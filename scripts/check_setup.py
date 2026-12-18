"""Check the local environment without downloading models or calling providers."""
from __future__ import annotations

import ast
import importlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    if sys.version_info < (3, 10):
        raise RuntimeError("Python 3.10 or newer is required")
    for module in (
        "numpy", "scipy", "sklearn", "matplotlib", "openai", "tokenizers",
        "huggingface_hub", "sympy", "mpmath",
    ):
        importlib.import_module(module)
    print(f"Dependencies OK; Python {sys.version.split()[0]}")

    sources = [path for folder in ("agent_pipeline", "scripts", "embedding_eval", "bench", "tests")
               for path in (ROOT / folder).rglob("*.py")]
    for path in sources:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    print(f"Python syntax OK: {len(sources)} files")

    sys.path.insert(0, str(ROOT / "embedding_eval"))
    import numpy as np
    from dynamics import metrics_at

    aligned = metrics_at(np.tile([1.0, 0.0, 0.0], (10, 1)))
    np.testing.assert_allclose(
        [aligned["R"], aligned["spread_total"], aligned["eff_dim"]],
        [1.0, 0.0, 0.0], atol=1e-10,
    )
    orthogonal = metrics_at(np.eye(10))
    np.testing.assert_allclose(
        [orthogonal["R"], orthogonal["spread_total"], orthogonal["eff_dim"]],
        [1 / np.sqrt(10), 0.9, 9.0], atol=1e-10,
    )
    print("Metrics OK: aligned and orthogonal reference vectors")
    print("Setup ready. No provider requests were made.")


if __name__ == "__main__":
    main()
