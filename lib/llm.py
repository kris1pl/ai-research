"""Minimal LLM provider: OpenAI-compatible API or local Ollama."""

from __future__ import annotations

import os
from pathlib import Path

import ollama
import openai
import yaml

_CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.yaml"


def _load_config() -> dict:
    if _CONFIG_PATH.exists():
        with open(_CONFIG_PATH) as f:
            return yaml.safe_load(f) or {}
    return {}


def default_model() -> str:
    env = os.getenv("LLM_MODEL")
    if env:
        return env
    cfg = _load_config()
    return cfg.get("llm", {}).get("default_model", "ollama/qwen3:8b")


def complete(prompt: str, model: str | None = None) -> str:
    model = model or default_model()
    if model.startswith("ollama/"):
        return _ollama_complete(prompt, model.removeprefix("ollama/"))
    return _openai_complete(prompt, model)


def _openai_complete(prompt: str, model: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Missing OPENAI_API_KEY for remote model")
    base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    client = openai.OpenAI(api_key=api_key, base_url=base_url)
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content or ""


def _ollama_complete(prompt: str, model: str) -> str:
    client = ollama.Client(host=os.getenv("OLLAMA_HOST", "http://localhost:11434"))
    response = client.chat(model=model, messages=[{"role": "user", "content": prompt}])
    return response.message.content or ""
