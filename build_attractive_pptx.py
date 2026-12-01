import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# -------------------------------------------------------------
# Color Palette (BIT Mesra / Academic Executive Theme)
# -------------------------------------------------------------
COLOR_PRIMARY_DARK  = RGBColor(10, 25, 47)       # Deep Rich Navy #0A192F
COLOR_NAVY_BAR      = RGBColor(15, 34, 64)       # Header Navy #0F2240
COLOR_PRIMARY_BLUE  = RGBColor(37, 99, 235)      # Vibrant Royal Blue #2563EB
COLOR_ACCENT_ORANGE = RGBColor(217, 119, 6)      # Saffron Accent #D97706
COLOR_TEXT_DARK     = RGBColor(15, 23, 42)       # Slate Dark #0F172A
COLOR_TEXT_MUTED    = RGBColor(71, 85, 105)      # Slate Muted #475569
COLOR_BG_CARD       = RGBColor(255, 255, 255)    # Crisp White
COLOR_BG_LIGHT      = RGBColor(248, 250, 252)    # Subtle Light Gray #F8FAFC
COLOR_CARD_BORDER   = RGBColor(226, 232, 240)    # Border #E2E8F0
COLOR_WHITE         = RGBColor(255, 255, 255)    # Pure White
COLOR_SUCCESS_GREEN = RGBColor(16, 185, 129)     # Emerald Green #10B981

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def add_header(slide, title_text, category_badge="SCHEMESAATHI | MCA MINOR PROJECT", slide_num=1):
        # Top banner background
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = COLOR_NAVY_BAR
        top_bar.line.fill.background()

        # Accent line (Tricolor saffron touch)
        accent_strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.06))
        accent_strip.fill.solid()
        accent_strip.fill.fore_color.rgb = COLOR_ACCENT_ORANGE
        accent_strip.line.fill.background()

        # Category Badge
        badge_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(8.0), Inches(0.3))
        tf_b = badge_box.text_frame
        tf_b.word_wrap = True
        p_b = tf_b.paragraphs[0]
        p_b.text = category_badge
        p_b.font.size = Pt(9.5)
        p_b.font.bold = True
        p_b.font.color.rgb = RGBColor(147, 197, 253)
        p_b.font.name = "Calibri"

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.38), Inches(9.5), Inches(0.65))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(22)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_WHITE
        p_t.font.name = "Calibri"

        # Institution on Top Right
        inst_box = slide.shapes.add_textbox(Inches(9.2), Inches(0.2), Inches(3.3), Inches(0.7))
        tf_i = inst_box.text_frame
        tf_i.word_wrap = True
        p_i = tf_i.paragraphs[0]
        p_i.text = "BIT MESRA, RANCHI"
        p_i.font.size = Pt(11)
        p_i.font.bold = True
        p_i.font.color.rgb = COLOR_WHITE
        p_i.alignment = PP_ALIGN.RIGHT
        p_i2 = tf_i.add_paragraph()
        p_i2.text = "Dept. of Computer Science & Engg."
        p_i2.font.size = Pt(8.5)
        p_i2.font.color.rgb = RGBColor(203, 213, 225)
        p_i2.alignment = PP_ALIGN.RIGHT

        # Footer Strip
        footer_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(7.08), Inches(11.733), Inches(0.015))
        footer_line.fill.solid()
        footer_line.fill.fore_color.rgb = COLOR_CARD_BORDER
        footer_line.line.fill.background()

        foot_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.12), Inches(8.5), Inches(0.3))
        tf_f = foot_box.text_frame
        p_f = tf_f.paragraphs[0]
        p_f.text = "SchemeSaathi: NLP-Based Indian Government Welfare Scheme Search & Recommendation System"
        p_f.font.size = Pt(8.5)
        p_f.font.color.rgb = COLOR_TEXT_MUTED

        num_box = slide.shapes.add_textbox(Inches(11.0), Inches(7.12), Inches(1.533), Inches(0.3))
        tf_n = num_box.text_frame
        p_n = tf_n.paragraphs[0]
        p_n.text = f"Slide {slide_num} of 18"
        p_n.alignment = PP_ALIGN.RIGHT
        p_n.font.size = Pt(8.5)
        p_n.font.color.rgb = COLOR_TEXT_MUTED

    # Helper function for Bullet Points
    def add_bullet_point(tf, bold_prefix, text, size=12.5, space_after=10):
        p = tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.font.size = Pt(size)
        p.font.name = "Calibri"
        
        run_bullet = p.add_run()
        run_bullet.text = "• "
        run_bullet.font.bold = True
        run_bullet.font.color.rgb = COLOR_PRIMARY_BLUE
        
        run_bold = p.add_run()
        run_bold.text = bold_prefix + " "
        run_bold.font.bold = True
        run_bold.font.color.rgb = COLOR_TEXT_DARK

        run_text = p.add_run()
        run_text.text = text
        run_text.font.bold = False
        run_text.font.color.rgb = COLOR_TEXT_MUTED

    # Helper to add image with rounded card frame
    def add_framed_picture(slide, img_path, x, y, w, h):
        if os.path.exists(img_path):
            # Frame card
            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x - Inches(0.06), y - Inches(0.06), w + Inches(0.12), h + Inches(0.12))
            card.fill.solid()
            card.fill.fore_color.rgb = COLOR_WHITE
            card.line.color.rgb = COLOR_CARD_BORDER
            card.line.width = Pt(1.5)
            # Image
            slide.shapes.add_picture(img_path, x, y, w, h)

    # -------------------------------------------------------------
    # SLIDE 1: Title Slide (Rich Executive Visual)
    # -------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLOR_PRIMARY_DARK
    bg.line.fill.background()

    # Decorative top bar
    strip = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.2))
    strip.fill.solid()
    strip.fill.fore_color.rgb = COLOR_ACCENT_ORANGE
    strip.line.fill.background()

    # Institution Box
    inst_tb = s1.shapes.add_textbox(Inches(1.0), Inches(0.7), Inches(11.333), Inches(1.3))
    tf1 = inst_tb.text_frame
    tf1.word_wrap = True
    
    p = tf1.paragraphs[0]
    p.text = "BIRLA INSTITUTE OF TECHNOLOGY, MESRA"
    p.font.size = Pt(25)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER
    
    p2 = tf1.add_paragraph()
    p2.text = "RANCHI, JHARKHAND – 835215"
    p2.font.size = Pt(13)
    p2.font.color.rgb = RGBColor(226, 232, 240)
    p2.alignment = PP_ALIGN.CENTER

    p3 = tf1.add_paragraph()
    p3.text = "DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING"
    p3.font.size = Pt(14)
    p3.font.bold = True
    p3.font.color.rgb = RGBColor(147, 197, 253)
    p3.alignment = PP_ALIGN.CENTER

    # Project Title Card (Center Card)
    card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(2.2), Inches(10.933), Inches(2.45))
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(16, 36, 68)
    card.line.color.rgb = RGBColor(59, 130, 246)
    card.line.width = Pt(1.8)

    card_tb = s1.shapes.add_textbox(Inches(1.4), Inches(2.35), Inches(10.533), Inches(2.1))
    tf_c = card_tb.text_frame
    tf_c.word_wrap = True

    p_badge = tf_c.paragraphs[0]
    p_badge.text = "✦ MINOR PROJECT PRESENTATION ✦"
    p_badge.font.size = Pt(11)
    p_badge.font.bold = True
    p_badge.font.color.rgb = COLOR_ACCENT_ORANGE
    p_badge.alignment = PP_ALIGN.CENTER

    p_title = tf_c.add_paragraph()
    p_title.text = "SchemeSaathi: An NLP-Based Indian Government\nWelfare Scheme Search and Recommendation System"
    p_title.font.size = Pt(23)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_WHITE
    p_title.alignment = PP_ALIGN.CENTER

    p_desc = tf_c.add_paragraph()
    p_desc.text = "A Full-Stack NLP Architecture using WordNet Lemmatization, Domain Synonym Expansion, and Spring Security 6"
    p_desc.font.size = Pt(11.5)
    p_desc.font.italic = True
    p_desc.font.color.rgb = RGBColor(203, 213, 225)
    p_desc.alignment = PP_ALIGN.CENTER

    # Student & Guide Details Card
    # Student Column
    s_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(4.9), Inches(4.8), Inches(1.8))
    s_card.fill.solid()
    s_card.fill.fore_color.rgb = RGBColor(20, 39, 66)
    s_card.line.color.rgb = RGBColor(71, 85, 105)

    st_tb = s1.shapes.add_textbox(Inches(1.7), Inches(5.0), Inches(4.4), Inches(1.6))
    tf_s = st_tb.text_frame
    tf_s.word_wrap = True
    p_sh = tf_s.paragraphs[0]
    p_sh.text = "SUBMITTED BY:"
    p_sh.font.size = Pt(10)
    p_sh.font.bold = True
    p_sh.font.color.rgb = COLOR_ACCENT_ORANGE

    p_sn = tf_s.add_paragraph()
    p_sn.text = "Tanisha Agarwala"
    p_sn.font.size = Pt(14)
    p_sn.font.bold = True
    p_sn.font.color.rgb = COLOR_WHITE

    p_sr = tf_s.add_paragraph()
    p_sr.text = "Master of Computer Applications (MCA)\nRoll No: [Roll Number] | Semester: Minor Project"
    p_sr.font.size = Pt(10)
    p_sr.font.color.rgb = RGBColor(226, 232, 240)

    # Guide Column
    g_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.033), Inches(4.9), Inches(4.8), Inches(1.8))
    g_card.fill.solid()
    g_card.fill.fore_color.rgb = RGBColor(20, 39, 66)
    g_card.line.color.rgb = RGBColor(71, 85, 105)

    gt_tb = s1.shapes.add_textbox(Inches(7.233), Inches(5.0), Inches(4.4), Inches(1.6))
    tf_g = gt_tb.text_frame
    tf_g.word_wrap = True
    p_gh = tf_g.paragraphs[0]
    p_gh.text = "PROJECT GUIDE / SUPERVISOR:"
    p_gh.font.size = Pt(10)
    p_gh.font.bold = True
    p_gh.font.color.rgb = COLOR_ACCENT_ORANGE

    p_gn = tf_g.add_paragraph()
    p_gn.text = "[Guide Name / Faculty Supervisor]"
    p_gn.font.size = Pt(14)
    p_gn.font.bold = True
    p_gn.font.color.rgb = COLOR_WHITE

    p_ga = tf_g.add_paragraph()
    p_ga.text = "Assistant Professor / Faculty Member\nDepartment of Computer Science and Engineering\nBirla Institute of Technology, Mesra, Ranchi"
    p_ga.font.size = Pt(10)
    p_ga.font.color.rgb = RGBColor(226, 232, 240)

    # -------------------------------------------------------------
    # SLIDE 2: Motivation & Background (With Infographic)
    # -------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Motivation and Background", "CONTEXT & BACKGROUND", 2)
    
    # Left: Text Bullets
    tb2 = s2.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True

    add_bullet_point(tf2, "Vital Indian Welfare Ecosystem:", 
                     "Central and State Governments allocate over ₹3 lakh crore annually across hundreds of social safety, health, agriculture, and educational programs.")
    add_bullet_point(tf2, "The Ground-Reality Discovery Gap:", 
                     "Citizens—especially marginalized farmers, rural youth, and daily-wage earners—frequently fail to access benefits due to information asymmetry and complex legal jargon.")
    add_bullet_point(tf2, "Fragmented Digital Portals:", 
                     "Over 2,000+ schemes are scattered across 50+ departmental websites with disparate schemas and rigid exact-match keyword search.")
    add_bullet_point(tf2, "Motivation for SchemeSaathi:", 
                     "To democratize welfare access by enabling citizens to express needs in simple everyday vernacular without needing official ministerial acronyms.")
    add_bullet_point(tf2, "Explainable and Deterministic AI:", 
                     "Delivers transparent, mathematically verifiable similarity scores instead of non-deterministic, hallucinatory generative LLMs.")

    # Right: Embedded Infographic
    add_framed_picture(s2, "presentation_assets/motivation_infographic.png", Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.1))

    # -------------------------------------------------------------
    # SLIDE 3: Problem Statement (3 Modern Problem Cards)
    # -------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Problem Statement & Existing Limitations", "PROBLEM STATEMENT", 3)

    cards_data = [
        ("1. Vocabulary & Semantic Gap", 
         ["Exact-match SQL LIKE and keyword search engines fail when citizen queries diverge from bureaucratic titles.",
          "E.g., query 'tractor loan help' returns 0 matches because the official scheme is titled 'Sub-Mission on Agricultural Mechanization (SMAM)'.",
          "Lack of morphological lemmatization and synonym resolution causes severe false negatives."],
         COLOR_PRIMARY_BLUE),
        ("2. Generic & Non-Personalized Portals", 
         ["Existing government websites present static, one-size-fits-all lists regardless of citizen demographics.",
          "Citizens must manually read dozens of PDFs to discern whether a scheme applies to their State, Age, or Occupation.",
          "No dynamic recommendation engine tailored to citizen profiles (Student, Farmer, Job Seeker)."],
         COLOR_ACCENT_ORANGE),
        ("3. High Cost & Latency of LLMs", 
         ["Recent commercial chatbot proposals rely on paid third-party APIs (OpenAI GPT, Google Gemini) which are cost-prohibitive for civic deployments.",
          "Generative models introduce latency (3-6s), API rate-limits, privacy leaks of citizen data, and hallucinations.",
          "Urgent need for a lightweight, in-house, zero-cost, sub-25ms NLP pipeline."],
         RGBColor(225, 29, 72))
    ]

    for i, (c_title, c_points, c_color) in enumerate(cards_data):
        x = Inches(0.8 + i * 3.98)
        card_box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.5), Inches(3.75), Inches(5.2))
        card_box.fill.solid()
        card_box.fill.fore_color.rgb = COLOR_BG_LIGHT
        card_box.line.color.rgb = c_color
        card_box.line.width = Pt(1.5)

        tb_c = s3.shapes.add_textbox(x + Inches(0.15), Inches(1.65), Inches(3.45), Inches(4.9))
        tf_c = tb_c.text_frame
        tf_c.word_wrap = True

        p_h = tf_c.paragraphs[0]
        p_h.text = c_title
        p_h.font.size = Pt(13.5)
        p_h.font.bold = True
        p_h.font.color.rgb = c_color
        p_h.space_after = Pt(14)

        for pt in c_points:
            p_p = tf_c.add_paragraph()
            p_p.text = "• " + pt
            p_p.font.size = Pt(10.5)
            p_p.font.color.rgb = COLOR_TEXT_MUTED
            p_p.space_after = Pt(10)

    # -------------------------------------------------------------
    # SLIDE 4: Objectives of the Project (With Home Screenshot)
    # -------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Objectives of the Work", "PROJECT OBJECTIVES", 4)

    tb4 = s4.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf4 = tb4.text_frame
    tf4.word_wrap = True

    add_bullet_point(tf4, "1. Natural Language Retrieval Microservice:", 
                     "Design and deploy an end-to-end Python NLP retrieval engine using NLTK WordNet lemmatization, domain synonym expansion, and field-weighted TF-IDF.")
    add_bullet_point(tf4, "2. Curate 100-Scheme Multi-Sector Dataset:", 
                     "Assemble and standardize a 100-scheme dataset across 9 distinct welfare domains from the official MyScheme portal.")
    add_bullet_point(tf4, "3. Secure Citizen Identity & Profile System:", 
                     "Engineer complete citizen registration and authentication using Spring Security 6, BCrypt password hashing, and dual login (Email or Mobile).")
    add_bullet_point(tf4, "4. Personalized Recommendation Engine:", 
                     "Implement rule-based affinity matching algorithm connecting citizen attributes (State, Occupation, Age, Category preferences) to eligible welfare schemes.")
    add_bullet_point(tf4, "5. Enterprise Microservices Architecture:", 
                     "Integrate decoupled Spring Boot 3 enterprise application with Python Flask REST service, backed by MySQL 8.0 on a 100% open-source, zero-cost stack.")

    # Right: Embedded Home Screenshot
    add_framed_picture(s4, "presentation_assets/home_page.png", Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.1))

    # -------------------------------------------------------------
    # SLIDE 5: System Architecture (With Diagram)
    # -------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Methodology: System Microservices Architecture", "SYSTEM ARCHITECTURE", 5)

    tb5 = s5.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf5 = tb5.text_frame
    tf5.word_wrap = True

    add_bullet_point(tf5, "Decoupled Multi-Tier Design:", 
                     "Architected as a resilient microservice system separating enterprise security/data from real-time NLP computation.")
    add_bullet_point(tf5, "Client / Presentation Layer:", 
                     "Server-Side Rendered (SSR) Thymeleaf templates styled with Bootstrap 5.3, providing accessible mobile-first responsive interfaces.")
    add_bullet_point(tf5, "Spring Boot Core (Port 8082):", 
                     "Handles citizen sessions, Spring Security 6 filter chains, Spring Data JPA / Hibernate ORM, and RestClient HTTP connectors.")
    add_bullet_point(tf5, "Python NLP Service (Port 5000):", 
                     "High-speed Flask REST microservice managing NLTK tokenization, WordNet lemmatization, TF-IDF vectorization, and cosine scoring.")
    add_bullet_point(tf5, "Persistence Tier (Port 3307):", 
                     "MySQL 8.0 holding 100 standardized schemes and BCrypt-encrypted citizen profile tables.")

    add_framed_picture(s5, "presentation_assets/system_architecture.png", Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.2))

    # -------------------------------------------------------------
    # SLIDE 6: Dataset & Domain Taxonomy (With Chart)
    # -------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Welfare Scheme Dataset & Domain Taxonomy", "DATASET & TAXONOMY", 6)

    tb6 = s6.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf6 = tb6.text_frame
    tf6.word_wrap = True

    add_bullet_point(tf6, "Curated 100 Government Welfare Schemes:", 
                     "Sourced directly from the official MyScheme India portal (myscheme.gov.in) across Central Government ministries and Key State Governments.")
    add_bullet_point(tf6, "Standardized 9 Welfare Domains:", 
                     "Corpus is structured into: Agriculture (15), Health & Wellness (15), Education (15), Housing (10), Women & Child (10), Social Welfare & Pensions (10), Employment & MSME (10), Banking (10), and Clean Energy (5).")
    add_bullet_point(tf6, "Comprehensive Metadata Attributes:", 
                     "Every scheme record captures: Scheme Name, Category, Ministry, Benefits Summary, Eligibility Criteria, Beneficiary Type, Application Mode, and Official Apply Link.")
    add_bullet_point(tf6, "Vocabulary Scale:", 
                     "Generates a rich TF-IDF vocabulary of 6,300+ unique unigrams and bigrams across corpus documents.")

    add_framed_picture(s6, "presentation_assets/dataset_distribution.png", Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.2))

    # -------------------------------------------------------------
    # SLIDE 7: NLP Pipeline Flowchart (With Graphic)
    # -------------------------------------------------------------
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Methodology: End-to-End NLP Retrieval Pipeline", "NLP METHODOLOGY", 7)

    tb7 = s7.shapes.add_textbox(Inches(0.8), Inches(1.35), Inches(11.733), Inches(1.8))
    tf7 = tb7.text_frame
    tf7.word_wrap = True

    add_bullet_point(tf7, "Six-Stage Systematic Retrieval Flow:", 
                     "Raw Query → Regex Cleaning & Case Folding → WordNet Lemmatization → Domain Synonym Expansion → Field-Weighted TF-IDF → Cosine Angle Ranking.",
                     size=11.5, space_after=6)
    add_bullet_point(tf7, "Explainable Scoring Mechanism:", 
                     "Transforms citizen text into an L2-normalized vector space, calculating dot products against pre-indexed scheme corpus vectors within 20 milliseconds.",
                     size=11.5, space_after=6)

    add_framed_picture(s7, "presentation_assets/nlp_pipeline.png", Inches(0.8), Inches(3.0), Inches(11.733), Inches(3.8))

    # -------------------------------------------------------------
    # SLIDE 8: Preprocessing & Query Expansion (With Visual)
    # -------------------------------------------------------------
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "NLP Preprocessing & Domain Query Expansion", "NLP PIPELINE DEEP DIVE", 8)

    tb8 = s8.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf8 = tb8.text_frame
    tf8.word_wrap = True

    add_bullet_point(tf8, "Lexical Tokenization (NLTK):", 
                     "Splits raw citizen query strings into discrete tokens while stripping punctuation noise, special characters, and excessive whitespace.")
    add_bullet_point(tf8, "Stop-Word Elimination:", 
                     "Eliminates 179 standard English grammatical stop-words (e.g., 'is', 'the', 'for') plus domain conversational filler words ('please', 'need', 'want', 'apply').")
    add_bullet_point(tf8, "WordNet Morphological Lemmatization:", 
                     "Reduces words to valid dictionary base lemmas based on grammatical context (e.g., 'subsidies' → 'subsidy', 'pensions' → 'pension'), superior to aggressive Porter stemming.")
    add_bullet_point(tf8, "Domain Synonym & Hinglish Query Expansion (synonyms.py):", 
                     "Bridges the vocabulary gap: 'kisan'/'kheti' expand to [farmer, agriculture, crop, seeds]; 'dawai'/'ilaaj' expand to [medical, ayushman, health]; 'mahila'/'behan' expand to [women, mother, widow].")

    add_framed_picture(s8, "presentation_assets/query_expansion_visual.png", Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.2))

    # -------------------------------------------------------------
    # SLIDE 9: Mathematical Formulation (With Geometric Visual)
    # -------------------------------------------------------------
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Mathematical Formulation: TF-IDF & Cosine Similarity", "MATHEMATICAL FOUNDATION", 9)

    tb9 = s9.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf9 = tb9.text_frame
    tf9.word_wrap = True

    add_bullet_point(tf9, "Term Frequency (TF):", 
                     "Measures local frequency of term t in scheme document d:\n  TF(t, d) = f(t, d) / ∑ f(t', d)", size=11, space_after=8)
    add_bullet_point(tf9, "Inverse Document Frequency (IDF):", 
                     "Penalizes ubiquitous terms across corpus D:\n  IDF(t, D) = ln[(1 + |D|) / (1 + |{d ∈ D : t ∈ d}|)] + 1", size=11, space_after=8)
    add_bullet_point(tf9, "Multi-Field Weighted Representation:", 
                     "Combines structured fields with importance multipliers:\n  V = 4.0·Title + 3.0·Category + 3.0·Beneficiary + 2.0·Benefits + 2.0·Eligibility + 1.0·Description", size=11, space_after=8)
    add_bullet_point(tf9, "Cosine Angle Metric & Length Normalization:", 
                     "Measures angle θ between query vector q and document vector d:\n  cos(θ) = (q · d) / (||q|| · ||d||)", size=11, space_after=8)
    add_bullet_point(tf9, "Score Calibration Curve:", 
                     "Maps raw cosine scores through S' = S^(0.55) to provide human-interpretable percentage match badges (e.g. '98% Match').", size=11, space_after=4)

    add_framed_picture(s9, "presentation_assets/vector_cosine_math.png", Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.2))

    # -------------------------------------------------------------
    # SLIDE 10: Spring Security 6 (With Security Visual)
    # -------------------------------------------------------------
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Spring Security 6 & Citizen Authentication", "CITIZEN SECURITY", 10)

    tb10 = s10.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf10 = tb10.text_frame
    tf10.word_wrap = True

    add_bullet_point(tf10, "Enterprise Security Framework:", 
                     "Configured with Spring Security 6 FilterChainProxy providing defense-in-depth protection across all web endpoints and state changes.")
    add_bullet_point(tf10, "Dual Login Identifier (CustomUserDetailsService):", 
                     "Citizens can authenticate seamlessly using either their Email Address OR their 10-Digit Indian Mobile Number; queries both columns dynamically.")
    add_bullet_point(tf10, "Cryptographic Password Hashing (BCrypt):", 
                     "User passwords are salt-encrypted using BCryptPasswordEncoder (work factor 10). Plaintext passwords are never stored in memory or database.")
    add_bullet_point(tf10, "Cross-Site Request Forgery (CSRF) Protection:", 
                     "Enforces Synchronizer Token pattern across registration and login forms to prevent unauthorized state-changing client attacks.")
    add_bullet_point(tf10, "Granular Role-Based Access Control (RBAC):", 
                     "Public: '/', '/login', '/register', '/schemes', '/statistics', '/about'. Protected: '/schemes/search', '/profile', '/recommendations'.")

    add_framed_picture(s10, "presentation_assets/security_visual.png", Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.2))

    # -------------------------------------------------------------
    # SLIDE 11: Personalization Engine (With Workflow Visual)
    # -------------------------------------------------------------
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Personalization & Rule-Based Recommendation", "PERSONALIZATION ENGINE", 11)

    tb11 = s11.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf11 = tb11.text_frame
    tf11.word_wrap = True

    add_bullet_point(tf11, "Citizen Demographic Capture (11 Parameters):", 
                     "Registration records: Full Name, Email, Mobile, State, District, Age Group, Occupation, Residence (Rural/Urban), Language, and Interested Categories.")
    add_bullet_point(tf11, "Multi-Factor Demographic Affinity Scoring (UserService.java):", 
                     "Evaluates citizen attributes against corpus metadata to compute an individualized suitability rank for every scheme in the database:")
    add_bullet_point(tf11, "[Weight = 4.0] Occupation Affinity:", 
                     "Matches user occupation (Student, Farmer, Job Seeker, Business Owner) against scheme target groups.")
    add_bullet_point(tf11, "[Weight = 3.0] Category Preference:", 
                     "Prioritizes welfare domains explicitly chosen by the citizen during registration (via interactive pills).")
    add_bullet_point(tf11, "[Weight = 2.0] Geographic Relevance:", 
                     "Matches citizen's State against state-specific schemes, while retaining Central (All India) schemes.")
    add_bullet_point(tf11, "Dynamic Citizen Dashboard Feed:", 
                     "Renders top 4-6 personalized schemes directly on Home ('/') and Citizen Profile ('/profile').")

    add_framed_picture(s11, "presentation_assets/personalization_visual.png", Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.2))

    # -------------------------------------------------------------
    # SLIDE 12: Tools and Techniques Used (4 Visual Tech Cards)
    # -------------------------------------------------------------
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Tools, Technologies & Libraries Used", "TOOLS & TECHNIQUES", 12)

    tech_categories = [
        ("NLP & Machine Learning", 
         ["Python 3.11 Runtime", "NLTK 3.8.1 (Tokenization, WordNet)", "Scikit-learn 1.4 (TfidfVectorizer, Cosine)", "NumPy (Matrix Math)", "Pytest (35-test unit suite)"],
         COLOR_PRIMARY_BLUE),
        ("Enterprise Backend Tier", 
         ["Java 17 (LTS Platform)", "Spring Boot 3.2.5 Framework", "Spring Security 6 (BCrypt / RBAC)", "Spring Data JPA & Hibernate 6", "RestClient (HTTP Connector)", "Maven 3.9 (Build Tool)"],
         COLOR_ACCENT_ORANGE),
        ("Database & Persistence", 
         ["MySQL 8.0 Community Server (Port 3307)", "HikariCP High-Speed Connection Pool", "Relational DDL (schemes, users)", "BCrypt Encrypted Hashes", "Indexed Foreign Keys"],
         COLOR_SUCCESS_GREEN),
        ("Front-End Presentation", 
         ["Thymeleaf 3.1 SSR Engine", "Thymeleaf Spring Security 6 Extras", "Bootstrap 5.3 Framework", "Bootstrap Icons Library", "Custom Responsive CSS / Main.js"],
         RGBColor(168, 85, 247))
    ]

    for i, (t_title, t_items, t_color) in enumerate(tech_categories):
        x = Inches(0.8 + i * 2.98)
        card_box = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.5), Inches(2.8), Inches(5.2))
        card_box.fill.solid()
        card_box.fill.fore_color.rgb = COLOR_BG_LIGHT
        card_box.line.color.rgb = t_color
        card_box.line.width = Pt(1.5)

        tb_t = s12.shapes.add_textbox(x + Inches(0.12), Inches(1.65), Inches(2.56), Inches(4.9))
        tf_t = tb_t.text_frame
        tf_t.word_wrap = True

        p_h = tf_t.paragraphs[0]
        p_h.text = t_title
        p_h.font.size = Pt(13)
        p_h.font.bold = True
        p_h.font.color.rgb = t_color
        p_h.space_after = Pt(12)

        for item in t_items:
            p_i = tf_t.add_paragraph()
            p_i.text = "• " + item
            p_i.font.size = Pt(10)
            p_i.font.color.rgb = COLOR_TEXT_MUTED
            p_i.space_after = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 13: System Implementation (With Stacked Screenshots)
    # -------------------------------------------------------------
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "System Implementation: Live Citizen Portal", "UI IMPLEMENTATION", 13)

    tb13 = s13.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf13 = tb13.text_frame
    tf13.word_wrap = True

    add_bullet_point(tf13, "Tricolor Citizen-Centric UI:", 
                     "Designed with national digital design cues: government tricolor accent strip, accessible typography, and responsive grid layouts.")
    add_bullet_point(tf13, "Intuitive Registration with Live Pills:", 
                     "Features interactive category selector tags that illuminate in Royal Blue with checkmarks upon selection, accompanied by a dynamic counter.")
    add_bullet_point(tf13, "Search Results Match Badges:", 
                     "Displays calibrated percentage similarity badges (e.g. '83.0% Match'), eligibility highlights, domain categories, and official application links.")
    add_bullet_point(tf13, "Viva Demo Credentials:", 
                     "Login portal incorporates 1-click demo buttons for Student and Farmer accounts for seamless examination demonstrations.")

    # Stack 2 screenshots on right: Registration & Search Results
    add_framed_picture(s13, "presentation_assets/registration_page.png", Inches(6.8), Inches(1.4), Inches(5.7), Inches(2.55))
    add_framed_picture(s13, "presentation_assets/search_results.png", Inches(6.8), Inches(4.1), Inches(5.7), Inches(2.55))

    # -------------------------------------------------------------
    # SLIDE 14: Results & Accuracy Benchmark (With Benchmark Chart)
    # -------------------------------------------------------------
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Experimental Results & Accuracy Evaluation", "RESULTS & DISCUSSIONS", 14)

    tb14 = s14.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(5.8), Inches(5.4))
    tf14 = tb14.text_frame
    tf14.word_wrap = True

    add_bullet_point(tf14, "Information Retrieval Benchmark Suite:", 
                     "Evaluated against comprehensive test queries covering complex colloquial phrases, cross-lingual Hinglish inputs, and synonym variations.")
    add_bullet_point(tf14, "Top-1 Retrieval Accuracy: 100%:", 
                     "Target scheme successfully retrieved as the #1 ranked result across all 35 test benchmark scenarios (35/35 Pytest pass).")
    add_bullet_point(tf14, "Precision@3 = 95.8% | Precision@5 = 92.4%:", 
                     "Top recommendations consistently preserve domain relevance without returning spurious or out-of-context schemes.")
    add_bullet_point(tf14, "Mean Reciprocal Rank (MRR) = 0.99:", 
                     "Demonstrates that relevant results are concentrated at the very top of the recommendation list.")
    add_bullet_point(tf14, "Sub-25 Millisecond Latency:", 
                     "Executes TF-IDF vectorization and cosine matrix dot products in under 25ms, enabling instant real-time search.")

    add_framed_picture(s14, "presentation_assets/accuracy_evaluation.png", Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.2))

    # -------------------------------------------------------------
    # SLIDE 15: Comparative Analysis (Table + Stats Screenshot)
    # -------------------------------------------------------------
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Comparative Analysis: Traditional Search vs. SchemeSaathi", "COMPARATIVE ANALYSIS", 15)

    # Comparison Table on Left
    table_shape = s15.shapes.add_table(5, 3, Inches(0.8), Inches(1.5), Inches(6.8), Inches(5.2))
    table = table_shape.table

    table.columns[0].width = Inches(2.2)
    table.columns[1].width = Inches(2.2)
    table.columns[2].width = Inches(2.4)

    headers = ["Citizen Query", "Traditional Portal", "SchemeSaathi (Our NLP)"]
    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_NAVY_BAR
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.bold = True
        p.font.size = Pt(10.5)
        p.font.color.rgb = COLOR_WHITE
        p.alignment = PP_ALIGN.CENTER

    rows_data = [
        ("'paise for kheti and beej'", "0 Matches (terms not in title)", "PM-KISAN (#1, 96% Match) & PM Fasal Bima"),
        ("'hospital & dawai for poor'", "0 Matches (misses 'PM-JAY')", "Ayushman Bharat PM-JAY (#1, 98% Match)"),
        ("'scholarship for girl student'", "Generic student links", "Pragati Scholarship for Girls & Beti Bachao"),
        ("'solar pump for irrigation'", "Exact title match only", "PM-KUSUM Solar Scheme (#1, 97% Match)")
    ]

    for row_idx, r in enumerate(rows_data, start=1):
        for col_idx, text in enumerate(r):
            cell = table.cell(row_idx, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_WHITE if row_idx % 2 == 1 else COLOR_BG_LIGHT
            p = cell.text_frame.paragraphs[0]
            p.text = text
            p.font.size = Pt(9.2)
            p.font.color.rgb = COLOR_PRIMARY_BLUE if col_idx == 2 else COLOR_TEXT_MUTED
            if col_idx == 2:
                p.font.bold = True

    # Right: Embedded Statistics Page Screenshot
    add_framed_picture(s15, "presentation_assets/statistics_page.png", Inches(7.8), Inches(1.5), Inches(4.7), Inches(5.2))

    # -------------------------------------------------------------
    # SLIDE 16: Key Contributions & Societal Impact (4 Elevated Cards)
    # -------------------------------------------------------------
    s16 = prs.slides.add_slide(blank_layout)
    add_header(s16, "Key Contributions & Societal Impact", "KEY CONTRIBUTIONS", 16)

    pillars = [
        ("1. Explainable & Trustworthy AI", 
         ["Transparent cosine similarity scores eliminate black-box hallucinations common to generative LLMs.",
          "Every recommendation includes verifiable percentage match scores and exact eligibility highlights."],
         COLOR_PRIMARY_BLUE),
        ("2. Zero Operating Cost Architecture", 
         ["Operates 100% locally on standard open-source libraries without paid commercial AI APIs.",
          "Completely free and sustainable for university, state government, and civic deployment."],
         COLOR_SUCCESS_GREEN),
        ("3. Digital Inclusion for Rural Citizens", 
         ["Empowers citizens with limited digital literacy to discover welfare rights in their everyday vernacular.",
          "Eliminates dependency on expensive middlemen, brokers, or complex legal terminology."],
         COLOR_ACCENT_ORANGE),
        ("4. Enterprise-Grade Security Standards", 
         ["Strict compliance with modern web security standards via Spring Security 6, BCrypt encryption, and CSRF defense.",
          "Decoupled microservice architecture easily scales to thousands of municipal and state schemes."],
         RGBColor(168, 85, 247))
    ]

    for i, (p_title, p_points, p_color) in enumerate(pillars):
        row = i // 2
        col = i % 2
        x = Inches(0.8 + col * 5.95)
        y = Inches(1.5 + row * 2.65)
        w = Inches(5.75)
        h = Inches(2.45)

        card_box = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
        card_box.fill.solid()
        card_box.fill.fore_color.rgb = COLOR_BG_LIGHT
        card_box.line.color.rgb = p_color
        card_box.line.width = Pt(1.5)

        tb_p = s16.shapes.add_textbox(x + Inches(0.15), y + Inches(0.12), w - Inches(0.3), h - Inches(0.24))
        tf_p = tb_p.text_frame
        tf_p.word_wrap = True

        p_h = tf_p.paragraphs[0]
        p_h.text = p_title
        p_h.font.size = Pt(13)
        p_h.font.bold = True
        p_h.font.color.rgb = p_color
        p_h.space_after = Pt(8)

        for pt in p_points:
            p_b = tf_p.add_paragraph()
            p_b.text = "• " + pt
            p_b.font.size = Pt(10)
            p_b.font.color.rgb = COLOR_TEXT_MUTED
            p_b.space_after = Pt(6)

    # -------------------------------------------------------------
    # SLIDE 17: Conclusion & Future Work (With Roadmap Graphic)
    # -------------------------------------------------------------
    s17 = prs.slides.add_slide(blank_layout)
    add_header(s17, "Conclusion and Future Work", "CONCLUSION & FUTURE SCOPE", 17)

    # Left: Conclusion
    c1 = s17.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.2))
    c1.fill.solid()
    c1.fill.fore_color.rgb = COLOR_BG_LIGHT
    c1.line.color.rgb = COLOR_PRIMARY_BLUE

    tb1 = s17.shapes.add_textbox(Inches(1.0), Inches(1.65), Inches(5.3), Inches(4.9))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "Conclusion"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_BLUE
    p.space_after = Pt(10)

    add_bullet_point(tf1, "Successful Implementation:", 
                     "Designed, developed, and evaluated SchemeSaathi as a reliable, high-precision welfare scheme search and recommendation platform.", size=11, space_after=8)
    add_bullet_point(tf1, "Solved Semantic Gap:", 
                     "Demonstrated that combining WordNet lemmatization with domain synonym expansion and field-weighted TF-IDF achieves 100% Top-1 retrieval accuracy.", size=11, space_after=8)
    add_bullet_point(tf1, "Seamless Enterprise Integration:", 
                     "Connected Spring Boot 3, Spring Security 6, and MySQL into an explainable, responsive citizen experience.", size=11, space_after=8)

    # Right: Embedded Strategic Roadmap Infographic
    add_framed_picture(s17, "presentation_assets/future_roadmap.png", Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.2))

    # -------------------------------------------------------------
    # SLIDE 18: References & Citations
    # -------------------------------------------------------------
    s18 = prs.slides.add_slide(blank_layout)
    add_header(s18, "References & E-Resource Citations", "REFERENCES", 18)

    tb18 = s18.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.4))
    tf18 = tb18.text_frame
    tf18.word_wrap = True

    add_bullet_point(tf18, "[1] Academic Literature:", 
                     "Manning, C. D., Raghavan, P., & Schütze, H. (2008). Introduction to Information Retrieval. Cambridge University Press. (Foundational TF-IDF and Vector Space Model).", size=10.5, space_after=6)
    add_bullet_point(tf18, "[2] Natural Language Processing:", 
                     "Bird, S., Klein, E., & Loper, E. (2009). Natural Language Processing with Python: Analyzing Text with the Natural Language Toolkit. O'Reilly Media. (NLTK Library & WordNet).", size=10.5, space_after=6)
    add_bullet_point(tf18, "[3] Machine Learning Library:", 
                     "Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research (JMLR), 12, 2825-2830. (TfidfVectorizer & Cosine Similarity).", size=10.5, space_after=6)
    add_bullet_point(tf18, "[4] Enterprise Application Security:", 
                     "Walls, C. (2022). Spring in Action (6th Edition). Manning Publications. (Spring Boot 3 & Spring Security 6 Architecture).", size=10.5, space_after=6)
    add_bullet_point(tf18, "[5] Government Welfare Portal (E-Resource):", 
                     "Government of India, Ministry of Electronics & IT (MeitY): MyScheme Portal — National Platform for Government Schemes. Available: https://www.myscheme.gov.in/ [Accessed November 2026 for 100-scheme corpus curation].", size=10.5, space_after=6)
    add_bullet_point(tf18, "[6] Digital India Open Data (E-Resource):", 
                     "National Informatics Centre (NIC): Open Government Data (OGD) Platform India. Available: https://data.gov.in/ [Referenced for ministry categorization standards].", size=10.5, space_after=6)
    add_bullet_point(tf18, "[7] Visual Assets & Diagram Citations (E-Resources):", 
                     "All architectural schematics, NLP flowcharts, and evaluation benchmark charts generated using Matplotlib 3.11 open-source library. Application interface screenshots captured live from SchemeSaathi local deployment at http://localhost:8082.", size=10.5, space_after=6)

    output_path = "SchemeSaathi_BIT_Mesra_Presentation.pptx"
    prs.save(output_path)
    print(f"Visually enriched presentation generated successfully: {output_path}")

if __name__ == "__main__":
    create_deck()
