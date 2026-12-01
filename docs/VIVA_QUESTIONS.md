# SchemeSaathi: 35 Master Viva Questions & Answers
> **Subject:** Natural Language Processing & Full-Stack Web Development  
> **Degree Program:** Master of Computer Applications (MCA)  
> **Project:** SchemeSaathi: An NLP-Based Indian Government Welfare Scheme Search System

---

### SECTION 1: NLP Fundamentals & Preprocessing

#### Q1. What is Natural Language Processing (NLP), and why is it used in this project?
**Answer:**  
NLP is a branch of Artificial Intelligence that enables computers to understand, process, and analyze human language text. In SchemeSaathi, NLP is used to interpret natural-language queries from citizens (e.g. *"financial help for poor farmers"*) and match them against official government scheme descriptions using mathematical vector similarity, rather than rigid keyword matching.

#### Q2. Why didn't you just use SQL `LIKE '%keyword%'` queries in MySQL?
**Answer:**  
SQL `LIKE` queries perform brittle substring matching. If a user enters *"money for college fees"* but the database contains *"financial assistance for post-matric tuition"*, SQL returns zero rows because none of the literal words overlap. NLP uses tokenization, stop-word removal, and TF-IDF weighting to compute semantic and topical similarity across multi-word queries.

#### Q3. What is Text Preprocessing, and what steps did you implement?
**Answer:**  
Text preprocessing standardizes noisy human text into a clean format. In our `preprocessing.py` module, we perform:
1. **Case Normalization:** Converting all characters to lowercase.
2. **Noise Removal:** Stripping HTML tags, URLs, and punctuation marks.
3. **Whitespace Collapsing:** Replacing tabs, newlines, and multiple spaces with a single space.
4. **Tokenization:** Splitting text into word tokens using NLTK.
5. **Stop-word Removal:** Filtering out common grammatical words while keeping crucial qualifiers.

#### Q4. What is Tokenization, and which library did you use?
**Answer:**  
Tokenization is the task of breaking a sentence or paragraph into discrete linguistic units called tokens (words). We used the **NLTK (`nltk.tokenize.word_tokenize`)** library in Python, which applies language-specific punctuation and boundary rules.

#### Q5. What are Stop Words? Give examples.
**Answer:**  
Stop words are high-frequency grammatical words in a language (such as *the, is, at, which, on, for, a, an*) that appear ubiquitously across all documents but carry virtually no distinctive topical meaning.

#### Q6. Did you remove ALL stop words? Why or why not?
**Answer:**  
**No.** In government scheme eligibility, words like **"not"**, **"no"**, **"without"**, **"under"**, **"above"**, and **"only"** drastically alter legal requirements (e.g. *"families without land"* vs *"families with land"*). Removing them blindly would cause false matches and invert eligibility logic. Therefore, in `preprocessing.py`, we created a `PRESERVED_WORDS` whitelist that preserves negative and conditional words.

#### Q7. Did you use Stemming or Lemmatization? Why or why not?
**Answer:**  
We deliberately avoided aggressive stemming (like PorterStemmer) because it truncates words into non-dictionary stems (e.g., *"university"* &rarr; *"univers"*), which can cause false matches across distinct domains and reduces interpretability. Instead, we used **unigrams and bigrams (`ngram_range=(1, 2)`)** in TF-IDF, which natively captures phrases like *"financial assistance"* and *"college students"* without distorting word integrity.

---

### SECTION 2: TF-IDF & Vector Space Models

#### Q8. What does TF-IDF stand for, and what does it measure?
**Answer:**  
TF-IDF stands for **Term Frequency - Inverse Document Frequency**. It is a numerical statistic reflecting how important a word is to a specific document relative to an entire collection (corpus) of documents.

#### Q9. What is Term Frequency (TF)? What is the formula?
**Answer:**  
Term Frequency measures how often a word $t$ appears in a specific document $d$:
$$\text{TF}(t, d) = \frac{\text{Count of term } t \text{ in document } d}{\text{Total words in document } d}$$
In our project, we enabled sublinear scaling: $1 + \ln(\text{TF})$, so repeated words don't artificially dominate the vector.

#### Q10. What is Inverse Document Frequency (IDF)? What is the formula?
**Answer:**  
IDF measures how rare or informative a word is across all $N$ documents in the corpus:
$$\text{IDF}(t) = \ln\left(\frac{1 + N}{1 + \text{DF}(t)}\right) + 1$$
If a word like *"scheme"* appears in every document ($\text{DF} = N$), its IDF is minimal. If a word like *"fertilizer"* appears in only 10 schemes, its IDF is high.

#### Q11. How is the final TF-IDF score calculated?
**Answer:**  
$$\text{TF-IDF}(t, d) = \text{TF}(t, d) \times \text{IDF}(t)$$
A word receives a high TF-IDF score if it is frequent in the current document but rare across the other documents in the corpus.

#### Q12. What is an N-gram, and why did you use `ngram_range=(1, 2)`?
**Answer:**  
An N-gram is a contiguous sequence of $N$ items from a given text. A 1-gram (unigram) is a single word (*"financial"*), and a 2-gram (bigram) is a two-word phrase (*"financial assistance"*). By setting `ngram_range=(1, 2)` in Scikit-learn's `TfidfVectorizer`, our engine indexes both individual keywords and meaningful compound terms.

#### Q13. Do you retrain the TF-IDF Vectorizer on every user search request?
**Answer:**  
**No.** The `TfidfVectorizer` is fitted **once** when the scheme dataset is loaded at startup. The document vectors (`tfidf_matrix`) are cached in memory. When a user submits a query, we only call `vectorizer.transform([query])`, which takes milliseconds.

---

### SECTION 3: Cosine Similarity & Ranking

#### Q14. What is Cosine Similarity, and why is it used?
**Answer:**  
Cosine Similarity measures the cosine of the angle between two non-zero vectors in a multi-dimensional space:
$$\cos(\theta) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \|\mathbf{B}\|}$$
It evaluates the direction/orientation of vectors rather than their magnitude. A 10-word query and a 200-word scheme document pointing in the same topical direction will have a high cosine similarity close to 1.0.

#### Q15. Why not use Euclidean Distance instead of Cosine Similarity?
**Answer:**  
Euclidean distance measures absolute distance between coordinates. A long document with 500 words and a short query with 5 words would have a huge Euclidean distance even if they are on the exact same topic. Cosine similarity is length-independent because it normalizes vector lengths.

#### Q16. Why does Cosine Similarity simplify to the Dot Product in your code?
**Answer:**  
Scikit-learn's `TfidfVectorizer` applies $L_2$ normalization (`norm='l2'`) to each vector, making $\|\mathbf{A}\| = 1$ and $\|\mathbf{B}\| = 1$. Since the denominator is $1 \times 1 = 1$, the cosine similarity simplifies directly to the dot product $\mathbf{A} \cdot \mathbf{B}$, which is extremely fast to compute with NumPy.

#### Q17. How does the search function filter out irrelevant results?
**Answer:**  
After calculating cosine similarity scores, schemes are sorted in descending order. We then apply a **minimum similarity threshold** (default `0.05`). Any scheme with a score below this threshold is excluded so the user is not shown irrelevant documents.

#### Q18. Does a similarity score of 0.85 mean the user has an 85% chance of being eligible?
**Answer:**  
**No.** This is a crucial distinction. The similarity score represents **linguistic and topical overlap** between the query and the scheme text. It does not certify legal eligibility. Formal eligibility requires submitting official proofs (Aadhaar, income certificates, caste certificates) verified by government officers.

---

### SECTION 4: Information Retrieval Evaluation

#### Q19. How did you evaluate the performance of your NLP search system?
**Answer:**  
We implemented the standard Information Retrieval metric **Precision@K** (specifically **Precision@5**) using a benchmark test suite of diverse queries spanning Education, Agriculture, Healthcare, Housing, Women's Welfare, and Employment.

#### Q20. What is the formula for Precision@5?
**Answer:**  
$$\text{Precision}@5 = \frac{\text{Number of relevant schemes in the top 5 results}}{5}$$
If 4 out of the 5 schemes returned for *"scholarship for college students"* are genuine education assistance programs, Precision@5 is $4 / 5 = 0.80$ (or 80%).

#### Q21. What is the difference between Precision and Recall in search engines?
**Answer:**  
- **Precision** measures quality: *"Out of the results shown to the user, how many are actually relevant?"*  
- **Recall** measures completeness: *"Out of all relevant schemes that exist in the entire database, how many did the system retrieve?"*  
For a search interface where users only view the top 5 cards, Precision@5 is the most practical metric.

---

### SECTION 5: System Architecture & Technologies

#### Q22. Explain the overall system architecture of SchemeSaathi.
**Answer:**  
SchemeSaathi follows a decoupled 3-tier microservice architecture:
1. **Frontend:** Responsive web interface built with HTML5, Bootstrap 5, and Thymeleaf.
2. **Backend (Java Spring Boot):** Manages web routing, request validation, business logic, MySQL persistence, and calls the Python NLP service.
3. **NLP Engine (Python Flask):** Performs text preprocessing, tokenization, TF-IDF vectorization, and cosine similarity calculations.
4. **Database (MySQL):** Stores persistent government scheme records.

#### Q23. Why did you use two different languages (Python and Java)?
**Answer:**  
- **Python** is the industry standard for Natural Language Processing and Data Science due to mature libraries like NLTK, Pandas, NumPy, and Scikit-learn.
- **Java Spring Boot** is an enterprise-grade backend framework known for type safety, robust architectural layering (Controller-Service-Repository), high concurrency, and seamless database ORM via Spring Data JPA.
Decoupling them via HTTP REST APIs demonstrates modern microservice design principles.

#### Q24. How does Spring Boot communicate with the Python NLP service?
**Answer:**  
Spring Boot uses a dedicated HTTP client (`NlpRestClient`) powered by Spring's `RestTemplate` (with connection and read timeouts). It serializes queries to JSON, posts them to `http://localhost:5000/api/nlp/search`, and deserializes the JSON response into Java DTOs (`NlpSearchResponseDto`).

#### Q25. What happens if the Python NLP service crashes or is offline?
**Answer:**  
The `NlpRestClient` catches connection timeouts and network errors (`ResourceAccessException`), throwing a customized `NlpServiceException`. The `GlobalExceptionHandler` catches this and renders a friendly error page advising the administrator to start the Python microservice, preventing a raw 500 white-label crash.

---

### SECTION 6: Dataset & Data Engineering

#### Q26. Which dataset was used in this project?
**Answer:**  
The project is built around the **"MyScheme India — 4,670+ Government Welfare Schemes"** dataset sourced from India's official National e-Governance platform (`myscheme.gov.in`).

#### Q27. How does your system handle missing or messy data in the dataset?
**Answer:**  
In `data_loader.py`, we implement flexible data cleaning:
1. **Fuzzy Column Mapping:** Maps variations like `'Scheme Name'`, `'title'`, `'scheme_name'` into a canonical schema.
2. **Missing Values:** Replaces `NaN` and `null` with empty strings or standard fallbacks.
3. **Empty Descriptions:** Synthesizes an overview from the scheme title and benefits.
4. **Deduplication:** Strips duplicate entries based on normalized scheme titles.
5. **URL Sanitization:** Validates URLs and prefixes relative slugs with `https://www.myscheme.gov.in/schemes/`.

#### Q28. How do you keep the MySQL database and the Python NLP index in sync?
**Answer:**  
Both components share the exact same normalized canonical schema. On application startup, Spring Boot's `DatasetImportService` checks MySQL; if empty, it calls `GET /api/nlp/schemes` on the Flask microservice to populate MySQL with the exact records used to fit the TF-IDF matrix.

---

### SECTION 7: Advanced Concepts, Limitations & Scope

#### Q29. What are the main limitations of the TF-IDF approach?
**Answer:**  
1. **Synonym Blindness:** TF-IDF relies on lexical term overlap. It does not know that *"physician"* and *"doctor"* mean the same thing unless they co-occur.
2. **Out-of-Vocabulary (OOV) Terms:** Misspelled words or terms not seen during training receive zero vector weights.
3. **Bag-of-Words Assumption:** It ignores complex grammatical relationships and deep sentence semantics.

#### Q30. Why didn't you use Deep Learning, LLMs, or Transformers (BERT / GPT)?
**Answer:**  
1. **Explainability:** TF-IDF is fully transparent; we can inspect exact term weights, vocabulary matrices, and mathematical dot products during a viva.
2. **Hardware Constraints:** BERT and LLMs require heavy GPU hardware and substantial RAM, whereas TF-IDF runs efficiently on any standard laptop CPU.
3. **MCA Syllabus Alignment:** The core objective of this project is mastering fundamental NLP techniques (tokenization, stop words, TF-IDF, vector space models) rather than calling third-party API black boxes.

#### Q31. What is the difference between unigrams and bigrams?
**Answer:**  
A unigram is a single word token (e.g. *"assistance"*). A bigram is a two-word sequence (e.g. *"financial assistance"*). In our TF-IDF model, bigrams preserve phrases where meaning is lost if split.

#### Q32. What is sublinear TF scaling?
**Answer:**  
Standard TF uses raw term count. Sublinear TF replaces raw frequency $f$ with $1 + \ln(f)$ for $f > 0$. This dampens the impact of excessive word repetition, acknowledging that a word appearing 10 times is not 10 times more important than one appearing once.

#### Q33. What are JPA Entities and Repositories in Spring Boot?
**Answer:**  
- **JPA Entity (`Scheme.java`):** A Java class mapped to a relational database table (`schemes`) using Jakarta Persistence annotations (`@Entity`, `@Table`, `@Id`).
- **JPA Repository (`SchemeRepository.java`):** An interface extending `JpaRepository` that provides CRUD operations, custom JPQL queries, pagination, and sorting without writing boilerplate SQL.

#### Q34. How did you test both applications?
**Answer:**  
- **Python NLP Service:** Tested with **pytest** across 32 unit and integration tests covering cleaning, tokenization, stop-word preservation, vectorization, ranking, thresholding, and Flask API endpoints.
- **Java Spring Boot:** Tested with **JUnit 5 and Mockito** across 16 tests covering controllers, service methods, REST client mocking (`MockRestServiceServer`), and exception handling.

#### Q35. What is the future scope of SchemeSaathi?
**Answer:**  
1. **Multilingual NLP Support:** Adding Indic tokenizers (e.g., IndicNLP) to support Hindi, Tamil, Bengali, and Marathi queries.
2. **Semantic Dense Embeddings:** Upgrading from lexical TF-IDF to dense vector representations using Sentence-Transformers (MiniLM) for synonym matching.
3. **Conversational Assistant:** Implementing an eligibility questionnaire that checks citizen age, income, and category prerequisites against official rules.
