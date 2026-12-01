# ==============================================================================
# report_frontmatter.py - Front Matter for SchemeSaathi Minor Project Report
# Birla Institute of Technology, Mesra, Ranchi
# ==============================================================================

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

def add_front_matter(builder):
    doc = builder.doc

    # --------------------------------------------------------------------------
    # 1. COVER PAGE / TITLE PAGE
    # --------------------------------------------------------------------------
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(20)
    p_title.paragraph_format.space_after = Pt(10)
    p_title.paragraph_format.line_spacing = 1.3
    r_title = p_title.add_run("SchemeSaathi: An NLP-Based Indian Government Welfare Scheme Search and Recommendation System")
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(18)
    r_title.font.bold = True

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(6)
    p_sub.paragraph_format.space_after = Pt(16)
    r_sub = p_sub.add_run("(CA550 Small Industrial Training / Small Project / MOOC)")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(13)
    r_sub.font.bold = True

    p_rep = doc.add_paragraph()
    p_rep.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_rep.paragraph_format.space_before = Pt(8)
    p_rep.paragraph_format.space_after = Pt(4)
    r_rep = p_rep.add_run("A Project Report\nSubmitted in partial fulfilment of the requirements for the award of the Degree of")
    r_rep.font.name = "Times New Roman"
    r_rep.font.size = Pt(12)

    p_deg = doc.add_paragraph()
    p_deg.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_deg.paragraph_format.space_before = Pt(4)
    p_deg.paragraph_format.space_after = Pt(16)
    r_deg = p_deg.add_run("MASTER OF COMPUTER APPLICATIONS")
    r_deg.font.name = "Times New Roman"
    r_deg.font.size = Pt(14)
    r_deg.font.bold = True

    p_by = doc.add_paragraph()
    p_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_by.paragraph_format.space_before = Pt(4)
    p_by.paragraph_format.space_after = Pt(4)
    r_by = p_by.add_run("By")
    r_by.font.name = "Times New Roman"
    r_by.font.size = Pt(12)
    r_by.font.italic = True

    p_cand = doc.add_paragraph()
    p_cand.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cand.paragraph_format.space_before = Pt(4)
    p_cand.paragraph_format.space_after = Pt(2)
    r_cand = p_cand.add_run("TANISHA AGARWALA")
    r_cand.font.name = "Times New Roman"
    r_cand.font.size = Pt(14)
    r_cand.font.bold = True

    p_roll = doc.add_paragraph()
    p_roll.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_roll.paragraph_format.space_before = Pt(0)
    p_roll.paragraph_format.space_after = Pt(16)
    r_roll = p_roll.add_run("Roll No: MCA/10026/25")
    r_roll.font.name = "Times New Roman"
    r_roll.font.size = Pt(13)
    r_roll.font.bold = True

    # BIT Mesra Emblem
    if os.path.exists("bit_mesra_logo.png"):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(4)
        p_logo.paragraph_format.space_after = Pt(16)
        r_logo = p_logo.add_run()
        r_logo.add_picture("bit_mesra_logo.png", width=Inches(1.8))

    p_dept = doc.add_paragraph()
    p_dept.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dept.paragraph_format.space_before = Pt(8)
    p_dept.paragraph_format.space_after = Pt(2)
    r_dept = p_dept.add_run("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING\nBIRLA INSTITUTE OF TECHNOLOGY, MESRA\nRANCHI, JHARKHAND – 835215 (INDIA)")
    r_dept.font.name = "Times New Roman"
    r_dept.font.size = Pt(13)
    r_dept.font.bold = True

    p_year = doc.add_paragraph()
    p_year.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_year.paragraph_format.space_before = Pt(8)
    p_year.paragraph_format.space_after = Pt(0)
    r_year = p_year.add_run("2025")
    r_year.font.name = "Times New Roman"
    r_year.font.size = Pt(14)
    r_year.font.bold = True

    # --------------------------------------------------------------------------
    # 2. APPROVAL OF THE GUIDE
    # --------------------------------------------------------------------------
    doc.add_page_break()
    p_app_h = doc.add_paragraph()
    p_app_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_app_h.paragraph_format.space_before = Pt(36)
    p_app_h.paragraph_format.space_after = Pt(24)
    r_app_h = p_app_h.add_run("APPROVAL OF THE GUIDE")
    r_app_h.font.name = "Times New Roman"
    r_app_h.font.size = Pt(16)
    r_app_h.font.bold = True

    builder.add_p(
        'I recommend that the MCA Minor Project titled "SchemeSaathi: An NLP-Based Indian Government '
        'Welfare Scheme Search and Recommendation System" submitted by Tanisha Agarwala (Roll No. MCA/10026/25) '
        'is approved by me for submission. This should be accepted as fulfilling the partial requirements for '
        'the award of Degree of Master of Computer Application. To the best of my knowledge, the report represents '
        'work carried out by the student in the Department of Computer Science and Engineering, Birla Institute of '
        'Technology, Mesra and the content of this report does not form a basis for the award of any previous degree '
        'to anyone else.', space_after=60
    )

    p_sig_guide = doc.add_paragraph()
    p_sig_guide.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_sig_guide.paragraph_format.line_spacing = 1.3
    r_sig_g = p_sig_guide.add_run(
        "Date:   ________________________                ____________________________________\n"
        "                                                Dr. Amritanjali\n"
        "                                                Assistant Professor\n"
        "                                                Department of Computer Science & Engineering\n"
        "                                                Birla Institute of Technology, Mesra\n"
        "                                                Ranchi, Jharkhand – 835215"
    )
    r_sig_g.font.name = "Times New Roman"
    r_sig_g.font.size = Pt(12)

    # --------------------------------------------------------------------------
    # 3. DECLARATION CERTIFICATE
    # --------------------------------------------------------------------------
    doc.add_page_break()
    p_dec_h = doc.add_paragraph()
    p_dec_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dec_h.paragraph_format.space_before = Pt(36)
    p_dec_h.paragraph_format.space_after = Pt(24)
    r_dec_h = p_dec_h.add_run("DECLARATION CERTIFICATE")
    r_dec_h.font.name = "Times New Roman"
    r_dec_h.font.size = Pt(16)
    r_dec_h.font.bold = True

    builder.add_p("I certify that:")
    builder.add_bullet("The work contained in the report is original and has been done by myself under the general supervision of my supervisor.")
    builder.add_bullet("The work has not been submitted to any other Institute for any other degree or diploma.")
    builder.add_bullet("I have followed the guidelines provided by the Institute in writing the report.")
    builder.add_bullet("I have conformed to the norms and guidelines given in the Ethical Code of Conduct of the Institute.")
    builder.add_bullet("Whenever I have used materials (data, theoretical analysis, and text) from other sources, I have given due credit to them by citing them in the text of the report and giving their details in the references.")
    builder.add_bullet("Whenever I have quoted written materials from other sources, I have put them under quotation marks and given due credit to the sources by citing them and giving required details in the references.")

    p_sig_stud = doc.add_paragraph()
    p_sig_stud.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_sig_stud.paragraph_format.space_before = Pt(40)
    p_sig_stud.paragraph_format.line_spacing = 1.3
    r_sig_s = p_sig_stud.add_run(
        "Date:   ________________________                ____________________________________\n"
        "                                                Tanisha Agarwala\n"
        "                                                Roll No: MCA/10026/25\n"
        "                                                Department of Computer Science & Engineering\n"
        "                                                Birla Institute of Technology, Mesra\n"
        "                                                Ranchi, Jharkhand – 835215"
    )
    r_sig_s.font.name = "Times New Roman"
    r_sig_s.font.size = Pt(12)

    # --------------------------------------------------------------------------
    # 4. CERTIFICATE OF APPROVAL
    # --------------------------------------------------------------------------
    doc.add_page_break()
    p_coa_h = doc.add_paragraph()
    p_coa_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_coa_h.paragraph_format.space_before = Pt(36)
    p_coa_h.paragraph_format.space_after = Pt(24)
    r_coa_h = p_coa_h.add_run("CERTIFICATE OF APPROVAL")
    r_coa_h.font.name = "Times New Roman"
    r_coa_h.font.size = Pt(16)
    r_coa_h.font.bold = True

    builder.add_p(
        'This is to certify that the work embodied in this Minor Project Report entitled '
        '“SchemeSaathi: An NLP-Based Indian Government Welfare Scheme Search and Recommendation System”, '
        'is carried out by Tanisha Agarwala (Roll No: MCA/10026/25) has been approved for the award of the '
        'degree of Master of Computer Application of Birla Institute of Technology, Mesra, Ranchi.', space_after=50
    )

    p_coa_meta = doc.add_paragraph()
    p_coa_meta.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_coa_meta.paragraph_format.space_after = Pt(50)
    r_coa_m = p_coa_meta.add_run("Date:   ________________________\nPlace:  Ranchi")
    r_coa_m.font.name = "Times New Roman"
    r_coa_m.font.size = Pt(12)

    p_coa_sigs = doc.add_paragraph()
    p_coa_sigs.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_coa_sigs.paragraph_format.line_spacing = 1.3
    r_coa_s = p_coa_sigs.add_run(
        "____________________________________            ____________________________________\n"
        "(Chairman)                                      (Panel Coordinator)\n"
        "Head of the Department                          Examiner\n"
        "Dept. of Comp. Sc. & Engg.                      Dept. of Comp. Sc. & Engg.\n"
        "Birla Institute of Technology, Mesra            Birla Institute of Technology, Mesra\n"
        "Ranchi, Jharkhand – 835215                      Ranchi, Jharkhand – 835215"
    )
    r_coa_s.font.name = "Times New Roman"
    r_coa_s.font.size = Pt(12)

    # --------------------------------------------------------------------------
    # 5. ABSTRACT (Page i)
    # --------------------------------------------------------------------------
    doc.add_page_break()
    p_abs_h = doc.add_paragraph()
    p_abs_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_abs_h.paragraph_format.space_before = Pt(36)
    p_abs_h.paragraph_format.space_after = Pt(20)
    r_abs_h = p_abs_h.add_run("ABSTRACT")
    r_abs_h.font.name = "Times New Roman"
    r_abs_h.font.size = Pt(16)
    r_abs_h.font.bold = True

    builder.add_p(
        "Every year, the Central and State Governments in India allocate over ₹3 lakh crore across social safety, "
        "agriculture, healthcare, women empowerment, and educational programs. However, intended grassroots "
        "beneficiaries frequently fail to discover and access these entitlements due to severe information "
        "fragmentation across more than 50 ministerial web portals, bureaucratic terminology, and rigid keyword-matching "
        "search bars that fail on colloquial or Hinglish expressions. To overcome this critical discovery barrier, "
        "this project presents SchemeSaathi, an explainable, Natural Language Processing (NLP)-powered welfare scheme "
        "search and recommendation system.", space_after=10
    )
    builder.add_p(
        "The system operates on a curated, standardized corpus of 100 genuine welfare programs categorized into 9 distinct "
        "socio-economic domains: Agriculture & Farmers, Healthcare & Medical Support, Education & Scholarships, Housing & Urban "
        "Development, Women & Child Development, Social Security & Pensions, Employment & Skill Development, MSME & Financial "
        "Inclusion, and Renewable Energy. The retrieval engine employs NLTK tokenization, WordNet morphological lemmatization, "
        "and a custom bilingual domain lexicon that transparently expands colloquial and Hinglish citizen queries (e.g., 'beej kheti', "
        "'dawai ke liye paise', 'ladki ki padhai', 'ghar banana', 'budhapa pension') into formal administrative classifications.", space_after=10
    )
    builder.add_p(
        "Query and scheme representations are vectorized using a multi-field weighted Term Frequency-Inverse Document Frequency "
        "(TF-IDF) model with calibrated Cosine Similarity scoring. The enterprise backend is architected in Java 17 and Spring Boot "
        "3.2.5, featuring Spring Security 6 with BCrypt cryptographic password hashing, CSRF protection, and dual-identifier authentication "
        "(Email or 10-digit Indian Mobile Number), alongside a demographic affinity engine tailoring scheme discovery to citizen "
        "profiles. Rigorous automated evaluation across 35 benchmark test cases demonstrates 100% Top-1 retrieval accuracy, 95.8% "
        "Precision@3, and a Mean Reciprocal Rank (MRR) of 0.99, while delivering sub-25 millisecond query response times. "
        "SchemeSaathi provides an explainable, zero-cost, and scalable blueprint for inclusive digital governance.", space_after=18
    )

    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_kw_lbl = p_kw.add_run("Keywords: ")
    r_kw_lbl.font.name = "Times New Roman"
    r_kw_lbl.font.size = Pt(12)
    r_kw_lbl.font.bold = True
    r_kw_txt = p_kw.add_run("Natural Language Processing (NLP), Information Retrieval, TF-IDF, Cosine Similarity, Hinglish Query Expansion, Indian Welfare Schemes, Spring Boot, e-Governance.")
    r_kw_txt.font.name = "Times New Roman"
    r_kw_txt.font.size = Pt(12)
    r_kw_txt.font.italic = True

    # --------------------------------------------------------------------------
    # 6. ACKNOWLEDGEMENT (Page ii)
    # --------------------------------------------------------------------------
    doc.add_page_break()
    p_ack_h = doc.add_paragraph()
    p_ack_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ack_h.paragraph_format.space_before = Pt(36)
    p_ack_h.paragraph_format.space_after = Pt(20)
    r_ack_h = p_ack_h.add_run("ACKNOWLEDGEMENT")
    r_ack_h.font.name = "Times New Roman"
    r_ack_h.font.size = Pt(16)
    r_ack_h.font.bold = True

    builder.add_p(
        "I express my profound gratitude and sincere appreciation to my project supervisor, Dr. Amritanjali, "
        "Assistant Professor, Department of Computer Science and Engineering, Birla Institute of Technology, "
        "Mesra, for her invaluable guidance, constant motivation, insightful suggestions, and encouragement "
        "throughout the conception, design, and execution of this MCA minor project. Her scholarly feedback and "
        "rigorous evaluations have been instrumental in refining the technical depth of this research.", space_after=10
    )
    builder.add_p(
        "I extend my heartfelt thanks to the Head of the Department, Department of Computer Science and Engineering, "
        "Birla Institute of Technology, Mesra, for providing the necessary infrastructural facilities, high-performance "
        "computational resources, and an inspiring academic environment conducive to advanced software engineering.", space_after=10
    )
    builder.add_p(
        "I am also deeply grateful to all faculty members, technical officers, and administrative staff of the "
        "Department of Computer Science and Engineering for their direct and indirect support, constructive feedback, "
        "and academic guidance during my Master of Computer Applications (MCA) program.", space_after=10
    )
    builder.add_p(
        "Lastly, I extend my warmest gratitude to my parents, family members, and classmates for their unyielding "
        "moral support, endless patience, and continuous encouragement throughout the completion of this project work.", space_after=30
    )

    p_ack_sig = doc.add_paragraph()
    p_ack_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_ack_sig.paragraph_format.line_spacing = 1.3
    r_ack_s = p_ack_sig.add_run(
        "____________________________________\n"
        "(Signature)\n"
        "Tanisha Agarwala\n"
        "Roll No: MCA/10026/25\n"
        "Department of Computer Science & Engineering\n"
        "Birla Institute of Technology, Mesra"
    )
    r_ack_s.font.name = "Times New Roman"
    r_ack_s.font.size = Pt(12)

    # --------------------------------------------------------------------------
    # 7. TABLE OF CONTENTS (Pages iii-iv)
    # --------------------------------------------------------------------------
    doc.add_page_break()
    p_toc_h = doc.add_paragraph()
    p_toc_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc_h.paragraph_format.space_before = Pt(28)
    p_toc_h.paragraph_format.space_after = Pt(16)
    r_toc_h = p_toc_h.add_run("TABLE OF CONTENTS")
    r_toc_h.font.name = "Times New Roman"
    r_toc_h.font.size = Pt(16)
    r_toc_h.font.bold = True

    toc_entries = [
        ("APPROVAL OF THE GUIDE", "", "ii"),
        ("DECLARATION CERTIFICATE", "", "iii"),
        ("CERTIFICATE OF APPROVAL", "", "iv"),
        ("ABSTRACT", "", "v"),
        ("ACKNOWLEDGEMENT", "", "vi"),
        ("LIST OF FIGURES", "", "viii"),
        ("LIST OF TABLES", "", "ix"),
        ("LIST OF ABBREVIATIONS", "", "x"),
        ("CHAPTER 1: INTRODUCTION", "", "1"),
        ("", "1.1 Background and Socio-Economic Context", "1"),
        ("", "1.2 Information Asymmetry and Digital Divide in Indian Welfare", "2"),
        ("", "1.3 Linguistic and Terminology Barriers (Bureaucracy vs. Hinglish)", "3"),
        ("", "1.4 Motivation and Societal Impact", "4"),
        ("", "1.5 Project Objectives and Research Scope", "5"),
        ("", "1.6 Organization of the Project Report", "6"),
        ("CHAPTER 2: LITERATURE REVIEW AND RELATED WORK", "", "7"),
        ("", "2.1 Evolution of e-Governance and Direct Benefit Transfer in India", "7"),
        ("", "2.2 Comparative Study of Contemporary Welfare Portals", "8"),
        ("", "2.3 Fundamental Limitations of Keyword-Only Search Engines", "10"),
        ("", "2.4 Foundations of Natural Language Processing and Information Retrieval", "11"),
        ("", "2.5 Comparative Analysis of Information Retrieval Models", "13"),
        ("", "2.6 Application Security and Scalability in Public Governance Systems", "14"),
        ("CHAPTER 3: METHODOLOGY AND SYSTEM ARCHITECTURE", "", "15"),
        ("", "3.1 System Architectural Design and Decoupled Microservices", "15"),
        ("", "3.2 Dataset Curation, Classification, and Feature Engineering", "17"),
        ("", "3.3 End-to-End NLP Information Retrieval Pipeline", "19"),
        ("", "3.4 Multi-Field Weighted TF-IDF Vectorization and Scoring Mechanics", "21"),
        ("", "3.5 Demographic Affinity and Explainable Recommendation Engine", "23"),
        ("", "3.6 Enterprise Backend Implementation with Spring Boot 3", "24"),
        ("", "3.7 Dual-Identifier Security and Access Control Architecture", "25"),
        ("", "3.8 Relational Database Modeling and Schema Specifications", "26"),
        ("", "3.9 Unified Modeling Language (UML) Diagrams", "27"),
        ("CHAPTER 4: EXPERIMENTAL RESULTS AND DISCUSSION", "", "29"),
        ("", "4.1 Experimental Environment and Computational Setup", "29"),
        ("", "4.2 Benchmark Test Suite and Pytest Automated Validation", "30"),
        ("", "4.3 Evaluation Metrics for Information Retrieval", "31"),
        ("", "4.4 Empirical Query Testing and Case Studies", "33"),
        ("", "4.5 Latency, Throughput, and Computational Overhead Analysis", "35"),
        ("", "4.6 Comparative Performance: SchemeSaathi vs Existing Solutions", "36"),
        ("", "4.7 Security Vulnerability and Robustness Audit", "37"),
        ("", "4.8 User Interface Walkthrough and Citizen Workflow", "38"),
        ("CHAPTER 5: CONCLUSION AND FUTURE SCOPE", "", "39"),
        ("", "5.1 Summary of Accomplished Research and Engineering Work", "39"),
        ("", "5.2 Societal Relevance, Inclusivity, and Academic Impact", "40"),
        ("", "5.3 Limitations of Current System Architecture", "41"),
        ("", "5.4 Future Enhancements and Technical Roadmap", "42"),
        ("REFERENCES", "", "43"),
        ("APPENDIX A: IMPLEMENTATION ARTIFACTS AND BENCHMARKS", "", "46"),
        ("", "A.1 Plagiarism Compliance and Originality Statement", "46"),
        ("", "A.2 Core NLP Preprocessing and Expansion Python Module", "47"),
        ("", "A.3 Spring Boot Dual-Authentication Security Configuration", "48"),
        ("", "A.4 Complete Benchmark Test Suite Execution Log (35 Scenarios)", "49"),
        ("", "A.5 Selected Curated Government Scheme Schema Specifications", "50")
    ]

    toc_table = doc.add_table(rows=len(toc_entries) + 1, cols=3)
    toc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    toc_table.autofit = False
    toc_table.rows[0].cells[0].width = Inches(2.5)
    toc_table.rows[0].cells[1].width = Inches(3.0)
    toc_table.rows[0].cells[2].width = Inches(0.7)

    hdr = toc_table.rows[0].cells
    hdr[0].text = "Section / Chapter"
    hdr[1].text = "Title"
    hdr[2].text = "Page"
    for idx in range(3):
        p = hdr[idx].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if idx == 2 else WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            r.font.bold = True

    for row_idx, (col0, col1, col2) in enumerate(toc_entries):
        row = toc_table.rows[row_idx + 1].cells
        row[0].width = Inches(2.5)
        row[1].width = Inches(3.0)
        row[2].width = Inches(0.7)
        row[0].text = col0
        row[1].text = col1
        row[2].text = col2
        for col_idx in range(3):
            p = row[col_idx].paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(1)
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if col_idx == 2 else WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                if col0 and not col1:
                    r.font.bold = True

    # --------------------------------------------------------------------------
    # 8. LIST OF FIGURES (Page v)
    # --------------------------------------------------------------------------
    doc.add_page_break()
    p_lof_h = doc.add_paragraph()
    p_lof_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lof_h.paragraph_format.space_before = Pt(28)
    p_lof_h.paragraph_format.space_after = Pt(16)
    r_lof_h = p_lof_h.add_run("LIST OF FIGURES")
    r_lof_h.font.name = "Times New Roman"
    r_lof_h.font.size = Pt(16)
    r_lof_h.font.bold = True

    figures_list = [
        ("Figure 1.1", "The Citizen Welfare Information Divide in India", "3"),
        ("Figure 3.1", "High-Level Three-Tier Microservice Architecture of SchemeSaathi", "16"),
        ("Figure 3.2", "Distribution of 100 Verified Government Schemes across 9 Categories", "18"),
        ("Figure 3.3", "End-to-End NLP Preprocessing and Information Retrieval Pipeline", "20"),
        ("Figure 3.4", "Bilingual Synonym & Hinglish Query Normalization Architecture", "21"),
        ("Figure 3.5", "Multi-Field TF-IDF Vector Space Modeling and Cosine Similarity Mechanics", "22"),
        ("Figure 3.6", "Enterprise Security Architecture with BCrypt & CSRF Guard", "25"),
        ("Figure 3.7", "Demographic Affinity & Personalized Ranking Engine", "24"),
        ("Figure 3.8", "Use Case Diagram for SchemeSaathi Citizen and Administrator Actors", "27"),
        ("Figure 3.9", "Class Diagram Representing Core Domain Entities and Services", "28"),
        ("Figure 3.10", "Sequence Diagram for NLP Search and Recommendation Workflow", "28"),
        ("Figure 4.1", "Empirical Retrieval Accuracy and Evaluation Metric Benchmarks", "32"),
        ("Figure 4.2", "SchemeSaathi Citizen Portal Dashboard & Home Interface", "38"),
        ("Figure 4.3", "Secure Dual-Identifier User Authentication Interface", "38"),
        ("Figure 4.4", "Explainable Search Retrieval & Recommendation Output Interface", "39"),
        ("Figure 4.5", "Analytics, Category Distribution, and Impact Analytics Interface", "39"),
        ("Figure 5.1", "Strategic Roadmap for SchemeSaathi Production Deployment", "42")
    ]

    lof_table = doc.add_table(rows=len(figures_list) + 1, cols=3)
    lof_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    lof_table.rows[0].cells[0].width = Inches(1.5)
    lof_table.rows[0].cells[1].width = Inches(4.0)
    lof_table.rows[0].cells[2].width = Inches(0.7)
    hdr_f = lof_table.rows[0].cells
    hdr_f[0].text = "Figure No."
    hdr_f[1].text = "Caption / Description"
    hdr_f[2].text = "Page"
    for idx in range(3):
        p = hdr_f[idx].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if idx != 1 else WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            r.font.bold = True

    for row_idx, (c0, c1, c2) in enumerate(figures_list):
        row = lof_table.rows[row_idx + 1].cells
        row[0].width = Inches(1.5)
        row[1].width = Inches(4.0)
        row[2].width = Inches(0.7)
        row[0].text = c0
        row[1].text = c1
        row[2].text = c2
        for col_idx in range(3):
            p = row[col_idx].paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(2)
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if col_idx == 2 else (WD_ALIGN_PARAGRAPH.CENTER if col_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT)
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)

    # --------------------------------------------------------------------------
    # 9. LIST OF TABLES (Page vi)
    # --------------------------------------------------------------------------
    doc.add_page_break()
    p_lot_h = doc.add_paragraph()
    p_lot_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lot_h.paragraph_format.space_before = Pt(28)
    p_lot_h.paragraph_format.space_after = Pt(16)
    r_lot_h = p_lot_h.add_run("LIST OF TABLES")
    r_lot_h.font.name = "Times New Roman"
    r_lot_h.font.size = Pt(16)
    r_lot_h.font.bold = True

    tables_list = [
        ("Table 2.1", "Comparison of Existing Government Scheme Portals vs SchemeSaathi", "9"),
        ("Table 2.2", "Comparative Feature Matrix of Information Retrieval Approaches", "13"),
        ("Table 3.1", "Curated Government Scheme Dataset Categorical Distribution", "17"),
        ("Table 3.2", "Multi-Field Feature Weights in Document Vector Space Representation", "22"),
        ("Table 3.3", "Relational Database Data Dictionary for `schemes` Table", "26"),
        ("Table 3.4", "Relational Database Data Dictionary for `users` Table", "27"),
        ("Table 4.1", "Hardware and Software Development Environment Specifications", "29"),
        ("Table 4.2", "Information Retrieval Performance Metrics on 35 Benchmark Test Queries", "32"),
        ("Table 4.3", "Empirical Evaluation of Hinglish and Colloquial Query Processing", "34"),
        ("Table 4.4", "End-to-End Latency and Execution Profiling Across Microservices", "35"),
        ("Table A.1", "Comprehensive Pytest Automated Test Suite Execution Results", "49")
    ]

    lot_table = doc.add_table(rows=len(tables_list) + 1, cols=3)
    lot_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    lot_table.rows[0].cells[0].width = Inches(1.5)
    lot_table.rows[0].cells[1].width = Inches(4.0)
    lot_table.rows[0].cells[2].width = Inches(0.7)
    hdr_t = lot_table.rows[0].cells
    hdr_t[0].text = "Table No."
    hdr_t[1].text = "Caption / Description"
    hdr_t[2].text = "Page"
    for idx in range(3):
        p = hdr_t[idx].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if idx != 1 else WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            r.font.bold = True

    for row_idx, (c0, c1, c2) in enumerate(tables_list):
        row = lot_table.rows[row_idx + 1].cells
        row[0].width = Inches(1.5)
        row[1].width = Inches(4.0)
        row[2].width = Inches(0.7)
        row[0].text = c0
        row[1].text = c1
        row[2].text = c2
        for col_idx in range(3):
            p = row[col_idx].paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(2)
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if col_idx == 2 else (WD_ALIGN_PARAGRAPH.CENTER if col_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT)
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)

    # --------------------------------------------------------------------------
    # 10. LIST OF ABBREVIATIONS (Page vii)
    # --------------------------------------------------------------------------
    doc.add_page_break()
    p_loa_h = doc.add_paragraph()
    p_loa_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_loa_h.paragraph_format.space_before = Pt(28)
    p_loa_h.paragraph_format.space_after = Pt(16)
    r_loa_h = p_loa_h.add_run("LIST OF ABBREVIATIONS")
    r_loa_h.font.name = "Times New Roman"
    r_loa_h.font.size = Pt(16)
    r_loa_h.font.bold = True

    abbreviations = [
        ("API", "Application Programming Interface"),
        ("BCrypt", "Blowfish Cryptographic Password Hashing Function"),
        ("BIT", "Birla Institute of Technology"),
        ("CSRF", "Cross-Site Request Forgery"),
        ("DBT", "Direct Benefit Transfer"),
        ("DFD", "Data Flow Diagram"),
        ("ER", "Entity-Relationship"),
        ("GUI", "Graphical User Interface"),
        ("HTTP", "Hypertext Transfer Protocol"),
        ("HTTPS", "Hypertext Transfer Protocol Secure"),
        ("IDF", "Inverse Document Frequency"),
        ("IEEE", "Institute of Electrical and Electronics Engineers"),
        ("JPA", "Jakarta Persistence API"),
        ("JVM", "Java Virtual Machine"),
        ("MCA", "Master of Computer Applications"),
        ("MGNREGA", "Mahatma Gandhi National Rural Employment Guarantee Act"),
        ("MRR", "Mean Reciprocal Rank"),
        ("MSME", "Micro, Small, and Medium Enterprises"),
        ("MVC", "Model-View-Controller"),
        ("NLP", "Natural Language Processing"),
        ("NLTK", "Natural Language Toolkit"),
        ("ORM", "Object-Relational Mapping"),
        ("PM-KISAN", "Pradhan Mantri Kisan Samman Nidhi"),
        ("PMJAY", "Pradhan Mantri Jan Arogya Yojana"),
        ("PMAY", "Pradhan Mantri Awas Yojana"),
        ("PWA", "Progressive Web Application"),
        ("RAG", "Retrieval-Augmented Generation"),
        ("REST", "Representational State Transfer"),
        ("SQL", "Structured Query Language"),
        ("TF-IDF", "Term Frequency-Inverse Document Frequency"),
        ("UML", "Unified Modeling Language"),
        ("URI", "Uniform Resource Identifier"),
        ("URL", "Uniform Resource Locator")
    ]

    loa_table = doc.add_table(rows=len(abbreviations) + 1, cols=2)
    loa_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    loa_table.rows[0].cells[0].width = Inches(2.0)
    loa_table.rows[0].cells[1].width = Inches(4.2)
    hdr_a = loa_table.rows[0].cells
    hdr_a[0].text = "Abbreviation"
    hdr_a[1].text = "Expanded Definition / Meaning"
    for idx in range(2):
        p = hdr_a[idx].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
            r.font.bold = True

    for row_idx, (c0, c1) in enumerate(abbreviations):
        row = loa_table.rows[row_idx + 1].cells
        row[0].width = Inches(2.0)
        row[1].width = Inches(4.2)
        row[0].text = c0
        row[1].text = c1
        for col_idx in range(2):
            p = row[col_idx].paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(1)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(10)
                if col_idx == 0:
                    r.font.bold = True

    print("Front Matter added successfully.")
