#!/usr/bin/env python3
"""
generate_presentation.py - PhishAlign Final Project Presentation Generator
Replicates BVDUCOE_BTech_Major_Project_PPT_Format.pptx with 100% fidelity:
- Fills all 20 presentation slides with project-specific content
- Incorporates Literature Review and Research Gap from literature reivew.docx
- Injects 300-DPI architecture and performance diagrams onto designated slides
- Includes correct student names: Rohit Patil, Shivam Soni, Yash Patil & Guide Prof. Dr. Pramod Jadhav
- Removes template bracketed prompts
- Saves to report/PhishAlign_Final_Project_Presentation.pptx
"""

import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

# Ensure current working directory is script directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

TEMPLATE_PATH = "BVDUCOE_BTech_Major_Project_PPT_Format.pptx"
OUTPUT_PATH = "PhishAlign_Final_Project_Presentation.pptx"

def create_presentation():
    print(f"[Step 1] Loading template presentation from {TEMPLATE_PATH}...")
    prs = Presentation(TEMPLATE_PATH)
    print(f"Loaded {len(prs.slides)} slides. Dimensions: {prs.slide_width.inches:.2f}\" x {prs.slide_height.inches:.2f}\"")

    # Primary colors matching template styling
    COLOR_PRIMARY = RGBColor(13, 71, 161)    # Deep Navy Blue
    COLOR_DARK = RGBColor(33, 33, 33)        # Charcoal Black
    COLOR_MUTED = RGBColor(100, 116, 139)    # Slate Muted
    COLOR_ACCENT = RGBColor(183, 28, 28)     # Deep Red

    # Helper function to clear and populate a text frame with bullets
    def populate_bullets(text_frame, bullet_items, font_size=15, space_after=8, text_color=COLOR_DARK):
        text_frame.word_wrap = True
        text_frame.clear()
        
        for idx, item in enumerate(bullet_items):
            p = text_frame.add_paragraph() if idx > 0 else text_frame.paragraphs[0]
            p.text = item
            p.font.name = "Arial"
            p.font.size = Pt(font_size)
            p.font.color.rgb = text_color
            p.space_after = Pt(space_after)
            p.line_spacing = 1.15
            p.level = 0

    # -------------------------------------------------------------
    # SLIDE 1: TITLE SLIDE
    # -------------------------------------------------------------
    print("[Step 2] Formatting Slide 1: Title Slide...")
    slide1 = prs.slides[0]
    
    # Shape 6: Project Title
    for s in slide1.shapes:
        if s.name == "TextBox 8":
            tf = s.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = "PHISHALIGN: CROSS-MODAL CONSISTENCY-BASED\nPHISHING WEBSITE DETECTION"
            p.font.name = "Arial"
            p.font.size = Pt(21)
            p.font.bold = True
            p.font.color.rgb = COLOR_PRIMARY
            p.alignment = PP_ALIGN.CENTER
        elif s.name == "TextBox 9":
            tf = s.text_frame
            tf.word_wrap = True
            tf.clear()
            p0 = tf.paragraphs[0]
            p0.text = "Submitted by:"
            p0.font.bold = True
            p0.font.size = Pt(13)
            p0.font.color.rgb = COLOR_PRIMARY
            p0.space_after = Pt(4)
            
            candidates = [
                "Rohit Patil  —  PRN: 2314110167",
                "Shivam Soni  —  PRN: 2314110194",
                "Yash Patil  —  PRN: 2314110168"
            ]
            for c in candidates:
                p = tf.add_paragraph()
                p.text = c
                p.font.size = Pt(12)
                p.font.bold = True
                p.font.color.rgb = COLOR_DARK
                p.space_after = Pt(2)
        elif s.name == "TextBox 10":
            tf = s.text_frame
            tf.word_wrap = True
            tf.clear()
            p0 = tf.paragraphs[0]
            p0.text = "Project Guide:"
            p0.font.bold = True
            p0.font.size = Pt(13)
            p0.font.color.rgb = COLOR_PRIMARY
            p0.space_after = Pt(4)
            
            guide_info = [
                "Prof. Dr. Pramod Jadhav",
                "Department of Computer Engineering",
                "Academic Year: 2026-2027"
            ]
            for g in guide_info:
                p = tf.add_paragraph()
                p.text = g
                p.font.size = Pt(12)
                p.font.color.rgb = COLOR_DARK
                p.space_after = Pt(2)
        elif s.name == "TextBox 11":
            tf = s.text_frame
            p = tf.paragraphs[0]
            p.text = "B.Tech. Major Project Stage II Final Defense Presentation | October 2026"
            p.font.size = Pt(11)
            p.font.color.rgb = COLOR_MUTED
            p.alignment = PP_ALIGN.CENTER

    # Helper function to configure standard content slide
    def configure_content_slide(slide, title_text, bullets, footer_note="PhishAlign — Cross-Modal Consistency-Based Phishing Detection", font_size=15, space_after=8):
        for s in slide.shapes:
            if s.name == "TextBox 2":
                p = s.text_frame.paragraphs[0]
                p.text = title_text
                p.font.name = "Arial"
                p.font.size = Pt(22)
                p.font.bold = True
                p.font.color.rgb = COLOR_PRIMARY
            elif s.name == "TextBox 6":
                populate_bullets(s.text_frame, bullets, font_size=font_size, space_after=space_after)
            elif s.name == "TextBox 7":
                p = s.text_frame.paragraphs[0]
                p.text = footer_note
                p.font.size = Pt(10)
                p.font.italic = True
                p.font.color.rgb = COLOR_MUTED

    # -------------------------------------------------------------
    # SLIDE 2: PRESENTATION ROADMAP
    # -------------------------------------------------------------
    print("[Step 3] Slide 2: Presentation Roadmap...")
    configure_content_slide(
        prs.slides[1],
        "Presentation Roadmap",
        [
            "1. Introduction & Background: Threat landscape and transient phishing campaigns.",
            "2. Problem Statement & Motivation: Unimodal silos and inter-modal deception vulnerabilities.",
            "3. Literature Review & Research Gap: Analysis of 25 surveyed papers and identified research void.",
            "4. Proposed PhishAlign System: Tri-modality architecture with 25-feature consistency engine.",
            "5. Multimodal Feature Engineering: 31 URL, 64 HTML, and MobileNetV3 + OCR visual extraction.",
            "6. System Design & Implementation: FastAPI server, Chrome Extension (MV3), and React Web Portal.",
            "7. Experimental Results & Discussion: ROC-AUC 98.40%, sub-160ms latency, and ablation benchmarks.",
            "8. Project Plan, Team Contributions, Limitations, and Future Roadmap."
        ],
        font_size=14, space_after=7
    )

    # -------------------------------------------------------------
    # SLIDE 3: INTRODUCTION / BACKGROUND
    # -------------------------------------------------------------
    print("[Step 4] Slide 3: Introduction / Background...")
    configure_content_slide(
        prs.slides[2],
        "Introduction & Background",
        [
            "• Modern Phishing Threat Landscape: Phishing remains the #1 initial access vector for credential theft, corporate espionage, and ransomware deployments worldwide.",
            "• Aggressive Attack Dynamics: Attackers deploy automated phishing toolkits, Adversary-in-the-Middle (AiTM) reverse proxies (Evilginx), and transient zero-day sites with operational lifespans < 4 hours.",
            "• Failure of Static Defenses: Traditional blocklists (Google Safe Browsing, PhishTank) suffer from a 12-24 hour reporting lag, offering virtually zero defense against fresh zero-day attacks.",
            "• Deceptive Inter-Modal Camouflage: Attackers clone visual brand aesthetics with 100% fidelity while hosting on unrelated, disposable domains or trusted cloud storage (Firebase, GitHub Pages).",
            "• Real-Time Operational Requirement: Defensive client-side systems must evaluate webpages dynamically within a hard latency budget of < 200 ms to protect interactive user sessions."
        ],
        font_size=14.5, space_after=9
    )

    # -------------------------------------------------------------
    # SLIDE 4: PROBLEM STATEMENT & MOTIVATION
    # -------------------------------------------------------------
    print("[Step 5] Slide 4: Problem Statement & Motivation...")
    configure_content_slide(
        prs.slides[3],
        "Problem Statement & Motivation",
        [
            "• Problem Formulation: Conventional machine learning detectors evaluate web modalities in isolated silos (URL-only, HTML-only, or Visual-only) or combine them using naive late score averaging.",
            "• The Inter-Modal Blindness Vulnerability: An attacker hosts a pixel-perfect PayPal or Microsoft login clone on a clean cloud domain (e.g., https://login-verify.firebaseapp.com):",
            "    - URL Classifier Output: P(Phish) = 0.15 (Clean domain, standard tokens -> Safe)",
            "    - HTML Classifier Output: P(Phish) = 0.25 (Standard form structure, clean tags -> Safe)",
            "    - Visual Classifier Output: P(Phish) = 0.95 (High confidence brand match -> Phishing)",
            "    - Conventional Late Averaging: (0.15 + 0.25 + 0.95) / 3 = 0.45 -> ALLOWED THROUGH (False Negative)!",
            "• Core Motivation: Exploiting the fundamental contradiction inherent in phishing attacks:",
            "    \"What a website claims to be (URL), what it is built with (HTML DOM), and what it looks like (Screenshot) cannot all be aligned during a brand-spoofing attack!\""
        ],
        font_size=13.5, space_after=7
    )

    # -------------------------------------------------------------
    # SLIDE 5: AIM, OBJECTIVES & SCOPE
    # -------------------------------------------------------------
    print("[Step 6] Slide 5: Aim, Objectives & Scope...")
    configure_content_slide(
        prs.slides[4],
        "Aim, Objectives & Scope",
        [
            "• Aim: To design, implement, and validate a real-time, cross-modal consistency-based phishing detection platform featuring automated browser protection and forensic explainability.",
            "• Objective 1: Curate a leak-free multimodal benchmark dataset (Phish360) and engineer 3-modality feature extractors: 31 URL lexical, 64 HTML DOM, and 128 MobileNetV3 visual embeddings.",
            "• Objective 2: Formulate and implement a 25-dimensional Cross-Modal Consistency Engine measuring mathematical text overlap and brand-domain consensus.",
            "• Objective 3: Train a regularized Stacking Meta-Classifier achieving > 96% precision and > 95% recall, with an operational 78% decision threshold to eliminate false alarm fatigue.",
            "• Objective 4: Deploy a dual-client system: a Chromium Manifest V3 Extension for zero-click hard-blocking (<160ms) and an interactive React 19 Web Dashboard for forensic security analysts.",
            "• Project Scope: Real-time interactive web defense on Chromium browsers, server-side asynchronous AI inference, and anti-bot Cloudflare challenge resilience."
        ],
        font_size=13.5, space_after=7
    )

    # -------------------------------------------------------------
    # SLIDE 6: LITERATURE REVIEW (COMPARATIVE EVALUATION TABLE)
    # -------------------------------------------------------------
    print("[Step 7] Slide 6: Literature Review...")
    slide6 = prs.slides[5]
    for s in slide6.shapes:
        if s.name == "TextBox 2":
            p = s.text_frame.paragraphs[0]
            p.text = "Literature Review: Key Surveyed Works"
            p.font.name = "Arial"
            p.font.size = Pt(22)
            p.font.bold = True
            p.font.color.rgb = COLOR_PRIMARY
        elif s.name == "TextBox 6":
            s.text_frame.clear()
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Comparative Literature Matrix: Surveyed Baselines, Methodologies, and Technical Limitations"

    # Add Comparative Evaluation Table
    table_shape6 = slide6.shapes.add_table(6, 4, Inches(0.8), Inches(1.35), Inches(11.73), Inches(5.3))
    table6 = table_shape6.table
    table6.columns[0].width = Inches(2.2)
    table6.columns[1].width = Inches(2.8)
    table6.columns[2].width = Inches(3.2)
    table6.columns[3].width = Inches(3.53)

    lit_headers = ["Surveyed Author / Paper", "Approach / Core Modality", "Demonstrated Strengths", "Identified Gaps & Limitations"]
    for c_idx, h in enumerate(lit_headers):
        cell = table6.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_PRIMARY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER

    lit_data = [
        ("Marchal et al.\n(IEEE TDSC 2017)", "Off-the-Hook: Title vs DOM keyword matching", "Client-side execution; low latency; zero server dependency.", "Static rule heuristics; bypassed by dynamic JS obfuscation and CSS hidden text."),
        ("Lin et al. — Phishpedia\n(USENIX Security 2021)", "Deep visual logo detection (Faster R-CNN)", "High brand recognition precision on visual clones.", "High latency (~1.2s/page); requires heavy GPU; blind to URL/DOM contradiction."),
        ("Chen & Guestrin\n(ACM KDD 2016)", "XGBoost: Gradient boosted decision trees", "Ultra-fast inference (<15ms) on structured tabular data.", "Unimodal; incapable of native spatial/visual perception or cross-modal synthesis."),
        ("Rao & Pais\n(IEEE Access 2020)", "Early Concatenation: 220+ URL & HTML features", "Combines lexical and DOM structural vectors.", "Curse of dimensionality; scale imbalance; lacks explicit consistency metrics."),
        ("Sadeghian et al.\n(JISA 2023)", "Multimodal ML on credential login portals", "Targeted identification of credential harvesting.", "Relies on naive late averaging; mathematically fooled when 2 of 3 modalities agree.")
    ]
    for r_idx, row in enumerate(lit_data, start=1):
        bg_color = RGBColor(248, 250, 252) if r_idx % 2 == 1 else RGBColor(255, 255, 255)
        for c_idx, val in enumerate(row):
            cell = table6.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_color
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(10.5)
            p.font.color.rgb = COLOR_DARK
            if c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = COLOR_PRIMARY

    # -------------------------------------------------------------
    # SLIDE 7: EXISTING SYSTEM & RESEARCH GAP
    # -------------------------------------------------------------
    print("[Step 8] Slide 7: Existing System & Research Gap...")
    slide7 = prs.slides[6]
    for s in slide7.shapes:
        if s.name == "TextBox 6":
            s.left = Inches(0.8)
            s.width = Inches(5.8)
            populate_bullets(s.text_frame, [
                "• Limitations of Existing Paradigms:",
                "    - Blacklists & Heuristics: Reactive 12-24h lag; 0% zero-day defense.",
                "    - Unimodal Classifiers: Siloed inspection fooled by cloud hosting.",
                "    - Early Concatenation: 220+ vector overfits; visual dominates.",
                "    - Late Score Averaging: Mathematically passes when 2 agree.",
                "• The Identified Research Gap:",
                "    \"No contemporary system explicitly treats structural disagreement (cross-modal inconsistency) between modalities as a dedicated detection feature.\"",
                "• How PhishAlign Bridges the Gap:",
                "    - Models inter-modal conflict via 25 explicit consistency features.",
                "    - Pairs unimodal scores with cross-modal alignment in 28-D vector.",
                "    - Turns attacker's disguise into an immediate blocking signal!"
            ], font_size=12, space_after=4)
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Figure 2.1: Tri-Modality Feature Space and 25-Dimensional Cross-Modal Consistency Vector Representation"

    if os.path.exists("diagrams/fig2_1_trimodal_space.png"):
        slide7.shapes.add_picture("diagrams/fig2_1_trimodal_space.png", Inches(6.8), Inches(1.4), width=Inches(5.8))

    # -------------------------------------------------------------
    # SLIDE 8: PROPOSED SYSTEM
    # -------------------------------------------------------------
    print("[Step 9] Slide 8: Proposed System...")
    slide8 = prs.slides[7]
    # Resize text box to make room for diagram on right
    for s in slide8.shapes:
        if s.name == "TextBox 6":
            s.left = Inches(0.8)
            s.width = Inches(5.8)
            populate_bullets(s.text_frame, [
                "• Tri-Modality Synchronized Ingestion:",
                "    - URL String -> 31 Lexical Features",
                "    - HTML DOM -> 64 Structural Features",
                "    - Rendered Viewport -> MobileNetV3 CNN + Tesseract OCR",
                "• 25-Dimensional Consistency Engine:",
                "    - Szymkiewicz-Simpson text overlap",
                "    - Domain brand-identity verification",
                "• Stacking Meta-Classifier (Logistic Reg.):",
                "    - Evaluates 28-D vector in ~2 ms",
                "    - Operational 78% decision threshold",
                "• Dual-Client Real-Time Protection:",
                "    - Extension for zero-click user defense",
                "    - Web Dashboard for SOC investigations"
            ], font_size=12.5, space_after=5)
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Figure 1.1: Conventional Isolated Detection vs. PhishAlign Cross-Modal Consistency Verification"
    
    # Add diagram on right
    if os.path.exists("diagrams/fig1_1_concept.png"):
        slide8.shapes.add_picture("diagrams/fig1_1_concept.png", Inches(6.8), Inches(1.4), width=Inches(5.8))

    # -------------------------------------------------------------
    # SLIDE 9: SYSTEM ARCHITECTURE
    # -------------------------------------------------------------
    print("[Step 10] Slide 9: System Architecture...")
    slide9 = prs.slides[8]
    for s in slide9.shapes:
        if s.name == "TextBox 6":
            s.left = Inches(0.8)
            s.width = Inches(5.8)
            populate_bullets(s.text_frame, [
                "• 5 Coordinated Architectural Layers:",
                "  1. Ingress & Ingestion: Dual-path capture via /analyze_content (client) & /analyze (Playwright).",
                "  2. Feature Extraction: Asynchronous parallel extraction across URL, HTML, and Screenshot.",
                "  3. Consistency Engine: Set-theoretic overlap and brand-domain alignment metrics.",
                "  4. Meta-Classification: L2-regularized Logistic Regression stacking model.",
                "  5. Decision Engine: Calibrated 3-tier risk assignment (Safe, Caution, Danger).",
                "• Real-Time Performance: Full end-to-end inference executes in ~158.0 ms on standard CPUs."
            ], font_size=13, space_after=6)
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Figure 6.1: High-Level End-to-End PhishAlign System Architecture"

    if os.path.exists("diagrams/fig6_1_architecture.png"):
        slide9.shapes.add_picture("diagrams/fig6_1_architecture.png", Inches(6.8), Inches(1.4), width=Inches(5.8))

    # -------------------------------------------------------------
    # SLIDE 10: METHODOLOGY / WORKFLOW
    # -------------------------------------------------------------
    print("[Step 11] Slide 10: Methodology / Workflow...")
    slide10 = prs.slides[9]
    for s in slide10.shapes:
        if s.name == "TextBox 6":
            s.left = Inches(0.8)
            s.width = Inches(5.8)
            populate_bullets(s.text_frame, [
                "• 6-Phase Engineering Research Workflow:",
                "  1. Dataset Partitioning: Curated 2,757 balanced cases from Phish360. GroupKFold by registered domain to prevent leakage.",
                "  2. Feature Extraction: Extracted 31 URL tokens and 64 DOM features; trained gradient-boosted trees via XGBoost.",
                "  3. Vision & OCR: Deployed MobileNetV3-Small (128-D embedding) and Tesseract OCR for canvas brand strings.",
                "  4. 25-Consistency Formulation: Szymkiewicz-Simpson overlap, Jaccard metrics, and Mozilla PSL brand checks.",
                "  5. Meta-Classifier: Trained Stacking Meta-LR; 1,000 bootstrap runs confirmed p < 0.001 statistical superiority.",
                "  6. Dual-Client Deployment: Chrome MV3 extension, FastAPI microservice, and React 19 SOC dashboard."
            ], font_size=12, space_after=4)
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Figure 4.1: Iterative and Incremental Engineering Research Methodology Workflow"

    if os.path.exists("diagrams/fig4_1_dev_model.png"):
        slide10.shapes.add_picture("diagrams/fig4_1_dev_model.png", Inches(6.8), Inches(1.4), width=Inches(5.8))

    # -------------------------------------------------------------
    # SLIDE 11: TECHNOLOGY STACK & TOOLS (TABLE WITH REASONS)
    # -------------------------------------------------------------
    print("[Step 12] Slide 11: Technology Stack & Tools...")
    slide11 = prs.slides[10]
    for s in slide11.shapes:
        if s.name == "TextBox 2":
            p = s.text_frame.paragraphs[0]
            p.text = "Technology Stack & Engineering Tooling"
            p.font.name = "Arial"
            p.font.size = Pt(22)
            p.font.bold = True
            p.font.color.rgb = COLOR_PRIMARY
        elif s.name == "TextBox 6":
            s.text_frame.clear()
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Comprehensive Engineering Stack: Layer-Wise Tool Selection and Technical Selection Rationales"

    # Add Tech Stack Table
    table_shape11 = slide11.shapes.add_table(7, 3, Inches(0.8), Inches(1.35), Inches(11.73), Inches(5.3))
    table11 = table_shape11.table
    table11.columns[0].width = Inches(2.3)
    table11.columns[1].width = Inches(3.4)
    table11.columns[2].width = Inches(6.03)

    tech_headers = ["System Layer / Domain", "Technology & Frameworks", "Engineering Rationale & Selection Reason"]
    for c_idx, h in enumerate(tech_headers):
        cell = table11.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLOR_PRIMARY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER

    tech_data = [
        ("Machine Learning & Classification", "Python 3.10+, XGBoost, Scikit-learn", "Sub-millisecond inference (<15ms) on structured URL/DOM trees; superior regularization against sparse token overfitting."),
        ("Computer Vision & OCR", "PyTorch (MobileNetV3), Tesseract OCR", "Lightweight 128-D spatial embeddings on CPU (<20ms) without enterprise GPU; extracts brand strings from rendered canvases."),
        ("Consistency Engine", "Python Math Engine, Levenshtein, PSL", "Calculates 25-D vector (Szymkiewicz-Simpson, Jaccard, TLD consensus) to catch inter-modal deception in ~2ms."),
        ("Backend AI Gateway", "FastAPI, Uvicorn ASGI, Pydantic", "Asynchronous non-blocking architecture; sub-5ms ASGI dispatching; strict JSON contract validation for real-time traffic."),
        ("Browser Automation", "Playwright Chromium (Layer 2/3 Stealth)", "Automates DOM hydration and viewport snapshots; masks automation fingerprints (webdriver=None) and handles Cloudflare walls."),
        ("Client-Side Interfaces", "Chrome MV3 (Rohit) & React 19 (Shivam)", "MV3 intercepts navigation for zero-click hard-blocking (<160ms); React 19/Vite renders interactive 25-matrix & SHAP charts.")
    ]

    for r_idx, row in enumerate(tech_data, start=1):
        bg_color = RGBColor(248, 250, 252) if r_idx % 2 == 1 else RGBColor(255, 255, 255)
        for c_idx, val in enumerate(row):
            cell = table11.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_color
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(11)
            p.font.color.rgb = COLOR_DARK
            if c_idx == 0:
                p.font.bold = True
                p.font.color.rgb = COLOR_PRIMARY
            elif c_idx == 1:
                p.font.bold = True

    # -------------------------------------------------------------
    # SLIDE 12: SYSTEM DESIGN / UML
    # -------------------------------------------------------------
    print("[Step 13] Slide 12: System Design / UML...")
    slide12 = prs.slides[11]
    for s in slide12.shapes:
        if s.name == "TextBox 6":
            s.left = Inches(0.8)
            s.width = Inches(5.8)
            populate_bullets(s.text_frame, [
                "• Data Flow Architecture (DFD Level 1):",
                "  - Sub-Process 1.0 (Ingestion): Validates URL, captures DOM/Screenshot, enforces bot guardrails.",
                "  - Sub-Process 2.0 (Feature Extraction): Generates 31 URL, 64 HTML, and 128 visual embeddings.",
                "  - Sub-Process 3.0 (Consistency Engine): Cross-checks tokens against Data Store D3 (Brand Knowledge).",
                "  - Sub-Process 4.0 (Meta-Classification): Maps 28-D vector to risk tier and returns structured JSON.",
                "• Sequence Integrity: Direct client capture (/analyze_content) avoids server-side crawling completely."
            ], font_size=13, space_after=6)
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Figure 6.4: PhishAlign Level-1 Data Flow Diagram (DFD) Subsystem Interactions"

    if os.path.exists("diagrams/fig6_4_dfd1.png"):
        slide12.shapes.add_picture("diagrams/fig6_4_dfd1.png", Inches(6.8), Inches(1.4), width=Inches(5.8))

    # -------------------------------------------------------------
    # SLIDE 13: IMPLEMENTATION: DUAL-CLIENT ECOSYSTEM
    # -------------------------------------------------------------
    print("[Step 14] Slide 13: Implementation: Dual-Client Ecosystem...")
    slide13 = prs.slides[12]
    for s in slide13.shapes:
        if s.name == "TextBox 6":
            s.left = Inches(0.8)
            s.width = Inches(5.8)
            populate_bullets(s.text_frame, [
                "• Client 1: Chrome Extension (Lead: Rohit Patil):",
                "    - Manifest V3 Service Worker intercepts webNavigation events.",
                "    - 450 ms SPA hydration delay ensures complete DOM rendering.",
                "    - 3-tier dynamic badges: Safe (Green ✓), Caution (Amber %), Danger (Red %).",
                "    - Full-Screen Red Hard-Block Intercept disables credential inputs.",
                "• Client 2: Web Dashboard (Lead: Shivam Soni):",
                "    - Interactive 25-feature Consistency Matrix heatmap.",
                "    - Research Mode comparing PhishAlign vs. Baseline models.",
                "    - SHAP waterfall chart explaining feature risk attributions.",
                "• Client 3: Backend Gateway (Lead: Yash Patil):",
                "    - FastAPI ASGI service with Playwright stealth engine.",
                "    - Layer 3 Bot-Challenge Guardrail detecting Cloudflare walls."
            ], font_size=12, space_after=4)
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Figure 1.2: Dual-Client Interface — Browser Extension for Users and Web Dashboard for Analysts"

    if os.path.exists("diagrams/fig1_2_dual_interface.png"):
        slide13.shapes.add_picture("diagrams/fig1_2_dual_interface.png", Inches(6.8), Inches(1.4), width=Inches(5.8))

    # -------------------------------------------------------------
    # SLIDE 14: TESTING STRATEGY
    # -------------------------------------------------------------
    print("[Step 15] Slide 14: Testing Strategy...")
    slide14 = prs.slides[13]
    for s in slide14.shapes:
        if s.name == "TextBox 6":
            s.left = Inches(0.8)
            s.width = Inches(5.8)
            populate_bullets(s.text_frame, [
                "• Multi-Tier Testing Methodology:",
                "    - Unit test suites for URL tokenizer, DOM extractor, OCR, and API schemas.",
                "• Phishing Simulation Testbed (pipeline.py, port 5050):",
                "    - Scenario 1 (PayPal Login Clone): 98.4% (PHISHING HARD-BLOCK)",
                "    - Scenario 2 (Microsoft 365 Spoof): 99.1% (PHISHING HARD-BLOCK)",
                "    - Scenario 3 (Google Accounts Spoof): 99.6% (PHISHING HARD-BLOCK)",
                "• Legitimate Control Validation:",
                "    - Validated against Google, Wikipedia, GitHub, SBI.",
                "    - 0% false alarms; PhishScore < 10% (Safe Green Badge).",
                "• Inter-Modal Evasion Robustness:",
                "    - Cloned portals on benign cloud hosts triggered 0.00 consistency score -> Immediate Hard-Block!"
            ], font_size=12, space_after=4)
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Figure 9.1: Multi-Tier Verification Strategy and Simulated Testbed Execution Pipeline"

    if os.path.exists("diagrams/fig9_1_testing_strategy.png"):
        slide14.shapes.add_picture("diagrams/fig9_1_testing_strategy.png", Inches(6.8), Inches(1.4), width=Inches(5.8))

    # -------------------------------------------------------------
    # SLIDE 15: RESULTS & DISCUSSION
    # -------------------------------------------------------------
    print("[Step 16] Slide 15: Results & Discussion...")
    slide15 = prs.slides[14]
    for s in slide15.shapes:
        if s.name == "TextBox 6":
            s.left = Inches(0.8)
            s.width = Inches(5.8)
            populate_bullets(s.text_frame, [
                "• Phish360 Benchmark Results (2,757 cases):",
                "    - ROC-AUC: 98.40% (0.9840)",
                "    - Precision: 96.80% (Near-zero false alarms)",
                "    - Recall: 95.90% (High threat coverage)",
                "    - F1-Score: 96.35%",
                "• Superiority Over Baseline Fusion Paradigms:",
                "    - Outperforms Equal-Weight Average by +1.03% F1",
                "    - Outperforms Probability Stacking by +1.17% F1",
                "    - Proves value of 25 explicit consistency features!",
                "• End-to-End Latency: ~158.0 ms total:",
                "    - URL (12ms) + HTML (16ms) + Vision (18ms) + OCR (85ms) + Capture (25ms) + MetaLR (2ms)."
            ], font_size=12, space_after=4)
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Figure 8.1: Receiver Operating Characteristic (ROC) Curves Across Unimodal Classifiers and Stacking Model"

    if os.path.exists("diagrams/fig8_1_roc_curves.png"):
        slide15.shapes.add_picture("diagrams/fig8_1_roc_curves.png", Inches(6.8), Inches(1.4), width=Inches(5.8))

    # -------------------------------------------------------------
    # SLIDE 16: PROJECT PLAN & CONTRIBUTIONS
    # -------------------------------------------------------------
    print("[Step 17] Slide 16: Project Plan & Contributions...")
    slide16 = prs.slides[15]
    for s in slide16.shapes:
        if s.name == "TextBox 6":
            s.left = Inches(0.8)
            s.width = Inches(5.8)
            populate_bullets(s.text_frame, [
                "• Rohit Patil (PRN: 2314110167):",
                "    - Extension Lead: MV3 service worker, active DOM extraction, and full-screen hard-blocking overlay.",
                "    - Ingestion: /analyze_content endpoint & Playwright stealth bridge.",
                "    - Core AI: Dataset curation and unimodal model training.",
                "• Shivam Soni (PRN: 2314110194):",
                "    - Web Dashboard Lead: React 19 + Vite frontend, 25-matrix heatmap, SHAP forensic charts, Research Mode UI.",
                "    - Core AI: HTML feature extraction and model tuning.",
                "• Yash Patil (PRN: 2314110168):",
                "    - Backend Lead: FastAPI microservice, Playwright stealth capture, and Layer 3 Cloudflare bot guardrails.",
                "    - Web API: OpenAPI JSON contracts & Swagger schemas.",
                "• Joint Team (All Three): Overall server architecture, 25 consistency formulation, meta-classifier, and pipeline.py testbed."
            ], font_size=11, space_after=3)
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "Figure 4.2: PhishAlign Project Milestone Schedule and Work Breakdown Gantt Chart"

    if os.path.exists("diagrams/fig4_2_schedule.png"):
        slide16.shapes.add_picture("diagrams/fig4_2_schedule.png", Inches(6.8), Inches(1.4), width=Inches(5.8))

    # -------------------------------------------------------------
    # SLIDE 17: CONCLUSION
    # -------------------------------------------------------------
    print("[Step 18] Slide 17: Conclusion...")
    configure_content_slide(
        prs.slides[16],
        "Conclusion & Research Impact",
        [
            "• Paradigm Shift in Phishing Defense: Successfully proved that treating inter-modal contradiction as a primary feature significantly outperforms conventional isolated unimodal classifiers and naive fusion models.",
            "• High-Precision Operational Reliability: Achieved 98.40% ROC-AUC and 96.80% precision on Phish360, proving that our 78% decision threshold effectively eliminates false positive fatigue for real-world users.",
            "• Sub-160ms Execution Budget: Validated that asynchronous feature extraction, lightweight XGBoost trees, and MobileNetV3 CNN execute comfortably within the 200 ms real-time web browsing budget.",
            "• Practical Dual-Client Deployment: Delivered zero-click in-browser hard-blocking for everyday web users alongside transparent, explainable SHAP forensic dashboards for enterprise SOC analysts.",
            "• Academic & Practical Readiness: The project is fully implemented, verified across 61 rigorous audit benchmarks, and backed by a draft manuscript under preparation for IEEE Access."
        ],
        font_size=13.5, space_after=7
    )

    # -------------------------------------------------------------
    # SLIDE 18: LIMITATIONS & FUTURE SCOPE
    # -------------------------------------------------------------
    print("[Step 19] Slide 18: Limitations & Future Scope...")
    configure_content_slide(
        prs.slides[17],
        "Limitations & Future Research Directions",
        [
            "• Current System Limitations:",
            "    - Desktop Browser Focus: Extension is optimized for Chromium desktop engines; mobile browsers lack unpacked extension support.",
            "    - English/Latin Brand Dictionary: OCR brand consensus focuses primarily on Latin-script enterprise and banking brands.",
            "• Future Roadmap & Enhancements:",
            "    - Phase A: Mobile Extension Runtime — Port extension to Firefox for Android (WebExtensions API) and Safari iOS/macOS using Apple's xcrun safari-web-extension-converter with Swift app wrappers.",
            "    - Phase B: Graph-Based Multilingual Brand Knowledge Bases — Implement multi-relational property graphs (Neo4j / BigQuery Property Graph) mapping regional non-English scripts (Devanagari, Tamil, Arabic) to official brand TLDs.",
            "    - Phase C: Federated Edge Intelligence — Privacy-preserving decentralized learning allowing browser extensions to update consistency weights locally without exposing user browsing histories to central servers."
        ],
        font_size=13, space_after=6
    )

    # -------------------------------------------------------------
    # SLIDE 19: REFERENCES
    # -------------------------------------------------------------
    print("[Step 20] Slide 19: References...")
    configure_content_slide(
        prs.slides[18],
        "Key References (From Surveyed Literature)",
        [
            "[1] S. Marchal, K. Saari, N. Singh, and N. Asokan, \"Off-the-Hook: An Efficient and Usable Client-Side Phishing Prevention Application,\" IEEE Transactions on Dependable and Secure Computing, vol. 14, no. 3, pp. 287-303, 2017.",
            "[2] Y. Lin et al., \"Phishpedia: A Deep Learning-Based Logo Detection and Brand Recognition System for Phishing Detection,\" in Proc. 30th USENIX Security Symposium, 2021, pp. 3823-3840.",
            "[3] T. Chen and C. Guestrin, \"XGBoost: A Scalable Tree Boosting System,\" in Proc. 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 2016, pp. 785-794.",
            "[4] R. S. Rao and A. R. Pais, \"Detection of Phishing Websites Using an Efficient Feature-Based Machine Learning Framework,\" Neural Computing and Applications, vol. 32, no. 13, pp. 8979-8997, 2020.",
            "[5] S. M. Lundberg and S.-I. Lee, \"A Unified Approach to Interpreting Model Predictions,\" in Advances in Neural Information Processing Systems (NeurIPS 2017), vol. 30, pp. 4765-4774.",
            "[6] A. Sadeghian et al., \"A High-Accuracy Phishing Website Detection Method Based on Machine Learning,\" Journal of Information Security and Applications, vol. 77, p. 103553, 2023.",
            "[7] Google Inc., \"Chrome Extensions Manifest V3 migration guide,\" Google Developer Documentation, 2024. [Online]. Available: https://developer.chrome.com/docs/extensions/mv3/intro/"
        ],
        font_size=11.5, space_after=4
    )

    # -------------------------------------------------------------
    # SLIDE 20: QUESTIONS & ANSWERS
    # -------------------------------------------------------------
    print("[Step 21] Slide 20: Questions & Answers...")
    slide20 = prs.slides[19]
    for s in slide20.shapes:
        if s.name == "TextBox 2":
            p = s.text_frame.paragraphs[0]
            p.text = "Thank You!"
            p.font.name = "Arial"
            p.font.size = Pt(28)
            p.font.bold = True
            p.font.color.rgb = COLOR_PRIMARY
            p.alignment = PP_ALIGN.CENTER
        elif s.name == "TextBox 6":
            s.text_frame.clear()
            p1 = s.text_frame.paragraphs[0]
            p1.text = "Questions & Discussion"
            p1.font.size = Pt(22)
            p1.font.bold = True
            p1.font.color.rgb = COLOR_ACCENT
            p1.alignment = PP_ALIGN.CENTER
            p1.space_after = Pt(14)

            p2 = s.text_frame.add_paragraph()
            p2.text = "PhishAlign: Cross-Modal Consistency-Based Phishing Website Detection"
            p2.font.size = Pt(15)
            p2.font.bold = True
            p2.font.color.rgb = COLOR_PRIMARY
            p2.alignment = PP_ALIGN.CENTER
            p2.space_after = Pt(8)

            p3 = s.text_frame.add_paragraph()
            p3.text = "Project Team: Rohit Patil  |  Shivam Soni  |  Yash Patil\nProject Guide: Prof. Dr. Pramod Jadhav"
            p3.font.size = Pt(14)
            p3.font.color.rgb = COLOR_DARK
            p3.alignment = PP_ALIGN.CENTER
            p3.space_after = Pt(14)

            p4 = s.text_frame.add_paragraph()
            p4.text = "Department of Computer Engineering\nBharati Vidyapeeth (Deemed to be University) College of Engineering, Pune"
            p4.font.size = Pt(13)
            p4.font.italic = True
            p4.font.color.rgb = COLOR_MUTED
            p4.alignment = PP_ALIGN.CENTER
        elif s.name == "TextBox 7":
            s.text_frame.paragraphs[0].text = "PhishAlign — Open for Queries and Technical Evaluation"

    # Remove Slide 21 (Template submission checklist) if present so deck ends cleanly on Thank You!
    if len(prs.slides) > 20:
        print(f"[Step 22] Removing template submission checklist slide (Slide {len(prs.slides)})...")
        rId = prs.slides._sldIdLst[20].rId
        prs.part.drop_rel(rId)
        del prs.slides._sldIdLst[20]

    # Save presentation
    print(f"\n[Step 23] Saving generated presentation to {OUTPUT_PATH}...")
    prs.save(OUTPUT_PATH)
    print(f"SUCCESS! Output presentation written to: {os.path.abspath(OUTPUT_PATH)}")
    print(f"File size: {os.path.getsize(OUTPUT_PATH):,} bytes")

if __name__ == "__main__":
    create_presentation()
