# AGENTS.md — AI Research Wiki Schema

Operacyjny kontrakt dla agenta LLM utrzymującego tę wiki. Pełna metodologia badawcza: [[research-methodology]].

## Architektura

| Warstwa | Ścieżka | Zasady |
|---------|---------|--------|
| Raw sources | `raw/` | Immutable po ingest. Agent nie edytuje istniejących plików. |
| Wiki | `ai-research-wiki/` | Agent tworzy i aktualizuje. Git = historia. |
| Schema | `AGENTS.md`, `config.yaml` | Reguły workflow i konfiguracja modeli. |

Obsidian vault = folder `ai-research-wiki/`. Linki względne do vault: `[[domains/trading]]`, **bez** prefiksu `ai-research-wiki/` (inaczej Obsidian tworzy zagnieżdżony podfolder). Ścieżki plików w kodzie/agent: `ai-research-wiki/sources/...`.

## Dziedziny badawcze (`domains`)

Każda strona wiki **musi** mieć `domains: [...]` w frontmatter (min. 1 slug).

Rejestr: [[domains/index]]. Startowe dziedziny:
- `trading` — data science dla transakcji giełdowych
- `methodology` — metody przekrojowe DS/ML (agenty, pipeline'y)
- `uncategorized` — tylko tymczasowo; lint ma to wychwycić

Przy ingest: przypisz dziedziny, zaktualizuj hub(y) w `ai-research-wiki/domains/`, rozważ cross-link do `trading`.

## Nazewnictwo źródeł (`slug`)

Każdy paper dostaje **slug** — krótki opis zawartości (nie nazwisko autora). Identyfikator źródła = arXiv.

| Pole | Przykład DS-STAR | Zasada |
|------|------------------|--------|
| **slug** | `ds-star` | Akronim / skrót tematu (małe litery, myślniki) |
| **arxiv** | `2509.21825` | W frontmatter każdej strony wiki |
| **PDF** | `ds-star-arxiv-2509-21825.pdf` | `<slug>-arxiv-<id>.pdf` w `raw/` |

**Ścieżki (kanoniczne):**
```
raw/papers/ds-star/ds-star-arxiv-2509-21825.pdf
raw/papers/ds-star/extracted/
ai-research-wiki/sources/ds-star.md
ai-research-wiki/schemas/ds-star.md
```

Folder `raw/papers/<slug>/` jest immutable po dodaniu. PDF skopiuj z dowolną nazwą — po ingest rename na `<slug>-arxiv-<id>.pdf` (slug + arXiv = łatwa identyfikacja wizualna).

Gdy brak krótkiego opisu: slug = `arxiv-2509-21825`, PDF = `arxiv-2509-21825.pdf`.

### Unikalność — drugi artykuł na ten sam temat

**Slug = jeden paper, nie temat.** `ds-star` jest zajęty przez arXiv:2509.21825. Drugi artykuł o DS-STAR dostaje **inny slug**.

| Sytuacja | Przykład slug | PDF |
|----------|---------------|-----|
| Pierwszy / główny paper o DS-STAR | `ds-star` | `ds-star-arxiv-2509-21825.pdf` |
| Drugi paper (np. survey, replikacja) | `ds-star-replication-juleslscx` | `ds-star-replication-juleslscx-arxiv-2512-xxxxx.pdf` |
| Kolizja nazwy / brak dobrego skrótu | `arxiv-2512-xxxxx` | `arxiv-2512-xxxxx.pdf` |

**Temat łączysz przez wiki, nie przez slug:** oba mogą mieć `domains: [methodology]`, tag `ds-star`, linki do wspólnych stron konceptów (`concepts/ds-star-overview`). Slug rozróżnia **źródła**; koncepty grupują **wiedzę**.

Przed ingest sprawdź `ai-research-wiki/index.md` — jeśli slug istnieje, dodaj sufiks (`-survey`, `-v2`, fragment arXiv) lub użyj samego `arxiv-<id>`.

## Ingest (checklist — obowiązkowy)

Przy każdym nowym źródle:

1. Umieść raw w `raw/papers/<slug>/` (PDF, artykuł, notatki)
2. Uruchom `uv run python scripts/extract_paper.py raw/papers/<slug>/<file>.pdf`
3. Utwórz `ai-research-wiki/sources/<slug>.md` z frontmatter (`type: source`, `domains`, metadata)
4. Wydziel koncepty → `ai-research-wiki/concepts/`
5. **Schemat wdrożenia** (obowiązkowy — zawsze próbuj): `ai-research-wiki/schemas/<slug>.md`
   - Paper = **koncepcja i wskazówka**, nie plan 1:1. Cel: jak **wdrożyć we własnych zastosowaniach**.
   - Czerp z: § Methods, appendixów (algorytmy, prompty), figur — skróć formalny pseudokod do sekcji „Koncepcja z papieru", nie twórz osobnego pliku.
   - Zawsze dodaj: diagram Mermaid, szkielet kodu, checklist wdrożenia, tabela pewności (`schema_origin`, `confidence` w frontmatter).
   - Gdy brak algorytmu w papierze → zsyntetyzuj z prozy; `confidence: low` jeśli dużo inferred.
   - Sekcja `## Schemat wdrożenia` w pliku source z linkiem do `schemas/<slug>.md`
6. **Reprodukcja**: `ai-research-wiki/reproduction/<slug>.md` — co z papieru da się wykorzystać, czego brakuje (datasety, API) — audyt, nie duplikat schema
7. Zaktualizuj `ai-research-wiki/index.md` i dopisz do `ai-research-wiki/log.md`
8. Cross-linki: min. 3 linki przychodzące na każdą nową stronę konceptu
9. Zaktualizuj huby dziedzin

## Query

1. Czytaj `ai-research-wiki/index.md` → znajdź relevantne strony
2. Syntezuj odpowiedź z cytatami `[[strona]]`
3. Wartościowe odkrycia zapisz z powrotem w wiki (nowa strona lub aktualizacja)

## Lint (okresowo)

- Sprzeczności między stronami
- Strony bez `domains` lub z samym `uncategorized`
- Osierocone strony (brak linków przychodzących)
- Koncepty wspomniane bez własnej strony
- Stare twierdzenia superseded przez nowsze źródła

## Konwencje wiki

```yaml
type: source | concept | schema | reproduction | domain
domains: [methodology]   # wymagane
tags: []                 # opcjonalne, uzupełniają domains
```

Język: polskie podsumowania, angielskie terminy techniczne.

## Modele LLM

Konfiguracja: `config.yaml` + `.env` (sekrety).

| Routing | Przykład | Env |
|---------|----------|-----|
| Ollama lokalnie | `ollama/qwen3:8b` | `OLLAMA_HOST` |
| OpenAI-compatible | `google/gemma-3-27b-it` | `OPENAI_API_KEY`, `OPENAI_BASE_URL` |

Override: `LLM_MODEL=...` lub argument w skryptach.

Smoke-test: `uv run python scripts/llm_chat.py "ping"`

Przy skryptach assist: loguj model w `ai-research-wiki/log.md`.

Nie commituj `.env`.

## Czego nie robić

- Nie modyfikuj `raw/` (poza dodaniem nowego źródła)
- Nie buduj multi-agent pipeline bez wyraźnej prośby (`experiments/`)
- Nie dodawaj embedding/RAG dopóki `index.md` wystarcza
