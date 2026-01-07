import google.generativeai as genai
import openai
from langdetect import detect

GOOGLE_API_KEY = "YOUR_KEY_HERE"
OPENAI_API_KEY = "YOUR_KEY_HERE"

class AIEngine:
    def __init__(self):
        if GOOGLE_API_KEY != "YOUR_KEY_HERE":
            genai.configure(api_key=GOOGLE_API_KEY)
        if OPENAI_API_KEY != "YOUR_KEY_HERE":
            openai.api_key = OPENAI_API_KEY

    def generate_response(self, text):
        lang = detect(text)
        prompt = f"Respond to: {text}. Keep it short."
        try:
            if GOOGLE_API_KEY != "YOUR_KEY_HERE":
                model = genai.GenerativeModel('gemini-pro')
                response = model.generate_content(prompt)
                return response.text
            elif OPENAI_API_KEY != "YOUR_KEY_HERE":
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.choices[0].message.content
            else:
                return "AI not configured."
        except Exception as e:
            return f"Error: {e}"
