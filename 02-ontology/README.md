# Practical 2: Agent Ontology (Mesa + RDFLib)

[← Main README](../README.md) · Practical 2 of 8

**Idea:** an **ontology** is a shared dictionary of knowledge: classes (types), individuals (items) and properties (facts). Agents read and update it while the simulation runs. Here `booking.owl` stores cinema seats and their `isAvailable` value.

## What is in this folder

| Item | What it is |
|------|------------|
| `make_owl.py` | Creates `booking.owl` with `Seat1` to `Seat10`, all available |
| Lecture notebook | `BookingRequestAgent` ×10 and one `BookingAgent` that edits the ontology |
| `booking.owl` | The generated ontology file |
| `real-world/hotel.py` | Hotel booking with room types, prices and a SPARQL query |
| `real-world/hotel.owl` | The ontology written after the hotel run |
| `screenshots/` | Evidence |

## How to run

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install "mesa==2.3.2" rdflib==7.0.0
python make_owl.py                 # creates booking.owl in the current folder
cd real-world
python hotel.py
```

Run the notebook from **inside this folder**, because it reads `booking.owl` from the working directory.

## Lecture practical

| Part | Meaning |
|------|---------|
| Class | A type of thing: `Seat`, `Booking` |
| Individual | One item: `Seat1` to `Seat10` |
| Property | A fact: `isAvailable` (true/false) |
| RDF triple | Subject, property, value |

In step 1 each seat is confirmed once and set to unavailable. Every later request is rejected, so only "is not available" lines remain. One trusted booking agent keeps the truth, which prevents double booking. Changes live in memory unless the graph is saved.

## Real-world use case: hotel room booking

Each room stores type, price per night and availability (3 Single at 80, 3 Double at 120, 2 Suite at 250). Guests arrive with a wanted type, a budget and a number of nights. The front desk runs a **SPARQL** query for the cheapest available room of the right type within budget.

Result: **5 of 12 guests booked, total revenue 1240** (160 + 120 + 240 + 360 + 360). Rejections have two real causes: budget too low (Guest 4: Double, budget 70) and room type sold out (Guest 6: Double, budget 300).
