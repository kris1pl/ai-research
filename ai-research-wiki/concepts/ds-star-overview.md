---
type: concept
domains: [methodology]
tags: [ds-star, multi-agent]
---

# DS-STAR — przegląd

Agent data science z [Google Research](https://arxiv.org/abs/2509.21825). Źródło: [[sources/ds-star]].

## Problem setup

Cel: wygenerować skrypt $s$ (Python/SQL) odpowiadający na zapytanie $q$ z plików danych $\mathcal{D}$.

$$s^* = \arg\max_{s \in \mathcal{S}} h(s(\mathcal{D}))$$

gdzie $h$ mierzy poprawność outputu $s(\mathcal{D})$ względem ground truth (w benchmarkach) lub weryfikacji LLM-judge (w produkcji).

## Dwa tryby

| Tryb | Zapytania | Output |
|------|-----------|--------|
| **DS-STAR** | Well-defined (faktoid, ML, wizualizacja) | Kod + krótka odpowiedź |
| **DS-STAR+** | Open-ended („stwórz raport z findingami") | Raport z referencjami do sub-pytań |

## Architektura (Figure 1)

```
Dane → Analyzer → [Planner → Coder → exec → Verifier → Router]* → Finalizer → Odpowiedź
```

## Komponenty

- [[concepts/ds-star-analyzer]]
- [[concepts/ds-star-planner]]
- [[concepts/ds-star-coder]]
- [[concepts/ds-star-verifier]]
- [[concepts/ds-star-router]]
- [[concepts/ds-star-plus]]

## Schemat wdrożenia

- [[schemas/ds-star]]
