from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite:///digitization.db"
    model_path: Path = Path("models")
    upload_path: Path = Path("uploads")
    output_path: Path = Path("outputs")
    max_upload_size_mb: int = 10

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()

for path in (settings.model_path, settings.upload_path, settings.output_path):
    path.mkdir(parents=True, exist_ok=True)
