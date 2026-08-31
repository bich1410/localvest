from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "LocalVest"
    database_url: str = "sqlite:///./localvest.db"
    debug: bool = True

    class Config:
        env_file = ".env"

settings = Settings()