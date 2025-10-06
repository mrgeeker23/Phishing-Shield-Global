import pyperclip
from modules.language_detect import detect_language
from modules.pattern_score import analyze_patterns
from modules.link_analyzer import extract_links, check_link_mismatch
from utils.preprocessing import clean_text
import csv
import datetime

# Read from clipboard
raw_text = pyperclip.paste()
cleaned_text = clean_text(raw_text)

# Run language detection
language = detect_language(cleaned_text)

# Analyze phishing-related patterns
pattern_result = analyze_patterns(cleaned_text)

# Check for suspicious links
links = extract_links(cleaned_text)
link_flags = [check_link_mismatch(link) for link in links]
link_suspicious = any(link_flags)

# Final phishing verdict based on score
final_score = pattern_result["score"]
if link_suspicious:
    final_score += 2  # Boost score for bad links

verdict = "⚠️ Phishing" if final_score >= 5 else "✅ Safe"
confidence = min(round((final_score / 8) * 100, 2), 99.99)

# Output
print(f"\n--- PhishShield Global Verdict ---")
print(f"Verdict: {verdict}")
print(f"Confidence: {confidence}%")
print(f"Detected Language: {language}")
print(f"Triggers: {', '.join(pattern_result['triggers'])}")
if links:
    print(f"Links Found: {', '.join(links)}")
print("\n")

# Log to CSV
timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open("phishing_log.csv", mode="a", newline='', encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([timestamp, verdict, confidence, language, "; ".join(pattern_result["triggers"]), raw_text[:100]])