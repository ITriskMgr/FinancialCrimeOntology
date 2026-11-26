# Modelling decisions

## Foundations
- **Upper ontology:** BFO-2020 (`obo:BFO_...`). The ontology imports `bfo-core.owl`.
- **CCO:** alignment is by `skos:closeMatch` or `skos:broadMatch` annotations to verified CCO IRIs (for example Criminal Act `ont00000165`, Report `ont00002043`, Legal Instrument `ont00001346`, Government Organization `ont00000408`). No logical commitment to CCO.
- **FIBO:** not imported. Optional alignment may follow later.
- **Identifiers:** opaque `FCGO_nnnnnnn`, frozen in `src/ids.tsv`. Labels carry the meaning.

## Choices that matter
- Financial-crime types (money laundering, fraud, sanctions evasion, typologies) are **processes** (`BFO_0000015`).
- `Placement`, `Layering` and `Integration` are processes that are `part of` `MoneyLaundering`.
- Roles (reporting entity, customer, beneficial owner, PEP, nominee, money mule, gatekeeper and others) are **roles** (`BFO_0000023`).
- Obligations, reports, sanctions lists and measures, legal instruments, indicators, risk ratings and assessments are **generically dependent continuants** (information content).
- Organisations, networks and legal persons are **object aggregates**.
- `SuspiciousTransaction` is a subclass of `Transaction` because a process cannot bear a role in BFO.
- Named laws, lists, authorities, the 40 FATF Recommendations, risk ratings and thresholds are **individuals** typed by the matching class.
- Disjointness is limited to a few safe sibling groups (reporting entity vs customer; financial crime vs transaction; information-content families).
- The 12 object properties (`regulatedUnder`, `subjectTo`, `reportsTo`, `supervisedBy`, `targetsActivity`, `appliesIn`, `administeredBy`, `indicatesActivity`, `appliesToRole`, `publishedBy`, `hasPredicateOffence`, `providedInProvision`) have **no domain or range declared yet**.

## Annotations on every term
`skos:definition`, `dcterms:source`, `fcgo:confidence`, `fcgo:governanceStatus`, `fcgo:proposedBy`, `fcgo:introducedIn`. Verified French labels also carry `fcgo:frenchLabelStatus`. A few terms carry `skos:altLabel` for an alternative French term (for example the EU wording of PEP).
