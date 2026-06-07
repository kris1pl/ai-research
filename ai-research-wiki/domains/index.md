---
type: domain
domains: []
---

# Rejestr dziedzin badawczych

Każda strona wiki ma pole `domains: [...]` w frontmatter.

| Slug | Hub | Opis |
|------|-----|------|
| `trading` | [[domains/trading]] | Data science dla transakcji na rynkach giełdowych |
| `methodology` | [[domains/methodology]] | Metody przekrojowe DS/ML: agenty, pipeline'y, benchmarki |
| `uncategorized` | — | Tymczasowy fallback; lint ma przepisać na właściwą dziedzinę |

## Dodawanie nowej dziedziny

1. Utwórz `ai-research-wiki/domains/<slug>.md`
2. Dodaj wiersz do tej tabeli
3. Nie zmieniaj struktury `sources/` / `concepts/` — tylko frontmatter
