
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: Gemini API key not found!")
else:
    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents="Reply with: Gemini connection successful!"
        )

        print("Gemini connection successful!")
        print("AI Response:", response.text)

    except Exception as e:
        print("Gemini connection failed!")
        print("Error:", e)
