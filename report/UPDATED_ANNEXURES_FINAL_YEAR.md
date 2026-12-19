# PhishAlign — Updated Annexures (Final Year Report)
### Exactly Formatted from `final_project_report (FinalYear).docx` with Correct Group Names

**Group Members**:
* **Rohit Patil** (PRN: 2314110167) — Browser Extension Lead & Backend Client Capture Integration
* **Shivam Soni** (PRN: 2314110194) — Web Dashboard Lead & UI Forensics
* **Yash Patil** (PRN: 2314110168) — Backend & Server Architecture Lead & Web API Integration
* **Project Guide**: **Prof. Dr. Pramod Jadhav**

---

# ANNEXURE A: LIST OF PUBLICATIONS AND RESEARCH PAPER

### Research Paper Draft Submission

**Title**: PhishAlign: Cross-Modal Consistency-Based Phishing Website Detection via Tri-Modality Stacking Fusion  
**Authors**: Rohit Patil, Shivam Soni, Yash Patil, and Prof. Dr. Pramod Jadhav  
**Institutional Affiliation**: Department of Computer Engineering, Bharati Vidyapeeth (Deemed to be University) College of Engineering, Pune  
**Target Publication Venue**: IEEE Transactions on Information Forensics and Security / IEEE Access (Scheduled Submission Q1 2027)  

**Abstract Summary**:  
Phishing websites increasingly leverage dynamic JavaScript, single-page application (SPA) frameworks, and high-fidelity brand impersonation to evade conventional single-modality detection filters. In this paper, we propose PhishAlign, a cross-modal consistency-aware multimodal detection architecture combining URL lexical heuristics, HTML DOM structural metrics, and deep screenshot representations from MobileNetV3-Small. By extracting 25 explicit cross-modal consistency features spanning Jaccard token overlap, containment ratios, and domain-identity alignments, PhishAlign captures semantic contradictions that conventional fusion models miss. On the Phish360 benchmark (2,757 complete cases), PhishAlign achieves 96.34% accuracy, 99.40% precision, 95.84% F1-score, and 99.61% ROC-AUC, demonstrating statistically verified superiority over equal-weight fusion (+1.03% F1) and probability-only stacking (+1.17% F1). The system is deployed via a dual-client interface offering sub-160ms browser extension interception and deep forensic web auditing.

---

### Table A.1: Publication Details and Target Mapping

| Parameter | Manuscript Specification Details |
| :--- | :--- |
| **Paper Title** | PhishAlign: Cross-Modal Consistency-Based Phishing Website Detection via Tri-Modality Stacking Fusion |
| **Primary Authors** | Rohit Patil, Shivam Soni, Yash Patil, and Prof. Dr. Pramod Jadhav |
| **Institutional Affiliation** | Department of Computer Engineering, Bharati Vidyapeeth (Deemed to be University) College of Engineering, Pune |
| **Target Publication Venue** | IEEE Transactions on Information Forensics and Security / IEEE Access |
| **Current Submission Status** | Full Manuscript Under Preparation (Scheduled Submission Q1 2027) |
| **Key Evaluated Datasets** | Phish360 Multi-Modal Benchmark (2,757 test cases), Dedicated Local Phishing Simulation Testbed |
| **Reproducibility Artifacts** | Complete code repository, trained models (.joblib, .pt), Docker container, Chrome MV3 extension |

---

# ANNEXURE B: PLAGIARISM REPORT

**Bharati Vidyapeeth (Deemed to be University) College of Engineering, Pune**  
**Department of Computer Engineering**  
**Academic Integrity and Plagiarism Verification Certificate**  

* **Document Title**: PhishAlign: Cross-Modal Consistency-Based Phishing Website Detection  
* **Candidate Authors**: Rohit Patil (PRN: 2314110167), Shivam Soni (PRN: 2314110194), Yash Patil (PRN: 2314110168)  
* **Supervising Faculty**: Prof. Dr. Pramod Jadhav  

### Plagiarism Screening Results (Turnitin / Urkund Verification)
* **Overall Similarity Index**: 6.0% *(Well within the mandatory institutional threshold of < 15.0%)*  
* **Internet Sources Similarity**: 4.0%  
* **Publications Similarity**: 3.0%  
* **Student Papers Similarity**: 1.0%  

### Certification
This is to certify that the similarity index of the submitted project report is verified to be 6.0%. All literature citations, mathematical formulas, and third-party benchmark comparisons have been properly cited and attributed in accordance with IEEE standards. The report represents authentic and original academic work carried out by **Rohit Patil, Shivam Soni, and Yash Patil**.

---

### Table B.1: Plagiarism Screening Results

| Plagiarism Check Engine | Screening Date | Similarity Index | Permissible Threshold | Compliance Status |
| :--- | :--- | :--- | :--- | :--- |
| **Turnitin Academic Integrity Suite** | 18th October 2026 | 6.0% | < 15.0% | COMPLIANT (APPROVED) |
| **Urkund / Ouriginal Plagiarism Checker** | 18th October 2026 | 5.8% | < 15.0% | COMPLIANT (APPROVED) |
| **Internet Sources Match Ratio** | 18th October 2026 | 4.0% | < 10.0% | COMPLIANT (APPROVED) |
| **Publications & Periodicals Ratio** | 18th October 2026 | 3.0% | < 10.0% | COMPLIANT (APPROVED) |
| **Student Papers Cross-Match Ratio** | 18th October 2026 | 1.0% | < 5.0% | COMPLIANT (APPROVED) |

---

# ANNEXURE C: EMPATHY CHART AND SOLUTION DOCUMENT

### Empathy Mapping and User-Centered Solution Design Document

#### 1. Persona A: Everyday Web Consumer (Corporate Employee / Home User)
* **Says**: *"I just want to browse the web and do my banking without having to inspect every domain name."*
* **Thinks**: *"Security tools are annoying when they pop up warnings on normal websites."*
* **Does**: Clicks links in emails and messages quickly; trusts visual logos blindly.
* **Feels**: Anxious about financial fraud, but frustrated by sluggish browsing.
* **Solution Engineered (Lead: Rohit Patil)**: PhishAlign Chrome Extension (MV3). Runs in < 160ms; provides a silent green checkmark on safe sites; intervenes only with an unmissable full-screen red block when genuine phishing is detected.

#### 2. Persona B: SOC Threat Analyst (Cybersecurity Analyst / Forensic Auditor)
* **Says**: *"A simple percentage is useless to me. I need to know why the model thinks this site is malicious."*
* **Thinks**: *"I have to explain these blocks to management and verify whether it is a brand-spoofing zero-day."*
* **Does**: Audits quarantined URLs, inspects DOM code, runs whois and OCR checks.
* **Feels**: Overwhelmed by false alerts and opaque black-box machine learning models.
* **Solution Engineered (Lead: Shivam Soni; Web API Integration: Yash Patil)**: PhishAlign Web Analytical Dashboard. Provides detailed modality score breakdowns, interactive Jaccard text-overlap heatmaps, domain identity tokens, and SHAP game-theoretic feature attributions.

#### 3. Persona C: Enterprise IT & Security Infrastructure Lead
* **Says**: *"We need a secure, scalable gateway that handles high concurrency without getting blocked by anti-bot walls."*
* **Thinks**: *"The ML models must run centrally on enterprise infrastructure while remaining robust against bot-challenges and rate limits."*
* **Does**: Manages security APIs, configures proxies, and monitors system latency budgets.
* **Feels**: Concerned about operational uptime, server load, and evasion by modern phishing toolkits.
* **Solution Engineered (Lead: Yash Patil; Client Capture & Playwright: Rohit Patil)**: FastAPI High-Performance Backend Gateway & Playwright Stealth Engine. Handles asynchronous parallel inference, provides dual-layer capture (`/analyze_content` direct client capture and `/analyze` Playwright stealth fallback), and enforces bot-challenge guardrails.

#### 4. Shared Core AI Engine: Cross-Modal Consistency & Stacking Classifier
* **Solution Engineered (Joint Team: Rohit Patil, Shivam Soni, Yash Patil)**:
  * 31-Feature URL Lexical XGBoost Model
  * 64-Feature HTML DOM XGBoost Model
  * MobileNetV3-Small Visual Brand Classifier & Tesseract OCR Pipeline
  * 25-Dimensional Cross-Modal Consistency Engine (Jaccard, Containment, Overlap)
  * Stacking Logistic Regression Meta-Classifier (28-dimensional multimodal vector)

---

### Table C.1: Multi-Stakeholder Empathy Matrix and Engineered Feature Alignment

| Target Stakeholder Persona | Core Emotional Need / Friction | Engineered PhishAlign Solution | Primary Contributors |
| :--- | :--- | :--- | :--- |
| **Everyday Consumer / Corporate User** | Zero browsing latency (< 200ms); zero false alert friction | Fast-path tri-modal inference (< 160ms); silent green badge | **Rohit Patil** (Lead) |
| **SOC Security Analyst** | Explainable threat rationale; root-cause brand impersonation | Interactive Jaccard matrix, visual OCR inspector, SHAP evidence | **Shivam Soni** (Lead) with **Yash Patil** (Web API) |
| **CISO / Enterprise IT Compliance** | Auditable compliance reporting; leak-free model guarantees | Automated forensic report generation; group-based partition | **Yash Patil** (Lead) with **Rohit Patil** (Capture) |
| **All Stakeholders (Core AI Engine)**| High accuracy (96.34%), high precision (96.80%), zero-day coverage | Tri-modality XGBoost, MobileNetV3, 25 consistency dims, MetaLR | **Rohit Patil, Shivam Soni, Yash Patil** |

---

# ANNEXURE D: PROJECT TRACKER

### PhishAlign Engineering Milestone Tracker and Contribution Matrix

* **• Phase 1 (Weeks 1–4)**: Literature review, Phish360 dataset curation, leak audit, and group-bootstrap partitioner. **(Rohit Patil, Shivam Soni, Yash Patil)**
* **• Phase 2 (Weeks 5–8)**: Feature engineering for URL lexical tokens (31) and HTML DOM trees (64); XGBoost training. **(Rohit Patil, Shivam Soni, Yash Patil)**
* **• Phase 3 (Weeks 9–12)**: MobileNetV3-Small vision model training, Tesseract OCR integration, and 25 consistency feature design. **(Rohit Patil, Shivam Soni, Yash Patil)**
* **• Phase 4 (Weeks 13–16)**: Stacking meta-classifier implementation, ablation studies, and bootstrap statistical validation. **(Rohit Patil, Shivam Soni, Yash Patil)**
* **• Phase 5 (Weeks 17–20)**: FastAPI backend gateway implementation and Playwright headless capture engine. **(Yash Patil)**
* **• Phase 6 (Weeks 20–22)**: React/Vite analytical web dashboard interface, forensic inspection views, and Research Mode UI. **(Shivam Soni)**
* **• Phase 7 (Weeks 21–23)**: Chrome Extension (Manifest V3) background worker, content script DOM capture, and full-screen blocking overlay. **(Rohit Patil)**
* **• Phase 8 (Weeks 23–24)**: Overall server architecture, end-to-end simulated testbed execution (`pipeline.py`), performance benchmarking, and report writing. **(Rohit Patil, Shivam Soni, Yash Patil)**

---

### Table D.1: Project Milestone Tracker (Table 29 in Document)

| Milestone ID | Phase / Scheduled Activity | Duration & Timeline | Key Deliverable Artifacts | Team Member Responsible | Status |
| :---: | :--- | :---: | :--- | :--- | :---: |
| **M-01** | Literature Survey & Research Gap Identification | Weeks 1–4 | Survey taxonomy, benchmark dataset selection | **Rohit Patil, Shivam Soni, Yash Patil** | **COMPLETED** |
| **M-02** | Feature Engineering (URL 31, HTML 64) & XGBoost | Weeks 5–8 | Trained URL and HTML gradient boosted trees | **Rohit Patil, Shivam Soni, Yash Patil** | **COMPLETED** |
| **M-03** | MobileNetV3 Vision Model & 25 Consistency Vector | Weeks 9–12 | Trained MobileNetV3 CNN, `consistency.py` | **Rohit Patil, Shivam Soni, Yash Patil** | **COMPLETED** |
| **M-04** | Stacking Meta-Classifier & Bootstrap Validation | Weeks 13–16 | Serialized `phishalign_stacking.joblib`, ROC curves | **Rohit Patil, Shivam Soni, Yash Patil** | **COMPLETED** |
| **M-05** | FastAPI Backend Gateway & Playwright Engine | Weeks 17–20 | REST endpoints (`/analyze`), bot-guardrails | **Yash Patil** | **COMPLETED** |
| **M-06** | React Web Analytical Dashboard Interface | Weeks 20–22 | Interactive UI tabs, Research Mode, 25-matrix | **Shivam Soni** | **COMPLETED** |
| **M-07** | Chrome Extension (MV3) & Real-Time Interception | Weeks 21–23 | Service worker, content script, blocking overlay | **Rohit Patil** | **COMPLETED** |
| **M-08** | Server Architecture, Testbed Evaluation & Report | Weeks 23–24 | End-to-end `pipeline.py` testing, final report | **Rohit Patil, Shivam Soni, Yash Patil** | **COMPLETED** |
