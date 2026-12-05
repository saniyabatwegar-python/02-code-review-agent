import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOCAL_ENV = PROJECT_ROOT / ".env"
FALLBACK_ENV = Path(r"C:\Users\saniy\l1-01-langchain-chatbot\.env")

if LOCAL_ENV.exists():
    load_dotenv(dotenv_path=LOCAL_ENV)
elif FALLBACK_ENV.exists():
    load_dotenv(dotenv_path=FALLBACK_ENV)
else:
    load_dotenv()


@dataclass(frozen=True)
class ReviewSettings:
    groq_api_key: str
    model_name: str = "openai/gpt-oss-20b"
    temperature: float = 0.2
    max_chars: int = 12000


def load_settings() -> ReviewSettings:
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        raise ValueError("Missing GROQ_API_KEY. Add it to your .env file.")

    model_name = (
        os.getenv("MODEL_NAME", "openai/gpt-oss-20b").strip()
        or "openai/gpt-oss-20b"
    )

    try:
        temperature = float(os.getenv("TEMPERATURE", "0.2"))
    except ValueError as exc:
        raise ValueError("TEMPERATURE must be a valid number.") from exc

    try:
        max_chars = int(os.getenv("MAX_CODE_CHARS", "12000"))
    except ValueError as exc:
        raise ValueError("MAX_CODE_CHARS must be a valid integer.") from exc

    return ReviewSettings(
        groq_api_key=api_key,
        model_name=model_name,
        temperature=temperature,
        max_chars=max_chars,
    )