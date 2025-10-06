 PhishShield Global (Lightweight Offline Phishing & Scam Detector)
 
PhishShield Global is a lightweight, AI-powered text analyzer that detects phishing attempts, scams, suspicious messages, and AI-generated content. Built for individuals, creators, students, and everyday users, it works 100% offline and respects your privacy. Detects threats in emails, DMs, SMS, or any copied text — in real-time, across multiple languages.

Designed with clarity, simplicity, and Windows XP-style nostalgia in mind.

📌 Features
✅ Offline & Private — no data leaves your machine

🌍 Multilingual Support — English, Hindi, Arabic, Chinese, Korean, Japanese, German, French, Russian

🧠 AI-based tone & origin analysis — built with Ollama + Mistral

🔍 Pattern Detection — scans for links, email addresses, passwords, phone numbers, credit card info, scam terms, and more

🔎 Social Media Scam Heuristics — detects scams common on Instagram, Discord, WhatsApp, etc.

📊 CSV Logging — all scans auto-logged with timestamp, risk score, verdict, and language

💻 Windows XP-style Tkinter GUI — simple box, “Analyze” button, and a detailed result window

🪶 Lightweight & Expandable — no API keys, minimal setup

📂 Project Structure
PHISHSHIELDGLOBAL/
├── gui.py                  # Main UI Application
├── test_modules.py         # Quick test for backend modules
├── requirements.txt        # Required dependencies
├── scan_log.csv            # Auto-generated log file (created after first scan)
├── modules/
│   ├── ai_origin.py        # Checks if text is AI-generated
│   ├── pattern_score.py    # Analyzes for scam patterns
│   ├── language_detect.py  # Detects language of message
│   └── logger.py           # Saves logs to CSV
├── screenshots/            # (Optional) GUI images
└── README.md               # Project documentation

🚀 Getting Started
1. Clone the Repository
git clone https://github.com/yourusername/phishshield-global.git
cd phishshield-global
2. Install Dependencies
pip install -r requirements.txt
3. Run the Tool
python gui.py

No API keys. No setup. Just copy suspicious messages and paste — PhishShield will analyze and respond.

⚙️ How It Works
You paste a suspicious email, message, DM, or link.

The tool detects:
Language
Scam patterns (card, password, phone, fake offers, sketchy links)
AI-generated tone
It gives you a full breakdown — verdict, risk score, and explanation.
Each result is auto-logged in scan_log.csv with time, language, snippet, and outcome.

📈 Sample Log Output (CSV)
Date & Time, Verdict, Risk Score, Language, Message Snippet
2025-07-04 18:52:00, Likely Phishing, 4/5, en, "Hi! Your Netflix account has expired. Click here to renew..."

You can open this CSV in Excel anytime to review your scans.

🧠 Why PhishShield Global?
Despite enterprise tools and antivirus suites, everyday users get phished daily.

PhishShield Global is for:
People who receive shady texts or DMs on WhatsApp, Instagram, Discord
Parents who aren't tech-savvy
Students getting free Nitro scam links
Creators offered “brand deals” out of nowhere
Anyone who just wants peace of mind before clicking something

What makes this different?
🔐 100% local — No cloud, no tracking, no data leaks
🪶 Minimal — No setups, no dashboards, just run and paste
🔍 Real-world context — We analyze what people actually receive, not just enterprise spam
🌍 Multilingual — Scams come in every language; so do we
🧰 Hackable — Add your own patterns, improve the model, fork it freely

✨ Author
Made with ❤️ by Abdul Haseeb and AI - Not everyone has a firewall. But everyone deserves a shield.





