#!/usr/bin/env python3
"""Export build/fcgo.ttl to ../ontology/ (Turtle, RDF/XML) and ../docs/term-index.csv."""
import rdflib, csv, shutil
from rdflib.namespace import RDFS, OWL, RDF, SKOS
F = "https://leger.ca/fcgo/"
g = rdflib.Graph(); g.parse("build/fcgo.ttl")
shutil.copy("build/fcgo.ttl", "../ontology/fcgo.ttl")
g.serialize("../ontology/fcgo.owl", format="xml")
def lab(s, lang):
    return next((str(l) for l in g.objects(s, RDFS.label) if l.language == lang), "")
def ann(s, p): return str(g.value(s, rdflib.URIRef(F + p)) or "")
name = lambda x: lab(x, "en") if str(x).startswith(F) else str(x).rsplit("/", 1)[-1]
rows = []
for s in sorted(set(g.subjects(RDF.type, OWL.Class)) | set(g.subjects(RDF.type, OWL.NamedIndividual)) | set(g.subjects(RDF.type, OWL.ObjectProperty))):
    if not str(s).startswith(F): continue
    kind = "class" if (s, RDF.type, OWL.Class) in g else "individual" if (s, RDF.type, OWL.NamedIndividual) in g else "property"
    parents = [name(o) for o in g.objects(s, RDFS.subClassOf) if not isinstance(o, rdflib.BNode)]
    if kind == "individual": parents = [name(o) for o in g.objects(s, RDF.type) if str(o).startswith(F)]
    rows.append([str(s), kind, lab(s, "en"), lab(s, "fr"), "; ".join(parents), str(g.value(s, SKOS.definition) or ""),
                 ann(s, "confidence"), ann(s, "governanceStatus"), ann(s, "introducedIn")])
with open("../docs/term-index.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["iri", "kind", "label_en", "label_fr", "parent_or_type", "definition_en", "confidence", "status", "introduced_in"]); w.writerows(rows)
print(len(rows), "rows")
