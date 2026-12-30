
import logging
import uuid

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Path, Depends
from security import verify_api_key
from langgraph.errors import GraphRecursionError

from agent import run_agent
from classifier import classify_ticket
from rag import answer_question

from database import (
    initialize_database,
    list_tickets,
    get_ticket
)

from schemas import TicketClassification

from api_schemas import (
    ChatRequest,
    ChatResponse,
    ClassificationRequest,
    RagRequest,
    RagResponse,
    TicketResponse
)


logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    initialize_database()

    yield


app = FastAPI(
    title="SmartDesk AI API",
    description=(
        "API de atendimento inteligente utilizando "
        "IA generativa, RAG e agentes ReAct."
    ),
    version="1.0.0",
    lifespan=lifespan
)


# ENDPOINTS DO SISTEMA

@app.get("/", tags=["Sistema"])
def root():

    return {
        "nome": "SmartDesk AI",
        "versao": "1.0.0",
        "descricao": "API de suporte técnico inteligente",
        "documentacao": "/docs"
    }


@app.get("/health", tags=["Sistema"])
def health_check():

    return {
        "status": "online",
        "servico": "SmartDesk AI"
    }


# ENDPOINT DO AGENTE

@app.post(
    "/chat",
    response_model=ChatResponse,
    tags=["Agente"],
    dependencies=[Depends(verify_api_key)]
)
def chat(request: ChatRequest):

    thread_id = str(
        request.thread_id or uuid.uuid4()
    )

    try:

        return run_agent(
    message=request.message,
    thread_id=thread_id,
    authorize_ticket_creation=(
        request.authorize_ticket_creation
    )
)

    except GraphRecursionError:

        raise HTTPException(
            status_code=503,
            detail="O agente atingiu o limite de execução."
        )

    except Exception:

        logger.exception("Erro na execução do agente")

        raise HTTPException(
            status_code=500,
            detail="Não foi possível processar a solicitação."
        )


# ENDPOINT DE CLASSIFICAÇÃO

@app.post(
    "/classify",
    response_model=TicketClassification,
    tags=["Classificação"],
    dependencies=[Depends(verify_api_key)]
)
def classify(request: ClassificationRequest):

    try:

        return classify_ticket(request.message)

    except Exception:

        logger.exception("Erro na classificação do chamado")

        raise HTTPException(
            status_code=500,
            detail="Não foi possível classificar o chamado."
        )


# ENDPOINT DO RAG

@app.post(
    "/rag",
    response_model=RagResponse,
    tags=["Base de Conhecimento"],
    dependencies=[Depends(verify_api_key)]
)
def rag(request: RagRequest):

    try:

        return answer_question(request.question)

    except Exception:

        logger.exception("Erro na consulta à base de conhecimento")

        raise HTTPException(
            status_code=500,
            detail="Não foi possível consultar a base de conhecimento."
        )


# ENDPOINTS DE CHAMADOS

@app.get(
    "/tickets",
    response_model=list[TicketResponse],
    tags=["Chamados"],
    dependencies=[Depends(verify_api_key)]
)
def tickets():

    try:

        return list_tickets()

    except Exception:

        logger.exception("Erro na listagem dos chamados")

        raise HTTPException(
            status_code=500,
            detail="Não foi possível listar os chamados."
        )


@app.get(
    "/tickets/{ticket_id}",
    response_model=TicketResponse,
    tags=["Chamados"],
    dependencies=[Depends(verify_api_key)]
)
def ticket_by_id(
    ticket_id: int = Path(gt=0)
):

    try:

        ticket = get_ticket(ticket_id)

    except Exception:

        logger.exception("Erro na consulta do chamado")

        raise HTTPException(
            status_code=500,
            detail="Não foi possível consultar o chamado."
        )

    if ticket is None:

        raise HTTPException(
            status_code=404,
            detail="Chamado não encontrado."
        )

    return ticket
