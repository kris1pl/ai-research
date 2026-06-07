---
type: concept
domains: [methodology]
tags: [ds-star, planner]
---

# DS-STAR Planner Agent

Agent $\mathcal{A}_{planner}$ formułujący kroki planu. Część [[concepts/ds-star-overview]].

## Inicjalizacja

$$p_0 = \mathcal{A}_{planner}(q, \{d_i\}_{i=1}^N)$$

Pierwszy krok jest **prosty** — nie musi wystarczać do odpowiedzi. Sekwencyjne dodawanie kroków.

## Kolejne kroki

Po wykonaniu kroku $k$ z wynikiem $r_k$:

$$p_{k'+1} = \mathcal{A}_{planner}(p, q, r_k, \{d_i\}_{i=1}^N)$$

gdzie $p$ może być skrócony przez [[concepts/ds-star-router]] (backtrack).

## Kluczowa idea

Plan **nie jest generowany w całości upfront** — agent adaptuje się do intermediate results.
