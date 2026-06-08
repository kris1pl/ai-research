# DS-STAR runtime (MVP)

Implementacja core DS-STAR (Alg. 1) — well-defined query, pętla Plan → Coder → Verify → Route.

## Wymagania

- Python 3.11+, `uv`
- `.env` w root repo z kluczem NVIDIA lub OpenAI-compatible API
- Model bez prefiksu `ollama/` (np. `deepseek-ai/deepseek-v3.1`)

## Uruchomienie

```bash
# smoke-test LLM
uv run python scripts/llm_chat.py "Reply with exactly: pong"

# pipeline DS-STAR
uv run python experiments/ds-star/cli.py \
  --query "What is the total sales per department?" \
  --data data/sales.csv
```

Artefakty: `experiments/ds-star/runs/<run_id>/` (kroki, kod, wyniki, log).

## Konfiguracja

| Plik | Zawartość |
|------|-----------|
| `experiments/ds-star/config.yaml` | timeout, max rund, debug attempts |
| `experiments/ds-star/prompts.yaml` | prompty agentów |
| `config.yaml` + `.env` | model LLM (`lib/llm.py`) |

Wiki: [[schemas/ds-star]], [[sources/ds-star]].
