from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Expert Decision Replay Platform"
    USE_SQLITE: bool = True
    DATABASE_HOST: str = ""
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str = ""
    DATABASE_USER: str = ""
    DATABASE_PASSWORD: str = ""

    SECRET_KEY: str = "local-development-secret-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    SMTP_SERVER: str = ""
    SMTP_PORT: int = 587
    SMTP_EMAIL: str = ""
    SMTP_PASSWORD: str = ""

    OPENROUTER_API_KEY: str = ""

    @property
    def DATABASE_URL(self):
        if self.USE_SQLITE or not all((self.DATABASE_HOST, self.DATABASE_NAME, self.DATABASE_USER)):
            return "sqlite:///./edrp.db"
        return (
            f"postgresql://{self.DATABASE_USER}:{self.DATABASE_PASSWORD}"
            f"@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}"
        )

    class Config:
        env_file = ".env"


settings = Settings()