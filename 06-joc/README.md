# Practical 6: Multi-Agent Joint Operations Center (LangGraph + Ollama)

[← Main README](../README.md) · Practical 6 of 8

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Behan-Ravishka/complex-systems-and-agent-technologies-practicles/blob/main/06-joc/Defense_Multi_Agent_LLM_fast_Colab.ipynb)

**Idea:** instead of one AI doing everything, **eight specialised agents in six steps** each do one job and hand over to the next, like a command centre. Built with **LangGraph** (workflow), **LangChain** and **Ollama** (local language model).

```mermaid
flowchart TD
    R[Mission report] --> P[Parallel layer: ISR + Cyber + Logistics]
    P --> T[Threat agent]
    T --> PL[Planner agent]
    PL --> D[Debate agent]
    D --> G[Governance agent]
    G --> C[Commander agent]
    C --> H{Human: Approve or Reject}
```

The slides put Governance before Debate, but the lecture code runs **Debate first**, so Governance reviews the plan after it has been challenged.

## What is in this folder

| Item | What it is |
|------|------------|
| `Defense_Multi_Agent_LLM_fast_Colab.ipynb` | Part 0 setup, Part 1 lecture practical, Part 2 disaster-response version |
| Lecture Streamlit app (local run) | The lecture UI used for Screenshots 22 to 25 |
| `audit_log.csv`, `lecture_run.json`, `reports/` | Outputs saved from Colab |
| `screenshots/` | Evidence |

## How to run (Google Colab)

1. Open the notebook in Colab and choose **Runtime ▸ Change runtime type ▸ T4 GPU**.
2. Run **Part 0** top to bottom: GPU check, mount Drive, install Ollama, start the server, download `llama3.1:latest` into Drive (first time only, about 5 GB), verify (`ollama ps` should show **100% GPU**), install packages.
3. Run **Part 1** (lecture) then **Part 2** (real-world). In cell 2.3 pick *Flood* or *Earthquake*, then record the decision in cell 2.4.

The model downloads on Google's servers and stays on Drive, so later sessions do not download it again. Results are saved to `Drive/CSAT_Practicals/06-joc/`.

Lecture Streamlit app, local: install [Ollama](https://ollama.com), run `ollama pull qwen2.5:0.5b`, then `streamlit run app.py`.

## Changes from the lecture setup

| Setting | Lecture | This notebook | Why |
|---------|---------|---------------|-----|
| Model | `gemma3:12b` / `qwen2.5:0.5b` | `llama3.1:latest` | Fits a T4 |
| `num_ctx` | 2048 | 8192 | The Commander prompt can exceed 2048 tokens |
| `num_thread` | 8 | 2 | Free Colab has 2 CPU cores |
| UI | Streamlit | Notebook cells | Runs inside Colab |

The agents and the graph are the lecture code, unchanged.

## Lecture results

* The small local model followed the briefing format but **invented details** (tank types) and gave **four different threat ratings**.
* In a second run, Governance and the Commander **refused**, yet Approve/Reject still appeared. One agent's failure travelled down the chain.
* On Colab the six-stage pipeline finished in **124 seconds**. The first model call took 173.6 seconds because Ollama loaded the 4.9 GB model from Drive.

## Real-world use case: disaster-response command centre

Improvements: a **scenario dropdown**, a **threat-level colour badge** (if several levels appear, the most severe wins), a **quality gate** that retries empty or refused answers and flags the failing agent, an **audit log** of the human decision, and an exported **text report**.

| Scenario | Threat | Governance | Time |
|----------|--------|------------|-----:|
| Flood | ORANGE | APPROVED | 87 s |
| Earthquake | ORANGE | REQUIRES HUMAN REVIEW | 91 s |

No agent failed the quality gate in either run. Governance was more cautious for the earthquake (140 injured, about 60,000 people nearby).

## Limitations

Everything is decision support, the scenario data is invented, and a human must always decide.
