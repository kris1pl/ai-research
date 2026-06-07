---
type: source
slug: ds-star
domains: [methodology]
arxiv: "2509.21825"
title: "DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries"
authors: [Jaehyun Nam, Jinsung Yoon, Jiefeng Chen, Raj Sinha, Jinwoo Shin, Tomas Pfister]
ingested: 2026-06-07
tags: [data-science-agent, multi-agent, llm, google-research]
---

# DS-STAR

**Artykuł:** [arXiv:2509.21825](https://arxiv.org/abs/2509.21825) | **PDF:** [ds-star-arxiv-2509-21825.pdf](../../raw/papers/ds-star/ds-star-arxiv-2509-21825.pdf)

## Abstract

DS-STAR to wyspecjalizowany agent data science od Google Cloud / KAIST. Wyróżnia się dwoma zdolnościami: (1) przetwarzanie danych w heterogenicznych formatach (CSV, JSON, tekst, markdown, xlsx) oraz (2) generowanie kompleksowych raportów badawczych dla otwartych zapytań (DS-STAR+), nie tylko odpowiedzi na pytania faktograficzne.

## Kluczowe wnioski

- **Multi-agent pipeline**: Analyzer → Planner → Coder → Verifier → Router w pętli refinement
- **Weryfikacja LLM-judge**: ocena wystarczalności planu na podstawie kodu i wyniku wykonania, nie tylko sukcesu exec
- **Sekwencyjne planowanie**: jeden krok planu na raz, nie pełny plan upfront
- **DS-STAR+**: dekompozycja open-ended query → sub-pytania → DS-STAR → Writer → iteracyjny refinement raportu
- **SOTA** na DABStep, DABStep-Research, KramaBench, DA-Code

## Benchmarki

| Benchmark | Wynik DS-STAR vs best baseline |
|-----------|-------------------------------|
| DABStep | 45.2% vs 41.0% |
| KramaBench | 44.7% vs 39.8% |
| DA-Code | 38.5% vs 37.0% |
| DABStep-Research | Raporty preferowane w >88% przypadków vs DeepAnalyze |

## Ograniczenia

- Wymaga proprietary LLM (Gemini) w eksperymentach autorskich
- Brak oficjalnego kodu open-source od Google
- DS-STAR+ bardziej złożony; community implementacje często pokrywają tylko core DS-STAR

## Schemat wdrożenia

Paper jako wskazówka — plan implementacji we własnych zastosowaniach: [[schemas/ds-star]].

Zawiera: koncepcję z Appendix C (skrót), diagram architektury, szkielet Python, checklist. Pewność: **wysoka**.

Audyt zasobów: [[reproduction/ds-star]].

## Zastosowanie w [[domains/trading]]

- Analiza wieloplikowych danych rynkowych (OHLCV + news + fundamentalne w różnych formatach)
- Eksploracyjne raporty: „przeanalizuj sektor X pod kątem Y" zamiast jednej liczby
- Agent może generować i weryfikować kod Python do backtestu/wranglingu

## Powiązane strony

- [[concepts/ds-star-overview]]
- [[schemas/ds-star]]
- [[reproduction/ds-star]]

## Raw

- Tekst: [raw/papers/ds-star/extracted/full.md](../../raw/papers/ds-star/extracted/full.md)
- Algorytmy: [appendix-c.md](../../raw/papers/ds-star/extracted/appendix-c.md)
- Prompty: [appendix-l.md](../../raw/papers/ds-star/extracted/appendix-l.md), [appendix-m.md](../../raw/papers/ds-star/extracted/appendix-m.md)
