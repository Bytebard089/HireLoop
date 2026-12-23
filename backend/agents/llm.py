import os

from langchain_openai import ChatOpenAI

GROQ_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_GROQ_MODEL = "openai/gpt-oss-20b"


def build_llm(temperature: float) -> ChatOpenAI:
    """Use Groq for gsk_ keys (OpenAI-compatible API), otherwise OpenAI."""
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing. Set it in your environment or .env file.")

    if api_key.startswith("gsk_"):
        return ChatOpenAI(
            model=os.getenv("GROQ_MODEL", DEFAULT_GROQ_MODEL),
            temperature=temperature,
            openai_api_key=api_key,
            openai_api_base=GROQ_BASE_URL,
        )
    return ChatOpenAI(model="gpt-4o-mini", temperature=temperature, openai_api_key=api_key)
