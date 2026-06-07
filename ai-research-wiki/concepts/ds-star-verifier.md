---
type: concept
domains: [methodology]
tags: [ds-star, verifier]
---

# DS-STAR Verifier Agent

LLM-judge $\mathcal{A}_{verifier}$ oceniający wystarczalność planu. Część [[concepts/ds-star-overview]].

## Mechanizm

$$v = \mathcal{A}_{verifier}(p, q, s_k, r_k)$$

Output: `sufficient` | `insufficient`

## Dlaczego nie tylko exec success?

Data Interpreter i podobne polegają na sukcesie wykonania kodu jako proxy poprawności. Verifier ocenia:
- czy $s_k$ dobrze implementuje plan $p$
- czy $r_k$ zawiera informacje potrzebne do odpowiedzi na $q$

## Różnica vs ground truth

W realnych zadaniach brak etykiet — verifier zastępuje metrykę $h(s)$ z równania w [[concepts/ds-star-overview]].
