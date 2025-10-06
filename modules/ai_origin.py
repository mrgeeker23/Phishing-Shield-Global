import subprocess

def analyze_ai_origin(text):
    try:
        prompt = f"Is this message AI-generated and is it potentially a scam or phishing attempt? Explain:\n{text}"

        result = subprocess.run(
            ["ollama", "run", "mistral", prompt],
            capture_output=True,
            text=True,
            timeout=60  # Increased timeout to handle longer response time
        )

        response = result.stdout.strip()

        if not response:
            return ["⚠️ No response from AI model."]

        return response.split("\n")

    except subprocess.TimeoutExpired:
        return ["⏱️ Ollama took too long to respond."]
    
    except Exception as e:
        return [f"❌ AI-Origin module error: {str(e)}"]