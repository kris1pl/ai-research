---
type: concept
domains: [methodology]
tags: [ds-star, coder]
---

# DS-STAR Coder Agent

Agent $\mathcal{A}_{coder}$ implementujący plan jako kod Python. Część [[concepts/ds-star-overview]].

## Dwa tryby

**Init** — implementacja pierwszego kroku $p_0$:
$$s_0 = \mathcal{A}_{coder}(p_0, \{d_i\})$$

**Incremental** — rozszerzenie istniejącego kodu $s_k$ o nowy krok:
$$s_{k+1} = \mathcal{A}_{coder}(p, q, s_k, \{d_i\})$$

Koder dostaje `base_code` z poprzednich kroków i implementuje tylko bieżący krok planu.

## Output

Self-contained Python script → `exec(s)` → obserwacja $r$.
