"""
============================================================
  HATE SPEECH DETECTOR — DEMO SCRIPT
  Developed by: KKR Gen AI Innovations
  Website     : https://kkrgenaiinnovations.com/
  WhatsApp    : +1 470-861-6312
============================================================

PURPOSE:
  This demo script shows students HOW TO USE both detectors.
  Run this file to see real examples with output.

HOW TO RUN:
  python examples/demo.py

EXPECTED RUNTIME: ~5 seconds (Rule-Based) | ~2 min (AI-Based, first run)
"""

# ─────────────────────────────────────────────────────────
# Add parent folder to path so we can import our module
# ─────────────────────────────────────────────────────────
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ─────────────────────────────────────────────────────────
# Import our custom detector module
# ─────────────────────────────────────────────────────────
from hate_speech_detector import RuleBasedDetector, AIBasedDetector, print_result, save_results


# ════════════════════════════════════════════════════════════
#  SAMPLE TEXTS FOR TESTING
#  Mix of harmful and safe texts so students can see both
# ════════════════════════════════════════════════════════════
SAMPLE_TEXTS = [
    # ── HARMFUL EXAMPLES ────────────────────────────────────
    "I hate you and you should not exist.",           # Hate Speech
    "You are ugly and nobody wants you.",             # Cyberbullying
    "I will hurt you if you do that again.",          # Threat
    "You are stupid and a complete failure.",         # Cyberbullying
    "Everyone hates you, just go away loser.",        # Hate Speech

    # ── SAFE EXAMPLES ────────────────────────────────────────
    "I love spending time with my family.",           # Safe
    "The weather today is wonderful!",                # Safe
    "Let us work together to solve this problem.",    # Safe
    "Great job on completing your assignment!",       # Safe
    "Python programming is fun and easy to learn.",   # Safe
]


# ════════════════════════════════════════════════════════════
#  DEMO 1: RULE-BASED DETECTOR
# ════════════════════════════════════════════════════════════
def demo_rule_based():
    """
    Demonstrates the Rule-Based Detector.
    This is the SIMPLEST method and best for beginners.
    """
    print("\n" + "╔" + "═"*58 + "╗")
    print("║  DEMO 1: RULE-BASED DETECTOR                           ║")
    print("║  Method: Keyword Matching (No AI required)             ║")
    print("╚" + "═"*58 + "╝")

    # ── Create detector instance ─────────────────────────────
    detector = RuleBasedDetector()
    print("\n✅ Rule-Based Detector initialized!\n")

    # ── Analyze all sample texts ─────────────────────────────
    all_results = []
    for i, text in enumerate(SAMPLE_TEXTS):
        result = detector.analyze(text)
        print_result(result, index=i)
        all_results.append(result)

    # ── Show summary statistics ──────────────────────────────
    print("\n" + "─"*60)
    print("  📊 SUMMARY")
    print("─"*60)
    harmful_count = sum(1 for r in all_results if r["is_harmful"])
    safe_count    = len(all_results) - harmful_count

    print(f"  Total texts analyzed : {len(all_results)}")
    print(f"  Harmful detected     : {harmful_count}")
    print(f"  Safe content         : {safe_count}")

    severity_counts = {}
    for r in all_results:
        sev = r.get("severity", "None")
        severity_counts[sev] = severity_counts.get(sev, 0) + 1
    print(f"  By severity          : {severity_counts}")
    print("─"*60)

    # ── Save results to JSON ─────────────────────────────────
    save_results(all_results, "rule_based_results.json")

    return all_results


# ════════════════════════════════════════════════════════════
#  DEMO 2: AI-BASED DETECTOR
# ════════════════════════════════════════════════════════════
def demo_ai_based():
    """
    Demonstrates the AI-Based Detector using HuggingFace.
    Requires: pip install transformers torch
    """
    print("\n" + "╔" + "═"*58 + "╗")
    print("║  DEMO 2: AI-BASED DETECTOR                             ║")
    print("║  Method: Transformer Model (HuggingFace)               ║")
    print("╚" + "═"*58 + "╝")

    print("\n⚠️  NOTE: First run downloads ~500MB model from internet.")
    print("   Subsequent runs are much faster (model is cached).\n")

    try:
        # ── Create AI detector instance ──────────────────────
        detector = AIBasedDetector()

        if not AIBasedDetector._model_loaded:
            print("⚠️  AI Model could not be loaded. Skipping AI demo.")
            return []

        # ── Analyze sample texts ──────────────────────────────
        all_results = []
        for i, text in enumerate(SAMPLE_TEXTS):
            print(f"  Analyzing text {i+1}/{len(SAMPLE_TEXTS)}...", end="\r")
            result = detector.analyze(text)
            print_result(result, index=i)
            all_results.append(result)

        # ── Save results ──────────────────────────────────────
        save_results(all_results, "ai_based_results.json")

        return all_results

    except Exception as e:
        print(f"\n❌ AI Demo error: {e}")
        print("   Make sure you ran: pip install transformers torch")
        return []


# ════════════════════════════════════════════════════════════
#  DEMO 3: INTERACTIVE MODE
# ════════════════════════════════════════════════════════════
def demo_interactive():
    """
    Interactive mode: lets users type their own text and see results.
    Great for classroom demonstrations!
    """
    print("\n" + "╔" + "═"*58 + "╗")
    print("║  DEMO 3: INTERACTIVE MODE                              ║")
    print("║  Type your own text and see results live!              ║")
    print("╚" + "═"*58 + "╝")

    detector = RuleBasedDetector()

    print("\n  Instructions:")
    print("  - Type any sentence and press ENTER")
    print("  - Type 'quit' or 'exit' to stop\n")
    print("─"*60)

    while True:
        try:
            user_input = input("\n  Enter text: ").strip()

            if user_input.lower() in ["quit", "exit", "q"]:
                print("\n  👋 Exiting interactive mode. Goodbye!\n")
                break

            if not user_input:
                print("  ⚠️  Please enter some text.")
                continue

            result = detector.analyze(user_input)
            print_result(result)

        except KeyboardInterrupt:
            print("\n\n  👋 Interrupted. Goodbye!\n")
            break


# ════════════════════════════════════════════════════════════
#  MAIN ENTRY POINT
# ════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("\n" + "╔" + "═"*58 + "╗")
    print("║                                                        ║")
    print("║    HATE SPEECH DETECTOR — KKR Gen AI Innovations      ║")
    print("║    https://kkrgenaiinnovations.com/                    ║")
    print("║    WhatsApp: +1 470-861-6312                           ║")
    print("║                                                        ║")
    print("╚" + "═"*58 + "╝")

    print("\nChoose which demo to run:")
    print("  [1] Rule-Based Detector (No AI, fast)")
    print("  [2] AI-Based Detector   (HuggingFace, accurate)")
    print("  [3] Interactive Mode    (Type your own text)")
    print("  [4] Run All Demos")
    print("  [q] Quit")

    choice = input("\nEnter choice (1/2/3/4/q): ").strip()

    if choice == "1":
        demo_rule_based()
    elif choice == "2":
        demo_ai_based()
    elif choice == "3":
        demo_interactive()
    elif choice == "4":
        demo_rule_based()
        demo_ai_based()
        demo_interactive()
    elif choice.lower() == "q":
        print("\n  👋 Goodbye!\n")
    else:
        print("\n  Invalid choice. Running Rule-Based demo by default...\n")
        demo_rule_based()
