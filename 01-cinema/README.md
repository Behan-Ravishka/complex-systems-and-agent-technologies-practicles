# Practical 1: Cinema Seat Booking (Mesa)

[← Main README](../README.md) · Practical 1 of 8

**Idea:** many small agents following simple rules produce behaviour nobody programmed directly. Here customers (agents) try to book seats in a cinema hall using the **Mesa** library.

## What is in this folder

| Item | What it is |
|------|------------|
| Lecture notebook | 15 customers, a 10 × 10 `MultiGrid` of seats, `RandomActivation`, `DataCollector` |
| `real-world/ticket_sales.py` | Online ticket sales: 120 customers compete for 100 seats with seat locking |
| `screenshots/` | Evidence, named after the booklet screenshot numbers |

## How to run

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install "mesa==2.3.2" numpy matplotlib
python real-world/ticket_sales.py
```

Open the lecture notebook in Jupyter or VS Code and run `model.step()` once, then 20 times.

## Lecture practical

| Mesa part | Meaning here |
|-----------|--------------|
| `CustomerAgent` | One customer who picks a random seat |
| `CinemaModel` | The cinema hall |
| `MultiGrid` | The 10 × 10 seat map |
| `RandomActivation` | Customers act in random order each step |
| `DataCollector` | Records each booking result |

* **1 step:** all 15 customers booked (only 15 of 100 cells are occupied, so clashes are rare).
* **20 steps:** some bookings fail when a random seat is already taken.
* **Weakness:** the original code never locks a seat, so a seat can be booked twice.

## Real-world use case: online ticket sales

Improvements: seats are **locked once sold**, **120 customers** compete for **100 seats**, and the model counts seats sold and failed attempts over time.

Result after 30 steps: **100/100 seats sold, 20 customers turned away, 695 failed attempts.** The sold-seat line flattens at 100 by about step 10, while failed attempts keep rising because the 20 customers without seats retry every step. Real systems limit retries and offer a waiting list.
