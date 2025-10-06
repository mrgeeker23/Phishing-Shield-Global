import re
from urllib.parse import urlparse

def extract_links(text):
    pattern = re.compile(r'https?://\S+|www\.\S+')
    return pattern.findall(text)

def check_link_mismatch(text):
    links = extract_links(text)
    flagged = []

    for link in links:
        parsed = urlparse(link)
        domain = parsed.netloc.lower()

        if any(domain.endswith(ext) for ext in [".ru", ".cn", ".kr", ".tk", ".xyz", ".top"]):
            flagged.append(link)
        elif "@" in link or "login" in link or "verify" in link:
            flagged.append(link)

    return flagged

def analyze_links(text):  # 👈 This must exist
    return check_link_mismatch(text)