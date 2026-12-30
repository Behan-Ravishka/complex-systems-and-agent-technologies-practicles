# Practical 4: Deep Q-Network (DQN) in a GridWorld

[← Main README](../README.md) · Practical 4 of 8

**Idea:** reinforcement learning teaches an agent by trial and error. A **DQN** uses a small neural network to predict how good each move is from each position.

## What is in this folder

| Item | What it is |
|------|------------|
| Lecture notebook | 5 × 5 grid, start (0,0), goal (4,4), obstacles at (1,1), (2,2), (3,3) |
| `real-world/warehouse_robot.py` | Warehouse robot with shelves, a hazard, replay and a target network |
| `screenshots/` | Evidence |

## How to run

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install tensorflow numpy matplotlib
cd real-world
python warehouse_robot.py          # about 1 to 3 minutes
```

The script saves the learning curve and the robot path as PNG files.

## Lecture practical

| Term | Value |
|------|-------|
| State | Position as 25 numbers (one per cell) |
| Actions | Up, down, left, right |
| Reward | +10 goal, −10 obstacle, −1 per step |
| Epsilon | 1.0 down to 0.01 |
| Gamma | 0.99 |
| Episodes | 500 |

Result: **8 steps, total reward 3**, the shortest possible route, avoiding every obstacle.

## Real-world use case: warehouse robot

A robot must reach the packing station through a shelf wall with two gaps: a short one with a wet floor (hazard) and a longer safe detour.

| Setting | Value |
|---------|-------|
| Grid | 6 × 6, start (0,2), goal (5,2) |
| Shelves (blocked) | (2,1), (2,3), (2,4), (2,5) |
| Hazard | (2,2), penalty 8 (passable) |
| Rewards | −1 step, −3 bump, +20 goal |
| Replay / target network | Memory 5000, batch 32, target synced every 5 episodes |
| Episodes | 400, gamma 0.95 |

Result with penalty 8: **9 steps, 0 hazards, reward 12** (the best possible). The robot takes the detour because the shortcut would score only 8.

**Experiment:** with `HAZARD_PENALTY = 2` the robot takes the **5-step shortcut** through the wet floor and scores 14. The break-even penalty is 4. The reward design decides how safe the behaviour is.