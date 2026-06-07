---
type: reproduction
domains: [methodology]
source: "[[sources/ds-star]]"
ingested: 2026-06-07
---

# Reprodukcja — DS-STAR

Ocena możliwości odtworzenia eksperymentów z [arXiv:2509.21825](https://arxiv.org/abs/2509.21825).

Schemat wdrożenia: [[schemas/ds-star]].

## Podsumowanie

| Element | Status | Źródło |
|---------|--------|--------|
| Algorytm core (DS-STAR) | **Reprodukowalny** | Appendix C + prompty L |
| DS-STAR+ | **Częściowo** | Alg. 2 w papierze; brak w community code |
| Benchmarki (DABStep, KramaBench, DA-Code) | Wymaga zewn. datasetów | §4 + Appendix D |
| Modele (Gemini) | API proprietary | §3, eksperymenty |
| [JulesLscx/DS-Star](https://github.com/JulesLscx/DS-Star) | Szybki prototyp core | Nieoficjalny; bez DS-STAR+ |

## Co można odtworzyć dziś

### Minimalna reprodukcja (własne dane)

1. Sklonuj referencję: `git clone https://github.com/JulesLscx/DS-Star experiments/ds-star-ref`
2. Podłącz model via `lib/llm.py` (OpenAI-compatible lub Ollama) zamiast Gemini SDK
3. Umieść CSV/xlsx w `data/`, uruchom pipeline na prostym zapytaniu faktograficznym
4. Porównaj z koncepcją w [[schemas/ds-star]]

### Pełna reprodukcja (benchmarki)

- Pobierz datasety: DABStep, KramaBench, DA-Code, DABStep-Research
- Użyj Gemini (lub najbliższy model) z hyperparametrami z Appendix
- Wymaga znacznych zasobów API i czasu

## Wymagane zasoby

- LLM z silnym coding (Gemini 2.5 Pro w papierze; alternatywy: GPT-4, Claude, lokalne modele)
- Python 3.11+, pandas, środowisko wykonania kodu agenta
- Datasety benchmarków (zewnętrzne)

## Luki

- Brak oficjalnego kodu Google
- Community implementacja: tylko DS-STAR, nie DS-STAR+
- Prompty w Appendix L/M — do ręcznej weryfikacji z `prompt.yaml` w DS-Star repo
- Wyniki zależne od modelu — pełny replay wymaga tego samego API

## Następne kroki

1. Klon `experiments/ds-star-ref` gdy gotowy do testów runtime
2. Adaptacja providera na `lib/llm.py`
3. Test na danych tradingowych ([[domains/trading]]) — prosty CSV OHLCV + zapytanie faktograficzne
4. Implementacja DS-STAR+ jako osobny eksperyment (Generator + Writer)
