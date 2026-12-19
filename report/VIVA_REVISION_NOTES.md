# PhishAlign — Master Viva Revision & Technical Defense Notes 🎓

This consolidated revision document compiles all essential technical explanations, architectural justifications, code mechanics, evaluation formulas, and examiner question scripts for the **PhishAlign** project oral examination (viva voce).

---

## 📑 Table of Contents

1. [How Browser Extensions Are Built (HTML, CSS, JS Architecture)](#1-how-browser-extensions-are-built)
2. [Web Application Firewalls (WAFs: Cloudflare, DDoS-Guard, Akamai)](#2-web-application-firewalls-wafs)
3. [DOM Evolution & Modern Webpages (Static vs. Dynamic SPAs)](#3-dom-evolution--modern-webpages)
4. [Evaluation Metrics: Precision, Recall, F1-Score, and ROC-AUC](#4-evaluation-metrics-explained)
5. [Complete Model Pipeline & Algorithmic Architecture](#5-complete-model-pipeline--algorithmic-architecture)
6. [XGBoost Deep-Dive: Mechanics, Pros, Cons & Evaluation Benefits](#6-xgboost-deep-dive)
7. [Cross-Platform & Mobile Extension Strategy (Mac, Android, iOS)](#7-cross-platform--mobile-extension-strategy)
8. [Future Scope: Graph-Based Multilingual Brand Knowledge Bases](#8-future-scope-graph-based-multilingual-knowledge-bases)
9. [Core Viva "Trap" Questions & Model Answers](#9-core-viva-trap-questions--model-answers)

---

## 1. How Browser Extensions Are Built

### Does an extension use HTML, CSS, and JS?
**Yes, 100%!** A browser extension is fundamentally a web application packaged to run inside the browser. It uses standard **HTML, CSS, and vanilla JavaScript**. No special programming language or compiled binary is required.

### What makes an extension different from a normal webpage?
1. **The `manifest.json` Blueprint**: A metadata configuration file declaring permissions, scripts, icons, and API access.
2. **Access to Privileged Browser APIs (`chrome.*`)**: Extensions can interact directly with the browser engine (`chrome.tabs`, `chrome.webNavigation`, `chrome.storage`, `chrome.action`)—capabilities strictly blocked for regular websites.

```
┌────────────────────────────────────────────────────────────────────────┐
│                        BROWSER EXTENSION ROOT                          │
├────────────────────────────────────────────────────────────────────────┤
│ 1. manifest.json   ──> The blueprint (Permissions, version, file maps) │
│ 2. background.js   ──> Headless Service Worker (Listens to events)     │
│ 3. content.js      ──> Injected Script (Reads & modifies web page DOM) │
│ 4. popup.html/js   ──> Mini Webpage (Opens when clicking toolbar icon) │
└────────────────────────────────────────────────────────────────────────┘
```

### The 4 Core Building Blocks in PhishAlign:
* **`manifest.json` (Manifest V3)**:
  * Defines permissions: `"webNavigation"`, `"tabs"`, `"activeTab"`, `"storage"`.
  * Declares host permissions: `http://127.0.0.1:8000/*` and `<all_urls>`.
* **Background Service Worker (`background.js`)**:
  * An event-driven headless JavaScript worker that intercepts navigation events (`webNavigation.onCommitted` and `webNavigation.onCompleted`).
  * Captures the active tab viewport screenshot using `chrome.tabs.captureVisibleTab()`.
  * Sends page data to the FastAPI backend and updates the extension toolbar badge (🟢 `✓`, 🟠 `[X]%`, 🔴 `[X]%`).
* **Content Script (`content.js`)**:
  * JavaScript injected directly into the target website's DOM context.
  * Reads the live hydrated HTML: `document.documentElement.outerHTML`.
  * If phishing is confirmed, renders the **Full-Screen Red Hard-Block Intercept** to disable click and typing events on malicious password inputs.
* **Popup Dropdown (`popup.html` & `popup.js`)**:
  * A standard HTML/CSS/JS page that opens when the user clicks the toolbar icon.
  * Displays the circular threat gauge, modality breakdown cards (URL, HTML, Visual), security signals, and a shortcut to the Web Dashboard.

### Does it require other scripts or languages?
* **For the extension itself: No.**
* **Connection to Python**: The extension uses standard JavaScript `fetch()` to communicate asynchronously over HTTP with our FastAPI server (`http://127.0.0.1:8000/analyze_content`). Heavy AI/ML libraries (PyTorch, XGBoost, Tesseract OCR) are kept on the server to prevent browser tab sluggishness and battery drain.

---

## 2. Web Application Firewalls (WAFs)

### What is a WAF?
A **Web Application Firewall** (Cloudflare, Akamai, DDoS-Guard) acts as a reverse-proxy shield between incoming traffic and the website's origin server.

```
[User / Scanner] ──> [ Cloudflare / Akamai WAF ] ──(If Clean)──> [ Origin Server ]
                                │
                         (If Suspicious)
                                │
                                ▼
                     [ 403 / "Just a moment..." Challenge ]
```

### How do WAFs detect automated bots?
1. **JavaScript Environment Inspection**:
   * Automated headless browsers (like default Selenium or Puppeteer) expose flags such as `navigator.webdriver = true`.
   * They have empty plugin arrays (`navigator.plugins.length == 0`) and lack authentic system fonts or WebGL vendor strings.
2. **Interactive Proof-of-Work Challenges (CAPTCHA & Turnstile)**:
   * WAFs serve a tiny cryptographic JavaScript challenge. A real browser solves it within 1–2 seconds and receives an authentication cookie (`cf_clearance`). Simple HTTP scrapers (Python `requests` or `curl`) cannot execute JavaScript and fail with HTTP 403 or 503.
3. **TLS/JA3 Fingerprinting**:
   * Inspects the TLS handshake ciphers and TCP packet attributes. Datacenter IPs (AWS, GCP) and script clients are immediately challenged.

### Why this mattered for PhishAlign:
1. Phishers frequently host scam sites behind free Cloudflare reverse proxies to hide their hosting IP and evade security scanners.
2. If our backend automated scanner visits a page and gets blocked by Cloudflare, it sees a generic "Just a moment..." challenge page. If fed into our ML models, this would cause **false positive alarms**.

### How PhishAlign Overcame This (3-Layer Defense-in-Depth):
* **Layer 1 (The Silver Bullet — Direct Client Capture)**:
  * In real-world browsing, **the user's authentic browser has already solved or bypassed the Cloudflare challenge**.
  * The PhishAlign Chrome Extension extracts the rendered DOM and viewport screenshot locally and transmits it via `POST /analyze_content`. **The backend never crawls the remote server, completely bypassing Cloudflare!**
* **Layer 2 (Playwright Stealth on Backend)**:
  * For manual URLs submitted to the Web Dashboard, Playwright uses stealth flags: `--disable-blink-features=AutomationControlled`, removes `navigator.webdriver`, and injects realistic Windows Chrome headers.
* **Layer 3 (Bot-Challenge Detection Guardrail)**:
  * If an interactive CAPTCHA is encountered, the backend checks for `BOT_WALL_TITLES` (`"just a moment..."`, `"attention required!"`) or HTTP 403/503 with `__cf_chl` in the URL, halting inference cleanly to prevent false alarms.

---

## 3. DOM Evolution & Modern Webpages

### What is the DOM?
The **Document Object Model (DOM)** is the live, in-memory tree representation of a webpage created by the browser after executing HTML, CSS, and JavaScript.

| Webpage Architecture | How It Renders | What Static Scrapers See (`requests.get`) | What PhishAlign Sees |
| :--- | :--- | :--- | :--- |
| **Traditional Static Page** | Full HTML with all text and forms is sent directly by server. | Complete HTML with all `<form>` and `<input>` tags. | Full DOM identical to server HTML. |
| **Modern Single Page App (SPA)** *(React, Angular, Vue, Next.js)* | Server sends an empty shell (`<div id="root"></div>`) + large JS bundle; browser hydrates DOM. | `<div id="root"></div>`<br>*(No visible forms or content!)* | **The fully hydrated DOM** after JavaScript mounts inputs and logos. |
| **Obfuscated Phishing Page** *(AiTM / Evilginx / Canvas)* | Malicious login forms are decoded from base64 strings or injected via `document.write()`. | Obfuscated script tags or blank body. | **The decrypted, rendered phishing form** ready to capture credentials. |

### How PhishAlign Handles This:
1. **Never Uses Static HTML Scrapers**: We extract the live DOM directly via `document.documentElement.outerHTML`.
2. **SPA Hydration Delay (450 ms)**: In [`extension/background.js`](file:///c:/Users/rohit/Desktop/projects/PhishAlign/extension/background.js), the extension waits 450 ms after `webNavigation.onCompleted` to ensure React/Angular components finish mounting before extracting DOM text.
3. **Playwright Event Synchronization**: In [`backend/app/page_capture.py`](file:///c:/Users/rohit/Desktop/projects/PhishAlign/backend/app/page_capture.py), the backend waits for `domcontentloaded` followed by an explicit 1500 ms paint timeout.

---

## 4. Evaluation Metrics Explained

```
                     Actual Phishing           Actual Legitimate
Predicted Phishing   True Positive (TP)        False Positive (FP) [False Alarm]
Predicted Legitimate False Negative (FN) [Miss] True Negative (TN)
```

### 1. Precision (Quality / User Trust)
$$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}$$
* **Cybersecurity Role**: High precision eliminates **False Positive Fatigue**. If an anti-phishing extension falsely blocks a legitimate banking or institutional website, the user loses trust and uninstalls the protection.
* **PhishAlign Score**: **96.80%**

### 2. Recall / Sensitivity (Safety / Attack Coverage)
$$\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}$$
* **Cybersecurity Role**: Measures the proportion of genuine attacks caught. High recall ensures zero-day phishing campaigns do not reach the user's credentials.
* **PhishAlign Score**: **95.90%**

### 3. F1-Score (Balanced Harmonic Metric)
$$\text{F1-Score} = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$$
* **Why Harmonic Mean?**: The harmonic mean severely penalizes systems that sacrifice one metric to inflate another. If Recall is 99% but Precision is 20%, the F1-Score collapses, exposing the defect.
* **PhishAlign Score**: **96.35%**

### 4. ROC-AUC (Threshold-Independent Discriminative Power)
* **What it is**: Plots the True Positive Rate ($\text{Recall}$) against the False Positive Rate ($\frac{\text{FP}}{\text{FP} + \text{TN}}$) across all possible decision thresholds ($0.0 \to 1.0$).
* **Why it matters**: Accuracy and F1 depend on a single arbitrary threshold (e.g., 0.78). ROC-AUC evaluates the model's fundamental mathematical capability to separate legitimate distributions from malicious ones.
* **PhishAlign Score**: **98.40% (0.9840)**

---

## 5. Complete Model Pipeline & Algorithmic Architecture

```
  ┌──────────────┐     ┌──────────────┐     ┌────────────────────────┐
  │  31 Lexical  │     │ 64 DOM/Tag   │     │ Rendered Screenshot    │
  │ URL Features │     │ HTML Features│     │ (1280x900 Viewport)    │
  └──────┬───────┘     └──────┬───────┘     └───────────┬────────────┘
         ▼                    ▼                         ▼
  ┌──────────────┐     ┌──────────────┐     ┌────────────────────────┐
  │ XGBoost URL  │     │ XGBoost HTML │     │ MobileNetV3 + OCR      │
  │  Classifier  │     │  Classifier  │     │ Visual Feature Extractor│
  └──────┬───────┘     └──────┬───────┘     └───────────┬────────────┘
         │                    │                         │
         │ P_url              │ P_html                  │ P_vis + Visual Tokens
         └─────────────┬──────┴─────────────┬───────────┘
                       │                    │
                       ▼                    ▼
             ┌─────────────────────────────────────────┐
             │   25 Cross-Modal Consistency Engine     │
             │ (Jaccard, Containment, Brand Consensus) │
             └────────────────────┬────────────────────┘
                                  │
                                  ▼
             ┌─────────────────────────────────────────┐
             │     28-Dimensional Multimodal Vector    │
             │   [P_url, P_html, P_vis, C_1 ... C_25]  │
             └────────────────────┬────────────────────┘
                                  │
                                  ▼
             ┌─────────────────────────────────────────┐
             │   Stacking Meta-Classifier (Logistic Reg)│
             └────────────────────┬────────────────────┘
                                  │
                                  ▼
                       Final Calibrated Risk %
```

1. **URL Classifier (XGBoost, 31 Features)**: Evaluates Shannon entropy, character counts (`.`, `-`, `@`), subdomain depth, and presence of IP addresses.
2. **HTML Classifier (XGBoost, 64 Features)**: Evaluates external `<form action>` targets, password input presence, iframe nesting depth, and script ratios.
3. **Visual & OCR Model (MobileNetV3 + Tesseract)**: Inverted residual CNN extracting a 128-dimensional latent vector of brand aesthetics + OCR text token extraction.
4. **Consistency Engine (25 Features)**: Calculates Szymkiewicz–Simpson overlap coefficients between DOM text and screenshot OCR text, brand-domain alignment, and URL-DOM asymmetry.
5. **Meta-Classifier (Stacking Logistic Regression)**: Takes the 28-dimensional vector ($P_{url}, P_{html}, P_{vis} + 25\text{ consistency features}$) and computes the final calibrated risk probability.

---

## 6. XGBoost Deep-Dive

### How XGBoost Works:
**XGBoost (eXtreme Gradient Boosting)** builds an ensemble of decision trees sequentially. Rather than averaging independent trees (like Random Forest), each new tree predicts the **negative gradients (residuals)** of the objective function from previous trees, minimizing overall loss using second-order Taylor approximations.

### Comparison Matrix:

| Evaluation Criteria | Deep Neural Networks (MLP) | Random Forest | XGBoost (Our Choice) |
| :--- | :--- | :--- | :--- |
| **Tabular Data Accuracy** | Moderate | High | **State-of-the-Art** |
| **Inference Latency** | Slow (Heavy matrix ops) | Moderate | **Ultra-Fast (< 15 ms via C++)** |
| **Overfitting Defense** | Requires Dropout/Weight Decay | Relies on max depth | **Built-in L1 ($\alpha$) & L2 ($\lambda$) Regularization** |
| **Sparsity / Missing Values**| Fails without imputation | Requires imputation | **Learns optimal default split paths** |

### Advantages in PhishAlign:
* **Built-in Regularization**: Loss objective includes penalization of tree complexity:
  $$\Omega(f) = \gamma T + \frac{1}{2} \lambda \sum_{j=1}^T w_j^2$$
  This prevents the model from memorizing specific phishing domain keywords.
* **Native SHAP Explainability**: Tree-based SHAP algorithms run in polynomial time on XGBoost trees, enabling real-time feature attribution in the Web Dashboard.

### Disadvantages:
* Cannot directly ingest unstructured image pixels (which is why MobileNetV3 is used for screenshots).
* Sensitive to extreme numerical outliers in continuous features if learning rate ($\eta$) is uncalibrated.

---

## 7. Cross-Platform & Mobile Extension Strategy

### Can we run it on Mac right now?
**YES, immediately.** Chromium browsers (Google Chrome, Microsoft Edge, Brave) share the exact same extension runtime on macOS. The extension folder can be loaded unpacked into `chrome://extensions` on macOS with zero modifications.

### How to Extend to Mobile Runtimes:

```
                          PhishAlign Extension (JS/HTML)
                                        │
           ┌────────────────────────────┼────────────────────────────┐
           ▼                            ▼                            ▼
  [Desktop Chromium]          [Firefox for Android]          [Safari iOS / macOS]
• Chrome, Edge, Brave       • WebExtensions API           • Apple xcrun converter
• Manifest V3               • Background Script Polyfill   • Wrapped in Swift App
• Runs directly!            • Mozilla Addon Collection     • App Store Deployment
```

1. **Firefox for Android**:
   * Uses Mozilla's WebExtensions API (compatible with Chrome MV3).
   * Replace `chrome.*` calls with `browser.*` via the official `webextension-polyfill` library.
   * Sign and publish via an Add-on Collection on Mozilla AMO.
2. **Safari Web Extensions (iOS and macOS)**:
   * Run Apple's conversion utility:
     ```bash
     xcrun safari-web-extension-converter /path/to/PhishAlign/extension
     ```
   * Xcode wraps the JavaScript files into a native Swift App container that deploys to the App Store or TestFlight.

---

## 8. Future Scope: Graph-Based Multilingual Knowledge Bases

### The Problem:
Static English brand lists miss regional phishing attacks targeting non-English scripts (e.g., attacks spoofing **State Bank of India** using Devanagari script: `"भारतीय स्टेट बैंक"`).

### The Graph Solution:
Model brand relationships as a **Multi-Relational Property Graph** (using Neo4j or BigQuery Property Graph):

```
 (Domain: "sbi.co.in") ◄──[OFFICIAL_TLD]── (Brand Node: "State Bank of India")
                                                        │
                      ┌─────────────────────────────────┼─────────────────────────────────┐
                      ▼                                 ▼                                 ▼
              [TRANSLATED_AS]                    [TRANSLATED_AS]                    [HAS_ALIAS]
                      │                                 │                                 │
                      ▼                                 ▼                                 ▼
               ("भारतीय स्टेट बैंक")                 ("இந்திய ஸ்டேட் வங்கி")                   ("SBI")
                (Devanagari Script)                 (Tamil Script)                   (Abbreviation)
```

### Detection Logic:
1. OCR extracts `"भारतीय स्टेट बैंक"` from the rendered screenshot.
2. The system executes a Graph Query:
   ```sql
   MATCH (b:Brand)-[:TRANSLATED_AS]->(t:Title {text: "भारतीय स्टेट बैंक"}),
         (b)-[:OFFICIAL_TLD]->(d:Domain)
   RETURN d.hostname
   ```
3. Traversal links `"भारतीय स्टेट बैंक"` $\to$ `State Bank of India` $\to$ official domain `sbi.co.in`.
4. If current URL is `sbi-kyc-update.online`, the graph detects a complete path disconnect $\to$ **Immediate Regional Phishing Alert triggered!**

---

## 9. Core Viva "Trap" Questions & Model Answers

### Q1: "Is your system training in real-time or offline?"
> **Answer**:
> *"Training is performed **completely offline** on the Phish360 benchmark dataset using domain-level GroupKFold partitioning. In real-time, the system only runs **inference**, which executes in approximately 158 milliseconds."*

### Q2: "How did you prevent data leakage during training?"
> **Answer**:
> *"We used **GroupKFold cross-validation grouped strictly by registered domain name**. If `paypal-login.com` is in the training set, no variant of that domain or brand template can appear in the test set. This forces the models to learn generalized structural and cross-modal deception patterns rather than memorizing domain strings."*

### Q3: "Why is your operational decision threshold set to 78% rather than 50%?"
> **Answer**:
> *"In active browser security, false positive fatigue causes users to disable protection. At 50%, recall is high but precision drops to 91.4%. At **78%**, precision reaches **96.80%** while maintaining **95.90%** recall. We use a 3-tier structure: `<50%` Safe, `50%–78%` Caution, and `≥78%` Phishing Hard-Block."*

### Q4: "What happens if an attacker knows PhishAlign exists and tries to evade it?"
> **Answer**:
> *"To evade the URL model, the attacker must use a clean, legitimate-looking domain. But to trick the human victim into entering credentials, they must display the target brand's logo and login form. The moment they show the brand logo on an unrelated domain, **the cross-modal inconsistency feature (`brand_domain_match`) triggers an immediate alarm**. An attacker cannot deceive the model and the human simultaneously without generating an inter-modal contradiction."*
