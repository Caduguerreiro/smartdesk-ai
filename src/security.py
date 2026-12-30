import os
import secrets

from dotenv import load_dotenv
from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader


load_dotenv()

API_KEY = os.getenv("SMARTDESK_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "SMARTDESK_API_KEY não configurada."
    )


api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verify_api_key(
    api_key: str | None = Security(api_key_header)
):

    if not api_key or not secrets.compare_digest(
        api_key.encode("utf-8"),
        API_KEY.encode("utf-8")
    ):

        raise HTTPException(
            status_code=401,
            detail="Chave de acesso ausente ou inválida."
        )

    return api_key
