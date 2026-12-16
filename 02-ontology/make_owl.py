from rdflib import Graph, Namespace, Literal, RDF, OWL, RDFS, XSD
NS = Namespace("http://example.org/booking.owl#")
g = Graph(); g.bind("", NS)
g.add((NS.Seat, RDF.type, OWL.Class))
g.add((NS.Booking, RDF.type, OWL.Class))
g.add((NS.isAvailable, RDF.type, OWL.DatatypeProperty))
g.add((NS.isAvailable, RDFS.domain, NS.Seat))
g.add((NS.isAvailable, RDFS.range, XSD.boolean))
for i in range(1, 11):
    s = NS[f"Seat{i}"]
    g.add((s, RDF.type, NS.Seat))
    g.add((s, NS.isAvailable, Literal(True, datatype=XSD.boolean)))
g.serialize("booking.owl", format="xml")
print("booking.owl created")