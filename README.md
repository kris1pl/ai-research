# AI Research Wiki

Osobista baza wiedzy badawczej wzorowana na [llm-wiki.md](llm-wiki.md). Obsidian = front-end, LLM agent = maintainer wiki.

## Szybki start

1. Otwórz folder `ai-research-wiki` jako vault w Obsidian (linki `[[domains/trading]]`, nie `[[ai-research-wiki/...]]`)
2. `uv sync` — instalacja zależności
3. Skopiuj `.env.example` → `.env` i ustaw klucze API
4. Przeczytaj [AGENTS.md](AGENTS.md) — reguły dla agenta

## Struktura

```
raw/          — źródła (immutable): PDF, extracted/
ai-research-wiki/  — wiki generowana przez agenta
lib/llm.py    — OpenAI-compatible + Ollama
scripts/      — extract_paper.py, llm_chat.py
```

## Ekstrakcja artykułu

```bash
uv run python scripts/extract_paper.py raw/papers/<slug>/paper.pdf
```

## Modele LLM

Edytuj `config.yaml` (model domyślny) i `.env` (sekrety).

| Preset | OPENAI_BASE_URL | Model |
|--------|-----------------|-------|
| Ollama | — | `ollama/qwen3:8b` |
| NVIDIA NIM | `https://integrate.api.nvidia.com/v1` | `google/gemma-3-27b-it` |
| DeepSeek | `https://api.deepseek.com/v1` | `deepseek-chat` |

```bash
uv run python scripts/llm_chat.py "ping"
```

## Pierwsze źródło

DS-STAR (`ds-star`): [arXiv:2509.21825](https://arxiv.org/abs/2509.21825) — `sources/ds-star.md`, PDF: `raw/papers/ds-star/ds-star-arxiv-2509-21825.pdf`.
