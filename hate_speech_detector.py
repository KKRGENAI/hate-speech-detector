"""
============================================================
  HATE SPEECH DETECTOR
  Developed by: KKR Gen AI Innovations
  Website     : https://kkrgenaiinnovations.com/
  WhatsApp    : +1 470-861-6312
============================================================

WHAT IS THIS FILE?
  This is the CORE module of our Hate Speech Detector.
  It contains TWO detection methods:
    1. Rule-Based Detector  → Simple keyword matching (good for learning)
    2. AI-Based Detector    → Uses a pre-trained HuggingFace model (more accurate)

HOW TO USE:
  from hate_speech_detector import RuleBasedDetector, AIBasedDetector
"""

# ─────────────────────────────────────────────
# STEP 1: Import all required Python libraries
# ─────────────────────────────────────────────
import re                     # For pattern matching in text
import json                   # For saving/loading results
from datetime import datetime # For timestamping results


# ══════════════════════════════════════════════════════════
#  METHOD 1 ─ RULE-BASED DETECTOR (Great for beginners!)
# ══════════════════════════════════════════════════════════
class RuleBasedDetector:
    """
    ┌─────────────────────────────────────────────────────────┐
    │  RULE-BASED DETECTOR                                    │
    │  Works by checking if any harmful keywords exist in     │
    │  the input text. Think of it like a word filter.        │
    │                                                         │
    │  PROS: Fast, no internet needed, easy to understand     │
    │  CONS: Can miss context, can flag false positives       │
    └─────────────────────────────────────────────────────────┘
    """

    def __init__(self):
        """
        Constructor: Loads the word lists when the class is created.
        Each category has words associated with that type of harmful content.
        """

        # ── Dictionary of harmful word categories ──────────────────────────
        # Each key is a CATEGORY, each value is a LIST of trigger words/phrases
        self.harmful_patterns = {
            "Hate Speech": [
                "hate you", "you are worthless", "go die",
                "nobody likes you", "you should not exist",
                "you are a waste", "get out of here", "go away loser"
            ],
            "Racial Slur": [
                "racial slur1", "racial slur2", "racial slur3"
                # NOTE TO STUDENTS: We use placeholders here.
                # Real systems would contain actual slurs - we keep them
                # out of this educational file on purpose.
            ],
            "Threat": [
                "i will hurt you", "i am going to kill",
                "watch your back", "you will pay for this",
                "i know where you live", "i will find you"
            ],
            "Cyberbullying": [
                "you are ugly", "nobody wants you", "you are stupid",
                "kill yourself", "everyone hates you",
                "you are a failure", "go cry"
            ],
            "Profanity": [
                "damn you", "what the hell", "screw you",
                "shut up idiot", "you moron"
            ]
        }

        # Severity scores for each category (1=Low, 2=Medium, 3=High)
        self.severity_map = {
            "Hate Speech":    3,   # HIGH
            "Racial Slur":    3,   # HIGH
            "Threat":         3,   # HIGH
            "Cyberbullying":  2,   # MEDIUM
            "Profanity":      1    # LOW
        }

    def analyze(self, text: str) -> dict:
        """
        Analyzes a piece of text for harmful content.

        PARAMETERS:
          text (str) → The sentence or paragraph to check

        RETURNS:
          dict → A dictionary containing:
            - is_harmful (bool)    : True if harmful content found
            - categories (list)    : Which harmful categories were found
            - severity (str)       : Overall severity level
            - flagged_phrases (list): Exact phrases that triggered the alert
            - confidence (str)     : How confident the detector is
            - recommendation (str) : What action to take
        """

        # Convert to lowercase so matching is case-insensitive
        text_lower = text.lower().strip()

        # ── Variables to collect results ────────────────────────────────────
        found_categories  = []   # Categories detected
        flagged_phrases   = []   # Specific phrases that matched
        max_severity      = 0    # Highest severity score found

        # ── Loop through each harmful category and its word list ────────────
        for category, patterns in self.harmful_patterns.items():
            for phrase in patterns:
                if phrase in text_lower:
                    # Found a match!
                    if category not in found_categories:
                        found_categories.append(category)
                    if phrase not in flagged_phrases:
                        flagged_phrases.append(phrase)

                    # Update max severity
                    sev_score = self.severity_map.get(category, 1)
                    if sev_score > max_severity:
                        max_severity = sev_score

        # ── Decide if the text is harmful ───────────────────────────────────
        is_harmful = len(found_categories) > 0

        # ── Convert severity score to label ─────────────────────────────────
        severity_label = {0: "None", 1: "Low", 2: "Medium", 3: "High"}.get(
            max_severity, "None"
        )

        # ── Give a recommendation based on severity ─────────────────────────
        recommendations = {
            "None":   "✅ Content appears safe.",
            "Low":    "⚠️  Review recommended. May be inappropriate.",
            "Medium": "🔶 Content should be moderated or removed.",
            "High":   "🚨 Immediate action required! Remove and report."
        }

        # ── Build and return the final result dictionary ────────────────────
        return {
            "text"           : text,
            "is_harmful"     : is_harmful,
            "label"          : "HARMFUL" if is_harmful else "SAFE",
            "categories"     : found_categories,
            "severity"       : severity_label,
            "flagged_phrases": flagged_phrases,
            "confidence"     : "High" if flagged_phrases else "N/A",
            "recommendation" : recommendations[severity_label],
            "method"         : "Rule-Based",
            "timestamp"      : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    def analyze_batch(self, texts: list) -> list:
        """
        Analyze multiple texts at once.

        PARAMETERS:
          texts (list) → A list of text strings

        RETURNS:
          list → A list of result dictionaries (one per text)
        """
        return [self.analyze(t) for t in texts]


# ══════════════════════════════════════════════════════════
#  METHOD 2 ─ AI-BASED DETECTOR (More Powerful!)
# ══════════════════════════════════════════════════════════
class AIBasedDetector:
    """
    ┌─────────────────────────────────────────────────────────┐
    │  AI-BASED DETECTOR                                      │
    │  Uses a pre-trained transformer model from HuggingFace. │
    │  Model: "Hate-speech-CNERG/dehatebert-mono-english"     │
    │                                                         │
    │  PROS: Understands context, much more accurate          │
    │  CONS: Requires internet for first download (~500MB)    │
    └─────────────────────────────────────────────────────────┘
    """

    # Class-level variable (shared across all instances)
    _model_loaded = False

    def __init__(self, model_name: str = "Hate-speech-CNERG/dehatebert-mono-english"):
        """
        Constructor: Sets up the AI model.

        PARAMETERS:
          model_name (str) → HuggingFace model ID to use
        """
        self.model_name = model_name
        self.pipeline   = None
        self._load_model()

    def _load_model(self):
        """
        PRIVATE METHOD: Loads the AI model.
        The underscore _ at the start means this is for internal use only.
        """
        try:
            # Import transformers library (must be installed first)
            from transformers import pipeline

            print(f"\n🔄 Loading AI model: {self.model_name}")
            print("   (First time may take a few minutes to download ~500MB)\n")

            # Create a text-classification pipeline
            self.pipeline = pipeline(
                task              = "text-classification",
                model             = self.model_name,
                return_all_scores = True   # Get scores for ALL labels
            )

            AIBasedDetector._model_loaded = True
            print("✅ AI Model loaded successfully!\n")

        except ImportError:
            print("❌ ERROR: 'transformers' library not found.")
            print("   Please run: pip install transformers torch")
            self.pipeline = None

        except Exception as e:
            print(f"❌ ERROR loading model: {e}")
            self.pipeline = None

    def analyze(self, text: str) -> dict:
        """
        Analyzes text using the AI model.

        PARAMETERS:
          text (str) → The text to classify

        RETURNS:
          dict → Analysis result with label, confidence, severity, etc.
        """

        # Fallback if model didn't load
        if self.pipeline is None:
            return {
                "text"          : text,
                "error"         : "AI model not available. Please check installation.",
                "is_harmful"    : None,
                "label"         : "UNKNOWN",
                "method"        : "AI-Based (Failed)",
                "timestamp"     : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

        try:
            # ── Run the model ─────────────────────────────────────────────
            # The pipeline returns something like:
            # [[{'label': 'HATE', 'score': 0.95}, {'label': 'NOTHATE', 'score': 0.05}]]
            raw_output = self.pipeline(text[:512])  # Limit to 512 chars (model max)
            scores     = raw_output[0]              # Get inner list

            # ── Find the label with the highest score ─────────────────────
            best = max(scores, key=lambda x: x["score"])
            label       = best["label"]       # e.g., "HATE" or "NOTHATE"
            confidence  = best["score"]       # e.g., 0.95 (95%)

            # ── Determine if it's harmful ─────────────────────────────────
            is_harmful  = "HATE" in label.upper() or "OFFENSIVE" in label.upper()

            # ── Map confidence to severity ────────────────────────────────
            if not is_harmful:
                severity = "None"
            elif confidence >= 0.90:
                severity = "High"
            elif confidence >= 0.70:
                severity = "Medium"
            else:
                severity = "Low"

            # ── Create all-scores summary ─────────────────────────────────
            all_scores = {item["label"]: round(item["score"] * 100, 2) for item in scores}

            # ── Recommendation ────────────────────────────────────────────
            recommendations = {
                "None"  : "✅ Content appears safe.",
                "Low"   : "⚠️  Review recommended.",
                "Medium": "🔶 Content should be moderated or removed.",
                "High"  : "🚨 Immediate action required! Remove and report."
            }

            return {
                "text"          : text,
                "is_harmful"    : is_harmful,
                "label"         : "HARMFUL" if is_harmful else "SAFE",
                "raw_label"     : label,
                "confidence"    : f"{confidence * 100:.1f}%",
                "confidence_val": round(confidence, 4),
                "severity"      : severity,
                "all_scores"    : all_scores,
                "recommendation": recommendations[severity],
                "method"        : "AI-Based (Transformer)",
                "model_used"    : self.model_name,
                "timestamp"     : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

        except Exception as e:
            return {
                "text"      : text,
                "error"     : str(e),
                "is_harmful": None,
                "label"     : "ERROR",
                "method"    : "AI-Based",
                "timestamp" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

    def analyze_batch(self, texts: list) -> list:
        """Analyze multiple texts at once."""
        return [self.analyze(t) for t in texts]


# ══════════════════════════════════════════════════════════
#  HELPER FUNCTION ─ Pretty Print Results
# ══════════════════════════════════════════════════════════
def print_result(result: dict, index: int = None) -> None:
    """
    Prints a detection result in a clean, readable format.

    PARAMETERS:
      result (dict) → The result dictionary from analyze()
      index  (int)  → Optional number to show which text this is
    """
    divider = "─" * 60

    if index is not None:
        print(f"\n{'═'*60}")
        print(f"  TEXT #{index + 1}")
        print(f"{'═'*60}")
    else:
        print(f"\n{divider}")

    # Show the text (truncate if too long)
    text_display = result.get("text", "")
    if len(text_display) > 80:
        text_display = text_display[:77] + "..."
    print(f"  📝 Text      : {text_display}")
    print(f"  🔍 Method    : {result.get('method', 'N/A')}")
    print(f"  🏷️  Label     : {result.get('label', 'N/A')}")
    print(f"  ⚡ Severity   : {result.get('severity', 'N/A')}")

    if result.get("confidence") and result.get("confidence") != "N/A":
        print(f"  📊 Confidence: {result.get('confidence')}")

    if result.get("categories"):
        print(f"  📁 Categories: {', '.join(result.get('categories', []))}")

    if result.get("flagged_phrases"):
        print(f"  🚩 Flagged   : {', '.join(result.get('flagged_phrases', []))}")

    if result.get("all_scores"):
        print(f"  📈 All Scores:")
        for lbl, score in result["all_scores"].items():
            print(f"       {lbl:15s} → {score}%")

    print(f"  💡 Action    : {result.get('recommendation', 'N/A')}")
    print(f"  🕐 Time      : {result.get('timestamp', 'N/A')}")
    print(divider)


def save_results(results: list, filename: str = "results.json") -> None:
    """
    Saves analysis results to a JSON file.

    PARAMETERS:
      results  (list) → List of result dictionaries
      filename (str)  → Output file name
    """
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n💾 Results saved to: {filename}")
