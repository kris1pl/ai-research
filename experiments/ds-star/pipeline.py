"""DS-STAR core pipeline (Algorithm 1, well-defined query)."""

from __future__ import annotations

import sys
from functools import partial
from pathlib import Path

import yaml

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from lib.llm import complete as llm_complete, default_model

from agents import (
    analyze_file,
    backtrack_plan,
    code_init,
    code_next,
    finalize,
    format_data_context,
    plan_init,
    plan_next,
    route,
    run_with_debug,
    verify,
)
from executor import exec_python
from storage import RunStorage, new_run_id

_DS_STAR_ROOT = Path(__file__).resolve().parent


def _load_yaml(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def _data_dir(data_files: list[Path]) -> Path:
    return data_files[0].resolve().parent


def run(
    query: str,
    data_files: list[Path],
    *,
    model: str | None = None,
    run_id: str | None = None,
) -> dict:
    data_files = [p.resolve() for p in data_files]
    cfg = _load_yaml(_DS_STAR_ROOT / "config.yaml")
    prompts = _load_yaml(_DS_STAR_ROOT / "prompts.yaml")
    storage = RunStorage(run_id or new_run_id())
    data_dir = _data_dir(data_files)
    model = model or default_model()
    complete = partial(llm_complete, model=model)

    max_rounds = int(cfg.get("max_refinement_rounds", 5))
    timeout = int(cfg.get("exec_timeout_seconds", 60))
    debug_attempts = int(cfg.get("debug_attempts", 3))
    finalizer_enabled = bool(cfg.get("finalizer_enabled", True))
    guidelines = str(cfg.get("guidelines", ""))

    storage.log(f"run_id={storage.run_id} model={model} query={query!r}")
    storage.log(f"data_files={[p.name for p in data_files]}")

    descriptions: dict[str, str] = {}
    for path in data_files:
        storage.log(f"analyzer: {path.name}")
        descriptions[path.name] = analyze_file(
            path,
            complete=complete,
            prompts=prompts,
            storage=storage,
            data_dir=data_dir,
            timeout=timeout,
            debug_attempts=debug_attempts,
            descriptions=descriptions,
        )

    data_context_files = descriptions
    plan: list[str] = []
    storage.log("planner: init")
    plan.append(
        plan_init(
            query,
            data_context_files,
            complete=complete,
            prompts=prompts,
            storage=storage,
        )
    )

    storage.log("coder: init")
    code = code_init(
        data_context_files,
        plan[0],
        complete=complete,
        prompts=prompts,
        storage=storage,
    )
    code, result = run_with_debug(
        code=code,
        cwd=data_dir,
        timeout=timeout,
        debug_attempts=debug_attempts,
        complete=complete,
        prompts=prompts,
        data_context=format_data_context(data_context_files),
        storage=storage,
        step_prefix="solution_init",
    )

    for round_id in range(max_rounds):
        storage.log(f"verify round {round_id}")
        if verify(
            query,
            plan,
            code,
            result,
            complete=complete,
            prompts=prompts,
            storage=storage,
            round_id=round_id,
        ):
            storage.log("verifier: sufficient")
            break

        action = route(
            query,
            data_context_files,
            plan,
            result,
            complete=complete,
            prompts=prompts,
            storage=storage,
            round_id=round_id,
        )
        storage.log(f"router: {action}")
        plan = backtrack_plan(plan, action)

        storage.log("planner: next")
        next_step = plan_next(
            query,
            data_context_files,
            plan,
            result,
            complete=complete,
            prompts=prompts,
            storage=storage,
            step_id=f"plan_next_{round_id}",
        )
        plan.append(next_step)

        storage.log("coder: next")
        if len(plan) == 1:
            code = code_init(
                data_context_files,
                plan[0],
                complete=complete,
                prompts=prompts,
                storage=storage,
            )
        else:
            base = code
            code = code_next(
                data_context_files,
                plan[:-1],
                base,
                plan[-1],
                complete=complete,
                prompts=prompts,
                storage=storage,
                step_id=f"code_next_{round_id}",
            )

        code, result = run_with_debug(
            code=code,
            cwd=data_dir,
            timeout=timeout,
            debug_attempts=debug_attempts,
            complete=complete,
            prompts=prompts,
            data_context=format_data_context(data_context_files),
            storage=storage,
            step_prefix=f"solution_{round_id}",
        )
    else:
        storage.log(f"max refinement rounds ({max_rounds}) reached")

    final_code = code
    final_result = result
    if finalizer_enabled:
        storage.log("finalizer")
        final_code = finalize(
            query,
            data_context_files,
            code,
            result,
            guidelines,
            complete=complete,
            prompts=prompts,
            storage=storage,
        )
        out, err = exec_python(final_code, data_dir, timeout)
        if err:
            final_code, final_result = run_with_debug(
                code=final_code,
                cwd=data_dir,
                timeout=timeout,
                debug_attempts=debug_attempts,
                complete=complete,
                prompts=prompts,
                data_context=format_data_context(data_context_files),
                storage=storage,
                step_prefix="finalizer",
            )
        else:
            final_result = out

    storage.save_final(final_code, final_result, query)
    storage.log("done")
    return {
        "run_id": storage.run_id,
        "code": final_code,
        "result": final_result,
        "plan": plan,
        "model": model,
    }
