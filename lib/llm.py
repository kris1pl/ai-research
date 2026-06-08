"""Minimal LLM provider: OpenAI-compatible API or local Ollama."""

from __future__ import annotations

import os
from pathlib import Path

import ollama
import openai
import yaml
from dotenv import load_dotenv

_ROOT = Path(__file__).resolve().parent.parent
_CONFIG_PATH = _ROOT / "config.yaml"

load_dotenv(_ROOT / ".env")


def _load_config() -> dict:
    if _CONFIG_PATH.exists():
        with open(_CONFIG_PATH) as f:
            return yaml.safe_load(f) or {}
    return {}


def default_model() -> str:
    env = os.getenv("LLM_MODEL") or os.getenv("MODEL_NAME")
    if env:
        return env.strip()
    cfg = _load_config()
    return cfg.get("llm", {}).get("default_model", "ollama/qwen3:8b")


def complete(prompt: str, model: str | None = None) -> str:
    model = model or default_model()
    if model.startswith("ollama/"):
        return _ollama_complete(prompt, model.removeprefix("ollama/"))
    return _openai_complete(prompt, model)


_PLACEHOLDER_KEYS = frozenset({"", "your-api-key", "changeme"})


def _openai_credentials() -> tuple[str, str]:
    openai_key = os.getenv("OPENAI_API_KEY", "").strip()
    nvidia_key = os.getenv("NVIDIA_API_KEY", "").strip()

    if nvidia_key and openai_key in _PLACEHOLDER_KEYS:
        base_url = os.getenv("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")
        return nvidia_key, base_url

    api_key = openai_key or nvidia_key
    if not api_key or api_key in _PLACEHOLDER_KEYS:
        raise ValueError("Missing OPENAI_API_KEY or NVIDIA_API_KEY for remote model")
    base_url = (
        os.getenv("OPENAI_BASE_URL")
        or os.getenv("NVIDIA_BASE_URL")
        or "https://api.openai.com/v1"
    )
    return api_key, base_url


def _openai_complete(prompt: str, model: str) -> str:
    api_key, base_url = _openai_credentials()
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
