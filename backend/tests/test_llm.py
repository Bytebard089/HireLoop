"""The API key decides which provider and model are used."""
import pytest

from agents.llm import build_llm


def test_groq_key_uses_groq_and_a_supported_default_model(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "gsk_test")
    monkeypatch.delenv("GROQ_MODEL", raising=False)
    llm = build_llm(temperature=0)
    assert "api.groq.com" in llm.openai_api_base
    assert llm.model_name == "openai/gpt-oss-20b"


def test_openai_key_uses_gpt_4o_mini(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
    assert build_llm(temperature=0).model_name == "gpt-4o-mini"


def test_missing_key_is_reported(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        build_llm(temperature=0)
