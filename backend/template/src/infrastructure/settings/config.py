"""src/infrastructure/settings/config.py — Centralización de variables de entorno."""

from __future__ import annotations

from functools import lru_cache

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Solo estos entornos aceptan claves ausentes o de ejemplo; cualquier otro valor se trata como producción.
ENTORNOS_LOCALES = frozenset({"development", "test"})
CLAVES_OBLIGATORIAS = ("SECRET_KEY",)
MARCA_DE_EJEMPLO = "change-this"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
        hide_input_in_errors=True,
    )

    # Entorno
    ENVIRONMENT: str = Field(default="production")
    DEBUG: bool = Field(default=False)
    LOG_LEVEL: str = Field(default="INFO")

    # API
    PROJECT_NAME: str = Field(default="backend-api")
    VERSION: str = Field(default="1.0.0")
    API_V1_PREFIX: str = Field(default="/api/v1")
    ALLOWED_HOSTS: list[str] = Field(default_factory=lambda: ["*"])

    # Seguridad
    SECRET_KEY: str = Field(default="")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60)

    # Base de Datos
    DATABASE_URL: str = Field(default="sqlite+aiosqlite:///./app.db")

    @model_validator(mode="after")
    def exigir_claves_reales(self) -> Settings:
        """Fuera de desarrollo y pruebas, no arranca con claves ausentes o de ejemplo."""
        if self.ENVIRONMENT in ENTORNOS_LOCALES:
            return self
        invalidas = [
            nombre
            for nombre in CLAVES_OBLIGATORIAS
            if not str(getattr(self, nombre)).strip()
            or MARCA_DE_EJEMPLO in str(getattr(self, nombre))
        ]
        if invalidas:
            raise ValueError(
                f"Falta un valor real para {', '.join(invalidas)} (ENVIRONMENT={self.ENVIRONMENT}). "
                "En desarrollo, copiá .env.example a .env."
            )
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
