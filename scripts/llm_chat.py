#!/usr/bin/env python3
"""Smoke-test LLM configuration."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.llm import complete, default_model


def main() -> None:
    prompt = sys.argv[1] if len(sys.argv) > 1 else "Reply with exactly: pong"
    model = default_model()
    print(f"Model: {model}")
    print(complete(prompt))


if __name__ == "__main__":
    main()
