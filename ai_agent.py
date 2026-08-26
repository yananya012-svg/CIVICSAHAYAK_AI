import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")


def get_client():

    if not api_key:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    client = genai.Client(
        api_key=api_key
    )

    return client


if __name__ == "__main__":

    client = get_client()

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents="Say: CivicSahayak AI connection successful!"
    )

    print(response.text)