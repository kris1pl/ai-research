---
type: meta
domains: []
---

# Wiki Index

Strona główna katalogu. Aktualizuj przy każdym ingest.

## Struktura wiki

| Warstwa | Folder | Rola |
|---------|--------|------|
| Źródła | `sources/` | Streszczenie artykułu |
| Koncepty | `concepts/` | Pojęcia, komponenty, linki w grafie |
| Schematy wdrożenia | `schemas/` | Paper jako wskazówka → diagram + szkielet kodu |
| Reprodukcja | `reproduction/` | Audyt: co da się wykorzystać, czego brakuje |
| Dziedziny | `domains/` | Huby tematyczne (trading, methodology, …) |

Raw (PDF, extracted): `../raw/papers/<slug>/` — poza vaultem, immutable.

## Dziedziny

- [[domains/index]] — rejestr dziedzin
- [[domains/trading]]
- [[domains/methodology]]

## Meta

- [[research-methodology]] — szkic metodologii badawczej (faza 1)
- [[log]] — chronologiczny log operacji

## Źródła

| Slug | Strona | arXiv | Dziedzina | Data |
|------|--------|-------|-----------|------|
| `ds-star` | [[sources/ds-star]] | [2509.21825](https://arxiv.org/abs/2509.21825) | methodology | 2026-06-07 |

PDF: `raw/papers/ds-star/ds-star-arxiv-2509-21825.pdf`

## Koncepty — DS-STAR

| Strona | Opis |
|--------|------|
| [[concepts/ds-star-overview]] | Przegląd frameworka |
| [[concepts/ds-star-analyzer]] | Opis plików danych |
| [[concepts/ds-star-planner]] | Sekwencyjne planowanie |
| [[concepts/ds-star-coder]] | Generowanie kodu |
| [[concepts/ds-star-verifier]] | LLM-judge wystarczalności |
| [[concepts/ds-star-router]] | Backtrack / add step |
| [[concepts/ds-star-plus]] | Open-ended raporty |

## Schematy wdrożenia

| Slug | Strona | Pewność |
|------|--------|---------|
| `ds-star` | [[schemas/ds-star]] | high |

## Reprodukcja (audyt)

| Slug | Strona | Status |
|------|--------|--------|
| `ds-star` | [[reproduction/ds-star]] | Core wdrażalny; DS-STAR+ częściowo |
