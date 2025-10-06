# gui.py
import tkinter as tk
from tkinter import ttk
import threading
from modules.language_detect import detect_language
from modules.pattern_score import get_pattern_score
from modules.ai_origin import analyze_ai_origin
from modules.logger import save_log
from rich.console import Console

console = Console()

def analyze_text():
    input_text = text_input.get("1.0", tk.END).strip()
    if not input_text:
        return

    # Set UI state to "analyzing..."
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, "🔍 Analyzing...\n")
    output_box.config(state="disabled")

    def run():
        try:
            # Step 1: Language Detection
            lang = detect_language(input_text)
            console.print(f"[blue]Detected Language:[/] {lang}")

            # Step 2: Pattern Detection
            pattern_report, risk_score = get_pattern_score(input_text)
            console.print(f"[yellow]Pattern Risk Score:[/] {risk_score}")

            # Step 3: AI-Origin Check
            ai_report = analyze_ai_origin(input_text)
            console.print("[magenta]AI-Origin Analysis:[/]")
            for line in ai_report:
                console.print(f" - {line}")

            # Step 4: Verdict Logic
            verdict = "Scam Likely 🚨" if risk_score >= 3 else "Looks Safe ✅"

            # Step 5: Log the scan
            save_log(verdict, risk_score, lang, input_text)

            # Step 6: Update GUI output
            result = f"Language: {lang}\n\n"
            result += f"Verdict: {verdict}\n"
            result += f"Pattern Risk Score: {risk_score}/5\n\n"
            result += f"Detected Patterns:\n{pattern_report}\n\n"
            result += "AI-Origin Analysis:\n" + "\n".join(ai_report)

            def update_output():
                output_box.config(state="normal")
                output_box.delete("1.0", tk.END)
                output_box.insert(tk.END, result)
                output_box.config(state="disabled")

            output_box.after(0, update_output)

        except Exception as e:
            console.print(f"[red]Error during analysis:[/] {e}")
            output_box.after(0, lambda: output_box.insert(tk.END, "\nError occurred."))

    threading.Thread(target=run).start()

# --- UI Setup ---
root = tk.Tk()
root.title("PhishShield Global ✉️")
root.geometry("600x500")
root.resizable(False, False)
root.configure(bg="#dbe9f4")  # Light XP-style blue

# Header
header = tk.Label(root, text="PhishShield Global", font=("Verdana", 16, "bold"),
                  bg="#1d73af", fg="white", pady=10)
header.pack(fill="x")

# Text Input
text_input = tk.Text(root, height=10, font=("Courier", 10), wrap="word", fg="gray")
text_input.insert("1.0", "Type or paste suspicious message here...")

def clear_placeholder(event):
    if text_input.get("1.0", "end-1c") == "Type or paste suspicious message here...":
        text_input.delete("1.0", tk.END)
        text_input.config(fg="black")

text_input.bind("<FocusIn>", clear_placeholder)
text_input.pack(padx=20, pady=10, fill="x")

# Analyze Button
analyze_button = ttk.Button(root, text="Analyze", command=analyze_text)
analyze_button.pack(pady=5)

# Output Box
output_box = tk.Text(root, height=15, state="disabled", bg="white", fg="black", font=("Courier", 10))
output_box.pack(padx=20, pady=10, fill="both", expand=True)

# Launch the app
root.mainloop()