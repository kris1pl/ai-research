"""DS-STAR agent calls (Analyzer, Planner, Coder, Verifier, Router, Debugger, Finalizer)."""

from __future__ import annotations

import re
from collections.abc import Callable
from pathlib import Path

from executor import exec_python
from storage import RunStorage

CompleteFn = Callable[[str], str]


def extract_python(text: str) -> str:
    match = re.search(r"```(?:python)?\s*\n(.*?)```", text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return text.strip()


def format_data_context(descriptions: dict[str, str]) -> str:
    parts = []
    for name, summary in descriptions.items():
        parts.append(f"## {name}\n{summary.strip()}")
    return "\n\n".join(parts)


def format_plan(plan: list[str]) -> str:
    return "\n".join(f"{i + 1}. {step}" for i, step in enumerate(plan))


def parse_verifier(response: str) -> bool:
    text = response.strip().lower()
    if text.startswith("yes"):
        return True
    if text.startswith("no"):
        return False
    return "yes" in text and "no" not in text


def parse_router(response: str, plan_len: int) -> str:
    text = response.strip()
    if re.search(r"add\s*step", text, re.IGNORECASE):
        return "Add Step"
    match = re.search(r"step\s*(\d+)", text, re.IGNORECASE)
    if match:
        n = int(match.group(1))
        if 1 <= n <= plan_len:
            return f"Step {n}"
    return "Add Step"


def backtrack_plan(plan: list[str], action: str) -> list[str]:
    if action == "Add Step":
        return plan[:]
    match = re.match(r"Step (\d+)", action)
    if not match:
        return plan[:]
    idx = int(match.group(1)) - 1
    return plan[:idx]


def _prompt(template: str, **kwargs: str) -> str:
    return template.format(**kwargs)


def run_with_debug(
    *,
    code: str,
    cwd: Path,
    timeout: int,
    debug_attempts: int,
    complete: CompleteFn,
    prompts: dict[str, str],
    data_context: str,
    storage: RunStorage,
    step_prefix: str,
    filename: str = "script.py",
) -> tuple[str, str]:
    """Execute code; on error, debugger loop. Returns (final_code, output)."""
    attempt = 0
    while True:
        result, err = exec_python(code, cwd, timeout)
        storage.save_step(
            f"{step_prefix}_exec_{attempt}",
            agent="exec",
            prompt="",
            code=code,
            result=result if not err else f"ERROR:\n{err}",
        )
        if err is None:
            return code, result

        if attempt >= debug_attempts:
            storage.log(f"Debug exhausted after {debug_attempts} attempts")
            return code, result

        summary_prompt = _prompt(
            prompts["debugger_summary"],
            bug=err,
            filename=filename,
        )
        bug_summary = complete(summary_prompt)
        fix_prompt = _prompt(
            prompts["debugger_fix"],
            data_context=data_context,
            code=code,
            bug=bug_summary,
        )
        fix_response = complete(fix_prompt)
        storage.save_step(
            f"{step_prefix}_debug_{attempt}",
            agent="debugger",
            prompt=fix_prompt,
            response=fix_response,
        )
        code = extract_python(fix_response)
        attempt += 1


def analyze_file(
    path: Path,
    *,
    complete: CompleteFn,
    prompts: dict[str, str],
    storage: RunStorage,
    data_dir: Path,
    timeout: int,
    debug_attempts: int,
    descriptions: dict[str, str],
) -> str:
    name = path.name
    data_context = format_data_context(descriptions) or f"(no prior descriptions)\n## {name}"
    prompt = _prompt(prompts["analyzer"], filename=name)
    response = complete(prompt)
    storage.save_step(
        f"analyze_{name}",
        agent="analyzer",
        prompt=prompt,
        response=response,
    )
    code = extract_python(response)
    code, result = run_with_debug(
        code=code,
        cwd=data_dir,
        timeout=timeout,
        debug_attempts=debug_attempts,
        complete=complete,
        prompts=prompts,
        data_context=data_context,
        storage=storage,
        step_prefix=f"analyze_{name}",
        filename=name,
    )
    storage.save_description(name, result)
    return result


def plan_init(
    query: str,
    descriptions: dict[str, str],
    *,
    complete: CompleteFn,
    prompts: dict[str, str],
    storage: RunStorage,
) -> str:
    prompt = _prompt(
        prompts["planner_init"],
        question=query,
        data_context=format_data_context(descriptions),
    )
    response = complete(prompt)
    storage.save_step("plan_init", agent="planner", prompt=prompt, response=response)
    return response.strip()


def plan_next(
    query: str,
    descriptions: dict[str, str],
    plan: list[str],
    result: str,
    *,
    complete: CompleteFn,
    prompts: dict[str, str],
    storage: RunStorage,
    step_id: str,
) -> str:
    prompt = _prompt(
        prompts["planner_next"],
        question=query,
        data_context=format_data_context(descriptions),
        plan=format_plan(plan),
        result=result,
    )
    response = complete(prompt)
    storage.save_step(step_id, agent="planner", prompt=prompt, response=response)
    return response.strip()


def code_init(
    descriptions: dict[str, str],
    step: str,
    *,
    complete: CompleteFn,
    prompts: dict[str, str],
    storage: RunStorage,
) -> str:
    prompt = _prompt(
        prompts["coder_init"],
        data_context=format_data_context(descriptions),
        plan=step,
    )
    response = complete(prompt)
    storage.save_step("code_init", agent="coder", prompt=prompt, response=response)
    return extract_python(response)


def code_next(
    descriptions: dict[str, str],
    plan: list[str],
    base_code: str,
    current_step: str,
    *,
    complete: CompleteFn,
    prompts: dict[str, str],
    storage: RunStorage,
    step_id: str,
) -> str:
    prompt = _prompt(
        prompts["coder_next"],
        data_context=format_data_context(descriptions),
        base_code=base_code,
        plan=format_plan(plan),
        current_step=current_step,
    )
    response = complete(prompt)
    storage.save_step(step_id, agent="coder", prompt=prompt, response=response)
    return extract_python(response)


def verify(
    query: str,
    plan: list[str],
    code: str,
    result: str,
    *,
    complete: CompleteFn,
    prompts: dict[str, str],
    storage: RunStorage,
    round_id: int,
) -> bool:
    prompt = _prompt(
        prompts["verifier"],
        plan=format_plan(plan),
        code=code,
        result=result,
        question=query,
    )
    response = complete(prompt)
    storage.save_step(
        f"verify_{round_id}",
        agent="verifier",
        prompt=prompt,
        response=response,
        metadata={"sufficient": parse_verifier(response)},
    )
    return parse_verifier(response)


def route(
    query: str,
    descriptions: dict[str, str],
    plan: list[str],
    result: str,
    *,
    complete: CompleteFn,
    prompts: dict[str, str],
    storage: RunStorage,
    round_id: int,
) -> str:
    prompt = _prompt(
        prompts["router"],
        question=query,
        data_context=format_data_context(descriptions),
        plan=format_plan(plan),
        result=result,
        k=len(plan),
    )
    response = complete(prompt)
    action = parse_router(response, len(plan))
    storage.save_step(
        f"route_{round_id}",
        agent="router",
        prompt=prompt,
        response=response,
        metadata={"action": action},
    )
    return action


def finalize(
    query: str,
    descriptions: dict[str, str],
    code: str,
    result: str,
    guidelines: str,
    *,
    complete: CompleteFn,
    prompts: dict[str, str],
    storage: RunStorage,
) -> str:
    prompt = _prompt(
        prompts["finalizer"],
        data_context=format_data_context(descriptions),
        code=code,
        result=result,
        question=query,
        guidelines=guidelines,
    )
    response = complete(prompt)
    storage.save_step("finalizer", agent="finalizer", prompt=prompt, response=response)
    return extract_python(response)
