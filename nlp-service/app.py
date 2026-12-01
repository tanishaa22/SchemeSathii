"""
SchemeSaathi - NLP Flask Microservice
=====================================
REST API service exposing NLP search, preprocessing demonstrations,
corpus statistics, and evaluation metrics for the Spring Boot backend
and browser clients.

Endpoints:
- GET  /health                    : Health and index readiness check
- GET  /api/nlp/stats             : Corpus and vocabulary statistics
- POST /api/nlp/search            : Cosine-similarity ranked natural language query search
- GET  /api/nlp/schemes           : Export all canonical schemes for database sync
- POST /api/nlp/reload            : Reload dataset from disk and rebuild TF-IDF index
- GET  /api/nlp/evaluation        : Run Precision@5 benchmark evaluation
- GET  /api/nlp/preprocess-demo   : Step-by-step tokenization/stop-word removal demo for viva
"""

import os
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

from preprocessing import explain_preprocessing_step, preprocess_text
from synonyms import expand_query_string
from data_loader import SchemeDataLoader
from nlp_engine import SchemeNlpEngine
from evaluation import run_benchmark_evaluation

load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("SchemeSaathi-NlpService")

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing

# Initialize NLP Engine as a singleton
data_dir = os.environ.get("DATA_DIR", None)
min_threshold = float(os.environ.get("MIN_SIMILARITY_THRESHOLD", "0.05"))
loader = SchemeDataLoader(data_dir=data_dir)
engine = SchemeNlpEngine(data_loader=loader, min_threshold=min_threshold)

# Index corpus on startup
try:
    engine.initialize_index()
    logger.info("NLP Search Engine initialized successfully.")
except Exception as e:
    logger.error(f"Failed to initialize NLP Search Engine on startup: {e}")


@app.route("/health", methods=["GET"])
def health_check():
    """
    Health check endpoint reporting microservice status,
    whether the dataset is loaded, scheme count, and vocabulary size.
    """
    return jsonify({
        "status": "UP",
        "service": "SchemeSaathi NLP Microservice",
        "dataset_loaded": engine.is_indexed,
        "total_schemes": len(engine.df_schemes) if engine.is_indexed else 0,
        "vocabulary_size": len(engine.vectorizer.vocabulary_) if engine.vectorizer else 0,
        "is_real_kaggle_dataset": loader.is_real_kaggle_dataset,
        "dataset_file": loader.dataset_file_path
    }), 200


@app.route("/api/nlp/stats", methods=["GET"])
def get_corpus_statistics():
    """
    Returns authentic statistics from the active dataset and NLP index.
    """
    try:
        stats = engine.get_stats()
        return jsonify(stats), 200
    except Exception as e:
        logger.error(f"Error fetching statistics: {e}")
        return jsonify({"error": "Failed to compute corpus statistics", "details": str(e)}), 500


@app.route("/api/nlp/search", methods=["POST"])
def search_schemes_endpoint():
    """
    Primary NLP Search Endpoint.
    
    Expected JSON Body:
    {
        "query": "scholarship for college students",
        "topK": 5,
        "threshold": 0.05
    }
    """
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Invalid request body. Expected JSON object."}), 400

    query = data.get("query", "").strip()
    if not query:
        return jsonify({
            "error": "Query parameter cannot be empty.",
            "results": [],
            "total_found": 0
        }), 400

    top_k = int(data.get("topK", data.get("top_k", 5)))
    top_k = max(1, min(50, top_k))  # Limit between 1 and 50

    threshold = data.get("threshold", None)
    if threshold is not None:
        try:
            threshold = float(threshold)
            threshold = max(0.0, min(1.0, threshold))
        except (ValueError, TypeError):
            threshold = None

    try:
        results = engine.search_schemes(query=query, top_k=top_k, threshold=threshold)
        return jsonify({
            "query": query,
            "preprocessed_query": preprocess_text(query),
            "expanded_query": expand_query_string(query),
            "top_k": top_k,
            "threshold_applied": threshold if threshold is not None else engine.min_threshold,
            "total_found": len(results),
            "results": results
        }), 200
    except Exception as e:
        logger.error(f"Error during search execution for query '{query}': {e}", exc_info=True)
        return jsonify({"error": "Internal NLP search failure", "details": str(e)}), 500


@app.route("/api/nlp/schemes", methods=["GET"])
def get_all_schemes_endpoint():
    """
    Returns all indexed schemes for Spring Boot database initialization or sync.
    Supports optional category query param: ?category=Education
    """
    try:
        schemes = engine.get_all_schemes()
        category = request.args.get("category", None)
        if category:
            schemes = [s for s in schemes if str(s.get("category", "")).lower() == category.lower()]
        
        return jsonify({
            "total": len(schemes),
            "schemes": schemes
        }), 200
    except Exception as e:
        logger.error(f"Error retrieving schemes: {e}")
        return jsonify({"error": "Failed to retrieve schemes", "details": str(e)}), 500


@app.route("/api/nlp/schemes/<int:scheme_id>", methods=["GET"])
def get_scheme_by_id_endpoint(scheme_id: int):
    """Retrieves a single scheme by ID."""
    scheme = engine.get_scheme_by_id(scheme_id)
    if scheme:
        return jsonify(scheme), 200
    return jsonify({"error": f"Scheme with ID {scheme_id} not found."}), 404


@app.route("/api/nlp/reload", methods=["POST"])
def reload_index():
    """
    Forces reloading the dataset from disk and rebuilding the TF-IDF index.
    Useful after placing the full Kaggle dataset 'schemes.csv' in the data folder.
    """
    try:
        success = engine.initialize_index(force_reload=True)
        if success:
            return jsonify({
                "message": "Dataset and NLP index successfully reloaded.",
                "total_schemes": len(engine.df_schemes),
                "vocabulary_size": len(engine.vectorizer.vocabulary_),
                "is_real_kaggle_dataset": loader.is_real_kaggle_dataset
            }), 200
        else:
            return jsonify({"error": "Failed to reload dataset."}), 500
    except Exception as e:
        logger.error(f"Error reloading index: {e}")
        return jsonify({"error": "Failed to reload index", "details": str(e)}), 500


@app.route("/api/nlp/evaluation", methods=["GET"])
def get_evaluation_metrics():
    """
    Runs benchmark queries and returns Precision@5 evaluation metrics.
    """
    try:
        k = int(request.args.get("k", 5))
        report = run_benchmark_evaluation(engine, k=k)
        return jsonify(report), 200
    except Exception as e:
        logger.error(f"Error running evaluation: {e}")
        return jsonify({"error": "Failed to run evaluation", "details": str(e)}), 500


@app.route("/api/nlp/preprocess-demo", methods=["GET"])
def preprocess_demo():
    """
    Demonstration helper for student viva:
    Accepts text input and displays the transformations at each discrete preprocessing stage.
    """
    sample = request.args.get("text", "Government provides Financial Assistance to College Students!")
    explanation = explain_preprocessing_step(sample)
    return jsonify(explanation), 200


@app.route("/api/nlp/download-instructions", methods=["GET"])
def download_instructions():
    """Returns instructions on how to acquire and load the full Kaggle dataset."""
    return jsonify(loader.get_kaggle_download_instructions()), 200


if __name__ == "__main__":
    port = int(os.environ.get("NLP_PORT", "5000"))
    logger.info(f"Starting SchemeSaathi NLP Microservice on http://0.0.0.0:{port}")
    app.run(host="0.0.0.0", port=port, debug=False)
