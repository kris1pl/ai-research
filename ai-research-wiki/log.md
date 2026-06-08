---
type: meta
domains: []
---

# Log

Chronologiczny zapis operacji na wiki.

## [2026-06-07] bootstrap | Inicjalizacja repo

- Utworzono strukturę raw/ + ai-research-wiki/ + lib/llm.py + scripts/
- Skonfigurowano Obsidian vault
- AGENTS.md, research-methodology (szkic), domains (trading, methodology)

## [2026-06-07] ingest | DS-STAR

- PDF: [ds-star-arxiv-2509-21825.pdf](../raw/papers/ds-star/ds-star-arxiv-2509-21825.pdf)
- Extract: `uv run python scripts/extract_paper.py`
- Wiki: source + 7 concepts + 2 algorithms + reproduction
- Model assist: brak (ingest manualny przez agenta)

## [2026-06-07] rename | wiki → ai-research-wiki

- Folder `wiki/` przemianowany na `ai-research-wiki/` (unikalna nazwa w Obsidian)
- Zaktualizowano linki i ścieżki w AGENTS.md, README, stronach wiki

## [2026-06-07] fix | linki Obsidian

- Usunięto przypadkowy podfolder `ai-research-wiki/ai-research-wiki/` (pusty stub z błędnych linków)
- Wikilinki bez prefiksu vault: `[[sources/...]]` zamiast `[[ai-research-wiki/sources/...]]`

## [2026-06-07] rename | PDF `<slug>-arxiv-<id>.pdf`

- `arxiv-2509-21825.pdf` → `ds-star-arxiv-2509-21825.pdf`

## [2026-06-07] rename | slug ds-star + arxiv PDF

- `nam2025-ds-star` → `ds-star` (opis treści, nie autor)
- PDF: `ds-star-arxiv-2509-21825.pdf`

## [2026-06-07] simplify | algorithms → schemas

- Usunięto folder `algorithms/` — jeden plik `schemas/<slug>.md` (wdrożenie, nie kopia papieru)
- Konwencja slug: opis treści (`ds-star`), PDF jako `arxiv-<id>.pdf`

## [2026-06-07] schema | Schemat wdrożenia przy ingest

- Nowy typ strony: `schemas/<slug>.md` — diagram + szkielet kodu + checklist (zawsze przy ingest)
- DS-STAR: [[schemas/ds-star]] — Mermaid, Python skeleton, confidence: high
- Zaktualizowano AGENTS.md, research-methodology, karpathy-guidelines

## [2026-06-07] runtime | DS-STAR MVP

- `experiments/ds-star/` — pipeline core (Analyzer → Planner → Coder → Verifier → Router → Finalizer)
- LLM: NVIDIA NIM (`deepseek-ai/deepseek-v4-flash`) via `lib/llm.py` + `python-dotenv`
- Test akceptacyjny: `sales.csv` + „total sales per department” → run `20260607T221317Z`
