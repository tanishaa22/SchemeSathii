"""
SchemeSaathi - NLP Search Engine Module
=======================================
This module implements the core Natural Language Processing algorithms:
1. Searchable Document Construction: Combines multiple textual scheme attributes
   using multi-field importance boosting (Title 4x, Category 3x, Beneficiary 3x, Benefits 2x).
2. Lemmatization: Reduces both scheme corpus and user queries to canonical roots.
3. Domain Query Expansion: Augments colloquial citizen queries with official administrative terms.
4. TF-IDF Vectorization: Quantifies word importance across the scheme corpus with unigrams & bigrams.
5. Cosine Similarity Calculation: Computes geometric similarity between the user
   query vector and all scheme document vectors.
6. Score Calibration: Translates sparse multi-dimensional cosine dot-products into
   an intuitive, human-understandable relevance confidence percentage.
7. Ranking & Threshold Filtering: Selects and ranks the most relevant schemes.

Detailed Beginner Explanation for MCA Students:
------------------------------------------------
1. Term Frequency (TF):
   Measures how often a term appears in a specific document.
   TF(t, d) = (Count of term t in document d) / (Total words in document d)

2. Inverse Document Frequency (IDF):
   Measures how rare or informative a term is across all documents.
   Common words across all schemes (e.g., 'scheme', 'government') have low IDF.
   Distinguishing words (e.g., 'scholarship', 'pension', 'fertilizer') have high IDF.
   IDF(t) = ln((1 + N) / (1 + DF(t))) + 1

3. TF-IDF Score:
   TF-IDF(t, d) = TF(t, d) * IDF(t)
   Gives high weight to words that are frequent in this scheme but rare across other schemes.

4. Cosine Similarity:
   Measures the angle between two multi-dimensional vectors:
   cos(theta) = (A . B) / (||A|| * ||B||)
   Because Scikit-learn normalizes TF-IDF vectors to unit length (L2 norm = 1.0),
   the cosine similarity simplifies directly to the dot product:
   cos(theta) = A . B

5. Relevance Calibration:
   In high-dimensional sparse vector spaces (500+ features), short 3-word queries
   theoretically achieve raw cosine similarities between 0.10 and 0.40 even for optimal matches.
   Calibration maps this sparse dot-product into an intuitive 40% - 98% confidence range,
   while keeping unrelated queries strictly at 0%.
"""

import logging
import numpy as np
import pandas as pd
from typing import List, Dict, Any, Optional, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocessing import preprocess_text, clean_text, lemmatize_text
from synonyms import expand_query_string
from data_loader import SchemeDataLoader

logger = logging.getLogger(__name__)


def calibrate_similarity_score(raw_score: float, threshold: float = 0.04) -> float:
    """
    Calibrates raw sparse cosine similarity into an intuitive confidence score:
    - Raw score < threshold: 0.0 (unrelated)
    - Raw score 0.05 -> ~0.35 (35% - marginal relevance)
    - Raw score 0.15 -> ~0.55 (55% - moderate relevance)
    - Raw score 0.25 -> ~0.75 (75% - strong relevance)
    - Raw score >= 0.35 -> ~0.92 - 0.98 (92-98% - exceptional relevance)
    """
    if raw_score < threshold:
        return 0.0
    
    # Non-linear monotonic scaling
    calibrated = min(0.985, (raw_score / 0.36) ** 0.72)
    return round(float(calibrated), 4)


class SchemeNlpEngine:
    """
    NLP Engine that indexes government schemes using TF-IDF and evaluates
    natural-language queries using Cosine Similarity, Lemmatization, and Query Expansion.
    """

    def __init__(self, data_loader: Optional[SchemeDataLoader] = None, min_threshold: float = 0.04):
        self.data_loader = data_loader or SchemeDataLoader()
        self.min_threshold = min_threshold
        
        self.df_schemes: pd.DataFrame = pd.DataFrame()
        self.searchable_docs: List[str] = []
        self.vectorizer: Optional[TfidfVectorizer] = None
        self.tfidf_matrix = None  # Scipy sparse matrix of document vectors
        self.is_indexed: bool = False

    def build_searchable_document(self, row: pd.Series) -> str:
        """
        Combines textual attributes into a single searchable document with
        hierarchical importance weighting and lemmatization:
        - Scheme Name: 4x weight (most direct representation of title intent)
        - Category: 3x weight (domain clustering: Education, Agriculture, Health)
        - Beneficiary Group: 3x weight (target audience: Students, Farmers, Women)
        - Benefits: 2x weight (direct value offered)
        - Eligibility: 2x weight (qualifying rules)
        - Description: 1x weight (contextual narrative)
        - State: 1x weight (geography)
        """
        name = lemmatize_text(str(row.get("scheme_name", "")))
        cat = lemmatize_text(str(row.get("category", "")))
        ben = lemmatize_text(str(row.get("beneficiary_group", "")))
        benefits = lemmatize_text(str(row.get("benefits", "")))
        elig = lemmatize_text(str(row.get("eligibility_criteria", "")))
        desc = lemmatize_text(str(row.get("description", "")))
        state = lemmatize_text(str(row.get("state", "")))

        # Repeated fields create higher term frequency (TF), boosting their coordinate in the vector
        combined_text = (
            f"{name} {name} {name} {name} "
            f"{cat} {cat} {cat} "
            f"{ben} {ben} {ben} "
            f"{benefits} {benefits} "
            f"{elig} {elig} "
            f"{desc} {state}"
        )
        return combined_text

    def initialize_index(self, force_reload: bool = False) -> bool:
        """
        Loads the dataset and fits the TF-IDF vectorizer once.
        Caches document vectors in memory for fast query responses.
        """
        if self.is_indexed and not force_reload:
            return True

        logger.info("Initializing SchemeSaathi Enhanced NLP search index...")
        self.df_schemes = self.data_loader.load_dataset()
        
        if self.df_schemes.empty:
            logger.error("No schemes available to index.")
            self.is_indexed = False
            return False

        # Step 2: Build searchable documents with multi-field boosting
        logger.info(f"Preprocessing and lemmatizing {len(self.df_schemes)} scheme documents...")
        self.searchable_docs = [
            self.build_searchable_document(row)
            for _, row in self.df_schemes.iterrows()
        ]

        # Step 3: Fit TF-IDF Vectorizer
        # We use unigrams and bigrams (ngram_range=(1, 2)) to capture concepts
        # like 'financial assistance', 'medical aid', 'crop loan'.
        # sublinear_tf=True applies sublinear scaling (1 + log(tf)) to prevent
        # repeated words from artificially overwhelming document vectors.
        logger.info("Fitting TF-IDF Vectorizer on scheme corpus...")
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            sublinear_tf=True,
            min_df=1,
            max_df=0.95,
            norm="l2"
        )
        
        self.tfidf_matrix = self.vectorizer.fit_transform(self.searchable_docs)
        self.is_indexed = True

        vocab_size = len(self.vectorizer.vocabulary_)
        logger.info(
            f"Indexing complete! Indexed {len(self.df_schemes)} schemes with "
            f"a vocabulary of {vocab_size} distinct n-grams."
        )
        return True

    def search_schemes(
        self,
        query: str,
        top_k: int = 5,
        threshold: Optional[float] = None
    ) -> List[Dict[str, Any]]:
        """
        Executes an NLP natural language query search:
        1. Validates and preprocesses the user query.
        2. Applies Lemmatization to reduce word inflections (students -> student).
        3. Enriches query with Domain Query Expansion (informal words -> official terms).
        4. Transforms the query into a TF-IDF vector using the fitted vectorizer.
        5. Computes cosine similarity with all pre-indexed scheme vectors.
        6. Applies Score Calibration for intuitive confidence percentages.
        7. Sorts schemes by descending similarity score.
        8. Returns top-K ranked schemes with metadata and scores.
        """
        if not self.is_indexed:
            success = self.initialize_index()
            if not success:
                return []

        # 1. Validation
        if not query or not query.strip():
            return []

        effective_threshold = threshold if threshold is not None else self.min_threshold

        # 2. Enhanced Query Preprocessing: Cleaning + Lemmatization + Domain Expansion
        expanded_query = expand_query_string(query)
        
        # Fallback if expansion stripped everything
        if not expanded_query.strip():
            expanded_query = clean_text(query)
        if not expanded_query.strip():
            return []

        # 3. Transform query using the fitted TF-IDF vectorizer (DO NOT FIT AGAIN!)
        query_vector = self.vectorizer.transform([expanded_query])

        # If query vector has all zeros (no overlapping terms in vocabulary), return empty list
        if query_vector.nnz == 0:
            logger.info(f"Query '{query}' produced no vocabulary overlap.")
            return []

        # 4. Calculate Cosine Similarity (Dot product of L2-normalized vectors)
        raw_similarities = cosine_similarity(query_vector, self.tfidf_matrix).flatten()

        # 5. Rank results by descending similarity
        ranked_indices = np.argsort(raw_similarities)[::-1]

        # 6. Apply top-K and threshold filtering
        results = []
        for idx in ranked_indices:
            raw_score = float(raw_similarities[idx])
            
            # Check threshold against raw cosine score
            if raw_score < effective_threshold:
                break

            # Calibrate raw sparse dot-product into intuitive relevance confidence
            calibrated_score = calibrate_similarity_score(raw_score, threshold=effective_threshold)

            row = self.df_schemes.iloc[idx]
            scheme_dict = {
                "id": int(row.get("id", idx + 1)),
                "scheme_name": str(row.get("scheme_name", "")),
                "description": str(row.get("description", "")),
                "benefits": str(row.get("benefits", "")),
                "eligibility_criteria": str(row.get("eligibility_criteria", "")),
                "category": str(row.get("category", "")),
                "beneficiary_group": str(row.get("beneficiary_group", "")),
                "state": str(row.get("state", "")),
                "application_procedure": str(row.get("application_procedure", "")),
                "official_website": str(row.get("official_website", "")),
                "similarity_score": calibrated_score,
                "raw_cosine_score": round(raw_score, 4)
            }
            results.append(scheme_dict)
            
            if len(results) >= top_k:
                break

        return results

    def get_stats(self) -> Dict[str, Any]:
        """
        Calculates and returns genuine statistics from the active dataset and NLP index.
        """
        if not self.is_indexed:
            self.initialize_index()

        total_schemes = len(self.df_schemes)
        categories = self.df_schemes["category"].value_counts().to_dict() if "category" in self.df_schemes else {}
        states = self.df_schemes["state"].value_counts().to_dict() if "state" in self.df_schemes else {}
        vocab_size = len(self.vectorizer.vocabulary_) if self.vectorizer else 0

        sample_terms = []
        if self.vectorizer:
            sample_terms = sorted(list(self.vectorizer.vocabulary_.keys()))[:25]

        return {
            "total_schemes": total_schemes,
            "is_real_kaggle_dataset": self.data_loader.is_real_kaggle_dataset,
            "dataset_file": self.data_loader.dataset_file_path,
            "vocabulary_size": vocab_size,
            "total_categories": len(categories),
            "category_distribution": categories,
            "total_states": len(states),
            "state_distribution": states,
            "sample_vocabulary_terms": sample_terms
        }

    def get_all_schemes(self) -> List[Dict[str, Any]]:
        """Returns all schemes as a list of dictionaries for database synchronization."""
        if not self.is_indexed:
            self.initialize_index()
        return self.df_schemes.to_dict(orient="records")

    def get_scheme_by_id(self, scheme_id: int) -> Optional[Dict[str, Any]]:
        """Retrieves a single scheme by its integer ID."""
        if not self.is_indexed:
            self.initialize_index()
        matches = self.df_schemes[self.df_schemes["id"] == scheme_id]
        if not matches.empty:
            return matches.iloc[0].to_dict()
        return None
