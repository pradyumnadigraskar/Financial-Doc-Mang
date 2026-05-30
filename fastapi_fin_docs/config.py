from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MYSQL_URL: str = "mysql+pymysql://root:password@localhost/findocs"
    QDRANT_URL: str = "http://localhost:6333"
    GEMINI_API_KEY: str = ""
    SECRET_KEY: str = "secret"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"

settings = Settings()