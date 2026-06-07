---
type: concept
domains: [methodology]
tags: [ds-star, router]
---

# DS-STAR Router Agent

Agent $\mathcal{A}_{router}$ decydujący o refinencie planu gdy verifier zwraca `insufficient`. Część [[concepts/ds-star-overview]].

## Decyzja

$$w = \mathcal{A}_{router}(p, q, r_k, \{d_i\})$$

| Output $w$ | Akcja |
|------------|-------|
| `Add Step` | Plan poprawny ale niekompletny → dodaj krok |
| `Step l` | Krok $p_l$ błędny → backtrack: $p \leftarrow \{p_0, \ldots, p_{l-1}\}$ |

## Backtrack vs korekta

Autorzy celowo **truncują i regenerują** zamiast korygować błędny krok — empirycznie korekta prowadzi do nadmiernie złożonych zamienników.

## Pętla

Router → Planner (nowy krok) → Coder → exec → Verifier → … max $M$ rund.
