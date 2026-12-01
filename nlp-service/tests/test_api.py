"""
Unit and Integration Tests for Flask NLP REST API Endpoints
"""

import pytest
import json
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    res = client.get("/health")
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "UP"
    assert data["dataset_loaded"] is True
    assert data["total_schemes"] > 0
    assert data["vocabulary_size"] > 0


def test_stats_endpoint(client):
    res = client.get("/api/nlp/stats")
    assert res.status_code == 200
    data = res.get_json()
    assert "total_schemes" in data
    assert "vocabulary_size" in data
    assert "category_distribution" in data
    assert data["total_schemes"] >= 10


def test_search_endpoint_valid_query(client):
    payload = {
        "query": "financial assistance for students higher education",
        "topK": 5,
        "threshold": 0.04
    }
    res = client.post(
        "/api/nlp/search",
        data=json.dumps(payload),
        content_type="application/json"
    )
    assert res.status_code == 200
    data = res.get_json()
    assert "results" in data
    assert data["total_found"] > 0
    first_result = data["results"][0]
    assert "scheme_name" in first_result
    assert "similarity_score" in first_result
    assert first_result["similarity_score"] >= 0.04


def test_search_endpoint_empty_query(client):
    payload = {"query": "  ", "topK": 5}
    res = client.post(
        "/api/nlp/search",
        data=json.dumps(payload),
        content_type="application/json"
    )
    assert res.status_code == 400
    data = res.get_json()
    assert "error" in data


def test_search_endpoint_missing_body(client):
    res = client.post("/api/nlp/search")
    assert res.status_code == 400


def test_get_all_schemes_endpoint(client):
    res = client.get("/api/nlp/schemes")
    assert res.status_code == 200
    data = res.get_json()
    assert "total" in data
    assert "schemes" in data
    assert data["total"] > 0


def test_get_scheme_by_id(client):
    res = client.get("/api/nlp/schemes/1")
    assert res.status_code == 200
    data = res.get_json()
    assert data["id"] == 1
    assert "scheme_name" in data


def test_get_scheme_by_invalid_id(client):
    res = client.get("/api/nlp/schemes/999999")
    assert res.status_code == 404


def test_preprocess_demo_endpoint(client):
    res = client.get("/api/nlp/preprocess-demo?text=Government+provides+Scholarship+to+Students")
    assert res.status_code == 200
    data = res.get_json()
    assert "step_1_input" in data
    assert "step_5_normalized_output" in data
    assert "scholarship" in data["step_5_normalized_output"]


def test_evaluation_endpoint(client):
    res = client.get("/api/nlp/evaluation?k=3")
    assert res.status_code == 200
    data = res.get_json()
    assert "mean_precision@3" in data
    assert "detailed_results" in data
