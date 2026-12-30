import os

from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

EMBEDDING_MODEL = os.getenv(
    "GEMINI_EMBEDDING_MODEL",
    "gemini-embedding-001"
)


def generate_embedding(
    text: str,
    task_type: str = "RETRIEVAL_DOCUMENT"
) -> list[float]:

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=768
        )
    )

    return response.embeddings[0].values


if __name__ == "__main__":

    text = "Não consigo realizar chamadas telefônicas."

    embedding = generate_embedding(text)

    print(f"Modelo: {EMBEDDING_MODEL}")
    print(f"Texto original: {text}")
    print(f"Dimensões do vetor: {len(embedding)}")
    print(f"Primeiros 10 valores: {embedding[:10]}")
