from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_HOST: str
    APP_PORT: int
    PROJECT_NAME: str
    PROJECT_VERSION: str
    API_KEY_VALUE: str
    API_KEY_HEADER: str

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_TIMEOUT_CONNECT: int

    @property
    def api_prefix(self) -> str:
        return f"{settings.PROJECT_NAME}/api/{settings.PROJECT_VERSION}"


    class Config:
        env_file = ".env"


settings = Settings()

