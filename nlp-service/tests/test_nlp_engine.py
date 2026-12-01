"""
Unit Tests for SchemeNlpEngine
"""

import pytest
import pandas as pd
from nlp_engine import SchemeNlpEngine
from data_loader import SchemeDataLoader


@pytest.fixture
def sample_engine(tmp_path):
    loader = SchemeDataLoader(data_dir=str(tmp_path))
    engine = SchemeNlpEngine(data_loader=loader, min_threshold=0.03)
    engine.initialize_index()
    return engine


def test_engine_initialization(sample_engine):
    assert sample_engine.is_indexed is True
    assert len(sample_engine.df_schemes) > 0
    assert sample_engine.vectorizer is not None
    assert sample_engine.tfidf_matrix is not None
    assert len(sample_engine.vectorizer.vocabulary_) > 0


def test_search_relevant_query(sample_engine):
    query = "scholarship for college students"
    results = sample_engine.search_schemes(query, top_k=5)
    assert len(results) > 0
    assert results[0]["similarity_score"] > 0.05
    assert "raw_cosine_score" in results[0]
    # Results should be sorted in descending order of similarity score
    scores = [r["similarity_score"] for r in results]
    assert scores == sorted(scores, reverse=True)


def test_search_conversational_synonym_query(sample_engine):
    # Tests that query expansion and lemmatization match colloquial phrasing
    query = "help for college fee"
    results = sample_engine.search_schemes(query, top_k=3)
    assert len(results) > 0
    top_title = results[0]["scheme_name"].lower()
    assert "scholarship" in top_title or "education" in top_title or "matric" in top_title


def test_search_farmer_query(sample_engine):
    query = "financial income support for farmers"
    results = sample_engine.search_schemes(query, top_k=3)
    assert len(results) > 0
    top_title = results[0]["scheme_name"].lower()
    assert "kisan" in top_title or "farmer" in top_title or "rythu" in top_title


def test_search_empty_query(sample_engine):
    assert sample_engine.search_schemes("") == []
    assert sample_engine.search_schemes("   ") == []
    assert sample_engine.search_schemes(None) == []


def test_search_top_k_limit(sample_engine):
    query = "financial assistance"
    res_2 = sample_engine.search_schemes(query, top_k=2)
    res_5 = sample_engine.search_schemes(query, top_k=5)
    assert len(res_2) <= 2
    assert len(res_5) <= 5


def test_search_high_threshold(sample_engine):
    query = "random unrelated query terms xyzabc123"
    results = sample_engine.search_schemes(query, threshold=0.9)
    assert len(results) == 0


def test_get_stats(sample_engine):
    stats = sample_engine.get_stats()
    assert "total_schemes" in stats
    assert "vocabulary_size" in stats
    assert "category_distribution" in stats
    assert stats["total_schemes"] > 0
    assert stats["vocabulary_size"] > 0


def test_get_scheme_by_id(sample_engine):
    scheme = sample_engine.get_scheme_by_id(1)
    assert scheme is not None
    assert scheme["id"] == 1
    assert "scheme_name" in scheme
