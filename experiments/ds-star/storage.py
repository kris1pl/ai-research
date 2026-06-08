"""Persist run artifacts under runs/<run_id>/."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

_ROOT = Path(__file__).resolve().parent


def new_run_id() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


class RunStorage:
    def __init__(self, run_id: str):
        self.run_id = run_id
        self.root = _ROOT / "runs" / run_id
        self.log_path = self.root / "logs" / "pipeline.log"
        self.root.mkdir(parents=True, exist_ok=True)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    def log(self, message: str) -> None:
        line = f"{datetime.now(timezone.utc).isoformat()} {message}\n"
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(line)

    def save_step(
        self,
        step_id: str,
        *,
        agent: str,
        prompt: str,
        response: str = "",
        code: str = "",
        result: str = "",
        metadata: dict | None = None,
    ) -> Path:
        step_dir = self.root / "steps" / step_id
        step_dir.mkdir(parents=True, exist_ok=True)
        (step_dir / "prompt.md").write_text(prompt, encoding="utf-8")
        if response:
            (step_dir / "response.md").write_text(response, encoding="utf-8")
        if code:
            (step_dir / "code.py").write_text(code, encoding="utf-8")
        if result:
            (step_dir / "result.txt").write_text(result, encoding="utf-8")
        meta = {"agent": agent, **(metadata or {})}
        (step_dir / "metadata.json").write_text(
            json.dumps(meta, indent=2), encoding="utf-8"
        )
        return step_dir

    def save_description(self, filename: str, text: str) -> None:
        desc_dir = self.root / "descriptions"
        desc_dir.mkdir(parents=True, exist_ok=True)
        safe = filename.replace("/", "_")
        (desc_dir / f"{safe}.txt").write_text(text, encoding="utf-8")

    def save_final(self, code: str, result: str, query: str) -> None:
        final_dir = self.root / "final"
        final_dir.mkdir(parents=True, exist_ok=True)
        (final_dir / "code.py").write_text(code, encoding="utf-8")
        (final_dir / "result.txt").write_text(result, encoding="utf-8")
        (final_dir / "query.txt").write_text(query, encoding="utf-8")
