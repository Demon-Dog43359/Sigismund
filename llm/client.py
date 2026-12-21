from dotenv import load_dotenv
import os
from google import genai


def get_client():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if api_key is None:
        raise ValueError("GEMINI_API_KEY is not set")

    return genai.Client(api_key=api_key)


def ask_llm(prompt):
    """Sends a prompt to Gemini and returns the generated response."""

    try:
        client = get_client()

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as error:
        raise RuntimeError(f"Gemini request failed: {error}")
