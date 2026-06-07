---
type: meta
domains: []
---

# Metodologia badawcza (szkic — faza 1)

> Pełna metodologia powstanie w **fazie 2**, po 2–3 ingestach lub pierwszej reprodukcji w `experiments/`.

## Założenia startowe

1. **Raw = źródło prawdy** (`raw/`, immutable). **Wiki = synteza** (`ai-research-wiki/`, mutable, audytowalna via git).
2. **Łańcuch ingest**: raw → extract → source → koncepty → **schemat wdrożenia** (zawsze; paper = wskazówka) → audyt reprodukcji.
3. **Eksploracje** warto archiwizować w wiki, nie tylko w czacie.
4. **Lint okresowy**: sprzeczności, osierocone strony, brakujące `domains`.
5. **Trading**: protokoły backtestu i leakage doprecyzujemy po pierwszych papers tradingowych.

## Do uzupełnienia w fazie 2

- [ ] Rubryka oceny papers (dowody, benchmarki, baseline'y)
- [ ] Standard reprodukcji (minimalny vs pełny replay)
- [ ] Trading research protocol (walk-forward, koszty, out-of-sample)
- [ ] Łańcuch: hipoteza → eksperyment → wpis wiki → synteza
- [ ] Kryteria wdrożenia do produkcji (powiązanie z repo tradingowym)

## Powiązane

- [[domains/trading]]
- [[domains/methodology]]
- [AGENTS.md](../AGENTS.md)
