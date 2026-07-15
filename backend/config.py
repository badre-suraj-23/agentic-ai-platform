from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Application 
    APP_NAME: str
    APP_VERSION: str
    DEBUG: bool

    # API keys
    OPENAI_API_KEY: str = ""
    GEMINI_API_KEY: str 

    # DAtabase
    DATABASE_URL: str = ""

    # JWT
    SECRET_KEY: str = ""
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int =30

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = Settings()
