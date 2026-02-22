from pydantic_settings import BaseSettings
import os

DATABASE_URL = os.getenv("DATABASE_URL")
class Settings(BaseSettings):
    # leaving a blank default lets pydantic construct the object so we can
    # raise a clearer runtime error below when the value is still empty.
    database_url: str = ""
    # optional key, no longer required for local embeddings
    openai_api_key: str | None = None

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# instantiate settings once (will read .env / environment variables)
settings = Settings()

# sanity check to provide clearer runtime error early
if not settings.database_url:
    raise RuntimeError(
        "DATABASE_URL is not configured.\n"
        "Please create a `.env` file or set the DATABASE_URL environment variable.\n"
        "See .env.example for a template."
    )
