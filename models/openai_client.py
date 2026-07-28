import os, dotenv
from openai import OpenAI

dotenv.load_dotenv()

openai_api = os.getenv("OPENAI_API_KEY")


client_openai = OpenAI(api_key=openai_api)
def get_openai_response(prompt: str):
    try:
        import openai
        response = client_openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=800
        )
        return response.choices[0].message.content
    except Exception as e: 
        print(f"OpenAI API Error handled: {e}")
        raise