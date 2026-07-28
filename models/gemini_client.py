
from google import genai
import os, dotenv

dotenv.load_dotenv()
google_api = os.getenv("GEMINI_API_KEY")
client_google = genai.Client(api_key=google_api)


def get_gemini_response(prompt: str):
    
    try:
        response = client_google.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={"temperature": 0.7, "max_output_tokens": 800}
        )
        return response.text
    except Exception as e:
        print(f"Google Gemini API Error handled: {e}")
        raise