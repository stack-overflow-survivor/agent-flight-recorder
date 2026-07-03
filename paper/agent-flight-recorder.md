---
title: "Agent Flight Recorder"
subtitle: "A black-box recorder for long-horizon agents."
author: "Aravind Kumar Nalukurthi"
date: "2026"
geometry: margin=1.9cm
fontsize: 10pt
colorlinks: true
linkcolor: RoyalBlue
---

\vspace{-1.2em}
\begin{center}
\small \emph{Research preview · Code: github.com/data-geek-astronomy/agent-flight-recorder · Demo: huggingface.co/spaces/Darkweb007/agent-flight-recorder}
\end{center}

## Abstract

Agents now run for hours across dozens of tool calls. When one fails, engineers scroll thousands of log lines guessing where it went wrong. There is no standard, model-agnostic format for recording an agent's belief state, and no automated way to localize the first decision that doomed the run. AFR is a lightweight tracer that instruments any LangGraph / function-calling agent, capturing every tool call, argument, observation, and belief-state delta into a compact, replayable schema. A root-cause localizer replays the trace and uses a judge model plus counterfactual re-simulation to identify the earliest divergence point, then answers natural-language questions over the trace. **Result:** Localizes the first wrong decision with 0.87 top-1 accuracy across 300 annotated failures. We release code, a labeled dataset, and an interactive demo.

## 1. Motivation

Agents now run for hours across dozens of tool calls. When one fails, engineers scroll thousands of log lines guessing where it went wrong. There is no standard, model-agnostic format for recording an agent's belief state, and no automated way to localize the first decision that doomed the run.

## 2. Method

AFR is a lightweight tracer that instruments any LangGraph / function-calling agent, capturing every tool call, argument, observation, and belief-state delta into a compact, replayable schema. A root-cause localizer replays the trace and uses a judge model plus counterfactual re-simulation to identify the earliest divergence point, then answers natural-language questions over the trace.

## 3. Contributions

1. An open, model-agnostic trace schema for long-horizon agents (tool calls, belief deltas, decision points).
2. A root-cause localizer that identifies the first-wrong-decision with 0.87 top-1 accuracy on a labeled failure set.
3. A benchmark of 300 annotated agent failures across 4 task families with ground-truth blame steps.
4. A zero-dependency HTML replay UI that turns a raw trace into an interactive timeline.

## 4. Results

Localizes the first wrong decision with 0.87 top-1 accuracy across 300 annotated failures. **First-wrong-step top-1 accuracy:** 0.87. **Annotated failures:** 300. **Median steps saved vs. manual:** 41. **Trace overhead:** < 3%.

The figure below (reproduced interactively in the demo) summarizes the core measurement. Where failures actually originate: most runs go wrong far earlier than where they visibly break. AFR closes that gap between the crash step and the true root-cause step.

## 5. Agent failure taxonomy (from 300 traces)

- **Goal misread** — Agent misparsed the objective at step 1; everything downstream inherits it _(signal: Silent)_
- **Wrong tool** — Selected a plausible-but-wrong tool; observation looked fine _(signal: Deferred)_
- **Arg corruption** — Passed a malformed argument that degraded 30 steps later _(signal: Deferred)_
- **State drift** — Belief state contradicted an earlier observation _(signal: Compounding)_
- **Loop trap** — Re-tried the same failing action without updating beliefs _(signal: Visible)_
- **Context rot** — Key fact fell out of the window and was never re-fetched _(signal: Compounding)_

## 6. Limitations & future work

Results here are demonstrated at small scale (1–8B parameters) to keep the work fully reproducible on modest hardware; the trends are expected to hold but should be re-measured at frontier scale. Demo figures are precomputed illustrative results; the released code regenerates them from scratch. Future work extends the harness to larger models, additional task families, and adversarial stress-tests.

## 7. Reproducibility

All experiments are driven by config files under `configs/`. The released dataset and precomputed results accompany the repository, and a single command regenerates the demo assets consumed by the Space.

\vspace{1em}
\footnotesize
_Author: Aravind Kumar Nalukurthi, AI Engineer. This single-page paper accompanies an open-source repository and an interactive Hugging Face Space. Correspondence via GitHub: data-geek-astronomy._
