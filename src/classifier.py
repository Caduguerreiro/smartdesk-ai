import json

from pydantic import ValidationError
from google.genai.errors import APIError

from llm import generate_response
from prompts import SUPPORT_PROMPT
from schemas import TicketClassification


def classify_ticket(message: str) -> TicketClassification:

    prompt = (
        SUPPORT_PROMPT
        + "\n\nMensagem do cliente:\n"
        + json.dumps(message, ensure_ascii=False)
    )

    response = generate_response(
        prompt,
        schema=TicketClassification
    )

    return TicketClassification.model_validate_json(response)


if __name__ == "__main__":
    message = input("Descreva o problema: ")

    try:
        result = classify_ticket(message)

        print("\nResultado da classificação:\n")
        print(result.model_dump_json(indent=4))

    except ValidationError:
        print("Erro: dados retornados pela IA são inválidos.")

    except APIError as error:
        print(f"Erro na comunicação com a API: {error.code}")
