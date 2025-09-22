from pydantic_settings import BaseSettings

class Setting(BaseSettings):
    DATABASE_URL: str
    DEBUG: bool = False

    class Config:
        env_file = ".env"

settings = Setting()