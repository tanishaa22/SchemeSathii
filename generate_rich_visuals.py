import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

os.makedirs("presentation_assets", exist_ok=True)

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#cbd5e1'

# -------------------------------------------------------------
# 1. Motivation Infographic: The Citizen Discovery Divide
# -------------------------------------------------------------
def make_motivation_infographic():
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=220)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    # Left: The Problem Side
    box_prob = patches.FancyBboxPatch((0.2, 0.4), 3.8, 4.0, boxstyle="round,pad=0.04,rounding_size=0.08",
                                     linewidth=1.8, edgecolor='#ef4444', facecolor='#fef2f2')
    ax.add_patch(box_prob)
    ax.text(2.1, 4.05, "The Problem: Discovery Divide", ha='center', va='center', fontsize=11, fontweight='bold', color='#991b1b')

    prob_items = [
        ("₹3+ Lakh Crore", "Annual welfare budget allocated"),
        ("2,000+ Schemes", "Fragmented across 50+ portals"),
        ("Strict Acronyms", "'SMAM', 'PM-KISAN', 'PM-JAY'"),
        ("Zero Keyword Match", "'kisan tractor loan' yields 0 results"),
        ("High Exclusion Rate", "Needy citizens miss out on benefits")
    ]
    for i, (title, sub) in enumerate(prob_items):
        y = 3.5 - i * 0.65
        circle = patches.Circle((0.55, y), 0.16, facecolor='#ef4444', edgecolor='none')
        ax.add_patch(circle)
        ax.text(0.55, y, "✕", ha='center', va='center', fontsize=9, fontweight='bold', color='#ffffff')
        ax.text(0.85, y + 0.08, title, ha='left', va='center', fontsize=10, fontweight='bold', color='#1e293b')
        ax.text(0.85, y - 0.12, sub, ha='left', va='center', fontsize=8.5, color='#64748b')

    # Right: The SchemeSaathi Solution Side
    box_sol = patches.FancyBboxPatch((4.5, 0.4), 3.8, 4.0, boxstyle="round,pad=0.04,rounding_size=0.08",
                                    linewidth=1.8, edgecolor='#10b981', facecolor='#f0fdf4')
    ax.add_patch(box_sol)
    ax.text(6.4, 4.05, "The Solution: SchemeSaathi", ha='center', va='center', fontsize=11, fontweight='bold', color='#065f46')

    sol_items = [
        ("Natural Language", "Search using everyday citizen phrasing"),
        ("WordNet Lemmatization", "Automatic morphological root mapping"),
        ("Domain Synonym Lexicon", "Bridges Hinglish & administrative terms"),
        ("100% Top-1 Accuracy", "Sub-25ms explainable cosine match"),
        ("Personalized Dashboard", "Tailored to occupation, state & age")
    ]
    for i, (title, sub) in enumerate(sol_items):
        y = 3.5 - i * 0.65
        circle = patches.Circle((4.85, y), 0.16, facecolor='#10b981', edgecolor='none')
        ax.add_patch(circle)
        ax.text(4.85, y, "✓", ha='center', va='center', fontsize=9, fontweight='bold', color='#ffffff')
        ax.text(5.15, y + 0.08, title, ha='left', va='center', fontsize=10, fontweight='bold', color='#1e293b')
        ax.text(5.15, y - 0.12, sub, ha='left', va='center', fontsize=8.5, color='#64748b')

    # Central Arrow
    ax.annotate('', xy=(4.4, 2.4), xytext=(4.1, 2.4),
                arrowprops=dict(facecolor='#2563eb', edgecolor='none', width=2.5, headwidth=7, headlength=7))

    ax.set_xlim(0, 8.5)
    ax.set_ylim(0.2, 4.6)
    plt.tight_layout()
    plt.savefig("presentation_assets/motivation_infographic.png", dpi=220)
    plt.close()
    print("Saved motivation_infographic.png")

# -------------------------------------------------------------
# 2. Vector Cosine Math Diagram
# -------------------------------------------------------------
def make_vector_cosine_math():
    fig, ax = plt.subplots(figsize=(8.0, 4.8), dpi=220)
    fig.patch.set_facecolor('#ffffff')
    ax.set_facecolor('#f8fafc')

    # Draw coordinate axes
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_position(('data', 0))
    ax.spines['bottom'].set_position(('data', 0))
    ax.spines['left'].set_color('#94a3b8')
    ax.spines['bottom'].set_color('#94a3b8')
    ax.set_xlim(-0.2, 4.5)
    ax.set_ylim(-0.2, 4.2)
    ax.set_xticks([])
    ax.set_yticks([])

    ax.text(4.4, 0.15, "Term 1 (e.g. Agriculture/Farmer)", fontsize=9, fontweight='600', color='#475569')
    ax.text(0.15, 4.0, "Term 2 (e.g. Subsidy/Financial)", fontsize=9, fontweight='600', color='#475569')

    # Vectors
    # Vector Query q
    ax.quiver(0, 0, 3.2, 1.8, angles='xy', scale_units='xy', scale=1, color='#2563eb', width=0.018)
    ax.text(3.3, 1.85, "Query Vector q\n(\"kisan subsidy\")", fontsize=10, fontweight='bold', color='#1d4ed8')

    # Vector Target Scheme d1 (Close angle)
    ax.quiver(0, 0, 2.7, 2.5, angles='xy', scale_units='xy', scale=1, color='#10b981', width=0.018)
    ax.text(2.65, 2.65, "Relevant Scheme d1\n(PM-KISAN, cos θ ≈ 0.96)", fontsize=10, fontweight='bold', color='#047857')

    # Vector Irrelevant Scheme d2 (Wide angle)
    ax.quiver(0, 0, 0.9, 3.5, angles='xy', scale_units='xy', scale=1, color='#ef4444', width=0.014)
    ax.text(0.95, 3.65, "Irrelevant Scheme d2\n(cos θ ≈ 0.08)", fontsize=9, fontweight='600', color='#b91c1c')

    # Angle arc between q and d1
    arc = patches.Arc((0, 0), 1.8, 1.8, angle=0, theta1=29, theta2=43, color='#f59e0b', linewidth=2.5)
    ax.add_patch(arc)
    ax.text(1.25, 0.75, "θ (Small Angle)", fontsize=9.5, fontweight='bold', color='#b45309')

    # Formula callout card
    f_box = patches.FancyBboxPatch((1.6, 0.2), 2.7, 0.9, boxstyle="round,pad=0.03,rounding_size=0.05",
                                   linewidth=1.2, edgecolor='#3b82f6', facecolor='#ffffff')
    ax.add_patch(f_box)
    ax.text(2.95, 0.75, "Cosine Metric Formulation:", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#1e3a8a')
    ax.text(2.95, 0.45, "cos(θ) = (q · d) / (||q|| · ||d||)", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#2563eb')

    ax.set_title("Geometric Representation of Cosine Similarity in TF-IDF Space", fontsize=11, fontweight='bold', color='#0f172a', pad=12)
    plt.tight_layout()
    plt.savefig("presentation_assets/vector_cosine_math.png", dpi=220)
    plt.close()
    print("Saved vector_cosine_math.png")

# -------------------------------------------------------------
# 3. Query Expansion Visual Diagram
# -------------------------------------------------------------
def make_query_expansion_visual():
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=220)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    steps = [
        ("Raw Input Query", "\"kisan ko tractor lene ke liye paisa\"", "#f1f5f9", "#475569"),
        ("Tokenize & Stopwords", "Tokens: ['kisan', 'tractor', 'lene', 'paisa']", "#e0e7ff", "#4338ca"),
        ("WordNet Lemmatization", "Base lemmas extracted (crop, tractor, fund)", "#dbeafe", "#1d4ed8"),
        ("Domain Query Expansion", "Added: ['farmer', 'agriculture', 'machinery', 'subsidy']", "#ccfbf1", "#0f766e"),
        ("Vector Matching", "Matched: 'Sub-Mission on Agricultural Mechanization'", "#dcfce7", "#15803d")
    ]

    for i, (title, content, bg, border) in enumerate(steps):
        y = 4.0 - i * 0.85
        box = patches.FancyBboxPatch((0.4, y - 0.32), 7.7, 0.68, boxstyle="round,pad=0.03,rounding_size=0.06",
                                     linewidth=1.5, edgecolor=border, facecolor=bg)
        ax.add_patch(box)
        
        # Step badge
        circle = patches.Circle((0.85, y + 0.02), 0.22, facecolor=border, edgecolor='none')
        ax.add_patch(circle)
        ax.text(0.85, y + 0.02, str(i+1), ha='center', va='center', fontsize=10, fontweight='bold', color='#ffffff')

        ax.text(1.3, y + 0.12, title, ha='left', va='center', fontsize=10, fontweight='bold', color='#0f172a')
        ax.text(1.3, y - 0.12, content, ha='left', va='center', fontsize=8.8, color='#334155')

        # Arrow down
        if i < len(steps) - 1:
            ax.annotate('', xy=(4.25, y - 0.35), xytext=(4.25, y - 0.32),
                        arrowprops=dict(facecolor='#94a3b8', edgecolor='none', width=1.5, headwidth=4.5, headlength=4.5))

    ax.set_title("Query Transformation Flow: Resolving Colloquial Vernacular to Official Scheme", fontsize=11, fontweight='bold', color='#0f172a', pad=15)
    ax.set_xlim(0, 8.5)
    ax.set_ylim(0.2, 4.6)
    plt.tight_layout()
    plt.savefig("presentation_assets/query_expansion_visual.png", dpi=220)
    plt.close()
    print("Saved query_expansion_visual.png")

# -------------------------------------------------------------
# 4. Security Architecture Visual
# -------------------------------------------------------------
def make_security_visual():
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=220)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    components = [
        ("Dual-Login Entry", "Email or 10-Digit Mobile", "#eff6ff", "#2563eb", 0.5, 3.2),
        ("Security FilterChain", "Spring Security 6 Gateway", "#f0fdf4", "#16a34a", 3.2, 3.2),
        ("BCrypt Cryptography", "Salted Work-Factor 10", "#fef3c7", "#d97706", 5.9, 3.2),
        ("CSRF Token Pattern", "Synchronizer Form Defense", "#fdf4ff", "#9333ea", 0.5, 1.2),
        ("Role-Based RBAC", "Public vs Protected Routes", "#fee2e2", "#dc2626", 3.2, 1.2),
        ("Session Manager", "Secure Invalidation & Cookies", "#f0fdfa", "#0d9488", 5.9, 1.2)
    ]

    for title, desc, bg, border, x, y in components:
        box = patches.FancyBboxPatch((x, y), 2.3, 1.3, boxstyle="round,pad=0.03,rounding_size=0.08",
                                     linewidth=1.5, edgecolor=border, facecolor=bg)
        ax.add_patch(box)
        ax.text(x + 1.15, y + 0.85, title, ha='center', va='center', fontsize=9.5, fontweight='bold', color='#0f172a')
        ax.text(x + 1.15, y + 0.45, desc, ha='center', va='center', fontsize=8.2, color='#475569')

    # Connectors
    ax.annotate('', xy=(3.2, 3.85), xytext=(2.8, 3.85), arrowprops=dict(facecolor='#2563eb', edgecolor='none', width=1.5, headwidth=5, headlength=5))
    ax.annotate('', xy=(5.9, 3.85), xytext=(5.5, 3.85), arrowprops=dict(facecolor='#16a34a', edgecolor='none', width=1.5, headwidth=5, headlength=5))
    ax.annotate('', xy=(3.2, 1.85), xytext=(2.8, 1.85), arrowprops=dict(facecolor='#9333ea', edgecolor='none', width=1.5, headwidth=5, headlength=5))
    ax.annotate('', xy=(5.9, 1.85), xytext=(5.5, 1.85), arrowprops=dict(facecolor='#dc2626', edgecolor='none', width=1.5, headwidth=5, headlength=5))

    ax.set_title("Spring Security 6 Defense-in-Depth Architecture", fontsize=11, fontweight='bold', color='#0f172a', pad=15)
    ax.set_xlim(0, 8.5)
    ax.set_ylim(0.5, 4.8)
    plt.tight_layout()
    plt.savefig("presentation_assets/security_visual.png", dpi=220)
    plt.close()
    print("Saved security_visual.png")

# -------------------------------------------------------------
# 5. Personalization Workflow Visual
# -------------------------------------------------------------
def make_personalization_visual():
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=220)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    # Step 1: User Profile Card
    p1 = patches.FancyBboxPatch((0.3, 0.8), 2.2, 3.2, boxstyle="round,pad=0.03,rounding_size=0.08",
                                linewidth=1.5, edgecolor='#3b82f6', facecolor='#eff6ff')
    ax.add_patch(p1)
    ax.text(1.4, 3.65, "Citizen Profile", ha='center', va='center', fontsize=10, fontweight='bold', color='#1d4ed8')
    ax.text(1.4, 3.0, "• Occupation: Student\n• State: Karnataka\n• Area: Urban\n• Interests:\n  - Education\n  - Employment\n  - Banking / MSME", 
            ha='center', va='center', fontsize=8.5, color='#334155')

    # Step 2: Affinity Scorer
    p2 = patches.FancyBboxPatch((3.0, 0.8), 2.5, 3.2, boxstyle="round,pad=0.03,rounding_size=0.08",
                                linewidth=1.5, edgecolor='#f59e0b', facecolor='#fffbeb')
    ax.add_patch(p2)
    ax.text(4.25, 3.65, "Affinity Scorer", ha='center', va='center', fontsize=10, fontweight='bold', color='#b45309')
    ax.text(4.25, 3.0, "Multi-Factor Scoring:\n\n[x4.0] Occupation\n[x3.0] Category Pills\n[x2.0] State Match\n\nRanked Matrix Sorting", 
            ha='center', va='center', fontsize=8.5, color='#334155')

    # Step 3: Tailored Feed Card
    p3 = patches.FancyBboxPatch((6.0, 0.8), 2.2, 3.2, boxstyle="round,pad=0.03,rounding_size=0.08",
                                linewidth=1.5, edgecolor='#10b981', facecolor='#f0fdf4')
    ax.add_patch(p3)
    ax.text(7.1, 3.65, "Tailored Dashboard", ha='center', va='center', fontsize=10, fontweight='bold', color='#047857')
    ax.text(7.1, 3.0, "Top Recommendations:\n\n1. PM Vidya Lakshmi\n2. AICTE Pragati\n3. Pre-Matric Scheme\n4. MUDRA Youth Loan\n\n(Rendered on /profile)", 
            ha='center', va='center', fontsize=8.5, color='#334155')

    # Connecting Arrows
    ax.annotate('', xy=(3.0, 2.4), xytext=(2.5, 2.4), arrowprops=dict(facecolor='#3b82f6', edgecolor='none', width=2, headwidth=6, headlength=6))
    ax.annotate('', xy=(6.0, 2.4), xytext=(5.5, 2.4), arrowprops=dict(facecolor='#f59e0b', edgecolor='none', width=2, headwidth=6, headlength=6))

    ax.set_title("Rule-Based Personalization & Demographic Affinity Matching Flow", fontsize=11, fontweight='bold', color='#0f172a', pad=15)
    ax.set_xlim(0, 8.5)
    ax.set_ylim(0.4, 4.4)
    plt.tight_layout()
    plt.savefig("presentation_assets/personalization_visual.png", dpi=220)
    plt.close()
    print("Saved personalization_visual.png")

# -------------------------------------------------------------
# 6. Future Roadmap Visual
# -------------------------------------------------------------
def make_future_roadmap():
    fig, ax = plt.subplots(figsize=(8.5, 4.6), dpi=220)
    ax.axis('off')
    fig.patch.set_facecolor('#ffffff')

    phases = [
        ("Phase 1: Core NLP", "100-Scheme Search\nPersonalization Feed\nSpring Security 6", "#10b981", "#ffffff", "Done"),
        ("Phase 2: Speech AI", "Bhashini & Whisper\n22 Scheduled Languages\nVoice Input for Rural", "#3b82f6", "#ffffff", "Planned"),
        ("Phase 3: DigiLocker", "Automated Doc Fetch\nIncome/Caste Verification\nInstant Eligibility", "#8b5cf6", "#ffffff", "Planned"),
        ("Phase 4: Omnichannel", "Android / React Native\nOffline Rural Caching\nWhatsApp Alert Bot", "#f59e0b", "#ffffff", "Planned")
    ]

    card_w = 1.8
    spacing = 0.2
    start_x = 0.35

    for i, (title, content, color, text_color, status) in enumerate(phases):
        x = start_x + i * (card_w + spacing)
        box = patches.FancyBboxPatch((x, 1.2), card_w, 2.6, boxstyle="round,pad=0.03,rounding_size=0.08",
                                     linewidth=1.5, edgecolor=color, facecolor='#ffffff')
        ax.add_patch(box)
        
        # Header banner on box
        h_box = patches.FancyBboxPatch((x, 3.2), card_w, 0.6, boxstyle="round,pad=0.02,rounding_size=0.05",
                                      linewidth=1, edgecolor=color, facecolor=color)
        ax.add_patch(h_box)
        ax.text(x + card_w/2, 3.5, title, ha='center', va='center', fontsize=8.8, fontweight='bold', color=text_color)

        ax.text(x + card_w/2, 2.3, content, ha='center', va='center', fontsize=8.0, color='#334155')

        # Status badge
        s_color = '#10b981' if status == "Done" else '#64748b'
        s_box = patches.FancyBboxPatch((x + 0.3, 1.4), card_w - 0.6, 0.32, boxstyle="round,pad=0.02,rounding_size=0.06",
                                       linewidth=1, edgecolor=s_color, facecolor=s_color)
        ax.add_patch(s_box)
        ax.text(x + card_w/2, 1.56, status, ha='center', va='center', fontsize=8.0, fontweight='bold', color='#ffffff')

        # Arrow to next
        if i < len(phases) - 1:
            ax.annotate('', xy=(x + card_w + spacing, 2.5), xytext=(x + card_w, 2.5),
                        arrowprops=dict(facecolor='#94a3b8', edgecolor='none', width=1.5, headwidth=5, headlength=5))

    ax.set_title("SchemeSaathi Strategic Innovation Roadmap", fontsize=11, fontweight='bold', color='#0f172a', pad=15)
    ax.set_xlim(0, 8.5)
    ax.set_ylim(0.8, 4.2)
    plt.tight_layout()
    plt.savefig("presentation_assets/future_roadmap.png", dpi=220)
    plt.close()
    print("Saved future_roadmap.png")

if __name__ == "__main__":
    make_motivation_infographic()
    make_vector_cosine_math()
    make_query_expansion_visual()
    make_security_visual()
    make_personalization_visual()
    make_future_roadmap()
    print("All rich infographic visuals created successfully!")
