# language_detect.py
from langdetect import detect, LangDetectException
from rich.console import Console

console = Console()

def detect_language(text):
    try:
        language = detect(text)
        console.print(f"[blue]Language detected:[/] {language}")
        return language
    except LangDetectException:
        console.print("[red]Could not detect language.[/]")
        return "Unknown"