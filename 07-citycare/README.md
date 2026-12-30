# Practical 7: CityCare Multi-Agent Registration (LangChain)

[← Main README](../README.md) · Practical 7 of 8

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Behan-Ravishka/complex-systems-and-agent-technologies-practicles/blob/main/07-citycare/citycare_hospital_multi_agent_FIXED.ipynb)

**Idea:** an **agentic AI** works in a loop: **Thought → Action → Observation**, repeated until a Final Answer. A hospital registers a patient with **seven agents**: one Coordinator and six specialists. The practical runs **offline** with a built-in "mock brain" that speaks the same format as a real model. No API key is needed.

```mermaid
flowchart LR
    C[Coordinator] --> I[Intake] --> T[Triage] --> R[Routing] --> S[Scheduling] --> N[Insurance] --> M[Messaging]
    I -.-> DB[(Shared hospital database)]
    T -.-> DB
    R -.-> DB
    S -.-> DB
    N -.-> DB
    M -.-> DB
```

| Agent | Owns | Forbidden from |
|-------|------|----------------|
| Intake | Identity, patient ID | Medicine, money |
| Triage | Urgency score | Doctors, money |
| Routing | Department, doctor | Booking |
| Scheduling | Calendar slots | Money |
| Insurance | Policy, bill | Booking |
| Messaging | SMS, instructions | Changing data |

## What is in this folder

| Item | What it is |
|------|------------|
| `citycare_hospital_multi_agent_FIXED.ipynb` | Lecture notebook with the bug fix, plus **Part B** (real-world) |
| `registrations_summary.csv`, `sms_log.csv` | Output of the busy-morning batch |
| `screenshots/` | Evidence |

## How to run

**Colab (CPU is enough) or local.** Use a fresh runtime or virtual environment:

```bash
pip install "langchain>=0.2,<0.4" langchain-core pandas
```

Keep the version pin: newer LangChain versions change the agent classes. Run all cells in order. Part A is the lecture demo, Part B is the real-world version.

## Problem found and fixed

My first run stopped with *"Agent stopped due to iteration limit"*. The helper `grab()` used the pattern `([^|;]+)`, which let a value run past the end of the line and **corrupted the doctor name** passed to the booking tool. Adding `\n` fixes it:

```python
hits = re.findall(rf"{key}=([^|;\n]+)", text, flags=re.IGNORECASE)
```

## Lecture results

| Patient | Result |
|---------|--------|
| Ravi Menon (chest pain) | EMERGENCY → Emergency Medicine, Dr. Rao, IMMEDIATE, pays 100 |
| Priya Sharma (high fever) | HIGH → General Medicine, Dr. Iyer, Mon 10:00, pays 200 |
| Arav Kumar (age 8, knee) | Pediatrics, Dr. Nair, Mon 09:00, pays 500 (the child rule comes before symptoms) |
| Meera Iyer (checkup) | General Medicine, Dr. Iyer, Wed 11:00, pays 500 |

## Real-world use case: online clinic appointment desk

The lecture version has a flaw: when a department is **full**, it still prints "REGISTRATION COMPLETE" and sends a **false confirmation**. Part B adds a **waiting-list tool**, **honest SMS messages** (confirmation only for real bookings), a **busy-morning batch** of 8 patients with a summary table, and **CSV export**.

| Patient | Department | Slot | Pays | SMS |
|---------|-----------|------|-----:|-----|
| Nimal Silva (8) | Pediatrics | Mon 09:00 | 500 | confirmation |
| Kamal Fernando (58) | Emergency Medicine | IMMEDIATE | 200 | confirmation |
| Asha Perera (34) | Orthopedics | Mon 15:00 | 100 | confirmation |
| Dilini Jayasuriya (45) | Cardiology | Mon 11:00 | 100 | confirmation |
| Ruwan Bandara (52) | Cardiology | Wed 10:00 | 500 | confirmation |
| Sanduni Weerasinghe (39) | Cardiology | Fri 12:00 | 200 | confirmation |
| Tharindu Gunawardena (61) | Cardiology | WAITLIST #1 | 100 | waiting-list notice |
| Malini Rathnayake (47) | Cardiology | WAITLIST #2 | 500 | waiting-list notice |

Check: **6 booked, 2 waitlisted, 6 confirmation SMS, 2 waiting-list SMS, "Confirmations match real bookings: True".**

## Limitations

The brain is rule-based, not a real language model, and the waiting list does not fill automatically when a slot is cancelled.
