import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", " ", text)         # remove URLs
    text = re.sub(r"\s+", " ", text)             # remove extra spaces
    text = re.sub(r"[^\w\s@.]", "", text)        # remove special chars except @ and .
    return text.strip()