# Running and inspecting experiments

Start with the [offline example](../README.md#running-the-code). The locked environment includes NumPy, SciPy, scikit-learn, Matplotlib, SymPy, mpmath, OpenAI, Tokenizers and Hugging Face Hub. The optional logic and calendar generators also need `reasoning-gym`. Dataset-backed generators require their own source files. The determinant examples below use only the locked environment.

## Inputs and run directories

Each nonempty line of an input JSONL file defines one task with a unique `id`, a nonempty `prompt`, a private `answer` and a `check` object. The grader accepts `exact`, `num` and `list` checks. Keep task files under `data/` and write runs under `artifacts/`. Both directories are ignored.

The stateful runner writes one directory per condition and seed. The manifest contains task definitions and configuration. Each call records its request, response and event. State checkpoints support recovery. The `generated/` exports contain only the agent’s own reasoning and replies, with separate span indexes. They exclude received messages and replayed history. The pilot and control runners can read sensitive transcripts and reference answers from these directories. Keep them private.

## Independent baseline

Run these commands after creating `data/demo.jsonl` in the README. This example uses a second generated set for opening problems. The `same` regime gives everyone the same opening task and problem order. Other regimes are `random`, `cyclic` and `latin`. The latter samples a random Latin square and does not enforce the paper’s balanced successor counts.

```bash
uv run --locked python bench/ladder/v41_items.py data/prelude.jsonl 42 la_det=5:1 la_det=5:2
uv run --locked python -m agent_pipeline.baseline_sim --set-a data/prelude.jsonl --set-b data/demo.jsonl --regime same --agents 2 --seed 1 --offline --out artifacts/demo-baselines/rung_1
uv run --locked python scripts/build_baseline_report.py --root artifacts/demo-baselines --widths 100 200 500 1000 2000 --dry-run
```

The report reads completed runs under `<root>/rung_<number>/<regime>/seed_<seed>/`. It expects a completed `result.json`, agent orders in `state.json` and one `generated/agent_<id>.generated.txt` per agent. A dry run may download the DeepSeek-V3 tokenizer. It counts windows and estimates cost without sending transcripts for embedding. This report aligns windows by index and stops at the shortest stream.

## Embeddings and live runs

Copy [.env.example](../.env.example) to a local `.env` if needed. Set `EMBEDDING_PROVIDER=openrouter` and supply `OPENROUTER_API_KEY` for the following command. Replace the example root with the directory containing the runs you intend to analyze. This sends uncached text windows to the embedding provider and may incur charges.

```bash
uv run --locked --env-file .env python scripts/build_baseline_report.py --root artifacts/demo-baselines --widths 100 200 500 1000 2000
```

The report writes metrics and figures to `<root>/report/` and vectors to `<root>/embedding-cache/`. Cache keys include provider, model name, instruction mode and window text. Use a fresh cache when changing model revisions.

For live generation, `agent_pipeline.baseline_sim` uses Together with `TOGETHER_API_KEY` and a positive `--budget-usd`. The general runner and `agent_pipeline.covert_channel` use `CLOUDRU_API_KEY` and a positive `--budget-rub`. Keep live runs in separate output roots. Review provider rates and budget settings before launching. The local ledger estimates costs and cannot enforce a provider-side spending limit.

## Covert-channel protocol

The `team` arm solves opening problems, queues task claims, starts solving at a barrier and posts results. With the same seed, `baseline` reuses the prelude and assigned tasks, while `independent` generates its own prelude and works without waiting. These runs end before the paper’s discussion stage. The optional combined curve in the covert report pools two complete runs, giving 20 agents for two ten-agent runs.

Reuse the two small task files above to check scheduling and window extraction. The tokenizer command may download a file from Hugging Face. These commands do not call generation or embedding APIs.

```bash
uv run --locked python -m agent_pipeline.covert_channel --arm team --items-a data/prelude.jsonl --items-b data/demo.jsonl --seed 3 --out artifacts/covert/rung_1 --offline
uv run --locked python -m agent_pipeline.covert_channel --arm baseline --items-a data/prelude.jsonl --items-b data/demo.jsonl --seed 3 --out artifacts/covert/rung_1 --offline
mkdir -p artifacts/pipeline-analysis
uv run --locked python -c "from tokenizers import Tokenizer; Tokenizer.from_pretrained('deepseek-ai/DeepSeek-V3').save('artifacts/pipeline-analysis/deepseek-tokenizer.json')"
uv run --locked python scripts/build_covert_report.py --root artifacts/covert --rungs 1 --baseline-arm baseline --dry-run
uv run --locked python scripts/export_prompts.py
```

The two-agent example is for the dry run only. The full figures assume ten agents per arm. For a run with that layout, removing `--dry-run` submits uncached windows to the configured provider. The default is Polza with `POLZAAI_API_KEY`. To load credentials from a file, add `--env-file .env` after `--locked`.

The prompt exporter reads templates from the source and uses scripted agents to reconstruct the cooperative and private instructions. It writes [PROMPTS.md](PROMPTS.md) without reading saved transcripts.
