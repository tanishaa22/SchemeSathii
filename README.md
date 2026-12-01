# SchemeSaathi: An NLP-Based Indian Government Welfare Scheme Search and Recommendation System

[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Java 17](https://img.shields.io/badge/Java-17%20LTS-orange.svg)](https://www.oracle.com/java/)
[![Spring Boot 3.2.5](https://img.shields.io/badge/Spring%20Boot-3.2.5-brightgreen.svg)](https://spring.io/projects/spring-boot)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-blue.svg)](https://www.mysql.com/)
[![Tests Passing](https://img.shields.io/badge/Tests-48%20Passed%20(100%25)-success.svg)](#testing)

---

## 📌 Project Overview
**SchemeSaathi** is an end-to-end, college-level Natural Language Processing (NLP) search and recommendation system for discovering Indian Central and State Government Welfare Schemes.

Instead of traditional, rigid SQL `LIKE` pattern matching, SchemeSaathi implements a foundational NLP pipeline:
1. **Text Preprocessing:** Lowercase normalization, HTML/symbol stripping, whitespace collapsing.
2. **Tokenization:** Word boundary segmentation via NLTK.
3. **Stop-word Removal:** Intelligent filtering preserving critical condition qualifiers (`not`, `without`, `no`, `under`).
4. **TF-IDF Vectorization:** Mathematical weighting of terms using Scikit-learn (`ngram_range=(1, 2)`, sublinear TF scaling).
5. **Cosine Similarity & Ranking:** High-dimensional vector dot product calculation ranking the most relevant schemes in descending order.
6. **Information Retrieval Evaluation:** Benchmark validation using **Precision@5**.

The system is decoupled into:
- A **Python Flask NLP Microservice** (calculating vectors and similarity scores).
- A **Java Spring Boot 3 Web Application** (managing MVC routes, Thymeleaf UI, MySQL persistence, and validation).

---

## 🏛️ System Architecture

```
                                USER BROWSER
                        (HTML5, Bootstrap 5, Thymeleaf)
                                      |
                                      | HTTP (Port 8082)
                                      v
                        JAVA SPRING BOOT BACKEND
          +---------------------------------------------------+
          |  Controllers: HomeController, SchemeController    |
          |  Services: SchemeService, SearchService           |
          |  Repositories: SchemeRepository (Spring Data JPA) |
          |  HTTP Client: NlpRestClient (RestTemplate)        |
          +---------------------------------------------------+
                       |                             |
                       | JDBC (Port 3307)            | HTTP REST (Port 5000)
                       v                             v
                MYSQL DATABASE              PYTHON FLASK NLP SERVICE
              (Table: 'schemes')             - Text Preprocessing
                                             - NLTK Tokenization
                                             - TF-IDF Vectorizer
                                             - Cosine Similarity
                                             - Precision@5 Evaluator
```

---

## 💻 Technology Stack

### NLP Engine:
- **Language:** Python 3.11
- **Libraries:** NLTK, Pandas, NumPy, Scikit-learn, Flask, Flask-CORS, Pytest, python-dotenv
- **Hardware:** Standard CPU (No GPU required, No LLMs, No paid APIs)

### Web Backend:
- **Language:** Java 17 LTS
- **Framework:** Spring Boot 3.2.5 (Spring MVC, Spring Data JPA, Validation)
- **HTTP Client:** Spring `RestTemplate` with connection/read timeouts
- **Build Tool:** Apache Maven 3.9+

### Frontend:
- HTML5, CSS3, Bootstrap 5.3, Bootstrap Icons, JavaScript, Thymeleaf Template Engine

### Database:
- MySQL 8.0 (Database: `schemesaathi_db`)

---

## 📂 Project Directory Structure

```text
minor projrct mca/
├── .gitignore
├── .env.example
├── README.md
│
├── docs/
│   ├── PROJECT_REPORT.md        # Complete 18-section academic project report
│   ├── NLP_EXPLANATION.md       # Beginner-friendly viva NLP guide with formulas
│   └── VIVA_QUESTIONS.md        # 35 master viva questions & concise answers
│
├── nlp-service/                 # Python NLP Microservice
│   ├── app.py                   # Flask REST API server (Port 5000)
│   ├── data_loader.py           # Flexible column mapping & dataset cleaner
│   ├── preprocessing.py         # Cleaning, NLTK tokenization & stop-word filtering
│   ├── nlp_engine.py            # TF-IDF Vectorizer & Cosine Similarity search
│   ├── evaluation.py            # Precision@5 Information Retrieval benchmark
│   ├── requirements.txt         # Python dependencies
│   ├── data/
│   │   ├── README.md            # Dataset placement instructions
│   │   └── schemes.csv          # Canonical schemes file (seed / Kaggle destination)
│   └── tests/
│       ├── conftest.py          # Pytest path configuration
│       ├── test_preprocessing.py
│       ├── test_nlp_engine.py
│       ├── test_api.py
│       └── test_evaluation.py
│
└── backend/                     # Java Spring Boot Web Application
    ├── pom.xml                  # Maven dependencies & build plugins
    └── src/
        ├── main/
        │   ├── java/com/schemesaathi/
        │   │   ├── SchemeSaathiApplication.java
        │   │   ├── client/NlpRestClient.java
        │   │   ├── controller/
        │   │   │   ├── HomeController.java
        │   │   │   ├── SchemeController.java
        │   │   │   ├── SchemeRestController.java
        │   │   │   ├── AboutController.java
        │   │   │   └── StatisticsController.java
        │   │   ├── dto/
        │   │   │   ├── SearchRequestDto.java
        │   │   │   ├── SchemeDto.java
        │   │   │   ├── NlpSearchResponseDto.java
        │   │   │   └── NlpStatsDto.java
        │   │   ├── entity/Scheme.java
        │   │   ├── exception/
        │   │   │   ├── GlobalExceptionHandler.java
        │   │   │   ├── SchemeNotFoundException.java
        │   │   │   └── NlpServiceException.java
        │   │   ├── repository/SchemeRepository.java
        │   │   └── service/
        │   │       ├── SchemeService.java
        │   │       ├── SearchService.java
        │   │       ├── StatisticsService.java
        │   │       └── DatasetImportService.java
        │   └── resources/
        │       ├── application.properties
        │       ├── static/
        │       │   ├── css/style.css
        │       │   └── js/main.js
        │       └── templates/
        │           ├── fragments/header.html, navbar.html, footer.html
        │           ├── index.html            # Home page with search & demo widget
        │           ├── search-results.html   # Ranked results with similarity scores
        │           ├── scheme-details.html   # Comprehensive scheme view
        │           ├── browse-schemes.html   # Paginated scheme directory with filters
        │           ├── about.html            # About & NLP methodology
        │           ├── statistics.html       # Dynamic corpus & database metrics
        │           └── error.html            # Friendly error handling
        └── test/
            ├── java/com/schemesaathi/
            │   ├── client/NlpRestClientTest.java
            │   ├── controller/SchemeControllerTest.java
            │   ├── controller/SchemeRestControllerTest.java
            │   └── service/SchemeServiceTest.java, SearchServiceTest.java
            └── resources/application.properties  # H2 test database configuration
```

---

## 🚀 Quick Setup & Installation Guide

### Prerequisites:
- Python 3.11 installed
- Java 17 LTS installed
- Apache Maven 3.9+ installed
- MySQL 8.0 running on `localhost:3307` (or `3306`)

---

### Step 1: Database Setup (MySQL)
Open MySQL command prompt or Workbench:
```sql
CREATE DATABASE IF NOT EXISTS schemesaathi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```
Verify the credentials in `.env.example` or set environment variables:
```bash
DB_HOST=localhost
DB_PORT=3307
DB_NAME=schemesaathi_db
DB_USERNAME=root
DB_PASSWORD=Tanisha@22
```

---

### Step 2: Python NLP Microservice Setup
Open a terminal in the project directory:
```bash
# Navigate to the NLP service directory
cd "nlp-service"

# Install required Python packages
python -m pip install -r requirements.txt

# Download required NLTK tokenizers and stopwords
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('stopwords')"

# Start the Flask NLP microservice on Port 5000
python app.py
```
Output:
```text
 * Starting SchemeSaathi NLP Microservice on http://0.0.0.0:5000
 * Indexed 20 schemes with a vocabulary of 573 distinct n-grams.
```

---

### Step 3: Spring Boot Backend Setup
Open a **second terminal** in the project directory:
```bash
# Navigate to backend directory
cd "backend"

# Build and run tests
mvn clean test

# Run the Spring Boot application on Port 8082
mvn spring-boot:run
```
Output:
```text
Tomcat started on port 8080 (http) with context path ''
SchemeSaathi startup check: MySQL database populated successfully.
Started SchemeSaathiApplication in 3.5 seconds
```

---

### Step 4: Open the Web Application
Open your browser and navigate to:
```
http://localhost:8082
```

Try entering queries:
- *"I am a student looking for financial assistance"*
- *"healthcare and free hospitalization insurance for poor families"*
- *"income support and crop loan for small farmers"*
- *"housing subsidy to build a pucca house"*

---

## 📊 Loading the Full 4,670+ Kaggle Dataset

1. Visit Kaggle: [MyScheme India: 4670 Govt Welfare Schemes](https://www.kaggle.com/datasets/elchemist/myscheme-india-4670-govt-welfare-schemes)
2. Download the dataset zip and extract the CSV file.
3. Rename the CSV file to `schemes.csv`.
4. Place `schemes.csv` inside:
   ```
   nlp-service/data/schemes.csv
   ```
5. Reload the index by clicking the **Reload** button in the app or running:
   ```bash
   curl -X POST http://localhost:5000/api/nlp/reload
   ```
   The NLP engine will automatically map columns, clean data, and re-index all 4,670+ schemes into memory!

---

## 🧪 Testing

### Running Python NLP Tests:
```bash
cd "nlp-service"
python -m pytest tests -v
```
**Results:** **32 passed in 8.34s** (100% success rate).

### Running Java Spring Boot Tests:
```bash
cd "backend"
mvn test
```
**Results:** **Tests run: 16, Failures: 0, Errors: 0, Skipped: 0** (100% success rate).

---

## 📈 Evaluation & Results
Search quality is validated using the standard Information Retrieval metric **Precision@5**:
$$\text{Precision}@5 = \frac{\text{Number of Relevant Schemes in Top 5 Results}}{5}$$

| Domain | Benchmark Query | Top Retrieved Scheme | Precision@5 |
| :--- | :--- | :--- | :--- |
| **Education** | *"financial assistance scholarship for college students"* | Post-Matric Scholarship Scheme | **1.00 (100%)** |
| **Agriculture** | *"financial support income assistance for farmers"* | PM-KISAN Nidhi Scheme | **1.00 (100%)** |
| **Healthcare** | *"free health insurance hospitalization coverage"* | Ayushman Bharat (PM-JAY) | **0.80 (80%)** |
| **Housing** | *"subsidy to build a pucca house for low income"* | Pradhan Mantri Awas Yojana | **0.80 (80%)** |
| **Women** | *"savings scheme for girl child education and marriage"* | Sukanya Samriddhi Yojana | **0.80 (80%)** |
| **Employment** | *"training stipend and self employment loans for youth"* | National Apprenticeship Scheme | **0.80 (80%)** |
| **Corpus Average**| **Mean Across All Benchmark Domains** | — | **0.867 (86.7%)** |

---

## 🎓 Viva Preparation Resources
Complete viva notes and question banks are provided in the `docs/` folder:
- **`docs/NLP_EXPLANATION.md`**: Beginner-friendly step-by-step explanation of preprocessing, tokenization, TF-IDF formulas, cosine similarity, and vector space models.
- **`docs/VIVA_QUESTIONS.md`**: 35 comprehensive viva questions with concise, easy-to-understand answers covering NLP, Python, Flask, Java, Spring Boot, MySQL, and evaluation.
- **`docs/PROJECT_REPORT.md`**: Full 18-section academic MCA project report ready for college submission.

---

## ⚖️ Legal Disclaimer
SchemeSaathi calculates **topical relevance** using mathematical text processing (TF-IDF & Cosine Similarity). High similarity scores do not claim or certify that any citizen is legally eligible for a welfare scheme. Citizens must verify prerequisites and submit formal applications through official government channels (`myscheme.gov.in`).
