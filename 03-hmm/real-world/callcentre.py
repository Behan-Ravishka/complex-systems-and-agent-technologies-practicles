import numpy as np
from hmmlearn import hmm
from mesa import Agent, Model
from mesa.time import RandomActivation

states = ["Happy", "Neutral", "Unhappy"]
obs_names = ["Purchase", "Complaint", "Silence"]

model_hmm = hmm.CategoricalHMM(n_components=3, init_params="")
model_hmm.startprob_ = np.array([0.5, 0.3, 0.2])
model_hmm.transmat_ = np.array([[0.6, 0.3, 0.1],
                                [0.2, 0.5, 0.3],
                                [0.1, 0.4, 0.5]])
model_hmm.emissionprob_ = np.array([[0.7, 0.1, 0.2],
                                    [0.3, 0.2, 0.5],
                                    [0.1, 0.6, 0.3]])

class Customer(Agent):
    def __init__(self, uid, model, name):
        super().__init__(uid, model)
        self.name = name
        self.state = self.random.choice(states)
        self.history = []

    def step(self):
        # the true mood changes over time (hidden from staff)
        probs = model_hmm.transmat_[states.index(self.state)]
        self.state = states[np.random.choice(3, p=probs)]
        # behaviour the call centre can see
        obs = np.random.choice(3, p=model_hmm.emissionprob_[states.index(self.state)])
        self.history.append(int(obs))
        self.model.inbox.append(self)

class Analyst(Agent):
    def step(self):
        while self.model.inbox:
            c = self.model.inbox.pop(0)
            seq = np.array(c.history).reshape(-1, 1)
            _, path = model_hmm.decode(seq, algorithm="viterbi")
            guess = states[path[-1]]
            alert = "  *** ALERT: call customer ***" if guess == "Unhappy" else ""
            print(f"{c.name:8} saw={obs_names[c.history[-1]]:9} "
                  f"guess={guess:8} (true={c.state}){alert}")
            c.model.log.append((c.model.t, c.name, guess == c.state))

class CallCentre(Model):
    def __init__(self):
        super().__init__()
        self.schedule = RandomActivation(self)
        self.inbox, self.log, self.t = [], [], 0
        for i, n in enumerate(["Alice", "Bob", "Carla", "Dev"]):
            self.schedule.add(Customer(i, self, n))
        self.schedule.add(Analyst(100, self))

    def step(self):
        self.t += 1
        print(f"\n--- Day {self.t} ---")
        self.schedule.step()

if __name__ == "__main__":
    np.random.seed(1)
    m = CallCentre()
    for _ in range(8):
        m.step()
    hits = sum(ok for _, _, ok in m.log)
    print(f"\nAnalyst accuracy: {hits}/{len(m.log)} = {hits/len(m.log):.0%}")    & '.\.venv\Scripts\python.exe' '.\03-hmm\real-world\callcentre.py'