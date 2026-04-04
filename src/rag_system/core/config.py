"""Typed application configuration loaded from environment variables / .env."""

from functools import lru_cache
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central config object.

    All values are read from environment variables (case-insensitive).
    Falls back to a .env file in the working directory when a variable is absent.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",  # silently drop unknown env vars
    )

    # ── LLM Providers ─────────────────────────────────────────────────────────
    openai_api_key: str = Field(default="", repr=False)
    anthropic_api_key: str = Field(default="", repr=False)
    llm_provider: Literal["openai", "anthropic"] = "openai"
    llm_model: str = "gpt-4o"

    # ── Embeddings ─────────────────────────────────────────────────────────────
    embedding_model: str = "all-MiniLM-L6-v2"

    # ── Vector Store (ChromaDB) ────────────────────────────────────────────────
    chroma_persist_dir: str = "./data/chroma"
    chroma_collection_name: str = "meridian_rag"

    # ── Retrieval ──────────────────────────────────────────────────────────────
    retrieval_top_k: int = Field(default=5, ge=1, le=100)

    # ── Document Ingestion ─────────────────────────────────────────────────────
    chunk_size: int = Field(default=512, ge=64, le=4096)
    chunk_overlap: int = Field(default=64, ge=0)

    # ── API Server ─────────────────────────────────────────────────────────────
    api_host: str = "0.0.0.0"
    api_port: int = Field(default=8000, ge=1, le=65535)

    # ── Observability ──────────────────────────────────────────────────────────
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    log_json: bool = False

    # ── Environment ────────────────────────────────────────────────────────────
    app_env: Literal["development", "staging", "production"] = "development"

    # ── Derived helpers ────────────────────────────────────────────────────────
    @property
    def is_production(self) -> bool:
        return self.app_env == "production"

    @property
    def active_api_key(self) -> str:
        """Return the API key for the currently selected LLM provider."""
        return (
            self.openai_api_key
            if self.llm_provider == "openai"
            else self.anthropic_api_key
        )

    @field_validator("chunk_overlap")
    @classmethod
    def overlap_less_than_chunk(cls, v: int, info: object) -> int:
        """Ensure chunk_overlap < chunk_size to avoid infinite chunking loops."""
        data = getattr(info, "data", {})
        chunk_size = data.get("chunk_size", 512)
        if v >= chunk_size:
            raise ValueError(
                f"chunk_overlap ({v}) must be less than chunk_size ({chunk_size})"
            )
        return v


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached singleton Settings instance.

    Using lru_cache means the .env file is read exactly once per process —
    subsequent calls return the same object without disk I/O.
    """
    return Settings()
