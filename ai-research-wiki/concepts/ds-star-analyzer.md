---
type: concept
domains: [methodology]
tags: [ds-star, analyzer]
---

# DS-STAR Analyzer Agent

Agent $\mathcal{A}_{analyzer}$ generujący opis każdego pliku danych. Część [[concepts/ds-star-overview]].

## Mechanizm

Dla każdego pliku $\mathcal{D}_i \in \mathcal{D}$:

$$d_i = \text{exec}(s^i_{desc}), \quad s^i_{desc} = \mathcal{A}_{analyzer}(\mathcal{D}_i)$$

Skrypt $s_{desc}$ parsuje plik i wypisuje właściwości: kolumny i typy (structured) lub metadane i podsumowanie tekstu (unstructured).

## Dlaczego to ważne

Konwencjonalne podejścia pokazują kilka wierszy CSV — nie działają na JSON, markdown, tekst. Analyzer uogólnia kontekst dla wszystkich agentów downstream.

## Równoległość

Analiza plików może być parallelizowana (niezależne $d_i$).

## Zastosowanie w tradingu

Opis wielu plików: `prices.csv`, `fundamentals.xlsx`, `news.md` → jeden kontekst dla [[domains/trading]].
