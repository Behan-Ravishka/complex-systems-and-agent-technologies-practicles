from mesa import Agent, Model
from mesa.time import RandomActivation
from mesa.datacollection import DataCollector
import matplotlib.pyplot as plt

class Customer(Agent):
    def __init__(self, uid, model):
        super().__init__(uid, model)
        self.seat = None

    def step(self):
        if self.seat is not None:          # already has a ticket
            return
        choice = self.random.randrange(self.model.n_seats)
        if self.model.seats[choice] is None:   # seat free -> lock it
            self.model.seats[choice] = self.unique_id
            self.seat = choice
        else:
            self.model.failed += 1         # seat taken -> retry next step

class TicketModel(Model):
    def __init__(self, n_customers=120, n_seats=100):
        super().__init__()
        self.n_seats = n_seats
        self.seats = {i: None for i in range(n_seats)}
        self.failed = 0
        self.schedule = RandomActivation(self)
        for i in range(n_customers):
            self.schedule.add(Customer(i, self))
        self.datacollector = DataCollector(model_reporters={
            "Seats sold": lambda m: sum(v is not None for v in m.seats.values()),
            "Failed attempts": lambda m: m.failed})

    def step(self):
        self.schedule.step()
        self.datacollector.collect(self)

if __name__ == "__main__":
    m = TicketModel()
    for _ in range(30):
        m.step()
    df = m.datacollector.get_model_vars_dataframe()
    print(df.tail())
    sold = df["Seats sold"].iloc[-1]
    print(f"Sold {sold}/100 seats, {120 - sold} customers turned away, "
          f"{m.failed} failed attempts")
    df.plot(title="Ticket sales over time"); plt.xlabel("Step"); plt.show()