"""retail stock replenishment with Q-learning.
Compares a learning retailer with simple fixed rules on a realistic profit formula."""
import random
import numpy as np
import matplotlib.pyplot as plt

random.seed(1); np.random.seed(1)

# ---------- Money rules of a real shop ----------
PRICE, COST, HOLD, LOST = 10, 6, 1, 2   # sell price, buy cost, holding cost/unit/day, penalty per lost sale
MAX_STOCK = 10                          # shelf space
ACTIONS = [0, 2, 4, 6]                  # how many units to order today

# ---------- Small messaging framework (same idea as the lecture) ----------
class Message:
    def __init__(self, to, sender, content):
        self.to, self.sender, self.content = to, sender, content

class Messaging:
    def __init__(self):
        self.agents, self.queue = {}, []
    def add(self, *agents):
        for a in agents:
            self.agents[a.name] = a
            a.bus = self
    def dispatch(self):
        while self.queue:                                  # keep going until all replies are done
            batch, self.queue = self.queue, []
            for m in batch:
                self.agents[m.to].receive(m)

class Agent:
    def __init__(self, name, stock=0):
        self.name, self.stock, self.bus = name, stock, None
    def send(self, to, **content):
        self.bus.queue.append(Message(to, self.name, content))

class Factory(Agent):
    def receive(self, m):                                  # the factory can always deliver
        self.send(m.sender, type="delivery", qty=m.content["qty"])

class Distributor(Agent):
    def __init__(self, name, stock):
        super().__init__(name, stock)
        self.pending = []                                  # orders waiting for stock
    def receive(self, m):
        c = m.content
        if c["type"] == "order":
            self.pending.append((m.sender, c["qty"]))
            if self.stock < sum(q for _, q in self.pending):
                self.send("Factory", type="order", qty=20)  # restock in bulk
        else:
            self.stock += c["qty"]                         # delivery from the factory
        while self.pending and self.stock >= self.pending[0][1]:
            who, q = self.pending.pop(0)
            self.stock -= q
            self.send(who, type="delivery", qty=q)         # the lecture version lost this order

class Retailer(Agent):
    def __init__(self, name, policy):
        super().__init__(name, stock=3)
        self.policy = policy
    def receive(self, m):
        if m.content["type"] == "delivery":
            self.stock = min(MAX_STOCK, self.stock + m.content["qty"])   # extra units do not fit
    def day(self, demand):
        s = self.stock
        a = self.policy(s)
        if a:
            self.send("Distributor", type="order", qty=a)
        self.bus.dispatch()                                # delivery arrives BEFORE the shop opens
        sold = min(self.stock, demand)
        lost = demand - sold
        self.stock -= sold
        profit = sold * PRICE - a * COST - self.stock * HOLD - lost * LOST
        return s, a, profit, self.stock, lost

# ---------- Q-learning brain ----------
class QPolicy:
    def __init__(self):
        self.q = np.zeros((MAX_STOCK + 1, len(ACTIONS)))
        self.eps = 1.0
    def act(self, s):
        if random.random() < self.eps:
            return random.choice(ACTIONS)
        return ACTIONS[int(np.argmax(self.q[s]))]
    def greedy(self, s):
        return ACTIONS[int(np.argmax(self.q[s]))]
    def learn(self, s, a, r, s2, alpha=0.1, gamma=0.9):
        i = ACTIONS.index(a)
        self.q[s, i] += alpha * (r + gamma * self.q[s2].max() - self.q[s, i])

def run(policy_fn, demands, learner=None):
    bus = Messaging()
    shop = Retailer("Retailer", policy_fn)
    bus.add(Factory("Factory"), Distributor("Distributor", 20), shop)
    profits, lost_total = [], 0
    for d in demands:
        s, a, p, s2, lost = shop.day(int(d))
        if learner:
            learner.learn(s, a, p, s2)
            learner.eps = max(0.05, learner.eps * 0.999)
        profits.append(p); lost_total += lost
    return np.array(profits), lost_total

# ---------- 1) Train ----------
brain = QPolicy()
train_profit, _ = run(brain.act, np.random.choice([1, 2, 3, 4], 6000), learner=brain)

# ---------- 2) Compare on the SAME 1000 test days ----------
test_days = np.random.choice([1, 2, 3, 4], 1000)
policies = {
    "Learning retailer (Q-learning)": brain.greedy,
    "Rule: reorder 4 when stock < 3": lambda s: 4 if s < 3 else 0,
    "Fixed: order 2 every day": lambda s: 2,
    "Fixed: order 4 every day": lambda s: 4,
}
results = {}
print(f"{'Policy':34}{'Avg profit/day':>16}{'Demand met':>12}")
for name, fn in policies.items():
    prof, lost = run(fn, test_days)
    results[name] = prof
    print(f"{name:34}{prof.mean():16.2f}{1 - lost / test_days.sum():12.0%}")

print("\nWhat the learning retailer decided (stock on shelf -> units to order):")
for s in range(0, 7):
    print(f"  stock {s} -> order {brain.greedy(s)}")

# ---------- 3) Charts ----------
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ma = np.convolve(train_profit, np.ones(100) / 100, mode="valid")
ax[0].plot(ma); ax[0].set_title("Training: average daily profit (100-day average)")
ax[0].set_xlabel("Training day"); ax[0].set_ylabel("Profit per day"); ax[0].grid(alpha=.3)
for name, prof in results.items():
    ax[1].plot(np.cumsum(prof), label=name)
ax[1].set_title("Test: cumulative profit over 1000 days")
ax[1].set_xlabel("Day"); ax[1].set_ylabel("Total profit"); ax[1].legend(fontsize=8); ax[1].grid(alpha=.3)
fig.tight_layout(); fig.savefig("replenishment_results.png", dpi=150)
plt.show()
