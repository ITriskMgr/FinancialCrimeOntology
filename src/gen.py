#!/usr/bin/env python3
"""Generate fcgo.ttl (Financial Crime Ontology, FCGO) from compact term tables (gen.py + terms2.py).
Run from the src/ directory:  python3 gen.py   ->  build/fcgo.ttl, build/sources.md
ids.tsv keeps the opaque identifiers stable across regenerations; never delete or renumber it."""
import re, sys, os
os.makedirs("build", exist_ok=True)

BASE = "https://leger.ca/fcgo/"          # PLACEHOLDER base IRI (decision Q11)
BFO = "http://purl.obolibrary.org/obo/"
UP = {"PROC": "BFO_0000015", "ROLE": "BFO_0000023", "GDC": "BFO_0000031",
      "IC": "BFO_0000004", "AGG": "BFO_0000027", "ENT": "BFO_0000001"}

S = {  # source keys -> URL ; R = read in full by WebResearch+, S = search snippet only, B = blocked / not retrieved
 "FATF-REC":  "https://www.fatf-gafi.org/en/topics/fatf-recommendations.html",       # S (page 403 on scrape)
 "FATF-GLOSS":"https://www.fatf-gafi.org/en/pages/fatf-glossary.html",               # S (page 403 on scrape)
 "FINTRAC-WHO":"https://fintrac-canafe.canada.ca/reporting-declaration/info/re-ed-eng",   # R
 "FINTRAC-STR":"https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/str-dod/str-dod-eng", # R (partial)
 "PCMLTFA":   "https://laws-lois.justice.gc.ca/eng/acts/P-24.501/",                 # S
 "GAC-SANC":  "https://www.international.gc.ca/world-monde/international_relations-relations_internationales/sanctions/essential-informations-essentielles.aspx?lang=eng", # R
 "BSA":       "https://www.fincen.gov/resources/statutes-and-regulations/bank-secrecy-act", # R
 "AMLR-OEIL": "https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1785526",    # R
 "AMLR":      "https://eur-lex.europa.eu/eli/reg/2024/1624/oj/eng",                  # not readable (HTTP 202 empty)
 "OFAC-FAQ":  "https://ofac.treasury.gov/faqs/topic/1601",                           # S
 "OECD-CONV": "https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/fighting-foreign-bribery/Convention%20and%20commentaries%20booklet%202024.pdf", # S
 "CFPOA-GUIDE":"https://publications.gc.ca/collections/Collection/J2-161-1999E.pdf", # S
}

# key | en | fr | parent(key or UP) | definition | sources | confidence
T = []
def t(*a): T.append(a)

# ---- activities (BFO process) ----
t("FinancialCrime","financial crime","criminalité financière","PROC","Unlawful activity that generates, conceals, moves or uses illicit funds or that abuses the financial system; umbrella for the activity types below.","FATF-REC","medium")
t("MoneyLaundering","money laundering","blanchiment d'argent","FinancialCrime","Process of disguising the criminal origin of proceeds of crime so that they appear to come from a legitimate source.","FATF-REC;PCMLTFA","medium")
t("Placement","placement stage","étape du placement","PROC","First stage of a laundering process: introduction of illicit funds into the financial system or the economy. Part of money laundering.","FATF-REC","medium")
t("Layering","layering stage","étape de l'empilage","PROC","Second stage of a laundering process: movement and transformation of funds to separate them from their source. Part of money laundering.","FATF-REC","medium")
t("Integration","integration stage","étape de l'intégration","PROC","Third stage of a laundering process: return of the laundered funds to the offender as apparently legitimate wealth. Part of money laundering.","FATF-REC","medium")
t("TerroristFinancing","terrorist financing","financement du terrorisme","FinancialCrime","Provision or collection of funds or other assets with the intention or knowledge that they will be used to support terrorist acts, terrorists or terrorist organisations. FINTRAC uses the term 'terrorist activity financing'.","FATF-REC;PCMLTFA;FINTRAC-STR","medium")
t("ProliferationFinancing","proliferation financing","financement de la prolifération","FinancialCrime","Provision of funds or financial services used for the manufacture, acquisition or transfer of weapons of mass destruction, in breach of counter-proliferation sanctions.","FATF-REC;GAC-SANC","medium")
t("Fraud","fraud","fraude","FinancialCrime","Deception carried out to obtain a financial or other advantage, or to cause loss to another.","FATF-REC","low")
t("SanctionsEvasion","sanctions evasion","contournement des sanctions","FinancialCrime","Activity that circumvents, or facilitates the circumvention of, prohibitions imposed by sanctions regulations, directly or through third parties. In Canada contravening sanctions is a criminal offence, and reporting entities must report reasonable grounds to suspect a sanctions evasion offence.","GAC-SANC;FINTRAC-STR","high")
t("Corruption","corruption","corruption","FinancialCrime","Abuse of entrusted power or public office for private gain, including bribery and acts of significant corruption that can trigger sanctions.","GAC-SANC;OECD-CONV","medium")
t("Bribery","bribery","pot-de-vin (corruption active ou passive)","Corruption","Offering, giving, requesting or accepting an undue advantage to influence the actions of a person in a position of trust. The OECD Convention calls the offence of the giver 'active bribery'.","OECD-CONV","medium")
t("ForeignBribery","bribery of a foreign public official","corruption d'un agent public étranger","Bribery","Bribery of a foreign public official to obtain or retain business or an improper advantage, criminalised by the OECD Convention and implemented in Canada by the Corruption of Foreign Public Officials Act and in the US by the Foreign Corrupt Practices Act.","OECD-CONV;CFPOA-GUIDE","medium")
t("TaxEvasion","tax evasion","évasion fiscale","FinancialCrime","Illegal non-payment or underpayment of taxes by deliberate concealment of income or assets. US suspicious activity reporting under the BSA covers activity that may signify tax evasion.","BSA","medium")
t("Structuring","structuring","structuration des opérations","FinancialCrime","Breaking a transaction into smaller ones, or arranging it, to avoid a reporting or record-keeping threshold. Prohibited in the US by 31 U.S.C. 5324.","BSA","high")
t("BulkCashSmuggling","bulk cash smuggling","contrebande d'espèces en vrac","FinancialCrime","Moving large amounts of currency across a border outside the reporting regime; criminalised in the US by 31 U.S.C. 5332.","BSA","high")
t("PredicateOffence","predicate offence","infraction principale (sous-jacente)","PROC","Criminal activity whose proceeds can be the object of money laundering. Modelled as a process type: an instance bears no role, it is simply a crime that generates proceeds.","FATF-GLOSS","medium")
t("Transaction","financial transaction","opération financière","PROC","Transfer, deposit, withdrawal, exchange or other movement of money, property or value, whether completed or attempted.","FINTRAC-STR","medium")
t("SuspiciousTransaction","suspicious transaction","opération douteuse","Transaction","Transaction or attempted transaction for which there are reasonable grounds to suspect that it relates to the commission or attempted commission of a money laundering, terrorist activity financing or sanctions evasion offence. Defined by the reporter's reasonable grounds, not by the transaction's own features.","FINTRAC-STR;GAC-SANC","high")
t("LargeCashTransaction","large cash transaction","opération importante en espèces","Transaction","Cash transaction at or above the reporting threshold (CAD 10,000 in Canada; more than USD 10,000 in a day in the US) that triggers a report or record.","PCMLTFA;BSA","medium")
# ---- roles ----
t("ReportingEntity","reporting entity (obliged entity)","entité déclarante (entité assujettie)","ROLE","Role of a person or entity subject to AML/CFT obligations such as customer due diligence, record keeping and reporting. Canada says 'reporting entity', the EU 'obliged entity'.","FINTRAC-WHO;AMLR-OEIL","high")
t("FinancialEntity","financial entity","entité financière","ReportingEntity","Reporting entity such as a bank, caisse populaire, credit union, loan company, trust company or life insurer, as listed by FINTRAC.","FINTRAC-WHO","high")
t("Bank","bank","banque","FinancialEntity","Bank listed in Schedule I or II of the Bank Act, or authorised foreign bank with respect to its operations in Canada.","FINTRAC-WHO","high")
t("CreditUnion","credit union / caisse populaire","caisse populaire / coopérative de crédit","FinancialEntity","Member-owned deposit-taking financial cooperative.","FINTRAC-WHO","high")
t("TrustCompany","trust company","société de fiducie","FinancialEntity","Entity that acts as trustee and may accept deposits; FINTRAC also lists unregulated trust companies.","FINTRAC-WHO","high")
t("LifeInsuranceCompany","life insurance company, broker or agent","société, courtier ou agent d'assurance vie","ReportingEntity","Life insurer or intermediary, reporting in respect of loans or prepaid payment products they offer.","FINTRAC-WHO","high")
t("SecuritiesDealer","securities dealer","courtier en valeurs mobilières","ReportingEntity","Reporting entity dealing in securities.","FINTRAC-WHO","high")
t("MoneyServicesBusiness","money services business","entreprise de services monétaires","ReportingEntity","Business that remits or transmits funds, exchanges currency or issues money orders; FINTRAC includes foreign money services businesses.","FINTRAC-WHO","high")
t("Casino","casino","casino","ReportingEntity","Gambling business reporting to FINTRAC.","FINTRAC-WHO","high")
t("RealEstateProfessional","real estate broker, sales representative or developer","courtier, représentant ou promoteur immobilier","ReportingEntity","Real estate professional reporting when carrying out certain activities.","FINTRAC-WHO","high")
t("AccountingProfessional","accountant or accounting firm","comptable ou cabinet comptable","ReportingEntity","Reporting entity when carrying out certain activities on behalf of clients. The EU list also covers auditors and tax advisors.","FINTRAC-WHO;AMLR-OEIL","high")
t("PreciousMetalsAndStonesDealer","dealer in precious metals and stones","négociant en métaux précieux et pierres précieuses","ReportingEntity","Reporting entity trading precious metals or stones.","FINTRAC-WHO","high")
t("MortgageProfessional","mortgage administrator, broker or lender","administrateur, courtier ou prêteur hypothécaire","ReportingEntity","Mortgage sector reporting entity.","FINTRAC-WHO","high")
t("ArmouredCarBusiness","armoured car business","entreprise de transport par véhicule blindé","ReportingEntity","Business transporting cash and valuables, reporting to FINTRAC.","FINTRAC-WHO","high")
t("NotaryPublic","public notary (British Columbia)","notaire public (Colombie-Britannique)","ReportingEntity","British Columbia public notary or notary corporation when carrying out certain activities for clients.","FINTRAC-WHO","high")
t("LegalProfessional","notary or lawyer (EU)","notaire ou avocat (UE)","ReportingEntity","Legal professional covered as obliged entity by the EU AML Regulation.","AMLR-OEIL","medium")
t("CryptoAssetServiceProvider","crypto-asset service provider","prestataire de services sur crypto-actifs","ReportingEntity","Provider of services in crypto-assets (FATF: virtual asset service provider). Under the EU AMLR it applies due diligence from an occasional transaction of EUR 1,000.","AMLR-OEIL;FATF-REC","medium")
t("LuxuryGoodsDealer","dealer in luxury goods and cultural property","négociant en biens de luxe et biens culturels","ReportingEntity","Obliged entity under the EU AML Regulation.","AMLR-OEIL","medium")
t("DNFBP","designated non-financial business or profession","entreprise et profession non financières désignées (EPNFD)","ReportingEntity","FATF category of non-financial businesses and professions (casinos, real estate agents, dealers in precious metals and stones, lawyers, notaries, accountants, trust and company service providers) subject to AML/CFT requirements.","FATF-REC;FATF-GLOSS","medium")
t("Customer","customer","client","ROLE","Role of a person or entity that has or seeks a business relationship, or carries out an occasional transaction, with a reporting entity.","AMLR-OEIL","medium")
t("BeneficialOwner","beneficial owner","bénéficiaire effectif","ROLE","Natural person who ultimately owns or controls a legal entity or arrangement. The EU sets an indicator of 25% or more of shares, voting rights or ownership interest, or control by other means.","AMLR-OEIL","high")
t("PoliticallyExposedPerson","politically exposed person","personne politiquement vulnérable","ROLE","Person holding or having held a prominent public function, whose position presents higher corruption risk and calls for enhanced due diligence. Canadian term: personne politiquement vulnérable.","FATF-REC;GAC-SANC","medium")
t("ListedPerson","listed person (designated person)","personne inscrite (personne désignée)","ROLE","Individual or entity named in sanctions regulations or consolidated lists, subject to a dealings prohibition and asset freeze.","GAC-SANC;OFAC-FAQ","high")
t("ProceedsOfCrime","proceeds of crime","produits de la criminalité","ROLE","Role borne by property that derives from, or is obtained through, a criminal offence.","PCMLTFA;FATF-GLOSS","medium")
t("Property","property","bien","ENT","Real or personal, tangible or intangible thing that can be owned or dealt with: money, financial instruments, land, goods, intellectual property.","GAC-SANC","medium")
t("VirtualAsset","virtual asset (virtual currency, crypto-asset)","actif virtuel (monnaie virtuelle, crypto-actif)","Property","Digital representation of value that can be traded or transferred and used for payment or investment; names differ by regime.","FATF-REC;AMLR-OEIL","medium")
# ---- organisations ----
t("CompetentAuthority","competent authority","autorité compétente","AGG","Public body with responsibilities in the AML/CFT or sanctions regime.","FATF-GLOSS","medium")
t("FinancialIntelligenceUnit","financial intelligence unit","cellule de renseignements financiers","CompetentAuthority","National centre that receives and analyses suspicious transaction reports and disseminates financial intelligence.","FATF-REC","medium")
t("Supervisor","AML/CFT supervisor","superviseur LBC/FAT","CompetentAuthority","Designated authority ensuring that financial institutions and DNFBPs comply with AML/CFT requirements.","FATF-GLOSS","high")
t("SanctionsAuthority","sanctions authority","autorité en matière de sanctions","CompetentAuthority","Authority that designates persons, administers or enforces sanctions.","GAC-SANC;OFAC-FAQ","medium")
t("LawEnforcementAgency","law enforcement agency","organisme d'application de la loi","CompetentAuthority","Agency investigating and prosecuting financial crime.","GAC-SANC","medium")
# ---- norms ----
t("LegalInstrument","legal instrument","instrument juridique","GDC","Text of a law, regulation, convention or international standard that creates or defines obligations, prohibitions or offences.","GAC-SANC","medium")
t("Statute","statute","loi","LegalInstrument","Act of a legislature.","PCMLTFA;BSA","high")
t("Regulation","regulation","règlement","LegalInstrument","Statutory instrument made under an Act (Canada, US) or directly applicable legislative act (EU Regulation).","GAC-SANC;AMLR-OEIL","high")
t("InternationalConvention","international convention","convention internationale","LegalInstrument","Treaty binding on states that ratify it.","OECD-CONV","high")
t("InternationalStandard","international standard","norme internationale","LegalInstrument","Non-treaty standard endorsed by states, such as the FATF Recommendations.","FATF-REC","high")
t("Obligation","AML/CFT or sanctions obligation","obligation LBC/FAT ou en matière de sanctions","GDC","Prescriptive content requiring a reporting entity or any person to do or refrain from something under a legal instrument.","GAC-SANC;AMLR-OEIL","medium")
t("CustomerDueDiligence","customer due diligence","vigilance à l'égard de la clientèle","Obligation","Identify and verify the customer and beneficial owner, understand the purpose of the relationship, and monitor it. EU: at establishment of a relationship, occasional transactions of EUR 10,000 or more, or when money laundering is suspected.","AMLR-OEIL;FATF-REC","high")
t("EnhancedDueDiligence","enhanced due diligence","vigilance renforcée","Obligation","Additional measures for higher risk; the EU requires examining the origin and destination of funds for complex, unusually large, unusual-pattern or no-apparent-lawful-purpose transactions.","AMLR-OEIL","high")
t("BeneficialOwnershipIdentification","beneficial ownership identification","identification du bénéficiaire effectif","Obligation","Identify the natural persons who own or control a customer and take reasonable steps to verify them; report discrepancies with central registers (EU).","AMLR-OEIL","high")
t("OngoingMonitoring","ongoing monitoring","contrôle continu","Obligation","Monitor the business relationship and its transactions on an ongoing basis.","AMLR-OEIL","high")
t("RecordKeeping","record keeping","tenue de documents","Obligation","Keep records of identification and transactions. In the US, records of cash purchases of negotiable instruments.","BSA;PCMLTFA","medium")
t("RiskAssessmentRequirement","risk assessment and internal controls requirement","exigence d'évaluation des risques et de contrôles internes","Obligation","Maintain internal policies, procedures and controls proportionate to the entity's identified money laundering, terrorist financing and sanctions-evasion risks, and ensure staff awareness.","AMLR-OEIL","high")
t("SuspiciousTransactionReporting","suspicious transaction reporting","déclaration des opérations douteuses","Obligation","Report to the financial intelligence unit as soon as practicable once measures show reasonable grounds to suspect, including attempted transactions. FinCEN equivalent: suspicious activity reporting.","FINTRAC-STR;BSA","high")
t("SanctionsEvasionReporting","sanctions evasion reporting","déclaration de contournement des sanctions","SuspiciousTransactionReporting","Report reasonable grounds to suspect a sanctions evasion offence to FINTRAC; failure to report is an offence liable to a fine of up to CAD 1,000,000 on summary conviction (PCMLTFA s. 77(1)).","GAC-SANC","high")
t("LargeCashTransactionReporting","large cash transaction reporting","déclaration des opérations importantes en espèces","Obligation","Report cash transactions at or above the threshold (US: currency transactions exceeding USD 10,000 daily aggregate).","BSA;PCMLTFA","medium")
t("GoodsReporting","reporting of imported or exported goods","déclaration des marchandises importées ou exportées","Obligation","Since 1 April 2025 (PCMLTFA Part 2.1), traders declare via customs declarations whether goods relate to proceeds of crime, money laundering, terrorist financing or sanctions evasion.","GAC-SANC","high")
t("SanctionsScreening","sanctions screening","filtrage des sanctions","Obligation","Check customers and counterparties, including owners and indirect links, against sanctions lists, noting alias and spelling variations. EU: verify whether customer or beneficial owners are subject to targeted financial sanctions.","GAC-SANC;AMLR-OEIL","high")
t("DealingsProhibition","dealings prohibition","interdiction de transactions","Obligation","Ban on persons in Canada and Canadians abroad from transacting with listed persons, making goods available to them or providing services for their benefit; extends to indirect dealings and to entities owned or controlled by listed persons.","GAC-SANC","high")
t("AssetFreeze","asset freeze","gel des avoirs","Obligation","Effect of designation: listed persons are prevented from accessing property or other assets.","GAC-SANC","high")
t("TravelRule","travel rule (originator and beneficiary information)","règle de voyage","Obligation","Requirement that originator and beneficiary information accompany funds and virtual-asset transfers (FATF Recommendation 16).","FATF-REC","low")
t("BeneficialOwnershipTransparency","beneficial ownership transparency","transparence des bénéficiaires effectifs","Obligation","Rules for registers and disclosure of beneficial owners of legal entities, trusts and similar arrangements.","AMLR-OEIL;BSA","medium")
# ---- reports / lists / measures (GDC) ----
t("Report","regulatory report","rapport réglementaire","GDC","Information content submitted by a reporting entity or person to an authority under an obligation.","FINTRAC-STR;BSA","medium")
t("SuspiciousTransactionReport","suspicious transaction report (STR)","déclaration d'opération douteuse (DOD)","Report","Report to the financial intelligence unit of a suspicious transaction or attempted transaction. FinCEN suspicious activity reports are the US equivalent.","FINTRAC-STR","high")
t("SuspiciousActivityReport","suspicious activity report (SAR)","déclaration d'activité suspecte","Report","US report of suspicious activity, filed electronically with FinCEN, that might signify money laundering, tax evasion or other crime.","BSA","high")
t("CurrencyTransactionReport","currency transaction report (CTR)","déclaration d'opération en espèces","Report","US report of cash transactions exceeding USD 10,000 in a day.","BSA","high")
t("LargeCashTransactionReport","large cash transaction report (LCTR)","déclaration d'opération importante en espèces","Report","Canadian report of large cash transactions filed with FINTRAC.","PCMLTFA","medium")
t("SanctionsList","sanctions list","liste de sanctions","GDC","List of designated persons: Consolidated Canadian Autonomous Sanctions List, UN Security Council Consolidated List, OFAC SDN List.","GAC-SANC;OFAC-FAQ","high")
t("SanctionsMeasure","sanctions measure","mesure de sanction","GDC","Prohibition or restriction imposed by sanctions regulations.","GAC-SANC","high")
t("FinancialProhibition","financial prohibition","interdiction financière","SanctionsMeasure","Restriction on financial transactions and services such as investments, acquisitions, wire transfers or letters of credit.","GAC-SANC","high")
t("ExportImportRestriction","export and import restriction","restriction à l'exportation et à l'importation","SanctionsMeasure","Prohibition on buying, selling or shipping identified goods, commodities, services or technologies to or from a targeted country.","GAC-SANC","high")
t("ArmsEmbargo","arms embargo","embargo sur les armes","SanctionsMeasure","Prohibition on exporting and importing arms and related materials to and from a targeted country.","GAC-SANC","high")
t("TechnicalAssistanceProhibition","technical assistance prohibition","interdiction d'assistance technique","SanctionsMeasure","Prohibition tied to products, services, commodities or technologies under export prohibitions.","GAC-SANC","high")
# ---- misc ----
t("Jurisdiction","jurisdiction","juridiction","IC","Territory and legal order within which a legal instrument applies.","GAC-SANC","medium")
t("HighRiskJurisdiction","high-risk jurisdiction","juridiction à haut risque","Jurisdiction","Jurisdiction with weaknesses in its AML/CFT arrangements. FATF identifies such jurisdictions; the EU Commission may adopt delegated acts to identify third countries with strategic weaknesses.","FATF-REC;AMLR-OEIL","medium")

# ---- individuals: (key, en, fr, type, definition, sources, conf) ----
I = []
def i(*a): I.append(a)
i("FATFRecommendations","The FATF Recommendations","Recommandations du GAFI","InternationalStandard","International standard against money laundering, terrorist financing and proliferation financing, adopted by the Financial Action Task Force.","FATF-REC","medium")
i("OECDAntiBriberyConvention","OECD Convention on Combating Bribery of Foreign Public Officials","Convention de l'OCDE sur la lutte contre la corruption d'agents publics étrangers","InternationalConvention","","OECD-CONV","medium")
i("PCMLTFA","Proceeds of Crime (Money Laundering) and Terrorist Financing Act","Loi sur le recyclage des produits de la criminalité et le financement des activités terroristes","Statute","Canadian statute (S.C. 2000, c. 17) setting record-keeping, identity verification, reporting and registration duties.","PCMLTFA","high")
i("SEMA","Special Economic Measures Act","Loi sur les mesures économiques spéciales","Statute","Canadian statute enabling autonomous sanctions, including for acts of significant corruption.","GAC-SANC","high")
i("JVCFOA","Justice for Victims of Corrupt Foreign Officials Act","Loi sur la justice pour les victimes de dirigeants étrangers corrompus","Statute","Canadian statute enabling sanctions against foreign nationals responsible for gross human rights violations or significant corruption.","GAC-SANC","high")
i("UnitedNationsAct","United Nations Act","Loi sur les Nations Unies","Statute","Canadian statute through which UN Security Council sanctions are implemented.","GAC-SANC","high")
i("FreezingAssetsOfCorruptForeignOfficialsAct","Freezing Assets of Corrupt Foreign Officials Act","Loi sur le blocage des biens de dirigeants étrangers corrompus","Statute","Canadian statute allowing the freezing of assets of politically exposed foreign persons at a state's request.","GAC-SANC","high")
i("CFPOA","Corruption of Foreign Public Officials Act","Loi sur la corruption d'agents publics étrangers","Statute","Canadian statute implementing the OECD Convention.","CFPOA-GUIDE","medium")
i("BankSecrecyAct","Bank Secrecy Act","Bank Secrecy Act (loi américaine sur le secret bancaire)","Statute","US statute authorising Treasury to impose record-keeping and reporting requirements to detect and prevent money laundering.","BSA","high")
i("EU_AMLR_2024_1624","Regulation (EU) 2024/1624 (AML Regulation)","Règlement (UE) 2024/1624 (règlement LBC)","Regulation","Directly applicable EU AML/CFT rules. Entered into force 9 July 2024; applies from 10 July 2027.","AMLR-OEIL;AMLR","high")
i("CanadianConsolidatedSanctionsList","Consolidated Canadian Autonomous Sanctions List","Liste consolidée des sanctions autonomes canadiennes","SanctionsList","","GAC-SANC","high")
i("UNSCConsolidatedList","United Nations Security Council Consolidated List","Liste récapitulative du Conseil de sécurité des Nations Unies","SanctionsList","","GAC-SANC","high")
i("OFAC_SDN","OFAC Specially Designated Nationals and Blocked Persons List","Liste des ressortissants spécifiquement désignés (OFAC)","SanctionsList","","OFAC-FAQ","medium")
i("FINTRAC","Financial Transactions and Reports Analysis Centre of Canada (FINTRAC)","Centre d'analyse des opérations et déclarations financières du Canada (CANAFE)","FinancialIntelligenceUnit","Canada's financial intelligence unit and AML/CFT supervisor of reporting entities.","FINTRAC-WHO;GAC-SANC","high")
i("FinCEN","Financial Crimes Enforcement Network (FinCEN)","Financial Crimes Enforcement Network (FinCEN)","FinancialIntelligenceUnit","US Treasury bureau administering the Bank Secrecy Act.","BSA","high")
i("OFAC","Office of Foreign Assets Control (OFAC)","Office of Foreign Assets Control (OFAC)","SanctionsAuthority","US Treasury office administering sanctions programmes.","OFAC-FAQ","medium")
i("GAC_SanctionsBureau","Global Affairs Canada Sanctions Bureau","Direction des sanctions d'Affaires mondiales Canada","SanctionsAuthority","Coordinates the development of Canadian sanctions measures.","GAC-SANC","high")
i("CBSA","Canada Border Services Agency","Agence des services frontaliers du Canada","LawEnforcementAgency","Enforces sanctions and export controls at the border; shares investigation responsibility with the RCMP.","GAC-SANC","high")
i("RCMP","Royal Canadian Mounted Police","Gendarmerie royale du Canada","LawEnforcementAgency","Investigates criminal sanctions evasion; main contact for self-reporting.","GAC-SANC","high")
i("AMLA","EU Anti-Money Laundering Authority (AMLA)","Autorité européenne de lutte contre le blanchiment de capitaux (AMLA)","Supervisor","EU authority that develops regulatory technical standards under the AML Regulation, such as on customer due diligence.","AMLR-OEIL","medium")

# object properties: key, en, fr, domain, range, definition, src, conf
P = [
 ("partOf","part of","partie de","BFO_0000015","BFO_0000015","Occurrent parthood (BFO).",None,None,"BFO"),  # replaced by BFO_0000050 below
]

def iri(k): return f"<{BASE}{k}>"
import os
try:
    from terms2 import T2, I2, OP2, S2, L2, ACC2, NEW3, SRC_ADD, CONF_UP, FR_OVR, FR_ALT, DEF_OVR
    T += T2; I += I2; S.update(S2)
except ImportError:
    T2=I2=S2=None; OP2=[]; L2=[]; ACC2={}; NEW3=set(); SRC_ADD={}; CONF_UP=set(); FR_OVR={}; FR_ALT={}; DEF_OVR={}
OP_ALL = None
ids = {}
if os.path.exists("ids.tsv"):
    for line in open("ids.tsv"):
        k,v = line.rstrip("\n").split("\t"); ids[k]=v
n = max([int(v.split("_")[1]) for v in ids.values()] + [0])
OP = [("regulatedUnder","regulated under","réglementé en vertu de",None,None,"Relates a reporting entity role, obligation or report to the legal instrument that creates it.","GAC-SANC","medium"),
      ("subjectTo","subject to obligation","assujetti à l'obligation",None,None,"Relates a person or entity to an obligation it must comply with.","FINTRAC-WHO","medium"),
      ("reportsTo","reports to","déclare à",None,None,"Relates a reporting entity or report to the authority that receives it.","FINTRAC-STR","medium"),
      ("supervisedBy","supervised by","supervisé par",None,None,"Relates a reporting entity to its supervisor.","FATF-GLOSS","medium"),
      ("targetsActivity","targets activity","vise l'activité",None,None,"Relates an obligation, report or measure to the type of financial crime it addresses.","GAC-SANC","medium"),
      ("appliesIn","applies in","s'applique dans",None,None,"Relates a legal instrument to the jurisdiction where it applies.","GAC-SANC","medium"),
      ("administeredBy","administered by","administré par",None,None,"Relates a legal instrument or list to the authority administering it.","GAC-SANC","medium")] + OP2
# keep original order for first assignment: classes, individuals, properties
if not ids:
    for rec in T: n+=1; ids[rec[0]] = f"FCGO_{n:07d}"
    for rec in I: n+=1; ids[rec[0]] = f"FCGO_{n:07d}"
    for o in OP: n+=1; ids[o[0]] = f"FCGO_{n:07d}"
else:
    for rec in T+I+OP:
        if rec[0] not in ids: n+=1; ids[rec[0]] = f"FCGO_{n:07d}"
with open("ids.tsv","w") as f:
    for k,v in ids.items(): f.write(f"{k}\t{v}\n")


DOWN=[]
acc_all={"FATF-REC":"search","FATF-GLOSS":"search","FINTRAC-WHO":"read in full","FINTRAC-STR":"read (first part)","PCMLTFA":"search","GAC-SANC":"read in full","BSA":"read in full","AMLR-OEIL":"read in full","AMLR":"not read","OFAC-FAQ":"search","OECD-CONV":"search","CFPOA-GUIDE":"search"}
acc_all.update(ACC2 if ACC2 else {})
# confidence guard: "high" requires at least one source read in full
def _read(k): return acc_all.get(k,"").startswith("read")
def _fix(rec, ci, si):
    rec=list(rec)
    if rec[ci]=="high" and rec[si] and not any(_read(x) for x in rec[si].split(";")): rec[ci]="medium"; DOWN.append(rec[0])
    return tuple(rec)
def q(s): return s.replace("\\","\\\\").replace('"','\\"')
def uriref(k):
    if k in UP: return f"obo:{UP[k]}"
    return f"fcgo:{ids[k]}"
def srcs(s): return " , ".join(f"<{S[x]}>" for x in s.split(";")) if s else ""

def _up(r):
    r=list(r)
    if r[0] in SRC_ADD and SRC_ADD[r[0]] not in r[5].split(";"): r[5]=(r[5]+";" if r[5] else "")+SRC_ADD[r[0]]
    if r[0] in CONF_UP: r[6]="high"
    if r[0] in FR_OVR: r[2]=FR_OVR[r[0]]
    if r[0] in DEF_OVR: r[4]=DEF_OVR[r[0]]
    return tuple(r)
T=[_up(r) for r in T]; I=[_up(r) for r in I]
T=[_fix(r,6,5) for r in T]; I=[_fix(r,6,5) for r in I]; OP=[_fix(r,7,6) if r[6] else r for r in OP]
print('downgraded high->medium:',len(DOWN))
out = []
out.append(f"""@prefix fcgo: <{BASE}> .
@prefix obo: <{BFO}> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

<{BASE}0.2.3/fcgo> a owl:Ontology ;
  owl:versionIRI <{BASE}0.2.3/fcgo> ;
  owl:imports <http://purl.obolibrary.org/obo/bfo/2020/bfo-core.owl> ;
  dcterms:title "Financial Crime Ontology (FCGO) - seed TBox"@en , "Ontologie de la criminalité financière (FCGO) - noyau initial"@fr ;
  dcterms:description "Seed ontology of financial crime (money laundering and terrorist financing, fraud, sanctions evasion, bribery, corruption and tax evasion) and its AML/CFT and sanctions regimes in FATF, Canada, EU and US sources. Built on BFO-2020. All terms are proposed and await review."@en ;
  dcterms:license <https://creativecommons.org/licenses/by/4.0/> ;
  owl:versionInfo "0.2.3 draft 2026-11-26" ;
  fcgo:governanceStatus "proposed" ;
  rdfs:comment "Base IRI is a placeholder. French labels are drafted by Claude and not yet verified against official terminology, except where a Canadian official title is given. 0.2.1 adds FATF Glossary terms and 0.2.0 adds typologies, FINTRAC/FinCEN indicator categories, risk-assessment concepts, more offences, actors and instruments. FR labels for FINTRAC indicator terms come from FINTRAC's French pages; other FR labels are drafted by Claude. CCO alignment uses skos:closeMatch/broadMatch only (no logical commitment)."@en .

fcgo:governanceStatus a owl:AnnotationProperty ; rdfs:label "governance status"@en , "statut de gouvernance"@fr ;
  rdfs:comment "proposed | approved | deprecated. Nothing is approved without the project owner's explicit approval."@en .
fcgo:confidence a owl:AnnotationProperty ; rdfs:label "confidence"@en , "confiance"@fr ;
  rdfs:comment "high: stated on a page read in full; medium: from search snippets or standard knowledge, source not fully read; low: drafted by Claude, weakly supported."@en .
fcgo:proposedBy a owl:AnnotationProperty ; rdfs:label "proposed by"@en .
fcgo:introducedIn a owl:AnnotationProperty ; rdfs:label "introduced in"@en .
fcgo:frenchLabelStatus a owl:AnnotationProperty ; rdfs:label "French label status"@en .
""")
ORDER=list(ids.keys())
def _ver(k):
    if k not in ORDER: return "0.2.3"
    n=ORDER.index(k)
    return "0.1.0" if n<111 else "0.2.0" if n<341 else "0.2.1" if n<449 else "0.2.2" if n<493 else "0.2.3"
def gov(c,k=None): return f'  fcgo:governanceStatus "proposed" ; fcgo:confidence "{c}" ; fcgo:proposedBy "Claude" ; fcgo:introducedIn "{_ver(k)}"'
for key,en,fr,par,df,sr,c in T:
    lines = [f"fcgo:{ids[key]} a owl:Class ;", f'  rdfs:label "{q(en)}"@en , "{q(fr)}"@fr ;']
    if key in FR_OVR: lines.append('  fcgo:frenchLabelStatus "verified against the French text of Regulation (EU) 2024/1624" ;')
    if key in FR_ALT: lines.append(f'  skos:altLabel "{q(FR_ALT[key])}"@fr ;')
    lines.append(f'  rdfs:subClassOf {uriref(par)} ;')
    if key in ("Placement","Layering","Integration"):
        lines.append(f"  rdfs:subClassOf [ a owl:Restriction ; owl:onProperty obo:BFO_0000050 ; owl:someValuesFrom fcgo:{ids['MoneyLaundering']} ] ;")
    lines.append(f'  skos:definition "{q(df)}"@en ;')
    if sr: lines.append(f"  dcterms:source {srcs(sr)} ;")
    lines.append(gov(c,key)+" .")
    out.append("\n".join(lines)+"\n")
# disjointness of top-level sibling groups (sound, simple)
out.append(f"""fcgo:{ids['ReportingEntity']} owl:disjointWith fcgo:{ids['Customer']} .
[] a owl:AllDisjointClasses ; owl:members ( fcgo:{ids['FinancialCrime']} fcgo:{ids['Transaction']} ) .
[] a owl:AllDisjointClasses ; owl:members ( fcgo:{ids['Report']} fcgo:{ids['Obligation']} fcgo:{ids['SanctionsList']} fcgo:{ids['SanctionsMeasure']} fcgo:{ids['LegalInstrument']} ) .
""")
for key,en,fr,dom,rng,df,sr,c in OP:
    out.append(f'fcgo:{ids[key]} a owl:ObjectProperty ;\n  rdfs:label "{q(en)}"@en , "{q(fr)}"@fr ;\n  skos:definition "{q(df)}"@en ;\n  dcterms:source <{S[sr]}> ;\n{gov(c,key)} .\n')
for key,en,fr,ty,df,sr,c in I:
    lines = [f"fcgo:{ids[key]} a owl:NamedIndividual , fcgo:{ids[ty]} ;", f'  rdfs:label "{q(en)}"@en , "{q(fr)}"@fr ;']
    if df: lines.append(f'  skos:definition "{q(df)}"@en ;')
    lines.append(f"  dcterms:source {srcs(sr)} ;")
    lines.append(gov(c,key)+" .")
    out.append("\n".join(lines)+"\n")
# a few illustrative links between individuals
def ix(a,p,b): return f"fcgo:{ids[a]} fcgo:{ids[p]} fcgo:{ids[b]} ."
L=[("PCMLTFA","administeredBy","FINTRAC"),("BankSecrecyAct","administeredBy","FinCEN"),("OFAC_SDN","administeredBy","OFAC"),
   ("CanadianConsolidatedSanctionsList","administeredBy","GAC_SanctionsBureau")]+[l for l in (L2 or [])]
out.append("\n".join(ix(*l) for l in L))
# CCO alignment (IRIs verified in the CCO merged TTL)
CC="https://www.commoncoreontologies.org/"
ALIGN=[("FinancialCrime","broadMatch","ont00000165"),("Report","closeMatch","ont00002043"),("LegalInstrument","closeMatch","ont00001346"),
 ("FinancialIntelligenceUnit","broadMatch","ont00000408"),("SanctionsAuthority","broadMatch","ont00000408"),("LawEnforcementAgency","broadMatch","ont00000408"),
 ("CompetentAuthority","broadMatch","ont00000408"),("Supervisor","broadMatch","ont00000408"),("Bank","broadMatch","ont00001180"),("ReportingEntity","broadMatch","ont00001180"),
 ("LegalEntity","broadMatch","ont00001180"),("CriminalOrganisation","broadMatch","ont00001180"),("MLTFIndicator","broadMatch","ont00000958"),("RiskAssessment","broadMatch","ont00000958"),
 ("GuidanceDocument","broadMatch","ont00000958"),("Cash","broadMatch","ont00000537"),("MonetaryInstrument","broadMatch","ont00000537") if False else ("Monetary_Instrument","closeMatch","ont00000537")]
out.append("@prefix cco: <"+CC+"> .\n"+"\n".join(f"fcgo:{ids[k]} skos:{p} cco:{o} ." for k,p,o in ALIGN))
open("build/fcgo.ttl","w").write("\n".join(out))
# source registry
with open("build/sources.md","w") as f:
    f.write("# Sources used (via WebResearch+, 2026-11-26)\n\n| Key | URL | Access |\n|---|---|---|\n")
    acc={"FATF-REC":"search snippet; page returned HTTP 403 (Cloudflare) on scrape","FATF-GLOSS":"search snippet; HTTP 403 on scrape","FINTRAC-WHO":"read in full","FINTRAC-STR":"read (first part)","PCMLTFA":"search snippet only","GAC-SANC":"read in full","BSA":"read in full","AMLR-OEIL":"read in full (European Parliament summary)","AMLR":"EUR-Lex returned an empty 202; cited but not read","OFAC-FAQ":"search snippet only","OECD-CONV":"search snippet only","CFPOA-GUIDE":"search snippet only"}
    acc.update(ACC2)
    for k,u in S.items(): f.write(f"| {k} | {u} | {acc.get(k,"not recorded")} |\n")
print(len(T),"classes",len(I),"individuals",len(OP),"properties")
