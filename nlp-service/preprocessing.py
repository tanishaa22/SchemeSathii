"""
SchemeSaathi - NLP Preprocessing Module
=======================================
This module implements the fundamental text preprocessing pipeline:
1. Lowercasing: Normalizing text to a common case so 'Student' and 'student' match.
2. Punctuation & Special Character Removal: Stripping irrelevant symbols.
3. Whitespace Normalization: Eliminating excess spaces, tabs, and newlines.
4. Tokenization: Splitting contiguous text into distinct words/tokens using NLTK.
5. Stop-word Removal: Filtering high-frequency grammatical words (e.g., 'the', 'is', 'in')
   while carefully preserving critical eligibility and negative qualifiers ('not', 'without', 'no').
6. Lemmatization: Normalizing inflected and plural word variants to their canonical dictionary root
   (e.g., 'students' -> 'student', 'farmers' -> 'farmer', 'subsidies' -> 'subsidy').

Why this is important for an MCA viva:
- Raw human text contains noise (case variations, punctuation, filler words).
- Preprocessing standardizes documents and user queries so TF-IDF can measure true topical overlap.
- Lemmatization solves inflectional mismatch without discarding root semantic meaning.
"""

import re
import string
from typing import List, Tuple, Dict, Any, Optional
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer, SnowballStemmer

# Ensure NLTK resources are available
try:
    _STOP_WORDS_SET = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords", quiet=True)
    _STOP_WORDS_SET = set(stopwords.words("english"))

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt", quiet=True)

try:
    nltk.data.find("corpora/wordnet")
except LookupError:
    nltk.download("wordnet", quiet=True)
    nltk.download("omw-1.4", quiet=True)

# Initialize Lemmatizer with safe fallback
try:
    _LEMMATIZER = WordNetLemmatizer()
    # Test execution
    _LEMMATIZER.lemmatize("students")
    _HAS_LEMMATIZER = True
except Exception:
    _LEMMATIZER = None
    _HAS_LEMMATIZER = False

try:
    _STEMMER = SnowballStemmer("english")
except Exception:
    _STEMMER = None

# Important words to PRESERVE even if present in the default stop words list.
# For government scheme eligibility, words like 'not', 'no', 'without' drastically
# alter legal and eligibility conditions. Blindly removing them causes false matches.
PRESERVED_WORDS = {
    "not", "no", "nor", "without", "against", "under", "above", 
    "below", "only", "all", "between", "both", "few", "more", "most"
}

# Common Hinglish conversational glue words (stop words) that Indian citizens type
# e.g., "kheti ke liye beej chahiye" -> "ke", "liye", "chahiye" are conversational filler words
HINGLISH_STOP_WORDS = {
    "ke", "liye", "ka", "ki", "ko", "se", "me", "mein", "par", "hai", "ho", "kare",
    "karna", "hoga", "chahiye", "kaise", "milega", "dena", "le", "wala", "wali",
    "wale", "aur", "ya", "bhi", "toh", "kya", "kab", "kaha", "kisko", "apna", "apni"
}

# Adjusted stop-words set: English + Hinglish minus essential negative qualifiers
EFFECTIVE_STOP_WORDS = (_STOP_WORDS_SET | HINGLISH_STOP_WORDS) - PRESERVED_WORDS


def clean_text(raw_text: str) -> str:
    """
    Cleans raw text by:
    - Handling None, NaN, and non-string inputs safely
    - Converting to lowercase
    - Removing HTML tags (if scraped)
    - Removing punctuation and special symbols
    - Normalizing repeated spaces to a single space
    
    Example:
    Input:  "Government provides Financial Assistance to Students!"
    Output: "government provides financial assistance to students"
    """
    if raw_text is None:
        return ""
    
    # Cast non-string types safely (e.g. floats, ints)
    text = str(raw_text)
    
    # 1. Lowercase normalization
    text = text.lower()
    
    # 2. Strip HTML tags if present (common in scraped government portals)
    text = re.sub(r"<[^>]+>", " ", text)
    
    # 3. Replace URLs with empty space
    text = re.sub(r"http[s]?://\S+", " ", text)
    
    # 4. Remove punctuation and symbols (preserve alphanumeric and spaces)
    text = re.sub(r"[^\w\s]", " ", text)
    
    # 5. Remove repeated spaces
    text = re.sub(r"\s+", " ", text).strip()
    
    return text


def tokenize_text(text: str) -> List[str]:
    """
    Tokenizes cleaned text into a list of individual word tokens using NLTK.
    Falls back to regex splitting if NLTK punkt is unavailable.
    
    Example:
    Input:  "government provides financial assistance"
    Output: ["government", "provides", "financial", "assistance"]
    """
    if not text or not text.strip():
        return []
    
    try:
        tokens = word_tokenize(text)
    except Exception:
        # Fallback regex tokenizer
        tokens = re.findall(r"\b\w+\b", text)
        
    return tokens


def remove_stopwords(tokens: List[str]) -> List[str]:
    """
    Filters out common grammatical English stop words from a list of tokens,
    while retaining meaningful eligibility modifiers (e.g. 'not', 'without').
    
    Example:
    Input:  ["government", "provides", "financial", "assistance", "to", "students"]
    Output: ["government", "provides", "financial", "assistance", "students"]
    """
    if not tokens:
        return []
    
    filtered = [
        token for token in tokens
        if (token not in EFFECTIVE_STOP_WORDS and len(token) > 1) or token in PRESERVED_WORDS
    ]
    return filtered


def lemmatize_tokens(tokens: List[str]) -> List[str]:
    """
    Normalizes words to their dictionary root form (lemma).
    Example:
    Input:  ["students", "scholarships", "farmers", "hospitals", "subsidies"]
    Output: ["student", "scholarship", "farmer", "hospital", "subsidy"]
    """
    if not tokens:
        return []

    lemmatized = []
    for token in tokens:
        if token in PRESERVED_WORDS:
            lemmatized.append(token)
            continue
            
        if _HAS_LEMMATIZER and _LEMMATIZER:
            lemma = _LEMMATIZER.lemmatize(token)
            # If noun lemmatization produced no change, check if it is a verb form (e.g. providing -> provide)
            if lemma == token and len(token) > 3:
                lemma = _LEMMATIZER.lemmatize(token, pos="v")
            lemmatized.append(lemma)
        elif _STEMMER:
            lemmatized.append(_STEMMER.stem(token))
        else:
            lemmatized.append(token)

    return lemmatized


def preprocess_text(raw_text: str, lemmatize: bool = False) -> str:
    """
    Complete end-to-end preprocessing pipeline for a text string:
    1. Clean text (lowercase, strip symbols, normalize spaces)
    2. Tokenize (split into word tokens)
    3. Filter stop words (preserve eligibility keywords)
    4. Optional lemmatization (canonical dictionary forms)
    5. Recombine tokens into a normalized string for TF-IDF vectorization.
    
    Example:
    Input:  "Government provides Financial Assistance to Students!"
    Output: "government provides financial assistance students" (lemmatize=False)
            "government provide financial assistance student" (lemmatize=True)
    """
    if not raw_text or str(raw_text).strip() == "" or str(raw_text).lower() == "nan":
        return ""
    
    cleaned = clean_text(raw_text)
    tokens = tokenize_text(cleaned)
    filtered_tokens = remove_stopwords(tokens)
    
    if lemmatize:
        filtered_tokens = lemmatize_tokens(filtered_tokens)
    
    return " ".join(filtered_tokens)


def lemmatize_text(raw_text: str) -> str:
    """Helper shortcut to preprocess and lemmatize text in one call."""
    return preprocess_text(raw_text, lemmatize=True)


def explain_preprocessing_step(sample_text: str) -> Dict[str, Any]:
    """
    Demonstration helper for student viva:
    Shows before-and-after representation at each discrete preprocessing step.
    """
    step1_raw = sample_text
    step2_cleaned = clean_text(sample_text)
    step3_tokens = tokenize_text(step2_cleaned)
    step4_filtered = remove_stopwords(step3_tokens)
    step5_lemmatized = lemmatize_tokens(step4_filtered)
    step6_final = " ".join(step5_lemmatized)
    
    return {
        "step_1_input": step1_raw,
        "step_2_cleaned_lowercase": step2_cleaned,
        "step_3_tokenized": step3_tokens,
        "step_4_stopwords_removed": step4_filtered,
        "step_5_lemmatized": step5_lemmatized,
        "step_5_normalized_output": " ".join(step4_filtered),
        "step_6_final_lemmatized_output": step6_final
    }
