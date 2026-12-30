import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not api_key:
    raise ValueError("Chave de API não encontrada.")

client = genai.Client(api_key=api_key)


def generate_response(prompt: str) -> str:
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    return response.text or ""


if __name__ == "__main__":
    prompt = "Explique brevemente o que é um agente de IA."
    print(generate_response(prompt))
