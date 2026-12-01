"""
Unit Tests for Evaluation Module
"""

import pytest
from evaluation import calculate_precision_at_k, run_benchmark_evaluation
from nlp_engine import SchemeNlpEngine
from data_loader import SchemeDataLoader


def test_calculate_precision_at_k_perfect():
    retrieved = [
        {"scheme_name": "Scholarship Scheme A", "description": "for students"},
        {"scheme_name": "Scholarship Scheme B", "description": "education aid"},
        {"scheme_name": "Higher Education Grant", "description": "tuition fee"},
        {"scheme_name": "Student Welfare", "description": "college support"},
        {"scheme_name": "Matric Assistance", "description": "scholarship fund"}
    ]
    keywords = ["scholarship", "education", "student"]
    prec = calculate_precision_at_k(retrieved, keywords, k=5)
    assert prec == 1.0


def test_calculate_precision_at_k_partial():
    retrieved = [
        {"scheme_name": "Scholarship A", "description": "for students"},
        {"scheme_name": "Unrelated Dam Project", "description": "civil works"},
        {"scheme_name": "Student Aid", "description": "educational help"},
        {"scheme_name": "Highway Expansion", "description": "toll road"},
        {"scheme_name": "Forest Reserve", "description": "wildlife sanctuary"}
    ]
    keywords = ["scholarship", "student", "educational"]
    prec = calculate_precision_at_k(retrieved, keywords, k=5)
    # 2 out of 5 relevant -> 0.40
    assert prec == 0.40


def test_calculate_precision_at_k_empty():
    assert calculate_precision_at_k([], ["farmer"], k=5) == 0.0


def test_run_benchmark_evaluation(tmp_path):
    loader = SchemeDataLoader(data_dir=str(tmp_path))
    engine = SchemeNlpEngine(data_loader=loader)
    engine.initialize_index()

    report = run_benchmark_evaluation(engine, k=5)
    assert "mean_precision@5" in report
    assert report["mean_precision@5"] > 0.0
    assert len(report["detailed_results"]) == 6
