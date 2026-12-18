# Agent Flight Recorder

Records agent traces and localizes the first wrong decision with replay and root cause analysis.

![License](https://img.shields.io/github/license/stack-overflow-survivor/agent-flight-recorder?style=flat)

**Status:** Research code | **Stack:** Python | **Run:** `python src/tracer.py --config configs/base.yaml`

[Quickstart](#quickstart) · [Benchmarks](#benchmarks-and-evaluation)

## Benchmarks And Evaluation

The results file in `data/` labels its figures as precomputed illustrative results for showcase. This README therefore reports no measured accuracy, overhead, or steps saved figure. The tracer, localizer, replay, and benchmark generation code in `src/` is the substance of the repo.

## The Problem

Agents now run for hours across dozens of tool calls. When one fails, engineers scroll thousands of log lines guessing where it went wrong. There is no standard, model agnostic format for recording an agent's belief state, and no automated way to localize the first decision that doomed the run.

## Approach

AFR is a lightweight tracer that instruments any LangGraph / function calling agent, capturing every tool call, argument, observation, and belief state delta into a compact, replayable schema. A root cause localizer replays the trace and uses a judge model plus counterfactual resimulation to identify the earliest divergence point, then answers natural language questions over the trace.

## Contributions

* An open, model agnostic trace schema for long horizon agents (tool calls, belief deltas, decision points).
* **Root cause localizer**: Identifies the first wrong decision in a labeled failure set
* **Failure benchmark**: Annotated agent failures across task families with ground truth blame steps
* A zero dependency HTML replay UI that turns a raw trace into an interactive timeline.

## Agent Failure Taxonomy

| Item | Description | Signal |
|---|---|---|
| Goal misread | Agent misparsed the objective at step 1; everything downstream inherits it | Silent |
| Wrong tool | Selected a plausible but wrong tool; observation looked fine | Deferred |
| Arg corruption | Passed a malformed argument that degraded 30 steps later | Deferred |
| State drift | Belief state contradicted an earlier observation | Compounding |
| Loop trap | Retried the same failing action without updating beliefs | Visible |
| Context rot | Key fact fell out of the window and was never refetched | Compounding |

## Project Structure

```
agent-flight-recorder/
├── src/            # runnable training & evaluation code
├── data/           # precomputed results + released datasets
├── paper/          # single-page research paper (PDF + source)
├── space/          # static Hugging Face Space UI (no API needed)
├── requirements.txt
└── README.md
```

**Source modules**
* `src/tracer.py`
* `src/schema.py`
* `src/localizer.py`
* `src/replay.py`
* `src/make_benchmark.py`

**Released data**
* `data/failure_traces.jsonl`

## Quickstart

```bash
git clone https://github.com/stack-overflow-survivor/agent-flight-recorder.git
cd agent-flight-recorder
pip install -r requirements.txt

# reproduce the headline experiment (small-model, single GPU or CPU-lite)
python src/tracer.py --config configs/base.yaml

# regenerate the precomputed demo results consumed by the Space
python src/make_benchmark.py
```

The Hugging Face Space is fully static: it reads precomputed results in `space/` and needs **no API keys or GPU** to browse.

## Live Demo

The Space at **huggingface.co/spaces/Darkweb007/agent-flight-recorder** presents the results interactively (Apple/Netflix style single page UI). Figures shown are precomputed illustrative results for showcase; all generating code is in `src/`.

## Citation

```bibtex
@misc{nalukurthi2026afr,
  title  = {Agent Flight Recorder: A black-box recorder for long-horizon agents.},
  author = {Nalukurthi, Aravind Kumar},
  year   = {2026},
  url    = {https://github.com/stack-overflow-survivor/agent-flight-recorder}
}
```

## License

MIT: see [LICENSE](LICENSE).

Built by Aravind Kumar. More systems at github.com/stack-overflow-survivor

Part of a public AI engineering portfolio covering serving, agents, retrieval, and evaluation.
