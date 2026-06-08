---
type: schema
domains: [methodology]
source: "[[sources/ds-star]]"
ingested: 2026-06-07
schema_origin: [appendix-c, section-3, figure-1, appendix-l, inferred]
confidence: high
---

# Schemat wdrożenia — DS-STAR

Paper = **wskazówka i koncepcja**, nie dokładny plan odtworzenia. Ten dokument to nasz plan **wdrożenia we własnych zastosowaniach** (trading, analiza danych, …).

| Źródło w papierze | Jak używamy |
|-------------------|-------------|
| §3 + Figure 1 | Koncepcja architektury agentów |
| Appendix C | Wskazówka struktury pętli (nie kopiujemy 1:1) |
| Appendix L/M | Inspiracja do promptów — adaptujemy do naszego LLM |
| Inferred | Szkielet kodu, katalogi, checklist |

Ocena zasobów i luk: [[reproduction/ds-star]]. Koncepcje: [[concepts/ds-star-overview]].

## Koncepcja z papieru (skrót)

**DS-STAR** — well-defined query:
1. Opisz każdy plik danych (Analyzer)
2. Planuj **jeden krok** na raz (Planner)
3. Generuj kod inkrementalnie (Coder)
4. Oceń wystarczalność na podstawie wyniku exec, nie tylko sukcesu (Verifier)
5. Dodaj krok lub cofnij się (Router) — max M rund

**DS-STAR+** — open-ended: Generator → DS-STAR per sub-pytanie → Writer → refinement K rund.

### Wskazówka z Appendix C — Alg. 1 (DS-STAR)

```
for each file D_i:  d_i = exec(A_analyzer(D_i))
p = [A_planner(q, {d_i})]
s, r = exec(A_coder(p)), ...
repeat up to M times:
    if A_verifier(p, q, s, r) == sufficient: break
    p = refine via A_router → A_planner → A_coder
output s
```

### Wskazówka z Appendix C — Alg. 2 (DS-STAR+)

```
{d_i} = analyze all files
{f_i}, {a_i} = A_generator(q), DS-STAR(f_i) for each
R = A_writer(q, {f_i, a_i})
repeat K times: generate new sub-questions, DS-STAR, update R
```

## Architektura do wdrożenia

```mermaid
flowchart TB
    subgraph inputs [Inputs]
        Q[query q]
        D[data files D]
    end
    subgraph phase1 [Phase 1: Analyze]
        A1[Analyzer per file]
        Ddesc["descriptions d_i"]
    end
    subgraph phase2 [Phase 2: Plan-Execute-Verify]
        P[Planner: step p_k]
        C[Coder: script s_k]
        E[exec s_k]
        V{Verifier sufficient?}
        R[Router: Add Step or backtrack]
    end
    F[Finalizer: format answer]
    OUT[output]

    D --> A1 --> Ddesc
    Q --> P
    Ddesc --> P
    P --> C --> E --> V
    V -->|no| R --> P
    V -->|yes| F --> OUT
```

## Szkielet kodu (nasza implementacja)

```python
# experiments/ds-star-minimal/pipeline.py

MAX_REFINEMENT = 5

def analyze_file(path: str, llm) -> str:
    code = llm.complete(PROMPT_ANALYZER.format(filename=path))
    return exec_python(code)

def ds_star(q: str, data_paths: list[str], llm) -> tuple[str, str]:
    descriptions = {p: analyze_file(p, llm) for p in data_paths}
    plan, code, result = [], None, ""
    plan.append(plan_step(q, descriptions, plan, "", llm))
    code = code_step(plan, descriptions, None, llm)
    result = exec_python(code)

    for _ in range(MAX_REFINEMENT):
        if verify(plan, q, code, result, llm):
            break
        action = route(plan, q, result, descriptions, llm)
        plan = backtrack(plan, action)
        plan.append(plan_step(q, descriptions, plan, result, llm))
        code = code_step(plan, descriptions, code, llm)
        result = exec_python(code)

    final_code = finalize(q, code, result, llm)
    return final_code, exec_python(final_code)
```

Pełniejszy szkielet z DS-STAR+: patrz historia w git lub [JulesLscx/DS-Star](https://github.com/JulesLscx/DS-Star) jako punkt odniesienia (nie zależność).

## Status implementacji (2026-06-07)

Runtime MVP: `experiments/ds-star/`

```bash
uv run python experiments/ds-star/cli.py \
  --query "What is the total sales per department?" \
  --data data/sales.csv
```

Artefakty: `experiments/ds-star/runs/<run_id>/` (kroki, kod, logi).

Model testowy: `deepseek-ai/deepseek-v4-flash` (NVIDIA NIM).

## Struktura katalogów

```
experiments/ds-star/
├── prompts.yaml
├── config.yaml
├── pipeline.py, agents.py, executor.py, storage.py, cli.py
├── data/
└── runs/<run_id>/
```

## Checklist wdrożenia

1. [x] Prompty dopasowane do `lib/llm.py` (Ollama / OpenAI-compatible / NVIDIA NIM)
2. [x] `exec_python` z timeoutem
3. [x] Test: 1 CSV + pytanie faktograficzne
4. [ ] Adaptacja pod [[domains/trading]] — wieloplikowe dane rynkowe
5. [ ] (Opcjonalnie) DS-STAR+ — Generator + Writer

## Pewność

| Element | Pewność | Uwagi |
|---------|---------|-------|
| Pętla Plan-Coder-Verify-Route | Wysoka | Appendix C + §3 |
| Analyzer per file | Wysoka | §3.1 |
| DS-STAR+ | Średnia | Alg. 2 jasny; prompty do adaptacji |
| Parametry z benchmarków autorskich | Niska | Nie kopiujemy — własne dane i metryki |
