# Complex Systems and Agent Technology: Practical Portfolio

Eight practicals from the **Complex Systems and Agent Technology** module. Each practical is run as taught in the lectures and then **extended into one real-world use case**.
Every folder contains the code, a README with step-by-step run instructions, my own screenshots as evidence, and the results.

> 🎥 **Video demonstration:** https://drive.google.com/file/d/12JbMeyE_T26ETMCV90rld9ohCSzoNe1l/view?usp=drive_link
> 📄 **Booklet (PDF):** (https://drive.google.com/file/d/1v5ukELF_iXhe9H-YqPi6Xgz5r26VY4uH/view?usp=sharing)

## The eight practicals

| # | Practical | Real-world use case | Runs on |
|---|-----------|---------------------|---------|
| 1 | [Cinema seat booking (Mesa)](01-cinema/) | Online ticket sales with seat locking | Local |
| 2 | [Agent ontology (Mesa + RDFLib)](02-ontology/) | Hotel room booking with SPARQL | Local |
| 3 | [Hidden Markov Model + Mesa](03-hmm/) | Call-centre unhappy-customer alerts | Local |
| 4 | [Deep Q-Network GridWorld](04-dqn/) | Warehouse robot avoiding hazard zones | Local (TensorFlow) |
| 5 | [Supply-chain Q-learning](05-supply-chain/) | Retail stock replenishment | Local |
| 6 | [Multi-agent Joint Operations Center (LangGraph + Ollama)](06-joc/) | Disaster-response command centre | Google Colab (T4 GPU) |
| 7 | [CityCare multi-agent registration (LangChain)](07-citycare/) | Online clinic appointment desk | Colab CPU or local (offline) |
| 8 | [Hospital triage assistant (Ollama + ReAct)](08-triage/) | Emergency-room triage board | Google Colab (T4 GPU) |

Practicals 6 and 8 use a **free Colab T4 GPU** and the model `llama3.1:latest`, stored once on Google Drive, so nothing large is downloaded over a home connection.

## Repository structure

```text
.
├── README.md                 <- main README
├── 01-cinema/                code, README, screenshots/, real-world/
├── 02-ontology/
├── 03-hmm/
├── 04-dqn/
├── 05-supply-chain/
├── 06-joc/
├── 07-citycare/
└── 08-triage/
```

Each folder has the same layout: lecture practical, a `real-world/` upgrade (or a Part 2 inside the notebook for 6 to 8), with evidences.

## Environments and versions

| Practicals | Key libraries | Notes |
|------------|---------------|-------|
| 1, 2, 3 | `mesa==2.3.2`, `numpy`, `matplotlib`; `rdflib==7.0.0` (2); `hmmlearn` (3) | Mesa 3 removed `mesa.time`, so keep Mesa 2.x |
| 4 | `tensorflow`, `numpy`, `matplotlib` | Real-world version trains in 1 to 3 minutes on a laptop CPU |
| 5 | `numpy`, `matplotlib`, `networkx` | |
| 6 | `langgraph`, `langchain`, `langchain-ollama`, Ollama with `llama3.1:latest` | Colab T4 + Google Drive |
| 7 | `langchain>=0.2,<0.4` (tested with 0.3.30) | Offline mock model, no API key |
| 8 | `langchain>=0.2,<0.4`, `langchain-community<0.4`, `ddgs`, Ollama with `llama3.1:latest` | Colab T4 + Google Drive |

Python 3.10 to 3.12 is recommended (tested with 3.12). Use a **separate virtual environment or a fresh Colab runtime for each practical**, because the practicals need different library versions.

Local quick start (Windows, from the repository folder):

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install "mesa==2.3.2" numpy matplotlib      # then add what the practical's README lists
```

## What each real-world version teaches

1. **Cinema → ticket sales:** locking a resource stops double booking, and retries waste effort.
2. **Ontology → hotel:** meaning (types, prices) lets agents query instead of hard-coding.
3. **HMM → call centre:** using history beats judging one event, but silence stays ambiguous.
4. **DQN → warehouse robot:** reward design decides how safe the behaviour is (penalty 8 detours, penalty 2 takes the risk).
5. **Q-learning → retail:** the timing of rewards decides whether anything is learned.
6. **LangGraph → disaster response:** checks between agents (quality gate) and an audit log catch failures.
7. **LangChain agents → clinic desk:** a waiting list stops false confirmations.
8. **ReAct → triage board:** the AI explains, the software calculates.

## Honest notes

* All data is **simulated**. Nothing here is validated for real operations.
* Practicals 7 and 8 are **educational demos**, not medical advice or clinical tools.
* The large `ollama_models` folder is **not** in this repository. It lives on Google Drive.

Author: [@Behan-Ravishka](https://github.com/Behan-Ravishka)
