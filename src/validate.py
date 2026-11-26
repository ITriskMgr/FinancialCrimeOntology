#!/usr/bin/env python3
"""Validate build/fcgo.ttl: parse, label/definition coverage, then HermiT consistency on a minimal BFO stub.
Needs: pip install rdflib owlready2   (and Java for HermiT, bundled call via owlready2)."""
import rdflib, collections, re, sys
from rdflib.namespace import RDFS, OWL, RDF, SKOS, DCTERMS
F = "https://leger.ca/fcgo/"
STUB = """
@prefix obo: <http://purl.obolibrary.org/obo/> . @prefix owl: <http://www.w3.org/2002/07/owl#> . @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
obo:BFO_0000001 a owl:Class . obo:BFO_0000002 a owl:Class ; rdfs:subClassOf obo:BFO_0000001 .
obo:BFO_0000003 a owl:Class ; rdfs:subClassOf obo:BFO_0000001 . obo:BFO_0000015 a owl:Class ; rdfs:subClassOf obo:BFO_0000003 .
obo:BFO_0000004 a owl:Class ; rdfs:subClassOf obo:BFO_0000002 . obo:BFO_0000031 a owl:Class ; rdfs:subClassOf obo:BFO_0000002 .
obo:BFO_0000020 a owl:Class ; rdfs:subClassOf obo:BFO_0000002 . obo:BFO_0000017 a owl:Class ; rdfs:subClassOf obo:BFO_0000020 .
obo:BFO_0000023 a owl:Class ; rdfs:subClassOf obo:BFO_0000017 . obo:BFO_0000040 a owl:Class ; rdfs:subClassOf obo:BFO_0000004 .
obo:BFO_0000027 a owl:Class ; rdfs:subClassOf obo:BFO_0000040 . obo:BFO_0000050 a owl:ObjectProperty .
[] a owl:AllDisjointClasses ; owl:members ( obo:BFO_0000002 obo:BFO_0000003 ) .
[] a owl:AllDisjointClasses ; owl:members ( obo:BFO_0000004 obo:BFO_0000031 obo:BFO_0000020 ) .
"""
src = sys.argv[1] if len(sys.argv) > 1 else "build/fcgo.ttl"
g = rdflib.Graph(); g.parse(src)
cls = [s for s in g.subjects(RDF.type, OWL.Class) if str(s).startswith(F)]
ind = [s for s in g.subjects(RDF.type, OWL.NamedIndividual)]
en = [str(l) for s in cls for l in g.objects(s, RDFS.label) if l.language == "en"]
bad = {
 "no French label": [s for s in cls + ind if not any(l.language == "fr" for l in g.objects(s, RDFS.label))],
 "no definition": [s for s in cls if not list(g.objects(s, SKOS.definition))],
 "no source": [s for s in cls + ind if not list(g.objects(s, DCTERMS.source))],
 "duplicate English label": [k for k, v in collections.Counter(en).items() if v > 1],
}
print(len(cls), "classes", len(ind), "individuals")
for k, v in bad.items(): print(f"{k}: {len(v)}")
ttl = open(src).read().replace("  owl:imports <http://purl.obolibrary.org/obo/bfo/2020/bfo-core.owl> ;\n", "")
open("build/_reason.ttl", "w").write(ttl + "\n" + STUB)
g2 = rdflib.Graph(); g2.parse("build/_reason.ttl"); g2.serialize("build/_reason.owl", format="xml")
from owlready2 import get_ontology, sync_reasoner_hermit, default_world, OwlReadyInconsistentOntologyError
import os
o = get_ontology("file://" + os.path.abspath("build/_reason.owl")).load()
with o:
    try:
        sync_reasoner_hermit(infer_property_values=False); print("HermiT: consistent")
    except OwlReadyInconsistentOntologyError:
        print("HermiT: INCONSISTENT"); sys.exit(1)
print("unsatisfiable classes:", [c.name for c in default_world.inconsistent_classes()])
