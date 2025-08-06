from typing import AsyncGenerator

from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.status import HTTP_401_UNAUTHORIZED

from src.core.settings import settings
from src.repositories.session import pg_accessor

api_key_header = APIKeyHeader(name=settings.API_KEY_HEADER, auto_error=False)


async def get_conn_db() -> AsyncGenerator[AsyncSession, None]:
    async with await pg_accessor.get_connection() as conn:
        yield conn


async def check_api_key(key_header: str = Security(api_key_header)):
    if key_header == settings.API_KEY_VALUE:
        return key_header
    else:
        raise HTTPException(
            status_code=HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API Key"
        )
