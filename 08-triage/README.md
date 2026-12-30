# Practical 8: Hospital Triage Assistant (Ollama + LangChain ReAct)

[← Main README](../README.md) · Practical 8 of 8

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Behan-Ravishka/complex-systems-and-agent-technologies-practicles/blob/main/08-triage/Agentic_AI_Explanation_Colab.ipynb)

> ⚠️ **Educational demo only. Not medical advice. Never use it for real patients.**

**Idea:** an agent is given a goal and chooses its own **tools** in a ReAct loop (Thought → Action → Observation). The agent type `zero-shot-react-description` means: no examples (*zero-shot*), the reasoning loop (*ReAct*), and tools chosen only from their written *descriptions*.

```mermaid
flowchart LR
    A[Triage agent llama3.1] --> V[PatientVitals]
    A --> E[EarlyWarningScore]
    A --> S[MedicalGuidelineSearch]
    A --> R[SaveTriageReport]
    E -.calculated by software.-> A
```

## What is in this folder

| Item | What it is |
|------|------------|
| `Agentic_AI_Explanation_Colab.ipynb` | Part 0 setup, Part 1 lecture practical, Part 2 triage board |
| `triage_board.csv`, `tool_call_log.csv` | Outputs of the real-world run |
| `triage_report.txt` | The lecture practical's saved report |
| `triage_reports/` | One report per patient |
| `screenshots/` | Evidence |

## How to run (Google Colab)

1. Open the notebook, choose a **fresh T4 GPU runtime**, and run **Part 0**. The model `llama3.1:latest` is already on Drive from Practical 6, so nothing is downloaded again.
2. Run **Part 1** (lecture), then **Part 2**. In cell 2.3 choose `ALL` or one patient.
3. Files are saved to `Drive/CSAT_Practicals/08-triage/`.

## Changes from the lecture code

* The lecture code sat inside a markdown cell. It is now real code cells.
* `duckduckgo-search` became **`ddgs`**, which current `langchain-community` requires.
* LangChain is pinned to **0.3**, because `initialize_agent` and `Tool` were removed in newer versions.
* Web search is wrapped in `safe_search` so a blocked search cannot crash the agent.
* `handle_parsing_errors=True` and a step limit help a small model that slips on the format.
* Model `llama3` became `llama3.1:latest`, and reports are saved to Drive.

## Lecture results

The agent used all three tools, but the quality was poor. It fetched the vitals several times in a row, repeated the question inside its "Thought", and claimed the patient was **"at high risk of cardiac arrest"**, which the vital signs do not support. The saved "report" was only a *description* of a report (127 bytes). A small model can use tools correctly in form and still fail in substance.

## Real-world use case: emergency-room triage board

Improvements:

1. **Four patients** looked up by ID. Unknown IDs are refused, never guessed.
2. An **early-warning score based on the published NEWS2 chart**, **calculated by software, not by the AI**. The score line at the top of each report is also written by code.
3. A **single-red-flag rule**: one badly abnormal reading raises the alert even if the total is low.
4. **Safety nets:** a failed web search returns a safe message, and software auto-saves a report if the agent forgets.
5. A **tool-call log** and a **ranked triage board**.

| Patient | Score | Band | Reason |
|---------|------:|------|--------|
| P-203 | 16 | HIGH | Confused, low blood pressure, low oxygen, fast breathing |
| P-201 | 6 | MEDIUM | The lecture patient: fever, fast breathing, oxygen 93% |
| P-204 | 3 | LOW-MEDIUM | Oxygen 91% scores 3 alone, so the single-red-flag rule applies |
| P-202 | 0 | LOW | Twisted ankle, normal vitals |

**What the log shows:** the agent made **36 tool calls** for 4 patients (about 14 were needed). Only P-203 finished cleanly (6 calls). The other three used exactly 10 calls, the step limit. It searched guidelines for low-risk patients against the instruction and saved P-204's report twice. Every patient still got a **correct** report, because the score, band and response were written by software. **The AI explains, the software calculates.**

## Limitations

The patients are invented and the score is a simplified version of a real chart. The board's `agent` column shows "ok" even when a run stopped at the step limit. A clinician must review every output.
