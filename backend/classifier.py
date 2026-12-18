
import os
from dotenv import load_dotenv
from google import genai
from prompt_manager import load_prompt

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=api_key)


def classify_email(email_text, prompt_version):

    # Load selected prompt
    prompt_data = load_prompt(prompt_version)

    system_prompt = prompt_data["system_prompt"]

    # Send email to Gemini
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=f"{system_prompt}\n\nCustomer Email:\n{email_text}"
    )

    # Get predicted category
    predicted_category = response.text.strip()

    return predicted_category
