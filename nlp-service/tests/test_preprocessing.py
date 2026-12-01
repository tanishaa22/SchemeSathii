"""
Unit Tests for NLP Preprocessing Module
"""

import pytest
from preprocessing import (
    clean_text,
    tokenize_text,
    remove_stopwords,
    lemmatize_tokens,
    lemmatize_text,
    preprocess_text,
    explain_preprocessing_step,
    PRESERVED_WORDS
)
from synonyms import expand_query_tokens, expand_query_string


def test_lemmatize_tokens():
    tokens = ["students", "scholarships", "farmers", "hospitals"]
    lemmatized = lemmatize_tokens(tokens)
    assert "student" in lemmatized
    assert "scholarship" in lemmatized
    assert "farmer" in lemmatized
    assert "hospital" in lemmatized


def test_expand_query_string():
    query = "financial help for college fee"
    expanded = expand_query_string(query)
    assert "financial" in expanded
    assert "scholarship" in expanded or "tuition" in expanded
    assert "education" in expanded or "university" in expanded


def test_clean_text_basic():
    raw = "Government provides Financial Assistance to Students!"
    cleaned = clean_text(raw)
    assert "!" not in cleaned
    assert "government" in cleaned
    assert "financial assistance" in cleaned


def test_clean_text_handles_html_and_urls():
    raw = "<p>Apply at <a href='https://schemes.gov.in'>portal</a> for ₹5000 subsidy.</p>"
    cleaned = clean_text(raw)
    assert "<p>" not in cleaned
    assert "https" not in cleaned
    assert "subsidy" in cleaned


def test_clean_text_handles_none_and_empty():
    assert clean_text(None) == ""
    assert clean_text("") == ""
    assert clean_text("   ") == ""


def test_tokenize_text():
    text = "government scholarship for students"
    tokens = tokenize_text(text)
    assert tokens == ["government", "scholarship", "for", "students"]


def test_tokenize_text_empty():
    assert tokenize_text("") == []
    assert tokenize_text("   ") == []


def test_remove_stopwords_filters_common_words():
    tokens = ["the", "government", "provides", "a", "scholarship", "to", "all", "students"]
    filtered = remove_stopwords(tokens)
    assert "the" not in filtered
    assert "a" not in filtered
    assert "to" not in filtered
    assert "government" in filtered
    assert "scholarship" in filtered
    assert "students" in filtered


def test_remove_stopwords_preserves_critical_qualifiers():
    # 'not', 'without', 'no' must be retained as they affect eligibility meaning
    tokens = ["families", "not", "owning", "pucca", "house", "without", "land"]
    filtered = remove_stopwords(tokens)
    assert "not" in filtered
    assert "without" in filtered
    assert "house" in filtered


def test_preprocess_text_end_to_end():
    sample = "Government provides Financial Assistance to Students!"
    processed = preprocess_text(sample)
    assert "government" in processed
    assert "financial" in processed
    assert "assistance" in processed
    assert "students" in processed
    assert "to" not in processed


def test_preprocess_text_edge_cases():
    assert preprocess_text("") == ""
    assert preprocess_text(None) == ""
    assert preprocess_text("!!! ???") == ""
    assert preprocess_text("123 456") == "123 456"


def test_explain_preprocessing_step():
    sample = "Free Education for Girls!"
    exp = explain_preprocessing_step(sample)
    assert "step_1_input" in exp
    assert "step_2_cleaned_lowercase" in exp
    assert "step_3_tokenized" in exp
    assert "step_4_stopwords_removed" in exp
    assert "step_5_normalized_output" in exp
    assert exp["step_5_normalized_output"] != ""
