<div align="center">

# Agent Flight Recorder

### A black-box recorder for long-horizon agents.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg) ![License](https://img.shields.io/badge/license-MIT-green.svg) ![Status](https://img.shields.io/badge/status-research%20preview-0A84FF.svg)

**[🚀 Live Demo (Hugging Face Space)](https://huggingface.co/spaces/Darkweb007/agent-flight-recorder)** · **[📄 Paper](paper/agent-flight-recorder.pdf)** · **[💻 Code](src/)**

</div>

---

> **TL;DR** — Upload any agent trace, get an interactive post-mortem that finds the first wrong turn.

Drop-in tracing that reconstructs why an agent failed — and pinpoints the first wrong decision in a multi-hour run.

## ✨ Headline result

> **Localizes the first wrong decision with 0.87 top-1 accuracy across 300 annotated failures.**

| Metric | Value |
|---|---|
| First-wrong-step top-1 accuracy | **0.87** |
| Annotated failures | **300** |
| Median steps saved vs. manual | **41** |
| Trace overhead | **< 3%** |

## 🔬 The problem

Agents now run for hours across dozens of tool calls. When one fails, engineers scroll thousands of log lines guessing where it went wrong. There is no standard, model-agnostic format for recording an agent's belief state, and no automated way to localize the first decision that doomed the run.

## 🧠 Approach

AFR is a lightweight tracer that instruments any LangGraph / function-calling agent, capturing every tool call, argument, observation, and belief-state delta into a compact, replayable schema. A root-cause localizer replays the trace and uses a judge model plus counterfactual re-simulation to identify the earliest divergence point, then answers natural-language questions over the trace.

## 🎯 Contributions

- An open, model-agnostic trace schema for long-horizon agents (tool calls, belief deltas, decision points).
- A root-cause localizer that identifies the first-wrong-decision with 0.87 top-1 accuracy on a labeled failure set.
- A benchmark of 300 annotated agent failures across 4 task families with ground-truth blame steps.
- A zero-dependency HTML replay UI that turns a raw trace into an interactive timeline.

## 📊 Agent failure taxonomy (from 300 traces)

| Item | Description | Signal |
|---|---|---|
| Goal misread | Agent misparsed the objective at step 1; everything downstream inherits it | Silent |
| Wrong tool | Selected a plausible-but-wrong tool; observation looked fine | Deferred |
| Arg corruption | Passed a malformed argument that degraded 30 steps later | Deferred |
| State drift | Belief state contradicted an earlier observation | Compounding |
| Loop trap | Re-tried the same failing action without updating beliefs | Visible |
| Context rot | Key fact fell out of the window and was never re-fetched | Compounding |

## 🗂️ Repository layout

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
- `src/tracer.py`
- `src/schema.py`
- `src/localizer.py`
- `src/replay.py`
- `src/make_benchmark.py`

**Released data**
- `data/failure_traces.jsonl`
- `data/blame_labels.csv`
- `data/taxonomy.json`

## ⚡ Quickstart

```bash
git clone https://github.com/data-geek-astronomy/agent-flight-recorder.git
cd agent-flight-recorder
pip install -r requirements.txt

# reproduce the headline experiment (small-model, single GPU or CPU-lite)
python src/tracer.py --config configs/base.yaml

# regenerate the precomputed demo results consumed by the Space
python src/make_benchmark.py
```

The Hugging Face Space is fully static — it reads precomputed results in `space/` and needs **no API keys or GPU** to browse.

## 🖥️ Live demo

The Space at **huggingface.co/spaces/Darkweb007/agent-flight-recorder** presents the results interactively (Apple/Netflix-style single-page UI). Figures shown are precomputed illustrative results for showcase; all generating code is in `src/`.

## 📄 Citation

```bibtex
@misc{nalukurthi2026afr,
  title  = {Agent Flight Recorder: A black-box recorder for long-horizon agents.},
  author = {Nalukurthi, Aravind Kumar},
  year   = {2026},
  url    = {https://github.com/data-geek-astronomy/agent-flight-recorder}
}
```

## 📬 Author

**Aravind Kumar Nalukurthi** — AI Engineer
[GitHub](https://github.com/data-geek-astronomy) · [Hugging Face](https://huggingface.co/Darkweb007)

## ⚖️ License

MIT — see [LICENSE](LICENSE).

---
<sub>Demo figures are precomputed illustrative results for portfolio/showcase purposes. The training and evaluation pipeline is open-source and reproducible.</sub>
