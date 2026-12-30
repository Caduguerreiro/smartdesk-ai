import json

from langchain_core.tools import tool
from permissions import consume_ticket_creation_authorization

from classifier import classify_ticket
from rag import answer_question
from database import (
    initialize_database,
    create_ticket,
    get_ticket
)


@tool
def classify_ticket_tool(message: str) -> str:
    """
    Classifica um chamado de suporte técnico.

    Identifica categoria, prioridade, usuários afetados,
    resumo e necessidade de atendimento humano.
    """

    result = classify_ticket(message)

    return result.model_dump_json()


@tool
def search_knowledge_base_tool(question: str) -> str:
    """
    Consulta a base de conhecimento técnico.

    Recupera documentos relevantes e gera orientações
    fundamentadas utilizando o pipeline RAG.
    """

    result = answer_question(question)

    return json.dumps(
        result,
        ensure_ascii=False
    )



@tool
def create_ticket_tool(message: str) -> str:
    """
    Registra um novo chamado no banco de dados.

    Classifica automaticamente a solicitação e retorna
    o número do protocolo gerado.

    A operação exige autorização explícita da aplicação.
    """

    if not message.strip():

        return json.dumps(
            {
                "sucesso": False,
                "mensagem": "A descrição não pode estar vazia."
            },
            ensure_ascii=False
        )

    if not consume_ticket_creation_authorization():

        return json.dumps(
            {
                "sucesso": False,
                "codigo": "AUTHORIZATION_REQUIRED",
                "mensagem": (
                    "A abertura do chamado não foi autorizada "
                    "pela aplicação."
                )
            },
            ensure_ascii=False
        )

    initialize_database()

    classification = classify_ticket(message)

    ticket_id = create_ticket(
        descricao=message,
        categoria=classification.categoria,
        prioridade=classification.prioridade,
        usuarios_afetados=classification.usuarios_afetados,
        resumo=classification.resumo,
        requer_atendimento_humano=(
            classification.requer_atendimento_humano
        )
    )

    return json.dumps(
        {
            "sucesso": True,
            "protocolo": ticket_id,
            "status": "Aberto",
            "classificacao": classification.model_dump()
        },
        ensure_ascii=False
    )


@tool
def get_ticket_tool(ticket_id: int) -> str:
    """
    Consulta um chamado pelo número do protocolo.

    Retorna os dados registrados, incluindo categoria,
    prioridade, descrição, status e data de criação.
    """

    initialize_database()

    ticket = get_ticket(ticket_id)

    if ticket is None:
        return json.dumps(
            {
                "sucesso": False,
                "mensagem": "Chamado não encontrado."
            },
            ensure_ascii=False
        )

    ticket["requer_atendimento_humano"] = bool(
        ticket["requer_atendimento_humano"]
    )

    return json.dumps(
        {
            "sucesso": True,
            "chamado": ticket
        },
        ensure_ascii=False
    )


TOOLS = [
    classify_ticket_tool,
    search_knowledge_base_tool,
    create_ticket_tool,
    get_ticket_tool
]


if __name__ == "__main__":

    print("Ferramentas disponíveis no SmartDesk AI:\n")

    for item in TOOLS:

        print(f"Nome: {item.name}")
        print(f"Descrição: {item.description}")
        print(f"Parâmetros: {item.args}")
        print("-" * 50)
