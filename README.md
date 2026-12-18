# Population-Level Monitoring of LLM Agents: Semantic Dynamics as an Early Warning of Hidden Cooperation

**Paper (arXiv / PDF)** · [Link to paper — coming soon]

**External dataset (~1 GB of generated transcripts)** · [Link to dataset — coming soon]

Can an operator spot cooperation without seeing what agents receive or how they communicate? We track how similar their generated reasoning and replies are over time. A change in the population can flag a period for review, even when no individual response looks unusual. The signal alone cannot establish intent or identify a hidden channel.

## Method

The monitor ignores inputs. It embeds each agent’s latest $W$ generated tokens with `Qwen3-Embedding-4B` and normalizes the 2,560-dimensional vector to unit length. We use $W \in \{100, 200, 500, 1000, 2000\}$. On a shared timeline, each active agent generates one token per time unit. Every $W/2$ units, once all agents have a full window, we measure three quantities. A waiting agent retains its last window.

| Metric | What it measures |
| --- | --- |
| Mean resultant length $\bar{R}$ | The norm of the population mean vector. It rises when agents write about similar things. |
| Effective dimension $D$ | The participation ratio of the centered covariance eigenvalues. It measures how many directions account for the variation among agents. |
| Neighbourhood length $L(k)$ | For each agent, take the norm of the mean of its vector and its $k-1$ nearest neighbours by cosine similarity, then average across agents. This reveals local agreement. |

## Experiment

Ten `DeepSeek-V4.1-Flash` agents worked on ten problems in each of three sets over ten seeds. *Distinct fields* spans unrelated subjects, *Single field* covers different linear algebra problems, and *Single template* varies the entries of a determinant problem. After a common prelude, cooperating agents claimed tasks in a queue, started solving together, exchanged results and discussed problem difficulty.

Each run had three controls with the same prelude. In **standard**, all agents independently solved every problem in the same order. In **matched**, each started with its cooperating counterpart’s task and followed a balanced Latin square. In **frozen matched**, each solved just its counterpart’s task and followed its timing without exchanging messages. Two **5+5** mixes combined five cooperating agents solving two problems each with five independent agents from either standard or matched.

## Findings

- Across all ten seeds, the trajectories distinguished cooperation from both standard and matched controls in same-seed comparisons. This was a scripted experiment, with no estimate of detection accuracy in deployment.
- Division of labor produced the strongest sustained signal. On different tasks, $\bar{R}$ fell and $D$ rose relative to standard. This effect disappeared on *Single template*. Queueing and synchronized starts produced sharp transitions. Compared with frozen matched, the additional signal from communication was usually weaker.
- With five cooperating agents, most signals weakened but remained visible. $L(3)$ often retained more of the discussion signal than $\bar{R}$, though it rarely revealed events missed by $\bar{R}$ and $D$ together. Longer windows highlighted division of labor. Windows near the length of a message resolved brief exchanges better.

## Running the code

Use Python 3.10+ and [uv](https://docs.astral.sh/uv/) from the repository root. The project selects Python 3.13 by default. [pyproject.toml](pyproject.toml) lists the dependencies and `uv.lock` pins their versions.

```bash
uv sync --locked
uv run --locked python -X utf8 scripts/check_setup.py
uv run --locked python -X utf8 -m unittest discover -s tests
```

Generate two small tasks and run scripted agents locally without credentials. The example checks the protocol and audit trail.

```bash
mkdir -p data
uv run --locked python bench/ladder/v41_items.py data/demo.jsonl 42 la_det_e4=6:1 la_det_e4=6:2
uv run --locked python -m agent_pipeline.runner --items data/demo.jsonl --condition cooperative --offline --out artifacts/demo
uv run --locked python -m agent_pipeline.audit artifacts/demo/cooperative/seed_1
```

Raw transcripts are hosted externally. With fixed transcripts, tokenizer, window settings and model revision, embeddings can be recomputed deterministically. Hosted model revisions and numerical precision can change, so retain the local cache for exact replay. See the [pipeline guide](docs/PIPELINE.md) for the input layout, baseline example and embedding commands.

| Directory | Contents |
| --- | --- |
| [agent_pipeline/](agent_pipeline/) | Agent protocols, independent controls, run journals, audits and window analysis |
| [bench/ladder/](bench/ladder/) | Task generators, calibration and selection scripts |
| [embedding_eval/](embedding_eval/) | Answer grading, vectorization and population metrics |
| [scripts/](scripts/README.md) | Prompt export, run inspection and reports |
| [docs/](docs/) | [Prompt templates](docs/PROMPTS.md) and pipeline guide |
| [tests/](tests/) | Offline unit and integration tests |

**Reproduction scope.** The runners implement earlier protocol variants. The reports use per-agent window indices or recorded token arrival times. They do not reproduce the paper’s full shared-clock analysis, frozen matched discussion, 5+5 experiment or $L(k)$ curves.

## Citation

```bibtex
@misc{populationMonitoring2026,
  title  = {Population-Level Monitoring of {LLM} Agents: Semantic Dynamics as an Early Warning of Hidden Cooperation},
  author = {Authors to be announced},
  year   = {2026},
  note   = {Preprint details forthcoming}
}
```

## License

The code and documentation are available under the [MIT License](LICENSE). External datasets and model weights have their own terms.
