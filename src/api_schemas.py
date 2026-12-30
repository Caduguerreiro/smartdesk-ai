
from pydantic import BaseModel, Field, ConfigDict
from uuid import UUID
from datetime import datetime



class ChatRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    message: str = Field(
        min_length=1,
        max_length=5000,
        description="Mensagem enviada ao agente"
    )

    thread_id: UUID | None = Field(
        default=None,
        description="Identificador da conversa"
    )

    authorize_ticket_creation: bool = Field(
        default=False,
        description="Autoriza a abertura de chamado nesta requisição"
    )



class ChatResponse(BaseModel):

    thread_id: UUID
    resposta: str
    ferramentas_executadas: list[str]


class ClassificationRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    message: str = Field(
        min_length=1,
        max_length=5000
    )


class RagRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    question: str = Field(
        min_length=1,
        max_length=5000
    )


class RagResponse(BaseModel):

    resposta: str
    fontes_recuperadas: list[str]


class TicketResponse(BaseModel):

    id: int
    descricao: str
    categoria: str
    prioridade: str
    usuarios_afetados: int | None
    resumo: str
    requer_atendimento_humano: bool
    status: str
    criado_em: datetime
