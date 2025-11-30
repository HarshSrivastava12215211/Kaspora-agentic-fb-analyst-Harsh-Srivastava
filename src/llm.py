import json
import google.generativeai as genai
from dotenv import load_dotenv
import os
import re

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

MODEL_NAME = "models/gemini-2.0-flash"

def call_llm(prompt: str):
    """
    Calls Gemini and returns parsed JSON object.
    Ensures no crash if model outputs text around JSON.
    """
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(prompt)

    text = response.text.strip()
    try:
        return json.loads(text)
    except:
        pass
    match = re.search(r'\{.*\}|\[.*\]', text, re.S)
    if match:
        try:
            return json.loads(match.group(0))
        except:
            return {}

    return {}
