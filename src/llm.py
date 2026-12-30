import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not api_key:
    raise ValueError("Chave de API não encontrada.")

client = genai.Client(api_key=api_key)


def generate_response(
    prompt: str,
    schema: type[BaseModel] | None = None
) -> str:

    config = None

    if schema is not None:
        config = types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=schema
        )

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=config
    )

    return response.text or ""


if __name__ == "__main__":
    prompt = "Explique brevemente o que é um agente de IA."
    print(generate_response(prompt))
