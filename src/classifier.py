
import json

from llm import generate_response
from prompts import SUPPORT_PROMPT


def classify_ticket(message: str) -> dict:
    prompt = (
        SUPPORT_PROMPT
        + "\n\nMensagem do cliente:\n"
        + json.dumps(message, ensure_ascii=False)
    )

    response = generate_response(prompt)

    return json.loads(response)


if __name__ == "__main__":
    message = input("Descreva o problema: ")

    try:
        result = classify_ticket(message)

        print("\nResultado da classificação:\n")
        print(json.dumps(result, indent=4, ensure_ascii=False))

    except json.JSONDecodeError:
        print("Erro: a IA não retornou um JSON válido.")
