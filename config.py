"""Application configuration and safe .env loading."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def load_dotenv_file(env_path: Path | None = None) -> None:
    """Load key=value pairs from a local .env file without overriding existing non-empty env vars."""
    target = env_path or (BASE_DIR / ".env")
    if not target.is_file():
        return

    parsed: dict[str, str] = {}
    for raw_line in target.read_text(encoding="utf-8-sig").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]
        if key:
            # Later non-empty lines in .env override earlier blank/placeholder lines.
            if value or key not in parsed:
                parsed[key] = value

    for key, value in parsed.items():
        if not os.environ.get(key):
            os.environ[key] = value


load_dotenv_file()


@dataclass(frozen=True)
class Settings:
    """Runtime settings loaded from environment variables."""

    gemini_api_key: str
    gemini_model: str
    host: str
    port: int
    debug: bool
    request_timeout: float


def get_settings() -> Settings:
    """Return current environment-backed settings."""
    return Settings(
        gemini_api_key=os.environ.get("GEMINI_API_KEY", "").strip(),
        gemini_model=os.environ.get("GEMINI_MODEL", "gemini-3-flash-preview").strip() or "gemini-3-flash-preview",
        host=os.environ.get("HOST", "0.0.0.0").strip() or "0.0.0.0",
        port=int(os.environ.get("PORT", "5000")),
        debug=os.environ.get("FLASK_DEBUG", "false").strip().lower() in ("1", "true", "yes"),
        request_timeout=float(os.environ.get("REQUEST_TIMEOUT", "12.0")),
    )
