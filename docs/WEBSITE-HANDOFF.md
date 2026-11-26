# Website handoff: FCGO page on leger.ca

**For:** the website management agent for leger.ca (GoDaddy-hosted, bilingual FR/EN).
**Task:** add a page presenting the Financial Crime Ontology (FCGO), in French and English, next to the existing CRGO page (leger.ca/crgo).
**Source of truth:** https://github.com/ITriskMgr/FinancialCrimeOntology (branch `main`, tag `v0.2.3`). Take every figure from this document or the repository, never from memory.

## 1. What FCGO is (use this wording as the base)

**EN:** FCGO is an open OWL 2 ontology of financial crime and the regimes that fight it. It covers money laundering and terrorist financing, fraud, sanctions evasion, bribery and corruption, and tax evasion, plus red-flag indicators, risk-assessment concepts, obligations and controls. It is built on BFO-2020, aligned by annotation to the Common Core Ontologies, and labelled in English and French. It frames FATF standards and the Canadian, EU and US legal regimes.

**FR :** FCGO est une ontologie OWL 2 ouverte de la criminalité financière et des cadres de lutte qui s'y rapportent. Elle couvre le blanchiment de capitaux et le financement du terrorisme, la fraude, le contournement des sanctions, la corruption et l'évasion fiscale, ainsi que les indicateurs d'alerte, les notions d'évaluation des risques, les obligations et les contrôles. Elle repose sur BFO-2020, s'aligne par annotation sur les Common Core Ontologies et porte des étiquettes en anglais et en français. Elle encadre les normes du GAFI et les régimes juridiques du Canada, de l'UE et des États-Unis.

## 2. Key facts (version 0.2.3, 2026-11-26)

| Item | Value |
|---|---|
| Classes | 386 |
| Named individuals | 122 |
| Object properties | 12 |
| Languages | EN + FR |
| Upper ontology | BFO-2020 |
| Reasoner check | HermiT: consistent, no unsatisfiable classes (against a minimal BFO stub) |
| Licence | CC BY 4.0 |
| Status | Draft: all terms `proposed`, no expert approval yet |
| Base IRI | `https://leger.ca/fcgo/` (placeholder, does not resolve yet) |

## 3. Mandatory messages (do not omit or soften)

1. **Draft status.** Say plainly that every term is *proposed* and awaits expert review. Never write "approved", "validated by experts", "official" or "compliant".
2. **Not legal advice.** The ontology is a research and teaching resource, not legal or compliance advice.
3. **No endorsement.** It is not affiliated with or endorsed by FATF, the EU, FINTRAC, FinCEN or any other source body. Do not use their logos.
4. **French labels.** Only 11 are verified against official French text; the rest are drafts.
5. **Base IRI is provisional.** Do not present `https://leger.ca/fcgo/...` as a live, dereferenceable address.

Short banner (EN): *Draft 0.2.3. All terms are proposed and await expert review. Not legal advice.*
Bannière (FR) : *Version préliminaire 0.2.3. Tous les termes sont proposés et en attente de revue par des experts. Ne constitue pas un avis juridique.*

## 4. Suggested page structure

1. Title and one-sentence summary, status banner.
2. What it covers (five crime areas, plus indicators, risk, obligations and controls).
3. Key numbers (table above).
4. Design approach: BFO-2020 foundation, CCO alignment, bilingual labels, provenance and confidence on every term, governance status.
5. Downloads and links (section 5).
6. How to use it (open in Protégé, load with an RDF library).
7. Limitations (section 3 and `docs/governance.md`).
8. Licence and how to cite.
9. Relation to CRGO: separate, independent ontology; a bridge module may follow later. Do not claim integration exists.
10. Contact / feedback: GitHub issues.

Match the structure, tone and navigation of the existing CRGO page. Check that page first and reuse its layout and styles rather than inventing a new design. Create the page in both languages with reciprocal language links, following however the site already handles FR/EN.

## 5. Links (all under https://github.com/ITriskMgr/FinancialCrimeOntology)

| Purpose | Path |
|---|---|
| Repository | `/` |
| Ontology, Turtle | `/blob/main/ontology/fcgo.ttl` (raw: `https://raw.githubusercontent.com/ITriskMgr/FinancialCrimeOntology/main/ontology/fcgo.ttl`) |
| Ontology, RDF/XML | `/blob/main/ontology/fcgo.owl` (raw URL the same way) |
| Term index (CSV) | `/blob/main/docs/term-index.csv` |
| Source register | `/blob/main/docs/sources.md` |
| Modelling decisions | `/blob/main/docs/modelling.md` |
| Governance and limits | `/blob/main/docs/governance.md` |
| Changelog | `/blob/main/CHANGELOG.md` |
| Licence | `/blob/main/LICENSE` |
| Issues | `/issues` |

Link to GitHub rather than copying the ontology files onto the site, unless the site owner asks otherwise. If files are hosted on leger.ca later, that is a separate decision tied to the base IRI.

## 6. Citation

Léger, M.-A. (2026). *Financial Crime Ontology (FCGO)*, version 0.2.3. CC BY 4.0. https://github.com/ITriskMgr/FinancialCrimeOntology

## 7. Attribution and licence text for the page

EN: "Released under CC BY 4.0. Definitions are paraphrased from the sources listed in the source register. Those sources keep their own terms."
FR : « Diffusée sous licence CC BY 4.0. Les définitions sont reformulées à partir des sources du registre des sources, qui conservent leurs propres conditions. »

## 8. SEO and metadata hints

- Titles: "Financial Crime Ontology (FCGO) | leger.ca" / "Ontologie de la criminalité financière (FCGO) | leger.ca".
- Keywords: financial crime ontology, OWL 2, BFO, anti-money laundering, AML/CFT, FATF, bilingual ontology; FR: ontologie, criminalité financière, blanchiment de capitaux, LBA/FT, GAFI.
- Add `lang` and `hreflang` pairs for the FR and EN pages.
- Optional schema.org `Dataset` markup: name, description, license `https://creativecommons.org/licenses/by/4.0/`, creator Marc-André Léger, `distribution` pointing at the two raw file URLs, `inLanguage` ["en","fr"].

## 9. What the agent should not do

- Do not alter the ontology, repository or any CRGO page.
- Do not invent statistics, endorsements, adopters or roadmap dates.
- Do not publish to social media or announce the release; the owner decides.
- Show the owner a preview (or the draft text) before the page goes live.

## 10. Acceptance checklist

- [ ] FR and EN pages exist, linked to each other.
- [ ] Status banner and "not legal advice" notice are visible without scrolling.
- [ ] Every figure matches section 2.
- [ ] All links in section 5 open (check after the repository is public or accessible).
- [ ] Licence and citation present.
- [ ] No claim of approval, endorsement or CRGO integration.
- [ ] Page added to the site menu or the ontologies index next to CRGO, as the owner prefers.
