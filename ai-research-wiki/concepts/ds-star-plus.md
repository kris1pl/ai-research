---
type: concept
domains: [methodology]
tags: [ds-star-plus, open-ended]
---

# DS-STAR+

Rozszerzenie [[concepts/ds-star-overview]] dla open-ended queries. Źródło: [[sources/ds-star]].

## Pipeline

1. **Analyzer** — jak w DS-STAR: opisy plików $\{d_i\}$
2. **Generator** $\mathcal{A}_{generator}$ — dekompozycja $q$ na sub-pytania $\{f_i\}$
3. **DS-STAR** — rozwiązanie każdego sub-pytania → $\{a_i\}$
4. **Writer** $\mathcal{A}_{writer}$ — raport $R$ z referencjami do par $(f_i, a_i)$
5. **Iteracyjny refinement** — Generator + DS-STAR + Writer, max $K$ rund

## Schemat wdrożenia

[[schemas/ds-star]] — sekcja DS-STAR+

## Output

Kompleksowy raport data science z grounded statements — każde twierdzenie oparte na sub-pytaniu i kodzie.

## Status implementacji

Community repo [JulesLscx/DS-Star](https://github.com/JulesLscx/DS-Star) implementuje głównie core DS-STAR, nie DS-STAR+.
