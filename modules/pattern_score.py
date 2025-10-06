# modules/pattern_score.py
import re
from rich.console import Console

console = Console()

def get_pattern_score(text):
    patterns = {
        "🔗 Link": r"https?://\S+",
        "📧 Email": r"\b[\w.-]+?@\w+?\.\w{2,4}\b",
        "📞 Phone": r"\b(?:\+?\d{1,3})?[-.\s]?\d{3,5}[-.\s]?\d{4,6}\b",
        "💳 Card": r"\b(?:\d[ -]*?){13,16}\b",
        "🔐 Password Keywords": r"\b(password|verify|reset|login|otp|code|pin|bank|credentials|account|user)\b",
        "🟣 Discord Nitro Scam": r"(nitro|discordgift|freediscord|nitrogiveaway|airdrop)",
        "🟠 Instagram/Follower Scam": r"(followers|handbag|dm to claim|boost reach|buy followers|promotion)",
        "🟢 WhatsApp Scam Texts": r"(crypto|bitcoin|daughter|send this|bank details|job offer|child alone|link below|urgent)",
        "🌍 Arabic/Korean Traps": r"(بيتكوين|송금|支付宝|微信|حسابك|خطر|경고|지금|클릭|무료|مجانًا|바로가기|ادخل|انقر)",
    }

    matches = []
    score = 0

    for label, pattern in patterns.items():
        found = re.findall(pattern, text, re.IGNORECASE)
        if found:
            matches.append(f"{label}: {len(found)} match(es)")
            score += 1
            console.print(f"[yellow]Detected {label}:[/] {found}")

    score = min(score, 5)
    return "\n".join(matches) if matches else "No suspicious patterns found.", score