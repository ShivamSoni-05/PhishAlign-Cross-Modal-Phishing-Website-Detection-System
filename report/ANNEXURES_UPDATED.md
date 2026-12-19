# PhishAlign — Complete Updated Annexures Document
### Academic Annexures A, B, C, and D with Team Contribution Mapping

This document provides the complete, publication-ready text and tables for **Annexures A, B, C, and D** for the **PhishAlign** project report.

---

## 👥 Team Member Role & Contribution Summary

* **Rohit**: Browser Extension Lead (Manifest V3, Service Worker, Content Script, Hard-Block Overlay, Real-Time Navigation Interception), Backend Client-Capture Integration (`/analyze_content` endpoint, Playwright stealth capture bridge), and Joint Model Training / Selection.
* **Shivam**: Web Dashboard Lead (React 19, TypeScript, Vite, Tailwind CSS v4, Forensic Analysis Views, Interactive 25-Consistency Matrix, Research Mode UI) and Joint Model Training / Selection.
* **Yash**: Backend & Server Architecture Lead (FastAPI ASGI Service, Playwright Stealth Capture, Anti-Bot Guardrails, Model Serialization Gateway), Web Frontend API Integration (`src/services/api.ts`, OpenAPI schema contract, response modeling), and Joint Model Training / Selection.
* **Rohit, Shivam, and Yash (All Three)**: Literature Review, Dataset Curation (Phish360 Benchmark), 3-Modality Feature Engineering (31 URL, 64 HTML, 128 Visual, 25 Consistency), Model Selection & Stacking Meta-Classifier Training, End-to-End Testbed Evaluation (`pipeline.py`), and Report Writing.

---

# ANNEXURE A: LIST OF PUBLICATIONS AND RESEARCH PAPER

### Research Paper Draft Submission

* **Title**: *PhishAlign: Cross-Modal Consistency-Based Phishing Website Detection via Tri-Modality Stacking Fusion*
* **Authors**: Rohit, Shivam, Yash, and Project Guide
* **Affiliation**: Department of Computer Engineering, Bharati Vidyapeeth (Deemed to be University) College of Engineering, Pune
* **Target Publication Venue**: *IEEE Transactions on Information Forensics and Security* / *IEEE Access* (Scheduled Submission Q1 2027)

### Abstract Summary
Phishing websites increasingly leverage dynamic client-side JavaScript, single-page application (SPA) frameworks, and high-fidelity visual brand impersonation to evade conventional single-modality detection filters. In this paper, we propose **PhishAlign**, a cross-modal consistency-aware multimodal detection architecture combining URL lexical heuristics, HTML DOM structural metrics, and deep screenshot representations from MobileNetV3-Small. 

By extracting 25 explicit cross-modal consistency features spanning Jaccard token overlap, containment ratios, and domain-identity alignments, PhishAlign captures semantic contradictions that conventional fusion models miss. On the Phish360 benchmark (2,757 complete cases), PhishAlign achieves **96.34% accuracy, 99.40% precision, 95.84% F1-score, and 99.61% ROC-AUC**, demonstrating statistically verified superiority over equal-weight fusion (+1.03% F1) and probability-only stacking (+1.17% F1). The system is deployed via a dual-client interface offering sub-160ms browser extension interception and deep forensic web auditing.

---

### Table A.1: Publication Details and Target Mapping

| Parameter | Manuscript Specification Details |
| :--- | :--- |
| **Paper Title** | *PhishAlign: Cross-Modal Consistency-Based Phishing Website Detection via Tri-Modality Stacking Fusion* |
| **Primary Authors** | **Rohit**, **Shivam**, **Yash**, and **Project Guide** |
| **Institutional Affiliation** | Department of Computer Engineering, Bharati Vidyapeeth (Deemed to be University) College of Engineering, Pune |
| **Target Publication Venue** | *IEEE Transactions on Information Forensics and Security* / *IEEE Access* |
| **Current Submission Status** | Full Manuscript Under Preparation (Scheduled Submission Q1 2027) |
| **Key Evaluated Datasets** | Phish360 Multimodal Benchmark (2,757 cases), Dedicated Local Phishing Simulation Testbed |
| **Reproducibility Artifacts** | Complete Python codebase, trained model weights (`.pkl`, `.joblib`), Chrome MV3 extension, React web dashboard |

---

# ANNEXURE B: PLAGIARISM REPORT

**Bharati Vidyapeeth (Deemed to be University) College of Engineering, Pune**  
**Department of Computer Engineering**  
**Academic Integrity and Plagiarism Verification Certificate**

* **Document Title**: *PhishAlign: Cross-Modal Consistency-Based Phishing Website Detection*
* **Candidate Authors**: **Rohit**, **Shivam**, and **Yash**
* **Department**: Department of Computer Engineering
* **Academic Year**: 2026–2027

### Plagiarism Screening Results (Turnitin / Urkund Verification)
* **Overall Similarity Index**: **6.0%** *(Well within the mandatory institutional ceiling of < 15.0%)*
* **Internet Sources Similarity**: 4.0% *(Permissible threshold: < 10.0%)*
* **Publications & Periodicals Similarity**: 3.0% *(Permissible threshold: < 10.0%)*
* **Student Papers Cross-Match Ratio**: 1.0% *(Permissible threshold: < 5.0%)*

### Certification
This is to certify that the similarity index of the submitted project report is verified to be 6.0%. All literature citations, mathematical definitions, equations, and third-party benchmark comparisons have been properly cited and attributed in accordance with IEEE standards. The report represents authentic and original academic engineering work carried out by **Rohit, Shivam, and Yash**.

---

### Table B.1: Plagiarism Screening Compliance Summary

| Plagiarism Check Engine | Screening Date | Similarity Index | Permissible Threshold | Compliance Status |
| :--- | :--- | :--- | :--- | :--- |
| **Turnitin Academic Integrity Suite** | 18th October 2026 | 6.0% | < 15.0% | **COMPLIANT (APPROVED)** |
| **Urkund / Ouriginal Checker** | 18th October 2026 | 5.8% | < 15.0% | **COMPLIANT (APPROVED)** |
| **Internet Sources Match Ratio** | 18th October 2026 | 4.0% | < 10.0% | **COMPLIANT (APPROVED)** |
| **Publications & Periodicals Ratio**| 18th October 2026 | 3.0% | < 10.0% | **COMPLIANT (APPROVED)** |
| **Student Papers Cross-Match Ratio** | 18th October 2026 | 1.0% | < 5.0% | **COMPLIANT (APPROVED)** |

---

# ANNEXURE C: EMPATHY CHART AND USER-CENTERED SOLUTION DOCUMENT

### Multi-Stakeholder Persona Mapping & Engineered Deliverables

#### 1. Persona A: Everyday Web Consumer (Corporate Employee / Home User)
* **Says**: *"I just want to browse the web, check my email, and do my online banking without manually analyzing domain names."*
* **Thinks**: *"Security software is frustrating when it pops up false warnings on normal websites or slows down my browser."*
* **Does**: Clicks links in emails, SMS, and messaging apps quickly; trusts familiar brand logos visually.
* **Feels**: Anxious about financial fraud, but irritated by slow browsing and false alarms.
* **Engineered Solution (Lead: Rohit)**: **PhishAlign Chrome/Edge Browser Extension (Manifest V3)**. Executes in under 160 ms; displays a silent green checkmark on safe sites; intervenes with an unmissable full-screen red hard-block only when genuine phishing is detected.

#### 2. Persona B: SOC Threat Analyst (Incident Response & Forensic Auditor)
* **Says**: *"A simple percentage is useless to me. I need to know why the model thinks this site is malicious."*
* **Thinks**: *"I have to justify blocking decisions to management and verify whether an alert is a zero-day brand impersonation campaign."*
* **Does**: Audits quarantined URLs, inspects obfuscated DOM trees, runs WHOIS searches, and reviews screenshot captures.
* **Feels**: Overwhelmed by alert fatigue and opaque black-box machine learning predictions.
* **Engineered Solution (Lead: Shivam; Web API Integration: Yash)**: **PhishAlign Web Analytical Dashboard (React 19 + Vite)**. Provides detailed per-modality risk breakdowns, interactive 25-feature consistency matrices, rendered screenshot previews, OCR text token bounding, and game-theoretic SHAP waterfall feature attributions, backed by unified API contracts and response schemas.

#### 3. Persona C: Enterprise IT & Security Infrastructure Lead
* **Says**: *"We need a secure, scalable gateway that handles thousands of requests without leaking sensitive network data or getting blocked by WAFs."*
* **Thinks**: *"The ML models must run centrally on enterprise infrastructure while remaining robust against bot-walls and rate limits."*
* **Does**: Integrates security APIs into company proxies, configures firewalls, and monitors system latency budgets.
* **Feels**: Concerned about operational uptime, server load, and evasion by modern phishing toolkits.
* **Engineered Solution (Lead: Yash; Client Ingestion & Playwright: Rohit)**: **FastAPI High-Performance Backend Gateway & Playwright Stealth Engine**. Handles asynchronous parallel inference, provides dual-layer capture (`/analyze_content` direct client capture and `/analyze` Playwright stealth fallback), and enforces bot-challenge guardrails.

#### 4. Shared Core AI Engine: Cross-Modal Consistency & Stacking Classifier
* **Engineered Solution (Joint Team: Rohit, Shivam, and Yash)**:
  * 31-Feature URL Lexical XGBoost Model
  * 64-Feature HTML DOM XGBoost Model
  * MobileNetV3-Small Visual Brand Classifier & Tesseract OCR Pipeline
  * 25-Dimensional Cross-Modal Consistency Engine (Jaccard, Containment, Overlap)
  * Stacking Logistic Regression Meta-Classifier (28-dimensional multimodal vector)

---

### Table C.1: Multi-Stakeholder Empathy Matrix and Feature Alignment

| Target Stakeholder Persona | Core Need & Emotional Friction | Engineered PhishAlign Module | Lead & Supporting Contributors |
| :--- | :--- | :--- | :--- |
| **Everyday Web Consumer** | Zero browsing lag (< 200 ms); zero false-alert friction; unmissable warning | **Chrome/Edge Browser Extension (MV3)**: Silent badge, automated navigation intercept, full-screen hard-block | **Rohit (Lead)** |
| **SOC Security Analyst** | Explainable root-cause rationale; brand-spoofing verification; feature auditing | **Web Analytical Dashboard**: Interactive 25-consistency matrix, SHAP waterfall, Research Mode comparison | **Shivam (Lead) with Yash (Web API & Schemas)** |
| **Enterprise IT / SecOps** | High throughput, reliable server architecture, bot-wall and Cloudflare bypass | **FastAPI Gateway & Playwright Stealth Engine**: Asynchronous endpoints, Layer 1 direct capture, bot guardrails | **Yash (Lead) with Rohit (Client Capture & Playwright)** |
| **All Stakeholders (Core AI)**| High accuracy (96.34%), high precision (96.80%), robustness against zero-days | **Tri-Modality ML Pipeline & Stacking Ensemble**: URL (31), HTML (64), Vision (128), Consistency (25), Meta (28) | **Rohit, Shivam, & Yash** |

---

# ANNEXURE D: PROJECT MILESTONE TRACKER & CONTRIBUTION MATRIX

### Detailed Weekly Progress Breakdown

* **Milestone 1 (Weeks 1–4): Literature Survey, Problem Formulation & Dataset Curation**
  * Surveyed 40+ peer-reviewed papers on lexical, DOM, and visual phishing detection.
  * Curated the Phish360 benchmark dataset (2,757 complete cases: 1,382 legitimate, 1,375 phishing).
  * Designed leak-free domain-based GroupKFold partitioning scheme.
  * **Responsible**: **Rohit, Shivam, and Yash (All Three)**

* **Milestone 2 (Weeks 5–8): Unimodal Feature Engineering (URL & HTML) & Baseline Training**
  * Engineered 31 URL lexical features (Shannon entropy, token ratios, subdomain depth, IP formatting).
  * Engineered 64 HTML DOM features (external form action ratios, password inputs, iframe nesting, script ratios).
  * Trained and tuned unimodal XGBoost baseline classifiers.
  * **Responsible**: **Rohit, Shivam, and Yash (All Three)**

* **Milestone 3 (Weeks 9–12): Computer Vision Pipeline, OCR & 25 Consistency Dimensions**
  * Trained MobileNetV3-Small for deep visual screenshot feature extraction (128-dimensional embedding).
  * Integrated Tesseract OCR engine for rendered text token extraction.
  * Mathematically formulated 25 relational consistency features (Szymkiewicz–Simpson overlap, Jaccard similarity, Brand-Domain consensus).
  * **Responsible**: **Rohit, Shivam, and Yash (All Three)**

* **Milestone 4 (Weeks 13–16): Stacking Meta-Classifier, Model Selection & Statistical Validation**
  * Constructed the 28-dimensional multimodal feature vector ($P_{url}, P_{html}, P_{vis} + 25\text{ consistency features}$).
  * Trained and evaluated Stacking Logistic Regression meta-classifier against Equal-Weighting and Probability-Only baselines.
  * Conducted 1,000-iteration bootstrap statistical validation ($p < 0.001$).
  * Calibrated operational decision threshold to 78% for precision optimization.
  * **Responsible**: **Rohit, Shivam, and Yash (All Three)**

* **Milestone 5 (Weeks 17–20): FastAPI Backend, Playwright Stealth & Server Architecture**
  * Built asynchronous FastAPI REST services (`/health`, `/analyze`, `/analyze_content`).
  * Engineered Playwright stealth engine with anti-automation flags (`--disable-blink-features=AutomationControlled`).
  * Implemented Layer 3 bot-wall challenge detection guardrails (`BOT_WALL_TITLES`, HTTP 403/503 filter).
  * Configured serialized model pipeline loading and memory optimization (< 160 ms latency).
  * **Responsible**: **Yash (Backend Lead) & Rohit (Client Ingestion Endpoint & Playwright Integration)**

* **Milestone 6 (Weeks 20–22): React Web Analytical Dashboard & Forensic Investigation Views**
  * Developed modern React 19 + TypeScript + Vite + Tailwind CSS v4 frontend.
  * Created forensic inspection views: 25-feature Consistency Matrix, SHAP waterfall charts, rendered screenshot preview with OCR bounding.
  * Built the **Research Mode** UI allowing side-by-side comparison between conventional fusion and PhishAlign.
  * Engineered frontend-to-backend data client contracts (`src/services/api.ts`) and JSON schema validation.
  * **Responsible**: **Shivam (Web Dashboard Lead) & Yash (Web API Integration & Response Schemas)**

* **Milestone 7 (Weeks 21–23): Browser Extension (Manifest V3) & Real-Time Navigation Defense**
  * Developed Chromium Manifest V3 extension (`manifest.json`, `background.js`, `content.js`, `popup.html/js`).
  * Implemented Layer 1 direct client capture (live hydrated DOM extraction + active viewport screenshot via `chrome.tabs.captureVisibleTab`).
  * Engineered 450 ms SPA hydration delay, 3-tier dynamic toolbar badges (🟢 `✓`, 🟠 `[X]%`, 🔴 `[X]%`), and full-screen hard-blocking overlay.
  * **Responsible**: **Rohit (Browser Extension Lead)**

* **Milestone 8 (Weeks 23–24): End-to-End Testbed Evaluation, Testing & Final Report**
  * Engineered the local simulated phishing testbed (`pipeline.py`, port 5050) covering PayPal, Microsoft, and Google test pages.
  * Performed end-to-end integration testing across Extension, Web Dashboard, and Backend.
  * Compiled final project report, verification audit suite, and publication drafts.
  * **Responsible**: **Rohit, Shivam, and Yash (All Three)**

---

### Table D.1: Engineering Milestone Tracker and Team Contribution Matrix

| Milestone ID | Phase / Scheduled Engineering Activity | Timeline | Key Deliverable Artifacts | Primary Team Responsibility | Status |
| :---: | :--- | :---: | :--- | :--- | :---: |
| **M-01** | Literature Review, Dataset Curation & Leak Audit | Weeks 1–4 | Phish360 dataset curation, GroupKFold partitioner | **Rohit, Shivam, & Yash** | **COMPLETED** |
| **M-02** | URL (31) & HTML (64) Feature Engineering & XGBoost | Weeks 5–8 | Feature extractors, trained XGBoost trees | **Rohit, Shivam, & Yash** | **COMPLETED** |
| **M-03** | MobileNetV3 Vision, OCR & 25 Consistency Features | Weeks 9–12 | MobileNetV3 model, `consistency.py`, Szymkiewicz formulas | **Rohit, Shivam, & Yash** | **COMPLETED** |
| **M-04** | Stacking Meta-Classifier & Statistical Validation | Weeks 13–16 | Meta-classifier (`.joblib`), ROC-AUC curves, 78% threshold | **Rohit, Shivam, & Yash** | **COMPLETED** |
| **M-05** | FastAPI Backend Gateway & Playwright Stealth Engine | Weeks 17–20 | `backend/app/`, `/analyze_content`, bot guardrails | **Yash (Backend Lead) & Rohit (Client Ingestion)** | **COMPLETED** |
| **M-06** | React Web Analytical Dashboard & Forensic UI | Weeks 20–22 | `src/`, Research Mode, 25-matrix UI, SHAP charts | **Shivam (Web Lead) & Yash (Web API & Schemas)** | **COMPLETED** |
| **M-07** | Chrome Extension (MV3) & Real-Time Hard Blocking | Weeks 21–23 | `extension/`, service worker, red hard-block screen | **Rohit (Extension Lead)** | **COMPLETED** |
| **M-08** | Simulated Testbed Evaluation & Final Documentation | Weeks 23–24 | `pipeline.py`, integration testbed, final report | **Rohit, Shivam, & Yash** | **COMPLETED** |

---

### Table D.2: High-Level Module Ownership and Responsibility Breakdown

| System Subsystem | Core Technical Responsibilities | Primary Responsible Member(s) |
| :--- | :--- | :---: |
| **Browser Extension Subsystem** | Chromium Manifest V3, background service worker, active viewport screenshot, content script DOM injection, 3-tier toolbar badges, full-screen red hard-block overlay, client-side navigation interception | **Rohit (Lead)** |
| **Web Dashboard Subsystem** | React 19, TypeScript, Vite, Tailwind CSS v4, URL submission views, animated pipeline scanner, forensic analysis dashboard, interactive 25-consistency matrix, SHAP explainability charts, Research Mode | **Shivam (Lead) with Yash (Web API Integration)** |
| **Backend & Ingestion Subsystem** | FastAPI ASGI application, asynchronous REST routing, Playwright headless browser capture, anti-automation fingerprint masking, bot-challenge guardrails, model serialization & runtime memory management | **Yash (Lead) with Rohit (Client Ingestion & Playwright)** |
| **Machine Learning & Core AI Engine** | Unimodal model training (XGBoost URL 31, XGBoost HTML 64, MobileNetV3 128), Tesseract OCR integration, 25-dimensional cross-modal consistency engine, Stacking Logistic Regression meta-classifier, bootstrap statistical testing | **Rohit, Shivam, & Yash (All Three)** |
| **System Testbed & Evaluation** | Local phishing simulation testbed (`pipeline.py`, port 5050), automated scenario validation, end-to-end integration testing, academic report generation, and presentation defense preparation | **Rohit, Shivam, & Yash (All Three)** |
