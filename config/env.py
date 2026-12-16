"""Read settings from the environment, loading .env first if it exists."""
import os
from pathlib import Path


def load(path: Path) -> None:
    """Real environment variables win over the file, so hosting settings are never overridden."""
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        key, sep, value = line.partition("=")
        if sep and not key.lstrip().startswith("#"):
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))


def text(name: str, default: str = "") -> str:
    return os.environ.get(name) or default


def flag(name: str, default: bool = False) -> bool:
    return text(name, str(default)).lower() in ("1", "true", "yes", "on")


def items(name: str, default: str = "") -> list[str]:
    return [part.strip() for part in text(name, default).split(",") if part.strip()]
