"""
Thin wrapper around an LLM (Groq) used to enrich planning / final response
generation. If no GROQ_API_KEY is configured, every function degrades
gracefully to deterministic, rule-based behavior so the whole system runs
fully offline on a local machine with zero external dependencies.
"""
import json
from app.config import settings

_llm = None
if settings.USE_LLM:
    try:
        from langchain_groq import ChatGroq
        _llm = ChatGroq(model=settings.GROQ_MODEL, api_key=settings.GROQ_API_KEY, max_tokens=1024)
    except Exception:
        _llm = None


def llm_available() -> bool:
    return _llm is not None


def ask_llm(system: str, user: str) -> str | None:
    """Returns None if LLM isn't configured/available so callers can fall back."""
    if _llm is None:
        return None
    try:
        resp = _llm.invoke([("system", system), ("human", user)])
        return resp.content if hasattr(resp, "content") else str(resp)
    except Exception:
        return None


def ask_llm_json(system: str, user: str) -> dict | None:
    raw = ask_llm(system, user)
    if raw is None:
        return None
    try:
        cleaned = raw.strip().strip("`")
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
        return json.loads(cleaned)
    except Exception:
        return None
