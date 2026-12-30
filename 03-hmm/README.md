# Practical 3: Hidden Markov Model + Mesa

[← Main README](../README.md) · Practical 3 of 8

**Idea:** staff cannot see how a customer feels, only what the customer does. A **Hidden Markov Model (HMM)** infers the hidden mood from visible behaviour.

## What is in this folder

| Item | What it is |
|------|------------|
| Lecture notebook | Customers and a service agent: one observation at a time |
| `real-world/callcentre.py` | Call-centre analysis with history and alerts |
| `screenshots/` | Evidence |

## How to run

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install "mesa==2.3.2" hmmlearn numpy rdflib
python real-world/callcentre.py
```

Mesa 2.x is required because the code uses `mesa.time`.

## The model

* **Hidden states:** Happy, Neutral, Unhappy
* **Observations:** Purchase, Complaint, Silence
* **Decoding:** Viterbi

| | Happy | Neutral | Unhappy |
|---|---|---|---|
| Start probability | 0.5 | 0.3 | 0.2 |

| From → To (daily change) | Happy | Neutral | Unhappy |
|---|---|---|---|
| Happy | 0.6 | 0.3 | 0.1 |
| Neutral | 0.2 | 0.5 | 0.3 |
| Unhappy | 0.1 | 0.4 | 0.5 |

| Mood → behaviour | Purchase | Complaint | Silence |
|---|---|---|---|
| Happy | 0.7 | 0.1 | 0.2 |
| Neutral | 0.3 | 0.2 | 0.5 |
| Unhappy | 0.1 | 0.6 | 0.3 |

## Lecture practical

With one observation the answer is always the same: Purchase → Happy, Complaint → Unhappy, Silence → Neutral. For a complaint: Happy 0.5 × 0.1 = 0.05, Neutral 0.3 × 0.2 = 0.06, Unhappy 0.2 × 0.6 = 0.12, so Unhappy wins. A customer whose true mood never changes still gets a jumping guess, which is the weakness.

## Real-world use case: call-centre alerts

Improvements: moods **change day by day**, the analyst keeps each customer's **history** and decodes the whole sequence, and an **ALERT** fires when the guess is Unhappy.

Result over 8 days: **21 of 31 guesses correct (68%)**, against 33% for random guessing among three moods.

* **False alarm:** Carla complained on Day 6 and triggered an alert although she was Happy.
* **Missed customers:** Alice and Dev were Unhappy but silent on Days 4 and 6, so the model said Neutral. Silence is produced by every mood, so it is the hardest signal.

## Known limitation

Customers and the analyst act in random order, so some days show fewer or more than four results and a repeated customer is counted twice. Keeping the analyst outside the scheduler and calling it after the customers (`self.schedule.step()` then `self.analyst.step()`) gives exactly four results per day.