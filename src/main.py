from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from src.core.settings import settings
from src.api.v1 import organizations
from src.repositories.session import pg_accessor


@asynccontextmanager
async def lifespan(app: FastAPI):
    await pg_accessor.on_connect()
    yield
    await pg_accessor.on_disconnect()


def main() -> FastAPI:
    app = FastAPI(
        title="BizLocator API",
        version="1.0.0",
        lifespan=lifespan,
        docs_url=f"/{settings.api_prefix}/docs",
        redoc_url=f"/{settings.api_prefix}/redoc",
        openapi_url=f"/{settings.api_prefix}/openapi.json"
    )

    app.include_router(
        organizations.router,
        prefix=f"/{settings.api_prefix}/organizations",
    )
    return app


if __name__ == "__main__":
    uvicorn.run(main(), host=settings.APP_HOST, port=settings.APP_PORT)
