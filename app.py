"""
============================================================
  HATE SPEECH DETECTOR — WEB APPLICATION
  Developed by: KKR Gen AI Innovations
  Website     : https://kkrgenaiinnovations.com/
  WhatsApp    : +1 470-861-6312
============================================================

PURPOSE:
  This file creates a FLASK web application so you can use
  the Hate Speech Detector through a web browser — no coding
  knowledge required after setup!

HOW TO RUN:
  python app.py
  Then open: http://127.0.0.1:5000 in your browser

REQUIREMENTS:
  pip install flask
"""

# ─────────────────────────────────────────────────────────
# STEP 1: Import required libraries
# ─────────────────────────────────────────────────────────
from flask import Flask, render_template, request, jsonify
import json
from datetime import datetime

# Import our custom detector module
from hate_speech_detector import RuleBasedDetector, print_result


# ─────────────────────────────────────────────────────────
# STEP 2: Create Flask application instance
# ─────────────────────────────────────────────────────────
app = Flask(__name__)  # __name__ tells Flask where to find templates

# ─────────────────────────────────────────────────────────
# STEP 3: Initialize the detector ONCE (not on every request)
#         This makes the app faster
# ─────────────────────────────────────────────────────────
detector = RuleBasedDetector()

# Store analysis history (in-memory, resets when server restarts)
analysis_history = []


# ════════════════════════════════════════════════════════════
#  ROUTE 1: HOME PAGE  →  GET /
#  Shows the main web interface
# ════════════════════════════════════════════════════════════
@app.route("/", methods=["GET"])
def home():
    """
    Renders the main page of the web app.
    Flask looks for 'index.html' inside the 'templates/' folder.
    """
    return render_template("index.html")


# ════════════════════════════════════════════════════════════
#  ROUTE 2: ANALYZE TEXT  →  POST /analyze
#  Receives text from the web form and returns results as JSON
# ════════════════════════════════════════════════════════════
@app.route("/analyze", methods=["POST"])
def analyze():
    """
    API endpoint for text analysis.

    REQUEST BODY (JSON):
      { "text": "your text here" }

    RESPONSE (JSON):
      { "is_harmful": true/false, "label": "HARMFUL/SAFE", ... }
    """

    # ── Get JSON data from the request ─────────────────────────────────────
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "Please provide text in the request body"}), 400

    text = data["text"].strip()

    if not text:
        return jsonify({"error": "Text cannot be empty"}), 400

    if len(text) > 5000:
        return jsonify({"error": "Text too long. Maximum 5000 characters."}), 400

    # ── Analyze the text ────────────────────────────────────────────────────
    result = detector.analyze(text)

    # ── Add to history ──────────────────────────────────────────────────────
    analysis_history.append(result)

    # Keep only last 100 results in memory
    if len(analysis_history) > 100:
        analysis_history.pop(0)

    # ── Return result as JSON ───────────────────────────────────────────────
    return jsonify(result)


# ════════════════════════════════════════════════════════════
#  ROUTE 3: BATCH ANALYSIS  →  POST /analyze-batch
#  Analyze multiple texts at once
# ════════════════════════════════════════════════════════════
@app.route("/analyze-batch", methods=["POST"])
def analyze_batch():
    """
    Analyze multiple texts in one request.

    REQUEST BODY (JSON):
      { "texts": ["text1", "text2", "text3"] }

    RESPONSE (JSON):
      { "results": [...], "summary": {...} }
    """

    data = request.get_json()

    if not data or "texts" not in data:
        return jsonify({"error": "Please provide a 'texts' array"}), 400

    texts = data["texts"]

    if not isinstance(texts, list):
        return jsonify({"error": "'texts' must be a list"}), 400

    if len(texts) > 50:
        return jsonify({"error": "Maximum 50 texts per batch"}), 400

    # ── Analyze all texts ───────────────────────────────────────────────────
    results = []
    for text in texts:
        if isinstance(text, str) and text.strip():
            result = detector.analyze(text.strip())
            results.append(result)

    # ── Build summary statistics ────────────────────────────────────────────
    harmful_count = sum(1 for r in results if r.get("is_harmful"))
    safe_count    = len(results) - harmful_count

    severity_counts = {}
    for r in results:
        sev = r.get("severity", "None")
        severity_counts[sev] = severity_counts.get(sev, 0) + 1

    summary = {
        "total"          : len(results),
        "harmful"        : harmful_count,
        "safe"           : safe_count,
        "harmful_percent": round((harmful_count / len(results)) * 100, 1) if results else 0,
        "severity_counts": severity_counts
    }

    return jsonify({"results": results, "summary": summary})


# ════════════════════════════════════════════════════════════
#  ROUTE 4: HISTORY  →  GET /history
#  Returns recent analysis history
# ════════════════════════════════════════════════════════════
@app.route("/history", methods=["GET"])
def history():
    """Returns the last 20 analyzed texts."""
    return jsonify({
        "history": analysis_history[-20:],
        "total_analyzed": len(analysis_history)
    })


# ════════════════════════════════════════════════════════════
#  ROUTE 5: STATS  →  GET /stats
#  Returns session statistics
# ════════════════════════════════════════════════════════════
@app.route("/stats", methods=["GET"])
def stats():
    """Returns overall statistics for this session."""

    harmful_count = sum(1 for r in analysis_history if r.get("is_harmful"))
    safe_count    = len(analysis_history) - harmful_count

    severity_counts = {"None": 0, "Low": 0, "Medium": 0, "High": 0}
    for r in analysis_history:
        sev = r.get("severity", "None")
        if sev in severity_counts:
            severity_counts[sev] += 1

    return jsonify({
        "session_stats": {
            "total_analyzed" : len(analysis_history),
            "harmful_found"  : harmful_count,
            "safe_content"   : safe_count,
            "severity_counts": severity_counts
        }
    })


# ════════════════════════════════════════════════════════════
#  ROUTE 6: HEALTH CHECK  →  GET /health
#  Simple endpoint to check if the server is running
# ════════════════════════════════════════════════════════════
@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({
        "status"   : "running",
        "version"  : "1.0.0",
        "developer": "KKR Gen AI Innovations",
        "website"  : "https://kkrgenaiinnovations.com/",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


# ════════════════════════════════════════════════════════════
#  MAIN ENTRY POINT
# ════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("\n" + "═"*60)
    print("  HATE SPEECH DETECTOR — Web Application")
    print("  KKR Gen AI Innovations")
    print("  https://kkrgenaiinnovations.com/")
    print("═"*60)
    print("\n  🚀 Server starting...")
    print("  📡 Open your browser and go to: http://127.0.0.1:5000")
    print("  🔴 Press CTRL+C to stop the server\n")

    # Run the Flask development server
    app.run(
        debug=True,   # Shows detailed errors in browser (disable in production)
        host="0.0.0.0",  # Listen on all network interfaces
        port=5000        # Port number
    )
