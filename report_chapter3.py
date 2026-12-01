# ==============================================================================
# report_chapter3.py - Chapter 3 for SchemeSaathi Project Report
# Birla Institute of Technology, Mesra, Ranchi
# ==============================================================================

import os
import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_chapter3(builder):
    # ==========================================================================
    # CHAPTER 3: METHODOLOGY AND SYSTEM ARCHITECTURE
    # ==========================================================================
    builder.add_chapter_heading(3, "METHODOLOGY AND SYSTEM ARCHITECTURE")

    builder.add_heading2("3.1 System Architectural Design and Decoupled Microservices")
    builder.add_p(
        "To achieve enterprise-grade resilience, horizontal scalability, and strict separation of concerns, SchemeSaathi is engineered "
        "as a decoupled, three-tier microservice architecture. Modern public e-governance systems must withstand unpredictable traffic "
        "surges during nationwide scheme enrollment drives while maintaining high availability and sub-second response times. Monolithic "
        "architectures intertwine presentation markup, database access, and computationally intensive machine learning inference inside a single "
        "runtime environment, creating severe performance bottlenecks. In contrast, SchemeSaathi isolates the NLP Information Retrieval "
        "engine into an autonomous Python service while anchoring business logic, session security, and database persistence inside an "
        "enterprise Java Spring Boot runtime."
    )
    builder.add_p(
        "The system comprises four primary architectural tiers communicating over secure, standardized network protocols:"
    )
    builder.add_bullet(
        "Engineered with HTML5, CSS3, modern Bootstrap 5, and Thymeleaf server-side template rendering, enhanced with asynchronous JavaScript "
        "(AJAX) for fluid search auto-complete and dynamic filtering. The interface is completely mobile-responsive, adhering to WCAG 2.1 "
        "accessibility standards to ensure seamless rendering across low-cost Android smartphones and desktop browsers.",
        bold_prefix="Presentation Tier (Client Layer): "
    )
    builder.add_bullet(
        "Built on Java 17 and Spring Boot 3.2.5 operating on port 8082. This tier acts as the centralized orchestrator, managing Spring Security 6 "
        "authentication, CSRF defenses, user profile state, demographic affinity scoring, and REST client communication.",
        bold_prefix="Application & Business Logic Tier: "
    )
    builder.add_bullet(
        "Constructed using Python 3.11, Flask, NLTK, and Scikit-learn operating on port 5000. It hosts the vectorized corpus representations, "
        "executes morphological tokenization, bilingual Hinglish synonym expansion, TF-IDF vectorization, and Cosine Similarity computations.",
        bold_prefix="NLP Retrieval & Inference Tier: "
    )
    builder.add_bullet(
        "Powered by MySQL 8.0 on port 3307, managed via Spring Data JPA and Hibernate ORM with HikariCP connection pooling, providing ACID-compliant "
        "persistence for citizen profiles and the standardized 100-scheme repository.",
        bold_prefix="Data Persistence Tier: "
    )

    builder.add_figure("presentation_assets/system_architecture.png", "Figure 3.1: High-Level Three-Tier Microservice Architecture of SchemeSaathi")

    builder.add_heading2("3.2 Dataset Curation, Classification, and Feature Engineering")
    builder.add_p(
        "A foundational challenge in public welfare informatics is the absence of a standardized, machine-readable dataset encompassing multi-ministerial "
        "welfare programs. Government circulars are traditionally disseminated as non-OCR scanned PDFs or unstructured press releases. For SchemeSaathi, "
        "a rigorous data engineering workflow was undertaken to curate, normalize, and verify a benchmark corpus of 100 genuine Indian welfare schemes."
    )
    builder.add_p(
        "Data was systematically ingested from official gazettes and statutory portals, including the Ministry of Agriculture and Farmers Welfare, "
        "Ministry of Health and Family Welfare, Ministry of Education, Ministry of Housing and Urban Affairs, Ministry of Women and Child Development, "
        "Ministry of Social Justice and Empowerment, Ministry of Skill Development, Ministry of MSME, and Ministry of New and Renewable Energy. "
        "Each scheme record was normalized into 9 structured attributes: Scheme ID, Official Title, Administering Ministry, Socio-Economic Category, "
        "Objective Statement, Detailed Benefits Breakdown, Strict Eligibility Criteria, Mandatory Document Checklist, and Direct Application URL."
    )

    builder.add_figure("presentation_assets/dataset_distribution.png", "Figure 3.2: Distribution of 100 Verified Government Schemes across 9 Categories")

    table_3_1_headers = ["Domain / Category", "No. of Schemes", "Representative Flagship Schemes", "Target Beneficiary Demographic", "Primary Ministry"]
    table_3_1_data = [
        ["Agriculture & Farmers Welfare", "15", "PM-KISAN, Kisan Credit Card, PM Fasal Bima, PMKSY, Soil Health Card", "Small / Marginal Farmers, Agricultural Laborers, Tenants", "Min. of Agriculture & Farmers Welfare"],
        ["Healthcare & Medical Support", "12", "Ayushman Bharat PMJAY, National Health Mission, PM Matritva Suraksha", "BPL Families, Rural Women, Chronic Disease Patients", "Min. of Health & Family Welfare"],
        ["Education & Scholarships", "14", "Post Matric Scholarship, Pre-Matric SC/ST, PM POSHAN, Pragati Scholarship", "Primary to Tertiary Students, SC/ST/OBC Scholars, Girls", "Ministry of Education"],
        ["Housing & Urban Development", "10", "PMAY-Gramin, PMAY-Urban, Affordable Rental Housing Complexes", "Homeless, Slum Dwellers, Low Income Group (LIG) Households", "Min. of Housing & Urban Affairs"],
        ["Women & Child Development", "11", "Sukanya Samriddhi Yojana, Beti Bachao Beti Padhao, Mission Shakti", "Girl Children, Pregnant & Lactating Mothers, Destitute Women", "Min. of Women & Child Development"],
        ["Social Security & Pensions", "10", "IGNOAPS Old Age Pension, Atal Pension Yojana, PM Vaya Vandana", "Senior Citizens (60+), Widows, Persons with Disabilities", "Min. of Social Justice & Empowerment"],
        ["Employment & Skill Dev.", "10", "MGNREGA, PM Kaushal Vikas Yojana 4.0, National Apprenticeship", "Rural Unskilled Labor, Unemployed Youth, Polytechnic Grads", "Min. of Skill Dev. & Entrepreneurship"],
        ["MSME & Financial Inclusion", "10", "PM Mudra Yojana, Stand-Up India, PM SVANidhi Street Vendor Loan", "Micro-Entrepreneurs, Street Vendors, SC/ST Business Owners", "Min. of Micro, Small & Medium Enterprises"],
        ["Renewable Energy & Solar", "8", "PM Surya Ghar Muft Bijli, PM-KUSUM Solar Pumps, Solar Mission", "Residential Homeowners, Farmers, Agricultural Pump Users", "Min. of New & Renewable Energy"]
    ]
    builder.add_table("Table 3.1: Curated Government Scheme Dataset Categorical Distribution", table_3_1_headers, table_3_1_data, [1.4, 0.7, 1.8, 1.3, 1.1])

    builder.add_heading2("3.3 End-to-End NLP Information Retrieval Pipeline")
    builder.add_p(
        "The NLP Retrieval Pipeline processes both offline corpus indexing and real-time citizen queries. When a citizen submits a search query "
        "(whether in standard English or vernacular Hinglish), the query traverses five sequential transformation stages designed to maximize semantic "
        "recall while maintaining ultra-low computational latency."
    )

    builder.add_figure("presentation_assets/nlp_pipeline.png", "Figure 3.3: End-to-End NLP Preprocessing and Information Retrieval Pipeline")

    builder.add_heading3("3.3.1 Preprocessing Workflow & Bilingual Stop-Word Elimination")
    builder.add_p(
        "The raw input string is first stripped of special punctuation symbols using regular expression matching `\\b[a-z0-9]+\\b` and converted to "
        "lowercase characters. Next, a customized bilingual stop-word elimination filter is applied. Standard English stop-word lists (such as the "
        "NLTK English corpus of 179 words) fail completely when confronted with Hinglish sentence structures. Consequently, SchemeSaathi integrates "
        "a domain-specific Hinglish stop-word lexicon encompassing high-frequency connective postpositions and auxiliaries: `ke`, `liye`, `ka`, "
        "`ki`, `ko`, `se`, `me`, `par`, `chahiye`, `milega`, `karna`, `karo`, `hoga`, `hai`, `hain`, `bhi`, `toh`, `apne`. Stripping these non-discriminatory "
        "tokens isolates the high-entropy semantic core."
    )

    builder.add_heading3("3.3.2 Bilingual Domain Synonym Normalization (Hinglish Engine)")
    builder.add_p(
        "To overcome the vocabulary mismatch between colloquial vernacular speech and formal statutory nomenclature, SchemeSaathi incorporates a "
        "curated, bidirectional bilingual synonym mapping dictionary (`synonyms.py`). The lexicon bridges colloquial agricultural, healthcare, "
        "educational, and socio-economic terms to their statutory equivalents."
    )

    builder.add_figure("presentation_assets/query_expansion_visual.png", "Figure 3.4: Bilingual Synonym & Hinglish Query Normalization Architecture")

    builder.add_p(
        "For example, when a citizen searches for 'beej kheti', the synonym normalizer maps 'beej' $\\rightarrow$ 'seed agricultural input' and 'kheti' $\\rightarrow$ "
        "'farming agriculture cultivator'. When a parent enters 'ladki ki padhai', the engine normalizes 'ladki' $\\rightarrow$ 'girl child woman female' and "
        "'padhai' $\\rightarrow$ 'education scholarship study'. This expansion occurs transparently before vector space projection, guaranteeing that "
        "the resulting query vector aligns perfectly with the statutory vocabulary embedded within the scheme corpus."
    )

    builder.add_algorithm(
        "Algorithm 3.1: Preprocessing and Bilingual Query Expansion Algorithm",
        [
            "Input: Raw citizen query string Q_raw, Bilingual Stop-word Set S_stop, Bilingual Synonym Map M_syn",
            "Output: Normalized expanded token vector T_exp",
            "Initialize T_clean = []",
            "Q_lower = Lowercase(Q_raw)",
            "Tokens = RegexTokenize(Q_lower, pattern='\\b[a-z0-9]+\\b')",
            "For each token t in Tokens:",
            "    If t not in S_stop and Length(t) > 1:",
            "        lemma_t = WordNetLemmatizer.lemmatize(t, pos='v')",
            "        lemma_t = WordNetLemmatizer.lemmatize(lemma_t, pos='n')",
            "        T_clean.append(lemma_t)",
            "Initialize T_exp = Copy(T_clean)",
            "For each token t in T_clean:",
            "    If t in M_syn.keys():",
            "        expanded_synonyms = M_syn[t]",
            "        For syn in expanded_synonyms:",
            "            If syn not in T_exp:",
            "                T_exp.append(syn)",
            "Return T_exp"
        ]
    )

    builder.add_heading2("3.4 Multi-Field Weighted TF-IDF Vectorization and Scoring Mechanics")
    builder.add_p(
        "A critical innovation in SchemeSaathi is the departure from naive flat-text concatenation. In a complex welfare document, distinct textual "
        "fields possess radically different semantic saliency. A match occurring within the official Scheme Name or Category is substantially more "
        "informative than an incidental keyword match buried inside a lengthy eligibility clause. To model this distinction, SchemeSaathi implements "
        "a Multi-Field Weighted Vector Space Model."
    )

    builder.add_figure("presentation_assets/vector_cosine_math.png", "Figure 3.5: Multi-Field TF-IDF Vector Space Modeling and Cosine Similarity Mechanics")

    builder.add_p(
        "Each scheme document $s$ is partitioned into five distinct textual zones: Scheme Title ($v_{name}$), Category ($v_{cat}$), Objective Statement "
        "($v_{obj}$), Detailed Benefits ($v_{ben}$), and Eligibility Criteria ($v_{elig}$). During offline indexing, the corpus vocabulary is fitted across "
        "all zones. The composite document vector $\\mathbf{Doc}(s)$ is computed as a linear combination of field vectors scaled by empirical importance weights:"
    )
    builder.add_equation_box(
        "3.1",
        "Doc(s) = 3.0 * v_name + 2.0 * v_cat + 2.0 * v_obj + 1.5 * v_ben + 1.0 * v_elig",
        "Multi-field weighted document vector composition."
    )

    table_3_2_headers = ["Document Field", "Assigned Multiplier Weight (w_f)", "Semantic Justification", "Field Examples"]
    table_3_2_data = [
        ["Scheme Title / Name", "3.0", "Direct nominal match represents highest intent confidence", "PM-KISAN, Ayushman Bharat, PMAY"],
        ["Socio-Economic Category", "2.0", "Domain categorization establishes macro-level relevance", "Agriculture, Healthcare, Education"],
        ["Objective Statement", "2.0", "High-entropy distillation of policy intention", "Income support to small and marginal landholding farmers"],
        ["Benefits Breakdown", "1.5", "Specific financial and material entitlements sought by citizen", "Rs. 6000 per year in three equal installments of Rs. 2000"],
        ["Eligibility Criteria", "1.0", "Demographic, economic, and landholding constraints", "Smallholder farmer owning cultivable land up to 2 hectares"]
    ]
    builder.add_table("Table 3.2: Multi-Field Feature Weights in Document Vector Space Representation", table_3_2_headers, table_3_2_data, [1.5, 1.2, 2.0, 1.6])

    builder.add_p(
        "When an expanded query vector $\\mathbf{q}$ is generated, the Cosine Similarity metric between $\\mathbf{q}$ and each composite document vector "
        "$\\mathbf{Doc}(s)$ is computed using Equation (2.4). A dynamic threshold $\\tau = 0.15$ is enforced: schemes exhibiting similarity scores below "
        "$\\tau$ are pruned from the candidate set to eliminate irrelevant noise. Surviving schemes are ranked in descending order of similarity score."
    )

    builder.add_algorithm(
        "Algorithm 3.2: Multi-Field TF-IDF and Cosine Ranking Algorithm",
        [
            "Input: Expanded Query Tokens T_exp, Scheme Corpus D = {s_1, s_2, ..., s_N}, Threshold tau = 0.15",
            "Output: Ranked List of Matching Schemes R_schemes with Relevance Percentages",
            "Construct query string Q_str = Join(T_exp, delimiter=' ')",
            "Transform Q_str into sparse TF-IDF query vector q using pre-fitted Vectorizer",
            "Initialize Scores = []",
            "For each scheme s_i in D:",
            "    Compute d_i = 3.0*v_name(s_i) + 2.0*v_cat(s_i) + 2.0*v_obj(s_i) + 1.5*v_ben(s_i) + 1.0*v_elig(s_i)",
            "    cosine_sim = (q . d_i) / (Norm(q) * Norm(d_i))",
            "    If cosine_sim >= tau:",
            "        percentage_score = Round(cosine_sim * 100, 1)",
            "        Scores.append( (s_i, percentage_score) )",
            "Sort Scores in descending order of percentage_score",
            "R_schemes = FormatOutput(Scores)",
            "Return R_schemes"
        ]
    )

    builder.add_heading2("3.5 Demographic Affinity and Explainable Recommendation Engine")
    builder.add_p(
        "Beyond keyword information retrieval, SchemeSaathi incorporates a demographic affinity recommendation engine. When an authenticated citizen "
        "logs into the portal, the Spring Boot backend inspects the citizen's profile attributes (Occupation, State of Residence, Gender, and Age). "
        "If a citizen's profile lists their occupation as 'Farmer' and their state as 'Jharkhand', the recommendation engine applies a demographic "
        "affinity boost (+15% relevance) to schemes belonging to the 'Agriculture' domain and schemes sponsored by the Government of Jharkhand."
    )

    builder.add_figure("presentation_assets/personalization_visual.png", "Figure 3.7: Demographic Affinity & Personalized Ranking Engine")

    builder.add_p(
        "Crucially, SchemeSaathi prioritizes *explainable AI*. For every retrieved scheme card, the UI renders an intuitive, transparent explanation "
        "badge: 'Matched 68.3% based on your query terms [beej, kheti]; Recommended based on your registered Farmer profile'. This total transparency "
        "fosters citizen trust and prevents algorithmic opacity."
    )

    builder.add_heading2("3.6 Enterprise Backend Implementation with Spring Boot 3")
    builder.add_p(
        "The application layer is engineered using Java 17 LTS and Spring Boot 3.2.5. The backend leverages Spring Framework's inversion of control "
        "(IoC) and dependency injection to achieve high testability and modularity. Key architectural components include:"
    )
    builder.add_bullet(
        "Handle incoming HTTP GET and POST requests, perform form validation using Jakarta Bean Validation (`@Valid`, `@NotBlank`, `@Size`), "
        "and route model attributes to Thymeleaf templates.",
        bold_prefix="Spring MVC Controllers (`AuthController`, `HomeController`, `SchemeController`): "
    )
    builder.add_bullet(
        "Encapsulates transactional business logic (`@Transactional`), coordinates inter-service REST communication with the Python NLP service via "
        "`RestTemplate`, and executes demographic affinity calculations.",
        bold_prefix="Service Layer (`UserService`, `SchemeService`, `NlpClientService`): "
    )
    builder.add_bullet(
        "Extends `JpaRepository<Scheme, Long>` and `JpaRepository<User, Long>`, providing type-safe, compile-time verified database query methods "
        "including custom JPQL queries for category filtering and user retrieval.",
        bold_prefix="Data Access Layer (`SchemeRepository`, `UserRepository`): "
    )

    builder.add_heading2("3.7 Dual-Identifier Security and Access Control Architecture")
    builder.add_p(
        "In rural and peri-urban India, many citizens do not possess personal email addresses, relying instead on mobile telephone numbers for all digital "
        "communications. Conversely, urban students and professionals predominantly utilize email. To accommodate both demographics seamlessly, "
        "SchemeSaathi implements an innovative Dual-Identifier Authentication architecture within Spring Security 6."
    )

    builder.add_figure("presentation_assets/security_visual.png", "Figure 3.6: Enterprise Security Architecture with BCrypt & CSRF Guard")

    builder.add_p(
        "During authentication, the citizen inputs an identifier string (which may be either a standard email format `user@example.com` or a 10-digit "
        "Indian mobile number `9876543210`) alongside their password. The custom `CustomUserDetailsService` inspects the input: if the string matches "
        "the regex `^[0-9]{10}$`, it queries `userRepository.findByMobileNumber(input)`; otherwise, it queries `userRepository.findByEmail(input)`. "
        "Passwords are cryptographically hashed using the BCrypt hashing function with a secure cost factor of 12, incorporating 128-bit random salts to "
        "neutralize rainbow table attacks. Cross-Site Request Forgery (CSRF) protection is enforced across all state-mutating endpoints."
    )

    builder.add_heading2("3.8 Relational Database Modeling and Schema Specifications")
    builder.add_p(
        "The relational database schema is deployed on MySQL 8.0, comprising two primary entities: `schemes` (persisting welfare program metadata) "
        "and `users` (persisting citizen credentials and demographic profiles). Tables 3.3 and 3.4 present the complete data dictionaries:"
    )

    table_3_3_headers = ["Column / Attribute Name", "SQL Data Type", "Nullability", "Constraints / Key", "Description & Semantic Purpose"]
    table_3_3_data = [
        ["id", "BIGINT", "NOT NULL", "PRIMARY KEY, AUTO_INCREMENT", "Surrogate primary key uniquely identifying each scheme"],
        ["name", "VARCHAR(255)", "NOT NULL", "UNIQUE, INDEXED", "Official nominal title of the government welfare scheme"],
        ["ministry", "VARCHAR(255)", "NOT NULL", "INDEXED", "Administering Central or State Ministry / Department"],
        ["category", "VARCHAR(100)", "NOT NULL", "INDEXED", "Socio-economic classification domain (e.g., Agriculture)"],
        ["objective", "TEXT", "NOT NULL", "None", "Summary statement outlining core public policy intention"],
        ["benefits", "TEXT", "NOT NULL", "None", "Detailed financial, subsidy, or in-kind entitlement specifics"],
        ["eligibility", "TEXT", "NOT NULL", "None", "Demographic, economic, landholding, and age criteria"],
        ["documents_required", "TEXT", "NULLABLE", "None", "Mandatory official identification and proof documents"],
        ["application_url", "VARCHAR(500)", "NULLABLE", "None", "Direct statutory URL to official government application portal"]
    ]
    builder.add_table("Table 3.3: Relational Database Data Dictionary for `schemes` Table", table_3_3_headers, table_3_3_data, [1.3, 1.1, 0.9, 1.4, 1.6])

    table_3_4_headers = ["Column / Attribute Name", "SQL Data Type", "Nullability", "Constraints / Key", "Description & Semantic Purpose"]
    table_3_4_data = [
        ["id", "BIGINT", "NOT NULL", "PRIMARY KEY, AUTO_INCREMENT", "Unique surrogate identifier for citizen account"],
        ["full_name", "VARCHAR(150)", "NOT NULL", "None", "Legal name of the registered citizen"],
        ["email", "VARCHAR(150)", "NOT NULL", "UNIQUE, INDEXED", "Registered email address for notifications and dual-login"],
        ["mobile_number", "VARCHAR(15)", "NOT NULL", "UNIQUE, INDEXED", "10-digit Indian mobile number for SMS and dual-login"],
        ["password", "VARCHAR(255)", "NOT NULL", "None", "BCrypt salted cryptographic hash (cost factor 12)"],
        ["occupation", "VARCHAR(100)", "NULLABLE", "None", "Citizen occupation used by demographic affinity engine"],
        ["state_of_residence", "VARCHAR(100)", "NULLABLE", "None", "Indian state / UT of domicile for regional scheme filtering"],
        ["gender", "VARCHAR(20)", "NULLABLE", "None", "Gender for women-specific and maternal welfare targeting"],
        ["age", "INT", "NULLABLE", "None", "Citizen age for youth, student, or senior pension schemes"],
        ["role", "VARCHAR(50)", "NOT NULL", "None", "Authorization role (`ROLE_USER` or `ROLE_ADMIN`)"]
    ]
    builder.add_table("Table 3.4: Relational Database Data Dictionary for `users` Table", table_3_4_headers, table_3_4_data, [1.3, 1.1, 0.9, 1.4, 1.6])

    builder.add_heading2("3.9 Unified Modeling Language (UML) Diagrams")
    builder.add_p(
        "To provide a rigorous structural and behavioral specification of the SchemeSaathi architecture, UML diagrams were constructed modeling "
        "actor interactions, static object structures, and runtime message flows."
    )
    builder.add_p(
        "The primary actors interacting with the system include the *Citizen* (who registers, logs in via dual-identifiers, submits queries in "
        "English or Hinglish, browses categories, and views explainable recommendations) and the *Administrator* (who oversees scheme updates, "
        "monitors query latency metrics, and inspects analytics). Figure 3.8 models these interactions in a formal Use Case specification."
    )
    builder.add_p(
        "The static domain architecture is encapsulated in Figure 3.9, illustrating the object-oriented relationships between `User`, `Scheme`, "
        "`SchemeRepository`, `SchemeService`, `NlpClientService`, and Spring Security's `AuthenticationManager`. Figure 3.10 outlines the runtime "
        "Sequence Diagram: the citizen's HTTP GET query reaches the Spring Boot Controller, which dispatches a JSON payload to the Python NLP Flask service. "
        "The Python engine tokenizes, expands Hinglish synonyms, computes Cosine similarity across the vectorized corpus, and returns ranked scheme IDs "
        "and match scores back to Spring Boot, which decorates them with demographic affinity bonuses before returning the rendered view to the browser."
    )

    print("Chapter 3 added successfully.")
