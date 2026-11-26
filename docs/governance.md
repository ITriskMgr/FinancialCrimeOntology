# Governance and known limitations

## Governance
- All terms are `proposed`. A term becomes `approved` only on explicit sign-off by the project owner; the generator never sets that value.
- Each term records the version that introduced it (`fcgo:introducedIn`), its sources and its confidence.
- Changes are listed in `CHANGELOG.md`. Identifiers never change once released.

## Confidence scale
- **high:** stated on a source document or page that was read in full.
- **medium:** from a search snippet, an incompletely read source, or standard knowledge; or a term derived from a source that does not itself define it.
- **low:** drafted from weakly supported material.

The generator downgrades any `high` term whose sources were all snippet-only. Current counts: classes 302 high, 72 medium, 12 low; individuals 105 high, 17 medium; properties 12 medium.

## Known limitations
1. **No expert review yet.** Treat every definition as a draft.
2. **French labels:** only 11 are verified against official French text (Regulation (EU) 2024/1624). FINTRAC French indicator terms were taken from FINTRAC's French pages. The remainder, including the titles of the 40 FATF Recommendations and the 10 OECD principles, are drafted and marked "titre à vérifier" where relevant.
3. **Sources not fully read:** the CAFC page was not available; the Egmont report and the OECD document were read in part; several legal texts (for example Canadian statute pages, US code) were seen as snippets or notes only. See `docs/sources.md`.
4. **Reasoning:** HermiT consistency was checked against a minimal BFO stub, not the full BFO file.
5. **Base IRI** is a placeholder and does not dereference.
6. **Properties** lack domain and range.
7. **Scope:** not legal advice. Law and guidance change; check the primary sources before relying on any term.
8. **Source access:** some official pages blocked automated access; their text was supplied by the project owner and is not redistributed here.
