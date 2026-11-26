# Financial Crime Ontology (FCGO)

An OWL 2 ontology of **financial crime** and the regimes that fight it, with English and French labels, built on **BFO-2020** and aligned (by annotation only) to the **Common Core Ontologies (CCO)**.

> **Status: draft 0.2.3, every term is `proposed`.** Nothing has been approved by a domain expert. Treat the ontology as a structured research draft, not as legal or compliance advice.

*Résumé en français : FCGO est une ontologie OWL 2 de la criminalité financière (blanchiment de capitaux et financement du terrorisme, fraude, contournement des sanctions, corruption, évasion fiscale) et de ses cadres de lutte (GAFI, Canada, UE, États-Unis), avec étiquettes bilingues. Tous les termes sont à l'état « proposé » et attendent une revue d'expert.*

## What is in it

| | |
|---|---|
| Classes | 386 |
| Named individuals | 122 (laws, lists, authorities, FATF Recommendations 1–40, risk ratings, thresholds) |
| Object properties | 12 |
| Languages | English and French (`rdfs:label @en/@fr`); 11 French labels verified against the French text of Regulation (EU) 2024/1624, the rest drafted |
| Coverage | money laundering and terrorist financing, fraud, sanctions evasion, bribery and corruption, tax evasion |
| Legal frame | FATF standards, Canada (PCMLTFA, Criminal Code, CFPOA, SEMA and related), EU (AMLR 2024/1624, Directives 2018/1673 and 2024/1226), US (BSA, OFAC, FinCEN, 18 U.S.C. 1956) |
| Layers | core concepts and typologies, red-flag indicators (FINTRAC, FinCEN), risk-assessment concepts, obligations and controls, regimes and instruments |

Every class and individual carries a definition (`skos:definition`), at least one source (`dcterms:source`), a confidence level, a governance status and the version that introduced it.

## Files

| Path | Purpose |
|---|---|
| `ontology/fcgo.ttl` | The ontology in Turtle (primary artefact) |
| `ontology/fcgo.owl` | Same content in RDF/XML for tools such as Protégé |
| `docs/term-index.csv` | Flat index of all terms (IRI, labels, parent, definition, confidence, status, version) |
| `docs/sources.md` | Source register with how each source was actually read |
| `docs/modelling.md` | Modelling decisions and BFO/CCO alignment |
| `docs/governance.md` | Governance, confidence scale and known limitations |
| `docs/WEBSITE-HANDOFF.md` | Brief for publishing a web page about FCGO |
| `src/` | Generator (`gen.py`, `terms2.py`, `ids.tsv`), validator and exporter |
| `CHANGELOG.md`, `CITATION.cff`, `LICENSE` | Release notes, citation metadata, CC BY 4.0 licence text |

## Using it

Open `ontology/fcgo.owl` in Protégé, or load `ontology/fcgo.ttl` with any RDF library. The file imports BFO-2020 (`http://purl.obolibrary.org/obo/bfo/2020/bfo-core.owl`).

Identifiers are opaque (`https://leger.ca/fcgo/FCGO_0000001`). Find terms by label or through `docs/term-index.csv`.

**The base IRI `https://leger.ca/fcgo/` is a placeholder.** It does not yet resolve to the ontology, and it may change before a first approved release.

## Rebuilding and validating

```bash
pip install rdflib owlready2        # Java is needed for HermiT
cd src
python3 gen.py                      # writes build/fcgo.ttl and build/sources.md
python3 validate.py                 # parse, coverage checks, HermiT on a BFO stub
python3 export.py                   # copies to ../ontology and rewrites ../docs/term-index.csv
```

`src/ids.tsv` freezes the identifier of every term. Never delete or renumber it; add terms by editing `src/gen.py` or `src/terms2.py`.

The HermiT check runs against a small BFO stub, not the full BFO file, so a full-BFO reasoning run is still to be done.

## Licence and attribution

The ontology, documentation and code in this repository are released under **CC BY 4.0** (see `LICENSE`). Definitions are paraphrased from the sources listed in `docs/sources.md`; no source text is redistributed. Those sources keep their own terms; in particular, do not use FATF logos or imply FATF endorsement.

Cite as in `CITATION.cff`.

## Contributing

Corrections and expert review are welcome through GitHub issues and pull requests. Please cite a source for any change, and keep new terms at `proposed`.
