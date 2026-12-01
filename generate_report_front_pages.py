import os
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING

def generate_report():
    input_path = r"C:\Users\TANISHA AGARWALA\.gemini\antigravity\brain\86f62353-b170-4bb4-8792-fbab23e6981a\.user_uploaded\media_1795419017482_624485e1.docx"
    doc = docx.Document(input_path)

    # -------------------------------------------------------------
    # PAGE 1: TITLE / COVER PAGE
    # -------------------------------------------------------------
    # P0: Title of the Project
    p0 = doc.paragraphs[0]
    p0.text = "SchemeSaathi: An NLP-Based Indian Government Welfare Scheme Search and Recommendation System"
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in p0.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(18)
        r.font.bold = True

    # P8: Student Name
    p8 = doc.paragraphs[8]
    p8.text = "Tanisha Agarwala"
    p8.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in p8.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(14)
        r.font.bold = True

    # P9: Roll Number
    p9 = doc.paragraphs[9]
    p9.text = "Roll No: MCA/10026/25"
    p9.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in p9.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
        r.font.bold = True

    # P23: Year
    p23 = doc.paragraphs[23]
    p23.text = "2025"
    p23.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in p23.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(14)
        r.font.bold = True

    # -------------------------------------------------------------
    # PAGE 2: APPROVAL OF THE GUIDE
    # -------------------------------------------------------------
    # P39: Approval body text part 1
    p39 = doc.paragraphs[39]
    p39.text = (
        'I recommend that the MCA Minor Project titled "SchemeSaathi: An NLP-Based Indian Government '
        'Welfare Scheme Search and Recommendation System" submitted by Tanisha Agarwala '
        '(Roll No. MCA/10026/25) is approved by me for submission. This should be accepted as '
        'fulfilling the partial requirements for the award of Degree of Master of Computer Application. '
        'To the best of my knowledge, the report represents work carried out by the student in '
    )
    p39.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p39.paragraph_format.line_spacing = 1.5
    for r in p39.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # P40: Approval body text part 2
    p40 = doc.paragraphs[40]
    p40.text = (
        "Department of Computer Science and Engineering, Birla Institute of Technology, Mesra "
        "and the content of this report does not form a basis for the award of any previous degree to anyone else."
    )
    p40.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p40.paragraph_format.line_spacing = 1.5
    for r in p40.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # P53: Guide Date & Name
    p53 = doc.paragraphs[53]
    p53.text = "Date:                              \t\t\tDr. Amritanjali"
    for r in p53.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True

    # P54: Guide Designation
    p54 = doc.paragraphs[54]
    p54.text = (
        "                                   \t\t\tAssistant Professor\n"
        "                                   \t\t\tDepartment of Computer Science and Engineering\n"
        "                                   \t\t\tBirla Institute of Technology, Mesra"
    )
    for r in p54.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # -------------------------------------------------------------
    # PAGE 3: DECLARATION CERTIFICATE
    # -------------------------------------------------------------
    # P74: Date & Name
    p74 = doc.paragraphs[74]
    p74.text = "Date:                              \t\t\tTanisha Agarwala"
    for r in p74.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True

    # P75: Roll & Dept
    p75 = doc.paragraphs[75]
    p75.text = (
        "                                   \t\t\tRoll No: MCA/10026/25\n"
        "                                   \t\t\tDepartment of Computer Science and Engineering\n"
        "                                   \t\t\tBirla Institute of Technology, Mesra"
    )
    for r in p75.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # Clear P76 duplicate if present
    if len(doc.paragraphs) > 76 and "Birla Institute" in doc.paragraphs[76].text:
        doc.paragraphs[76].text = ""

    # -------------------------------------------------------------
    # PAGE 4: CERTIFICATE OF APPROVAL
    # -------------------------------------------------------------
    p87 = doc.paragraphs[87]
    p87.text = (
        'This is to certify that the work embodied in this Minor Project Report entitled '
        '“SchemeSaathi: An NLP-Based Indian Government Welfare Scheme Search and Recommendation System”, '
    )
    p87.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p87.paragraph_format.line_spacing = 1.5
    for r in p87.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # Clear P88 if empty quotes
    if len(doc.paragraphs) > 88:
        doc.paragraphs[88].text = ""

    p90 = doc.paragraphs[90]
    p90.text = (
        "is carried out by Tanisha Agarwala (Roll No: MCA/10026/25) has been approved for the award of "
        "the degree of Master of Computer Application of Birla Institute of Technology, Mesra, Ranchi."
    )
    p90.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p90.paragraph_format.line_spacing = 1.5
    for r in p90.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    p96 = doc.paragraphs[96]
    p96.text = "Date: "
    for r in p96.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    p97 = doc.paragraphs[97]
    p97.text = "Place: Ranchi"
    for r in p97.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # -------------------------------------------------------------
    # PAGE 5: ABSTRACT (Page i)
    # -------------------------------------------------------------
    p110 = doc.paragraphs[110]
    p110.text = (
        "Every year, Central and State Governments in India allocate over ₹3 lakh crore across social safety, "
        "agriculture, healthcare, and educational programs. However, intended beneficiaries frequently fail to "
        "access these benefits due to information fragmentation across 50+ ministerial portals and dense bureaucratic "
        "acronyms. To resolve this critical discovery divide, this project presents SchemeSaathi, an explainable, "
        "NLP-powered welfare scheme search and recommendation web platform. The system operates on a curated, "
        "standardized corpus of 100 genuine welfare programs categorized into 9 distinct domains (Agriculture, Health, "
        "Education, Housing, Women, Pensions, Employment, MSME, and Clean Energy). The retrieval engine employs NLTK "
        "tokenization, WordNet morphological lemmatization, and a specialized bilingual domain lexicon to expand colloquial "
        "and Hinglish citizen queries (e.g., 'beej kheti', 'dawai ke liye paise', 'ladki ki padhai') into formal administrative terms. "
        "Query and scheme representations are vectorized using multi-field weighted Term Frequency-Inverse Document Frequency "
        "(TF-IDF) with calibrated Cosine Similarity matching. The backend is architected on enterprise Java 17 and Spring Boot 3.2.5, "
        "integrating Spring Security 6 with BCrypt cryptographic password hashing, CSRF defense, and dual-identifier authentication "
        "(Email or Mobile Number), alongside a demographic affinity engine tailoring recommendations to citizen occupations and locations. "
        "Empirical evaluation across 35 benchmark scenarios demonstrates 100% Top-1 retrieval accuracy, 95.8% Precision@3, and Mean "
        "Reciprocal Rank of 0.99 with sub-25 millisecond query latency on standard hardware. SchemeSaathi establishes an explainable, "
        "zero-cost, and secure architecture for citizen-centric digital governance."
    )
    p110.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p110.paragraph_format.line_spacing = 1.5
    for r in p110.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # -------------------------------------------------------------
    # PAGE 6: ACKNOWLEDGEMENT (Page ii)
    # -------------------------------------------------------------
    p114 = doc.paragraphs[114]
    p114.text = (
        "I express my profound gratitude and sincere appreciation to my project supervisor, Dr. Amritanjali, "
        "Assistant Professor, Department of Computer Science and Engineering, Birla Institute of Technology, "
        "Mesra, for her invaluable guidance, constant motivation, insightful suggestions, and encouragement "
        "throughout the conception, design, and execution of this minor project.\n\n"
        "I extend my heartfelt thanks to the Head of the Department, Department of Computer Science and Engineering, "
        "Birla Institute of Technology, Mesra, for providing the necessary infrastructural facilities, computational "
        "resources, and an inspiring academic environment conducive to project development.\n\n"
        "I am also deeply grateful to all faculty members and technical staff of the Department of Computer Science "
        "and Engineering for their direct and indirect support, constructive feedback, and academic guidance during "
        "my Master of Computer Applications (MCA) curriculum.\n\n"
        "Lastly, I extend my warmest gratitude to my parents, family members, and classmates for their unyielding "
        "moral support, patience, and encouragement throughout the completion of this project work."
    )
    p114.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p114.paragraph_format.line_spacing = 1.5
    for r in p114.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    p134 = doc.paragraphs[134]
    p134.text = "Date:                              \t\t\t(Signature)"
    for r in p134.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    p135 = doc.paragraphs[135]
    p135.text = (
        "                                   \t\t\tTanisha Agarwala\n"
        "                                   \t\t\tRoll No: MCA/10026/25"
    )
    for r in p135.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True

    output_path = "SchemeSaathi_BIT_Mesra_Minor_Project_Report_Front_Pages.docx"
    doc.save(output_path)
    print(f"Report Front Pages generated successfully: {output_path}")

if __name__ == "__main__":
    generate_report()
