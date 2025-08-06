import asyncio

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine

from src.core.settings import Settings, settings


class PGAccessor:
    __slots__ = ("engine", "config")

    def __init__(self, config: Settings):
        self.engine: AsyncEngine | None = None
        self.config = config

    async def on_connect(self):
        async with asyncio.timeout(self.config.POSTGRES_TIMEOUT_CONNECT):
            engine = create_async_engine(
                f"postgresql+asyncpg://{self.config.POSTGRES_USER}:{self.config.POSTGRES_PASSWORD}@"
                f"{self.config.POSTGRES_HOST}:{self.config.POSTGRES_PORT}/{self.config.POSTGRES_DB}",
            )
            self.engine = engine

            async with self.engine.connect() as conn:
                await conn.execute(text("SELECT 1"))

    async def on_disconnect(self):
        if self.engine:
            await self.engine.dispose()

    async def get_connection(self):
        return self.engine.connect()


pg_accessor = PGAccessor(settings)
