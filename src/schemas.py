
from typing import Literal
from pydantic import BaseModel, Field


class TicketClassification(BaseModel):

    categoria: Literal[
        "Telefonia",
        "Internet",
        "Hardware",
        "Software",
        "Acesso e autenticação",
        "Outros"
    ]

    prioridade: Literal[
        "Baixa",
        "Média",
        "Alta",
        "Crítica"
    ]

    usuarios_afetados: int | None = Field(ge=1)

    resumo: str = Field(min_length=1)

    requer_atendimento_humano: bool
