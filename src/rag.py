import json

from google.genai.errors import APIError

from retriever import search_documents
from llm import generate_response
from prompts import RAG_PROMPT


def build_context(documents: list[dict]) -> str:

    context = []

    for index, document in enumerate(documents, start=1):

        context.append(
            f"Documento {index}\n"
            f"Fonte: {document['fonte']}\n"
            f"Conteúdo:\n{document['conteudo']}"
        )

    return "\n\n".join(context)


def answer_question(question: str) -> dict:

    documents = search_documents(question, top_k=3)

    context = build_context(documents)

    prompt = (
        RAG_PROMPT
        + "\n\nContexto técnico:\n"
        + context
        + "\n\nSolicitação do cliente:\n"
        + json.dumps(question, ensure_ascii=False)
    )

    answer = generate_response(prompt)

    sources = sorted({
        document["fonte"]
        for document in documents
    })

    return {
        "resposta": answer,
        "fontes_recuperadas": sources
    }


if __name__ == "__main__":

    question = input("Descreva o problema: ")

    try:

        result = answer_question(question)

        print("\nResposta do SmartDesk AI:\n")
        print(result["resposta"])

        print("\nFontes recuperadas:")

        for source in result["fontes_recuperadas"]:
            print(f"- {source}")

    except ValueError as error:
        print(f"Erro: {error}")

    except APIError as error:
        print(f"Erro na comunicação com a API: {error.code}")
