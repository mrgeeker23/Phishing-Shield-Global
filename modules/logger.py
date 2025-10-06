# modules/logger.py
import csv
import os
from datetime import datetime

def save_log(verdict, risk_score, language, snippet):
    file_name = "scan_log.csv"
    headers = ["Date & Time", "Verdict", "Risk Score", "Language", "Message Snippet"]

    log_data = [
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        verdict,
        f"{risk_score}/5",
        language,
        snippet[:150].replace('\n', ' ').replace('\r', '')
    ]

    file_exists = os.path.exists(file_name)

    try:
        with open(file_name, mode="a", newline='', encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(headers)
            writer.writerow(log_data)
    except Exception as e:
        print(f"[Logger Error] Failed to save log: {e}")