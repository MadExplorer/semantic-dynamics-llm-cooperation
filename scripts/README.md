# Scripts

Run scripts from the repository root with `uv run --locked python scripts/<name>.py`. The [pipeline guide](../docs/PIPELINE.md) includes complete examples and credential requirements.

| Script | Purpose |
| --- | --- |
| `check_setup.py` | Check dependencies, syntax and geometry on known vectors without network calls. |
| `export_prompts.py` | Regenerate [prompt templates](../docs/PROMPTS.md) from code. |
| `build_baseline_report.py` | Count windows with `--dry-run` or embed completed baseline runs and write metrics and figures. |
| `build_isolated_run.py` | Assemble a baseline from individually generated solutions. |
| `plot_baseline_timeline.py`, `plot_latin_vs_cyclic.py` | Plot baseline timelines and compare ordering regimes. |
| `covert_trace.py` | Inspect event timing and changes in agent activity. |
| `build_covert_report.py` | Replay frozen vectors from recorded token arrival times and compare paired runs. |
| `restart_halted_run.py` | Prepare recovery turns for interrupted private or sequential runs. |

Other scripts support specific pilot experiments, prompt comparisons and window ablations. They expect previously generated runs and may assume fixed paths under `artifacts/`. Review their input paths and provider settings before use. Some recovery and study scripts issue live requests.
