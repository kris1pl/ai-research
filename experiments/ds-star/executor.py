"""Execute agent-generated Python with timeout."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path


def exec_python(code: str, cwd: Path, timeout: int) -> tuple[str, str | None]:
    """Run code in cwd. Returns (combined output, error message or None)."""
    cwd = cwd.resolve()
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".py", dir=cwd, delete=False, encoding="utf-8"
    ) as f:
        f.write(code)
        script = Path(f.name)

    try:
        proc = subprocess.run(
            [sys.executable, str(script.name)],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return "", f"Execution timed out after {timeout}s"
    finally:
        script.unlink(missing_ok=True)

    output = (proc.stdout or "") + (proc.stderr or "")
    if proc.returncode != 0:
        return output, output or f"Process exited with code {proc.returncode}"
    return output, None
