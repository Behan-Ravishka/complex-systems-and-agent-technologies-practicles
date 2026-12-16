from mesa import Agent, Model
from mesa.time import RandomActivation
from rdflib import Graph, Namespace, Literal, RDF, RDFS, XSD

H = Namespace("http://example.org/hotel.owl#")

def build_hotel():
    g = Graph(); g.bind("h", H)
    for c in ["Room", "Guest"]:
        g.add((H[c], RDF.type, RDFS.Class))
    n = 1
    for rtype, price, count in [("Single", 80, 3), ("Double", 120, 3), ("Suite", 250, 2)]:
        for _ in range(count):
            r = H[f"Room{n}"]
            g.add((r, RDF.type, H.Room))
            g.add((r, H.hasType, Literal(rtype)))
            g.add((r, H.pricePerNight, Literal(price, datatype=XSD.integer)))
            g.add((r, H.isAvailable, Literal(True, datatype=XSD.boolean)))
            n += 1
    return g

class Guest(Agent):
    def __init__(self, uid, model):
        super().__init__(uid, model)
        self.want = self.random.choice(["Single", "Double", "Suite"])
        self.budget = self.random.choice([70, 100, 150, 300])
        self.nights = self.random.randint(1, 4)

    def step(self):
        self.model.front_desk(self)

class HotelModel(Model):
    def __init__(self, n_guests=12):
        super().__init__()
        self.graph = build_hotel()
        self.revenue = 0
        self.schedule = RandomActivation(self)
        for i in range(1, n_guests + 1):
            self.schedule.add(Guest(i, self))

    def front_desk(self, guest):
        q = """PREFIX h: <http://example.org/hotel.owl#>
        SELECT ?room ?price WHERE {
          ?room h:hasType "%s" ; h:pricePerNight ?price ; h:isAvailable true .
          FILTER(?price <= %d) } ORDER BY ?price LIMIT 1""" % (guest.want, guest.budget)
        rows = list(self.graph.query(q))
        if rows:
            room, price = rows[0]
            self.graph.set((room, H.isAvailable, Literal(False, datatype=XSD.boolean)))
            total = int(price) * guest.nights
            self.revenue += total
            print(f"Guest {guest.unique_id}: wants {guest.want} (budget {guest.budget}) "
                  f"-> BOOKED {room.split('#')[-1]} for {guest.nights} nights = {total}")
        else:
            print(f"Guest {guest.unique_id}: wants {guest.want} (budget {guest.budget}) "
                  f"-> REJECTED (no matching room)")

    def step(self):
        self.schedule.step()

if __name__ == "__main__":
    m = HotelModel()
    m.step()
    print(f"\nTotal revenue: {m.revenue}")
    m.graph.serialize("hotel.owl", format="xml")