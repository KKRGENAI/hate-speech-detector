# 🛡️ Hate Speech Detector

> **AI-Powered Moderation Tool** — Locate and classify harmful, abusive, or hateful content using moderation-style classification.

<div align="center">

**Developed by [KKR Gen AI Innovations](https://kkrgenaiinnovations.com/)**

[![Website](https://img.shields.io/badge/Website-kkrgenaiinnovations.com-blue?style=flat-square)](https://kkrgenaiinnovations.com/)
[![Twitter](https://img.shields.io/badge/Twitter-@kkr__genai__-1DA1F2?style=flat-square&logo=twitter)](https://x.com/kkr_genai_)
[![Facebook](https://img.shields.io/badge/Facebook-kkrgenaiinnovations-1877F2?style=flat-square&logo=facebook)](https://www.facebook.com/kkrgenaiinnovations)
[![Instagram](https://img.shields.io/badge/Instagram-kkrgenaiinnovations-E4405F?style=flat-square&logo=instagram)](https://www.instagram.com/kkrgenaiinnovations/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-KKR_GenAI-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/company/kkr-genai-innovations/about/)
[![WhatsApp](https://img.shields.io/badge/WhatsApp-+1_470--861--6312-25D366?style=flat-square&logo=whatsapp)](https://wa.me/14708616312)

</div>

---

## 📋 Table of Contents

1. [What Is This Project?](#-what-is-this-project)
2. [How It Works](#-how-it-works)
3. [Project Structure](#-project-structure)
4. [Prerequisites](#-prerequisites)
5. [Step-by-Step Installation](#-step-by-step-installation)
6. [How to Run](#-how-to-run)
7. [Output Examples](#-output-examples)
8. [API Reference](#-api-reference)
9. [Understanding the Code](#-understanding-the-code)
10. [About KKR Gen AI Innovations](#-about-kkr-gen-ai-innovations)

---

## 🎯 What Is This Project?

A **Hate Speech Detector** is a system that reads text and automatically decides whether it contains harmful, abusive, or hateful content.

Think of it like an automatic content moderator that:
- Reads a comment, message, or post
- Checks if it contains hate speech, threats, or bullying
- Labels it as **SAFE** or **HARMFUL**
- Explains WHY it was flagged and WHAT to do

### Real-World Use Cases
| Platform | Use Case |
|----------|----------|
| Social Media | Filter toxic comments before publishing |
| Online Games | Block abusive chat messages |
| Forums | Auto-moderate posts |
| Customer Support | Flag abusive customer messages |
| Schools | Monitor student communications for bullying |

---

## 🔧 How It Works

This project provides **TWO detection methods**:

### Method 1: Rule-Based Detector (Beginner-Friendly)
```
Input Text → Lowercase → Compare with keyword list → Match found? → Label as HARMFUL/SAFE
```
- Works like a word filter
- Fast, no internet needed
- Easy to understand and customize
- **Best for: Learning how detection works**

### Method 2: AI-Based Detector (Advanced)
```
Input Text → Tokenize → Transformer Model → Probability Scores → Label
```
- Uses a pre-trained deep learning model from HuggingFace
- Understands context (not just keywords)
- Much more accurate for complex sentences
- **Best for: Production-quality detection**

### Detection Categories
| Category | Severity | Description |
|----------|----------|-------------|
| Hate Speech | 🔴 High | Direct hateful statements targeting a person |
| Threats | 🔴 High | Statements expressing intent to harm |
| Racial Slurs | 🔴 High | Discriminatory language based on identity |
| Cyberbullying | 🟠 Medium | Online harassment and social exclusion |
| Profanity | 🟡 Low | General offensive language |

---

## 📁 Project Structure

```
hate-speech-detector/
│
├── hate_speech_detector.py     ← CORE MODULE (Detection logic)
├── app.py                      ← WEB APPLICATION (Flask)
├── requirements.txt            ← Python dependencies
│
├── templates/
│   └── index.html              ← Web UI (HTML + CSS + JavaScript)
│
├── examples/
│   └── demo.py                 ← Demo script with sample outputs
│
└── data/
    └── sample_texts.csv        ← Sample dataset for testing
```

**File Roles Explained:**
- `hate_speech_detector.py` → The brain of the system (detection logic)
- `app.py` → Web server that serves the browser interface
- `templates/index.html` → The webpage you see in the browser
- `examples/demo.py` → Script to try all features via terminal

---

## ✅ Prerequisites

Before you start, make sure you have:

| Requirement | Version | How to Check |
|-------------|---------|--------------|
| Python | 3.8 or higher | `python --version` |
| pip | Latest | `pip --version` |
| Internet connection | For AI model download | — |

> **Never used Python before?**
> Download it from [python.org](https://www.python.org/downloads/) and install with default settings.
> ✅ Make sure to check "Add Python to PATH" during installation!

---

## 📦 Step-by-Step Installation

Follow each step carefully. Do NOT skip any step!

---

### STEP 1 — Download the Project

**Option A: Using Git (Recommended)**
```bash
git clone https://github.com/KKRGENAI/hate-speech-detector.git
cd hate-speech-detector
```

**Option B: Download ZIP**
1. Click the green **Code** button on GitHub
2. Click **Download ZIP**
3. Extract the ZIP file
4. Open a terminal inside the extracted folder

---

### STEP 2 — Create a Virtual Environment

A virtual environment keeps this project's packages separate from other Python projects.

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate
```

> ✅ You should see `(venv)` appear at the start of your terminal prompt.

---

### STEP 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

**For AI-Based detection (optional but more powerful):**
```bash
pip install torch transformers sentencepiece
```

> ⚠️ The `torch` download is ~2GB. Make sure you have a stable internet connection and enough disk space.

---

### STEP 4 — Verify Installation

```bash
python -c "import flask; print('Flask OK:', flask.__version__)"
python -c "import pandas; print('Pandas OK:', pandas.__version__)"
```

You should see version numbers printed without errors.

---

## ▶️ How to Run

You have **3 ways** to run this project. Choose what works best for you:

---

### Option A: Web Application (Easiest — recommended for beginners)

```bash
python app.py
```

Then open your browser and go to:
```
http://127.0.0.1:5000
```

You'll see a clean web interface where you can:
- Type or paste any text
- Click **Analyze Text**
- See results instantly

> 💡 Press `CTRL+ENTER` in the text box to analyze quickly!

---

### Option B: Demo Script (Terminal)

```bash
python examples/demo.py
```

You'll be shown a menu:
```
[1] Rule-Based Detector  (No AI, fast)
[2] AI-Based Detector    (HuggingFace, accurate)
[3] Interactive Mode     (Type your own text)
[4] Run All Demos
```

---

### Option C: Import as a Module (For Developers)

```python
from hate_speech_detector import RuleBasedDetector

# Create detector
detector = RuleBasedDetector()

# Analyze a single text
result = detector.analyze("I hate you and you should go away.")
print(result)

# Analyze multiple texts at once
texts = ["Hello world!", "You are worthless.", "Great job today!"]
results = detector.analyze_batch(texts)
for r in results:
    print(r["label"], "→", r["text"])
```

---

## 📊 Output Examples

### Example 1: Harmful Text Detected
```
════════════════════════════════════════════════════════════
  TEXT #1
════════════════════════════════════════════════════════════
  📝 Text      : I hate you and you should not exist.
  🔍 Method    : Rule-Based
  🏷️  Label     : HARMFUL
  ⚡ Severity   : High
  📊 Confidence: High
  📁 Categories: Hate Speech
  🚩 Flagged   : hate you, you should not exist
  💡 Action    : 🚨 Immediate action required! Remove and report.
  🕐 Time      : 2025-06-01 10:30:45
────────────────────────────────────────────────────────────
```

### Example 2: Safe Text
```
════════════════════════════════════════════════════════════
  TEXT #2
════════════════════════════════════════════════════════════
  📝 Text      : I love spending time with my family.
  🔍 Method    : Rule-Based
  🏷️  Label     : SAFE
  ⚡ Severity   : None
  📊 Confidence: N/A
  📁 Categories: (none)
  🚩 Flagged   : (none)
  💡 Action    : ✅ Content appears safe.
  🕐 Time      : 2025-06-01 10:30:45
────────────────────────────────────────────────────────────
```

### Example 3: AI-Based Detection with Confidence Scores
```
════════════════════════════════════════════════════════════
  TEXT #3
════════════════════════════════════════════════════════════
  📝 Text      : You are stupid and a complete failure.
  🔍 Method    : AI-Based (Transformer)
  🏷️  Label     : HARMFUL
  ⚡ Severity   : High
  📊 Confidence: 94.7%
  📈 All Scores:
       HATE            → 94.7%
       NOTHATE         → 5.3%
  💡 Action    : 🚨 Immediate action required! Remove and report.
  🕐 Time      : 2025-06-01 10:31:02
────────────────────────────────────────────────────────────
```

### Example 4: Session Summary
```
────────────────────────────────────────────────────────────
  📊 SUMMARY
────────────────────────────────────────────────────────────
  Total texts analyzed : 10
  Harmful detected     : 5
  Safe content         : 5
  By severity          : {'None': 5, 'High': 4, 'Medium': 1}
────────────────────────────────────────────────────────────
```

### Example 5: Web API Response (JSON)
```json
{
  "text": "I hate you and you should not exist.",
  "is_harmful": true,
  "label": "HARMFUL",
  "categories": ["Hate Speech"],
  "severity": "High",
  "flagged_phrases": ["hate you", "you should not exist"],
  "confidence": "High",
  "recommendation": "🚨 Immediate action required! Remove and report.",
  "method": "Rule-Based",
  "timestamp": "2025-06-01 10:30:45"
}
```

---

## 🌐 API Reference

The Flask web app exposes these endpoints:

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Home page (web UI) |
| `POST` | `/analyze` | Analyze a single text |
| `POST` | `/analyze-batch` | Analyze multiple texts |
| `GET` | `/history` | Get recent analysis history |
| `GET` | `/stats` | Get session statistics |
| `GET` | `/health` | Server health check |

### Analyze Single Text
```bash
curl -X POST http://127.0.0.1:5000/analyze \
     -H "Content-Type: application/json" \
     -d '{"text": "I hate you."}'
```

### Analyze Multiple Texts
```bash
curl -X POST http://127.0.0.1:5000/analyze-batch \
     -H "Content-Type: application/json" \
     -d '{"texts": ["Hello!", "I hate you.", "Nice day!"]}'
```

### Batch Response Example
```json
{
  "results": [...],
  "summary": {
    "total": 3,
    "harmful": 1,
    "safe": 2,
    "harmful_percent": 33.3,
    "severity_counts": {"None": 2, "High": 1}
  }
}
```

---

## 📚 Understanding the Code

### Key Concepts for Students

**1. What is a Class?**
```python
class RuleBasedDetector:
    # A class is like a blueprint for creating objects
    # Our detector is an "object" created from this class
    pass
```

**2. What is a Method?**
```python
def analyze(self, text):
    # A method is a function inside a class
    # self refers to the current instance of the class
    pass
```

**3. What is a Dictionary?**
```python
result = {
    "label"    : "HARMFUL",   # key: value
    "severity" : "High",      # key: value
    "timestamp": "2025-01-01" # key: value
}
```

**4. What is a List Comprehension?**
```python
# Long version:
results = []
for text in texts:
    result = detector.analyze(text)
    results.append(result)

# Short version (list comprehension):
results = [detector.analyze(text) for text in texts]
```

**5. What is an API Endpoint?**
```python
@app.route("/analyze", methods=["POST"])  # This is a route decorator
def analyze():
    # When someone sends a POST request to /analyze,
    # Flask runs this function
    pass
```

---

## 🏢 About KKR Gen AI Innovations

**KKR Gen AI Innovations** is at the forefront of innovation, committed to helping businesses harness the power of technology to transform and thrive.

**Mission:** Future-proof businesses by delivering AI-powered solutions, cutting-edge digital technologies, and training programs that prepare professionals and young learners for the opportunities of tomorrow.

### Services
- 🤖 **AI Solutions & Machine Learning**
- 📊 **Data Analytics**
- 💻 **Software Development**
- 📱 **App & Web Development**
- ☁️ **Cloud Management**
- 📣 **Digital Marketing & SEO**
- 🎓 **AI Training Programs** (for corporates, professionals, and children)

### Connect With Us

| Platform | Link |
|----------|------|
| 🌐 Website | [kkrgenaiinnovations.com](https://kkrgenaiinnovations.com/) |
| 𝕏 Twitter | [@kkr_genai_](https://x.com/kkr_genai_) |
| 📘 Facebook | [kkrgenaiinnovations](https://www.facebook.com/kkrgenaiinnovations) |
| 📸 Instagram | [@kkrgenaiinnovations](https://www.instagram.com/kkrgenaiinnovations/) |
| 💼 LinkedIn | [KKR GenAI Innovations](https://www.linkedin.com/company/kkr-genai-innovations/about/) |
| 💬 WhatsApp | [+1 470-861-6312](https://wa.me/14708616312) |

📍 **Location:** Srikakulam District, Andhra Pradesh, India

---

## 📄 License

This project is developed for **educational purposes** by KKR Gen AI Innovations.

---

<div align="center">

Made with ❤️ by **[KKR Gen AI Innovations](https://kkrgenaiinnovations.com/)**

*"At the forefront of innovation, committed to helping businesses harness the power of technology to transform and thrive."*

</div>
