from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    app_name: str = Field(default="TaskTrackerAPI")
    secret_key: str = Field(default="dev-secret-change")
    jwt_algorithm: str = Field(default="HS256")
    access_token_ttl_minutes: int = Field(default=60)
    database_url: str = Field(default="sqlite:///./app.db")

    class Config:
        env_file = ".env"


settings = Settings()
