import random
import numpy as np
import matplotlib.pyplot as plt
from collections import deque
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Input
from tensorflow.keras.optimizers import Adam

random.seed(0); np.random.seed(0)

# ---------- Warehouse layout (6 x 6) ----------
N = 6
START, GOAL = (0, 2), (5, 2)                      # robot start -> packing station
SHELVES = {(2, 1), (2, 3), (2, 4), (2, 5)}        # blocked cells
HAZARDS = {(2, 2)}                                # wet floor: passable but dangerous
HAZARD_PENALTY = 2                                # try 2 later to see riskier behaviour
# Row 2 is a wall of shelves with two gaps: (2,2) is short but hazardous,
# (2,0) is safe but needs a longer detour.

ACTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]      # up, down, left, right

def env_step(s, a):
    r, c = s[0] + ACTIONS[a][0], s[1] + ACTIONS[a][1]
    if not (0 <= r < N and 0 <= c < N) or (r, c) in SHELVES:
        return s, -3, False                       # bump into wall/shelf: stay, penalty
    if (r, c) == GOAL:
        return (r, c), 20, True
    if (r, c) in HAZARDS:
        return (r, c), -1 - HAZARD_PENALTY, False
    return (r, c), -1, False

def enc(s):
    v = np.zeros(N * N, dtype=np.float32)
    v[s[0] * N + s[1]] = 1
    return v

# ---------- DQN with experience replay + target network ----------
def build():
    m = Sequential([Input(shape=(N * N,)),
                    Dense(64, activation="relu"),
                    Dense(64, activation="relu"),
                    Dense(4)])
    m.compile(optimizer=Adam(0.001), loss="mse")
    return m

model, target = build(), build()
target.set_weights(model.get_weights())
memory = deque(maxlen=5000)
EPISODES, MAX_STEPS, BATCH, GAMMA = 400, 60, 32, 0.95
eps, eps_min, eps_decay = 1.0, 0.05, 0.99

def learn():
    batch = random.sample(memory, BATCH)
    S  = np.array([b[0] for b in batch]); A = np.array([b[1] for b in batch])
    R  = np.array([b[2] for b in batch], dtype=np.float32)
    S2 = np.array([b[3] for b in batch]); D = np.array([b[4] for b in batch], dtype=np.float32)
    q = np.array(model.predict_on_batch(S))
    q_next = np.array(target.predict_on_batch(S2)).max(axis=1)
    q[np.arange(BATCH), A] = R + GAMMA * q_next * (1 - D)
    model.train_on_batch(S, q)

rewards = []
for ep in range(EPISODES):
    s, total = START, 0
    for t in range(MAX_STEPS):
        if random.random() < eps:
            a = random.randrange(4)
        else:
            a = int(np.argmax(model.predict_on_batch(enc(s)[None, :])[0]))
        s2, r, done = env_step(s, a)
        memory.append((enc(s), a, r, enc(s2), done))
        total += r
        s = s2
        if len(memory) >= BATCH:
            learn()
        if done:
            break
    eps = max(eps_min, eps * eps_decay)
    if ep % 5 == 0:
        target.set_weights(model.get_weights())
    rewards.append(total)
    if (ep + 1) % 20 == 0:
        print(f"Episode {ep+1}/{EPISODES}  reward={total:6.1f}  "
              f"avg(last 20)={np.mean(rewards[-20:]):6.1f}  epsilon={eps:.2f}")

# ---------- Test the trained robot (no exploration) ----------
s, path, total = START, [START], 0
for _ in range(40):
    a = int(np.argmax(model.predict_on_batch(enc(s)[None, :])[0]))
    s, r, done = env_step(s, a)
    path.append(s); total += r
    if done:
        break
hazards_hit = sum(p in HAZARDS for p in path)
print(f"\nTest: reached goal={path[-1]==GOAL}, steps={len(path)-1}, "
      f"hazards entered={hazards_hit}, total reward={total}")
print("Path:", path)

# ---------- Figures ----------
fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(rewards, alpha=0.3, label="reward per episode")
ma = np.convolve(rewards, np.ones(20) / 20, mode="valid")
ax.plot(range(19, len(rewards)), ma, label="moving average (20)")
ax.set_xlabel("Episode"); ax.set_ylabel("Total reward"); ax.set_title("Robot learning curve")
ax.legend(); fig.tight_layout(); fig.savefig("learning_curve.png", dpi=150)

fig, ax = plt.subplots(figsize=(5, 5))
ax.set_xlim(-0.5, N - 0.5); ax.set_ylim(N - 0.5, -0.5); ax.set_aspect("equal")
ax.set_xticks(range(N)); ax.set_yticks(range(N)); ax.grid(True)
for (r, c) in SHELVES: ax.add_patch(plt.Rectangle((c-.5, r-.5), 1, 1, color="grey"))
for (r, c) in HAZARDS: ax.add_patch(plt.Rectangle((c-.5, r-.5), 1, 1, color="red", alpha=.5))
ax.add_patch(plt.Rectangle((GOAL[1]-.5, GOAL[0]-.5), 1, 1, color="green", alpha=.5))
ys, xs = zip(*path)
ax.plot(xs, ys, "o-", color="blue")
ax.text(START[1], START[0] - 0.3, "START", ha="center", va="center", fontsize=9)
ax.text(GOAL[1], GOAL[0] + 0.3, "GOAL", ha="center", va="center", fontsize=9)
ax.set_title("Warehouse layout\n(grey=shelf, red=hazard, green=packing station)", fontsize=9)
fig.savefig(f"robot_path_penalty{HAZARD_PENALTY}.png", dpi=150)
print("Saved learning_curve.png and robot_path.png")