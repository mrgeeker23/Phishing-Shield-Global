# test_modules.py
from modules.language_detect import detect_language
from modules.pattern_score import get_pattern_score
from modules.ai_origin import analyze_ai_origin

test_text = """Hi! Your Netflix account has expired. Please click the link to renew: http://netfix.billing-update.biz"""

lang = detect_language(test_text)
pattern_report, score = get_pattern_score(test_text)
ai = analyze_ai_origin(test_text)

print("\n== Final Report ==")
print(f"Language: {lang}")
print(f"Pattern Score: {score}/5")
print(f"Patterns:\n{pattern_report}")
print(f"AI-Origin:\n{ai}")