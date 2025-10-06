from modules.ai_origin import check_ai_generated

sample_text = """
Hi, I'm from Binance customer service. Your account is restricted. 
Please click the link below to verify your identity: http://verify-binance-help-center.com
"""

result = check_ai_generated(sample_text)

print("🧠 AI-Origin Module Result:")
print(result)
