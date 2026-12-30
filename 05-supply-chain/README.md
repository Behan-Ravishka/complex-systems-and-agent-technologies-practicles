# Practical 5: Multi-Agent Supply Chain with Q-Learning

[← Main README](../README.md) · Practical 5 of 8

**Idea:** a supply chain is a team of agents (Factory, Distributor, Retailer, Customer) that talk through **messages**. The retailer uses **Q-learning** to decide how many items to order each day.

## What is in this folder

| Item | What it is |
|------|------------|
| Lecture notebook | Message passing, supply-chain ontology graph, Q-learning retailer |
| `real-world/retail_replenishment.py` | Retail stock replenishment compared with fixed rules |
| `screenshots/` | Evidence |

## How to run

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install numpy matplotlib networkx
python real-world/retail_replenishment.py     # about 1 second, saves replenishment_results.png
```

## Lecture practical

State = stock on the shelf, action = order 0, 2, 4 or 6, reward = 10 per item sold minus 1 per item left over.

The profit chart is mostly zero with spikes. The cause: **the delivery arrives after the day's sales, and the learning step reads the stock before the delivery lands**, so an order never changes that day's reward. In my run of the lecture code, 173 of 200 days started with an empty shelf. The timing of rewards decides whether anything is learned.

## Real-world use case: retail stock replenishment

| Rule | Value |
|------|-------|
| Selling price / purchase cost | 10 / 6 |
| Holding cost | 1 per unit per day |
| Lost-sale penalty | 2 per unit |
| Shelf space | 10 units |
| Demand | 1 to 4 per day |

Improvements: delivery **before opening**, real money rules, a distributor that **never loses an order** (it restocks from the factory, then delivers), and a fair comparison on the **same 1000 test days**.

| Policy | Avg profit/day | Demand met |
|--------|---------------:|-----------:|
| **Learning retailer (Q-learning)** | **7.66** | 91% |
| Rule: reorder 4 when stock < 3 | 7.60 | 98% |
| Fixed: order 2 every day | 6.38 | 80% |
| Fixed: order 4 every day | −6.49 | 100% |

Learned rule: stock 0 → order 4, stock 1 → order 2, stock 2 or more → order 0. The retailer trades some service for profit because the lost-sale penalty is small.

## Limitations

Demand is simple and delivery is instant. Real shops face delays, weekends and seasons, which need a bigger state.
