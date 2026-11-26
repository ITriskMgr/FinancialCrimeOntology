# Extension terms for FCGO 0.2.0 (second research pass, 2026-11-26)
S2 = {
 "FINTRAC-IND-FIN": "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/indicators-indicateurs/fin_mltf-eng",  # R
 "FINTRAC-IND-FIN-FR": "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/indicators-indicateurs/fin_mltf-fra",  # R (FR)
 "FINTRAC-IND-VC": "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/indicators-indicateurs/vc_mltf-eng",  # R
 "FINTRAC-SANC": "https://fintrac-canafe.canada.ca/guidance-directives/transaction-operation/sanctions/sanctions-eng",  # R
 "FINTRAC-WHO-FR": "https://fintrac-canafe.canada.ca/reporting-declaration/info/re-ed-fra",  # R (FR)
 "FINCEN-TBML": "https://www.fincen.gov/resources/advisories/fincen-advisory-fin-2010-a001",  # R
 "FINCEN-CDD": "https://www.fincen.gov/resources/statutes-and-regulations/cdd-final-rule",  # R
 "CC-462.31": "https://laws-lois.justice.gc.ca/eng/acts/C-46/section-462.31.html",  # R
 "CC-380": "https://laws-lois.justice.gc.ca/eng/acts/c-46/section-380.html",  # R
 "CC-402.2": "https://laws-lois.justice.gc.ca/eng/acts/c-46/section-402.2.html",  # R
 "CC-403": "https://laws-lois.justice.gc.ca/eng/acts/c-46/section-403.html",  # S
 "CRA-TAX": "https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/combat-tax-crimes.html",  # R
 "ITA-239": "https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-239.html",  # S
 "CFPOA-2013": "https://laws-lois.justice.gc.ca/eng/annualstatutes/2013_26/FullText.html",  # R
 "OFAC-401": "https://ofac.treasury.gov/faqs/401",  # R
 "USC-1956": "https://www.law.cornell.edu/uscode/text/18/1956",  # R (notes only)
 "USC-5318A": "https://www.law.cornell.edu/uscode/text/31/5318A",  # R (notes only)
 "TREAS-311": "https://home.treasury.gov/policy-issues/terrorism-and-illicit-finance/311-actions",  # S
 "NRA-2025": "https://www.canada.ca/en/department-finance/programs/financial-sector-policy/nira-neri/2025.html",  # R (overview)
 "NRA-2023": "https://www.canada.ca/en/department-finance/programs/financial-sector-policy/updated-assessment-inherent-risks-money-laundering-terrorist-financing-canada.html",  # R
 "EUCRIM-6AMLD": "https://eucrim.eu/news/new-directive-criminalisation-money-laundering/pdf/",  # R
 "EU-2024-1226": "https://eur-lex.europa.eu/eli/dir/2024/1226/oj/eng",  # S
 "EUROPOL-FIN": "https://www.europol.europa.eu/crime-areas/criminal-finances-and-money-laundering",  # S (page needs JavaScript)
 "UNODC-ML": "https://www.unodc.org/roseap/uploads/archive/documents/2009/02/TOCAMLO/07-CHAPTER_II.pdf",  # S
 "EGMONT-BECA": "https://egmontgroup.org/wp-content/uploads/2024/09/EGMONT_2021-2023-BECA-III_FINAL.pdf",  # S
 "OECD-TAX": "https://www.oecd.org/en/publications/2021/06/fighting-tax-crime-the-ten-global-principles-second-edition_1f0b22cf/full-report/component-12.html",  # S
 "OECD-CRS": "https://www.oecd.org/en/publications/2025/04/consolidated-text-of-the-common-reporting-standard-2025_e478bc04.html",  # S
 "CAFC": "https://antifraudcentre-centreantifraude.ca/scams-fraudes/investment-investissement-eng.htm",  # S
 "FCPA-DOJ": "https://www.justice.gov/criminal-fraud/foreign-corrupt-practices-act",  # S
 "FATF-SCAM": "https://www.fatf-gafi.org/content/dam/fatf-gafi/reports/combating-illicit-financial-flows-linked-to-scam-compounds-fatf-2026.pdf.coredownload.pdf",  # S
}
ACC2 = {'FINTRAC-IND-FIN': 'read in full', 'FINTRAC-IND-FIN-FR': 'read in full (FR)', 'FINTRAC-IND-VC': 'read in full', 'FINTRAC-SANC': 'read in full', 'FINTRAC-WHO-FR': 'read in full (FR)', 'FINCEN-TBML': 'read in full', 'FINCEN-CDD': 'read', 'CC-462.31': 'read in full', 'CC-380': 'read in full', 'CC-402.2': 'read in full', 'CC-403': 'search snippet only', 'CRA-TAX': 'read in full', 'ITA-239': 'search snippet only', 'CFPOA-2013': 'read in full', 'OFAC-401': 'read in full', 'USC-1956': 'read in full (notes only)', 'USC-5318A': 'read in full (notes only)', 'TREAS-311': 'search snippet only', 'NRA-2025': 'read in full (overview)', 'NRA-2023': 'read in full', 'EUCRIM-6AMLD': 'read in full', 'EU-2024-1226': 'search snippet only', 'EUROPOL-FIN': 'search snippet only (page needs JavaScript)', 'UNODC-ML': 'search snippet only', 'EGMONT-BECA': 'search snippet only', 'OECD-TAX': 'search snippet only', 'OECD-CRS': 'search snippet only', 'CAFC': 'search snippet only', 'FCPA-DOJ': 'search snippet only', 'FATF-SCAM': 'search snippet only'}
T2 = []; I2 = []; OP2 = []; L2 = []
def t(*a): T2.append(a)
def i(*a): I2.append(a)

# ===== A. Money-laundering variants and predicate crimes =====
t("ThirdPartyMoneyLaundering","third-party money laundering","blanchiment d'argent par un tiers","MoneyLaundering","Laundering carried out for others by a person who did not commit the predicate offence. Rated a very high ML threat in Canada's 2023 assessment.","NRA-2023;EUCRIM-6AMLD","high")
t("SelfLaundering","self-laundering","autoblanchiment","MoneyLaundering","Laundering committed by the perpetrator of the criminal activity that generated the property; the EU 2018 Directive requires Member States to punish certain forms.","EUCRIM-6AMLD","high")
t("LaunderingForCriminalOrganisation","laundering for the benefit of a criminal organisation","blanchiment au profit d'une organisation criminelle","MoneyLaundering","Laundering committed for the benefit of, at the direction of or in association with a criminal organisation; Criminal Code s. 462.31(2.1), maximum 14 years.","CC-462.31","high")
t("IllicitDrugTrafficking","illicit drug trafficking","trafic de drogues illicites","PredicateOffence","Predicate offence rated very high as a money laundering threat in Canada's 2023 assessment.","NRA-2023","high")
t("IllegalGambling","illegal gambling","jeu illégal","PredicateOffence","Predicate offence rated very high as a money laundering threat in Canada's 2023 assessment.","NRA-2023","high")
t("Collusion","collusion (bid rigging)","collusion (truquage d'offres)","PredicateOffence","Anti-competitive agreement; grouped with corruption and bribery among very high ML threats in the 2023 Canadian assessment.","NRA-2023","medium")
t("HumanTrafficking","human trafficking","traite de personnes","PredicateOffence","Profit-oriented crime generating proceeds that need laundering (Criminal Code s. 279.01 is cited among offences in the laundering provisions).","NRA-2023;CC-462.31","low")
t("Extortion","extortion","extorsion","PredicateOffence","Profit-oriented crime; the 2023 Canadian assessment notes new extortion schemes as an emerging typology.","NRA-2023","medium")
t("IllegalFishing","illegal fishing","pêche illégale","PredicateOffence","Newly assessed ML threat in Canada's 2023 update.","NRA-2023","high")
t("CounterfeitingAndPiracy","counterfeiting and piracy","contrefaçon et piratage","PredicateOffence","Profit-oriented crime assessed among the 23 ML threats; US predicate list includes copyright infringement and trafficking in counterfeit goods.","NRA-2023;USC-1956","low")
t("SanctionsOffence","sanctions evasion offence","infraction de contournement des sanctions","PredicateOffence","Offence arising from contravention of a restriction or prohibition made under the United Nations Act, the Special Economic Measures Act or the Justice for Victims of Corrupt Foreign Officials Act. Reportable to FINTRAC since August 2024.","FINTRAC-SANC;GAC-SANC","high")

# ===== B. Fraud, identity, tax =====
t("InvestmentFraud","investment fraud","fraude en matière de placement","Fraud","Fraud inducing victims to invest in non-existent or misrepresented opportunities; Europol links it to money mules.","CAFC;EUROPOL-FIN","medium")
t("RomanceFraud","romance fraud","fraude amoureuse","Fraud","Fraud built on a feigned personal relationship. Combined with investment fraud it is often called 'pig butchering'.","CAFC","medium")
t("PigButchering","pig butchering scam","arnaque d'élevage de porcs (« pig butchering »)","Fraud","Romance/investment fraud in which a long cultivation ends in a fake investment platform; the Canadian Anti-Fraud Centre reported an increase in 2023.","CAFC","medium")
t("BusinessEmailCompromise","business email compromise","compromission de courriels d'affaires","Fraud","Fraud in which a criminal impersonates or takes over a business email account to redirect payments; FinCEN identified money mules and real-estate laundering typologies.","EGMONT-BECA","medium")
t("IdentityTheft","identity theft","vol d'identité","Fraud","Obtaining or possessing another person's identity information with intent to use it to commit an indictable offence involving fraud, deceit or falsehood; also trafficking in identity information (Criminal Code s. 402.2).","CC-402.2","high")
t("IdentityFraud","identity fraud","fraude à l'identité","Fraud","Fraudulently personating another person, living or dead, to gain advantage (Criminal Code s. 403).","CC-403","medium")
t("GovernmentImpersonationFraud","government official impersonation","fraude par usurpation de l'identité d'un représentant du gouvernement","Fraud","Fraud in which the offender pretends to be a government or agency official.","CAFC","medium")
t("CapitalMarketFraud","capital market fraud","fraude sur les marchés financiers","Fraud","Fraud affecting the public market price of stocks, shares or merchandise (Criminal Code s. 380(2)); an emerging typology in the 2023 Canadian assessment.","CC-380;NRA-2023","high")
t("OnlineMassMarketingFraud","online mass-marketing fraud","fraude en ligne par marketing de masse","Fraud","Large-scale online fraud; new typologies emerged in the 2023 Canadian assessment.","NRA-2023","medium")
t("HealthCareFraud","health care fraud","fraude dans le domaine de la santé","Fraud","Fraud against public health programmes; the subject of a 2026 FinCEN advisory.","FINCEN-TBML","low")
t("PayrollTaxFraud","payroll tax fraud","fraude liée aux charges sociales","Fraud","Scheme to avoid payroll taxes; referenced in FinCEN's 2023 notice and 2026 advisory.","FINCEN-TBML","low")
t("TaxFraud","tax fraud","fraude fiscale","Fraud","Use of deceit, falsehoods or other fraudulent means to defraud a person or the public of money, applied to taxes; an offence under Criminal Code s. 380, punishable by up to 14 years.","CRA-TAX;CC-380","high")
t("OffshoreTaxNonCompliance","offshore tax non-compliance","inobservation fiscale à l'étranger","TaxEvasion","Hiding assets or income in foreign jurisdictions to evade tax.","CRA-TAX","medium")
t("TaxEvasionSchemePromotion","promotion of tax evasion schemes","promotion de stratagèmes d'évasion fiscale","TaxEvasion","Promoting or selling schemes that help others evade tax.","CRA-TAX","medium")
t("FalsifiedTaxRecords","falsifying records and claims","falsification de registres et de demandes","TaxEvasion","Falsifying records, not reporting income on purpose, inflating expenses or claiming a fraudulent refund or benefit.","CRA-TAX","high")
t("TaxAvoidance","tax avoidance","évitement fiscal","PROC","Arrangement reducing tax within or at the edge of the law; a civil matter handled by audit, unlike evasion, which is criminal. Not a financial crime.","CRA-TAX","medium")
t("MoneyMuleActivity","money mule activity","activité de mule financière","FinancialCrime","Receiving and forwarding illicit funds for others through one's own account; used by networks running investment fraud.","EUROPOL-FIN","medium")
t("ScamCompoundOperation","scam compound operation","exploitation d'un complexe d'arnaques","Fraud","Organised operation running large-scale fraud typologies from a compound, supported by money mules and laundering facilitators.","FATF-SCAM","low")
t("RipDealScam","rip deal scam","arnaque du « rip deal »","Fraud","Scheme in which a suspect lures a victim interested in investing or buying and then steals the funds.","EUROPOL-FIN","low")

# ===== C. Bribery and corruption detail =====
t("ActiveBribery","active bribery","corruption active","Bribery","Offence of the person who promises or gives the bribe.","OECD-CONV","high")
t("PassiveBribery","passive bribery","corruption passive","Bribery","Offence of the person who requests or accepts the bribe.","OECD-CONV","medium")
t("BooksAndRecordsOffence","books and records offence (foreign bribery)","infraction relative aux livres et registres","Corruption","Falsifying or omitting entries, keeping off-books accounts, recording non-existent expenditures, using false documents or destroying records early, for the purpose of bribing a foreign public official or hiding it (CFPOA s. 4; up to 14 years).","CFPOA-2013","high")
t("FacilitationPayment","facilitation payment","paiement de facilitation","Bribery","Small payment to expedite routine government action. The facilitation payments exception to the Canadian foreign bribery offence was eliminated.","CFPOA-2013","high")
t("InfluencePeddling","influence peddling","trafic d'influence","Corruption","Offering or accepting an advantage to exert improper influence over a public decision; the Criminal Code also covers frauds on the government.","CFPOA-GUIDE","low")

# ===== D. Sanctions evasion variants =====
t("DualUseGoodsProcurementEvasion","illegal procurement of dual-use goods","acquisition illégale de biens à double usage","SanctionsEvasion","Procurement of dual-use goods for illegal export to sanctioned end-users and the laundering of the related proceeds; subject of a 2024 joint financial intelligence advisory.","GAC-SANC","high")
t("OilPriceCapEvasion","oil price cap evasion","contournement du plafonnement du prix du pétrole","SanctionsEvasion","Circumventing the price cap on seaborne Russian-origin oil and petroleum products.","GAC-SANC","high")
t("IndirectDealingWithListedPerson","indirect dealing with a listed person","opération indirecte avec une personne inscrite","SanctionsEvasion","Entering or facilitating a transaction related to a dealing with a listed person through a third party, including a non-Canadian third party, as prohibited by most SEMA and JVCFOA regulations.","GAC-SANC","high")

# ===== E. Laundering and fraud typologies =====
t("Smurfing","smurfing","fractionnement par prête-noms (« smurfing »)","Structuring","Use of many individuals ('smurfs') to deposit small amounts in cash or instruments to stay under reporting thresholds.","FINCEN-TBML","high")
t("MicroStructuring","micro-structuring","micro-structuration","Structuring","Frequent cash deposits below USD 1,000 followed by foreign ATM withdrawals, as described by FinCEN.","FINCEN-TBML","high")
t("TradeBasedMoneyLaundering","trade-based money laundering","blanchiment d'argent par le commerce international","MoneyLaundering","Use of international trade transactions to move value across borders and disguise the origin of criminal proceeds.","FINCEN-TBML","high")
t("OverInvoicing","over-invoicing","surfacturation","TradeBasedMoneyLaundering","Misrepresenting the price of goods or services upward to move value out of one country.","FINCEN-TBML","high")
t("UnderInvoicing","under-invoicing","sous-facturation","TradeBasedMoneyLaundering","Misrepresenting the price of goods or services downward.","FINCEN-TBML","high")
t("DoubleInvoicing","double invoicing","double facturation","TradeBasedMoneyLaundering","Invoicing the same goods or services more than once.","FINCEN-TBML","high")
t("BlackMarketPesoExchange","black market peso exchange","marché noir du peso","TradeBasedMoneyLaundering","Complex trade-based scheme in which brokers swap pesos for drug dollars and use the dollars to buy goods that are resold.","FINCEN-TBML","high")
t("PhantomShipment","phantom shipment","expédition fictive","TradeBasedMoneyLaundering","Paperwork for goods that are not actually shipped, used to justify payments.","FINCEN-TBML","low")
t("UndergroundBanking","underground banking (informal value transfer)","système bancaire clandestin (transfert informel de valeur)","MoneyLaundering","Informal value transfer outside the regulated sector, such as hawala; noted by UNODC with casinos and organised crime.","UNODC-ML","low")
t("CasaDeCambioUse","use of money exchange houses (casas de cambio)","recours aux maisons de change (casas de cambio)","MoneyLaundering","Negotiating sequentially numbered checks through foreign money services businesses.","FINCEN-TBML","high")
t("ShellCompanyUse","use of shell companies","recours à des sociétés écrans","MoneyLaundering","Moving or hiding funds through companies with no real operations; in Egmont trade-based laundering cases.","EGMONT-BECA;UNODC-ML","medium")
t("NomineeUse","use of a nominee","recours à un prête-nom","MoneyLaundering","Account or transaction activity conducted by a person other than the stated account holder, or accounts held in the names of family members or entities with no apparent purpose.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("GatekeeperUse","use of a gatekeeper","recours à un contrôleur d'accès","MoneyLaundering","Using a professional such as a lawyer or accountant to carry out transactions, hide the client's identity or lend credibility.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("ThirdPartyUse","use of a third party","recours à un tiers","MoneyLaundering","Deposits, transfers or transactions made by or through persons unrelated to the account holder.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("StrawPartyAccount","straw party account","compte d'un homme de paille","MoneyLaundering","Account opened by a visitor who later gives control of cheque books and cards to the beneficial owner.","FINCEN-TBML","high")
t("FunnelAccountUse","funnel or pass-through account use","recours à un compte de transit","MoneyLaundering","Account in which funds are received in one place and moved out in the same or nearly the same amounts, or pass-through use of a professional's account.","FINCEN-TBML;FINTRAC-IND-FIN","medium")
t("CommingledFunds","commingling of illicit and legitimate funds","mélange de fonds illicites et licites","MoneyLaundering","Mixing criminal proceeds with legitimate receipts at financial institutions.","FINCEN-TBML","high")
t("WireTransferLayering","layering through wire transfers","empilage par télévirements","Layering","Series of complicated transfers that seem to hide the source and intended use of funds.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("RealEstateLaundering","laundering through real estate","blanchiment par l'immobilier","MoneyLaundering","Purchase of real estate with illicit funds, also in BEC and corruption cases.","UNODC-ML;EGMONT-BECA","medium")
t("CasinoLaundering","laundering through casinos and gambling","blanchiment par les casinos et le jeu","MoneyLaundering","Gambling-based laundering with defined stages described by UNODC.","UNODC-ML","low")
t("HighValueAssetPurchase","purchase of high-value assets","achat d'actifs de grande valeur","MoneyLaundering","Purchase of valuable assets such as vehicles or luxury goods with illicit funds; inconsistent with reported source of wealth.","UNODC-ML;FINTRAC-IND-FIN","medium")
t("CashCourierSmuggling","cash courier smuggling","passage d'espèces par des passeurs","BulkCashSmuggling","Carrying currency or monetary instruments across borders by couriers.","UNODC-ML","medium")
t("PrivacyCoinConversion","privacy-coin conversion","conversion en cryptomonnaies à confidentialité renforcée","MoneyLaundering","Exchanging large volumes of bitcoin for privacy coins or holding mainly privacy coins, noted by FINTRAC as an indicator.","FINTRAC-IND-VC","high")
t("MixerUse","use of a cryptocurrency mixer","recours à un mélangeur de cryptomonnaies","MoneyLaundering","Service that mixes crypto-asset flows to break the trail between sender and recipient.","FINTRAC-IND-VC","low")
t("CorruptionProceedsLaundering","laundering of the proceeds of corruption","blanchiment du produit de la corruption","MoneyLaundering","Laundering of funds derived from bribery or embezzlement of public funds, often through shell companies.","EGMONT-BECA;FINTRAC-IND-FIN","medium")
t("CommissionToOffshoreAccount","commission payment to an offshore account","paiement de commission sur un compte à l'étranger","Bribery","Commission payments to offshore bank accounts as a vehicle for bribes.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")

# ===== F. Indicators (red flags) =====
t("MLTFIndicator","ML/TF indicator (red flag)","indicateur de BA/FT (signal d'alarme)","GDC","Fact, behaviour, pattern or contextual factor that may initiate suspicion or show something unusual in the absence of a reasonable explanation; one indicator alone may not appear suspicious.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("IdentificationIndicator","indicator related to identifying the person or entity","indicateur lié à la vérification de l'identité","MLTFIndicator","For example inability to identify the client, refusal to give required information or beneficial owner details.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("ClientBehaviourIndicator","indicator related to client behaviour","indicateur lié au comportement du client","MLTFIndicator","For example statements about criminal activity, untruthfulness, or conducting transactions at different locations.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("ProfileInconsistencyIndicator","indicator of transactions inconsistent with the client profile","indicateur d'opérations incompatibles avec le profil","MLTFIndicator","For example activity far exceeding the projected activity at account opening or inconsistent with financial standing.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("ProductServiceIndicator","indicator related to products and services","indicateur lié aux produits et services","MLTFIndicator","For example multiple accounts at several institutions for no apparent reason, or a personal account used for business.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("AccountActivityChangeIndicator","indicator related to change in account activity","indicateur lié à la modification de l'activité des comptes","MLTFIndicator","For example an inactive account suddenly active, or ownership change with increased activity.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("AtypicalActivityIndicator","indicator based on atypical transactional activity","indicateur fondé sur une activité transactionnelle atypique","MLTFIndicator","For example complicated transfers that seem to hide the source of funds, or links between unconnected businesses.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("StructuringIndicator","indicator of structuring below reporting or identification thresholds","indicateur d'opérations structurées sous les seuils de déclaration ou d'identification","MLTFIndicator","For example structured deposits across branches or institutions, or collaboration with others to avoid thresholds.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("WireTransferIndicator","indicator involving wire transfers","indicateur concernant les télévirements","MLTFIndicator","For example a client who does not know the sender or recipient, or who sends wires abroad using cash, prepaid cards or money orders at many locations.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("ForeignJurisdictionIndicator","indicator involving non-Canadian jurisdictions","indicateur lié à des opérations concernant des territoires étrangers","MLTFIndicator","For example transactions with higher-risk jurisdictions, drug-producing or transit areas, or conflict zones.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("ThirdPartyUseIndicator","indicator related to use of a third party","indicateur lié à l'utilisation de tiers","MLTFIndicator","For example deposits by non-account-holders or unrelated senders to the same beneficiary.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("NomineeIndicator","indicator related to use of a nominee","indicateur lié à l'utilisation d'un prête-nom","MLTFIndicator","For example another person conducting most of the account activity.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("GatekeeperIndicator","indicator related to use of a gatekeeper","indicateur lié à l'utilisation d'un contrôleur d'accès","MLTFIndicator","For example avoiding identifying the client, accepting higher fees, or using the professional's account atypically.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("CorruptionIndicator","indicator related to bribery and corruption","indicateur de BA lié à la corruption","MLTFIndicator","Indicators of laundering related to bribery and corruption.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("OpaqueGovernmentContract","opaque long-term government contract","contrat gouvernemental opaque à long terme","CorruptionIndicator","Indicator of foreign corruption.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("StateOwnedEntityServices","services to state-owned entities in high-risk corruption jurisdictions","services fournis à des entités appartenant à l'État dans des territoires à risque élevé de corruption","CorruptionIndicator","Indicator of foreign corruption.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("GovernmentBusinessPersonalAccount","government business conducted through personal accounts","activités gouvernementales menées par le biais de comptes personnels","CorruptionIndicator","Indicator of foreign corruption.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("UnrelatedIntermediaryIndicator","involvement of unrelated entities, intermediaries or consultants","participation d'entités indépendantes, d'intermédiaires ou d'experts-conseils","CorruptionIndicator","Intermediaries that took no part in the project or would not usually be involved in the client's line of business.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("HighValuePaymentHighRisk","high-value payments in high-risk jurisdictions","paiements de grande valeur dans des territoires à risque élevé","CorruptionIndicator","Indicator of foreign corruption.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("OpaqueNewEntityTransactions","transactions with opaque or newly established entities","opérations avec des entités opaques ou nouvellement établies","CorruptionIndicator","Indicator of foreign corruption.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("RoutingThroughUnrelatedCountries","funds routed through intermediaries in unrelated countries","fonds acheminés par des intermédiaires dans des pays sans lien apparent","CorruptionIndicator","Indicator of foreign corruption.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("FictitiousEmailFalseInvoices","fictitious email addresses and false invoices","adresses électroniques fictives et fausses factures","CorruptionIndicator","Indicator of foreign corruption.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("OwnershipObscuringIndicator","use of third parties or legal entities to obscure ownership","utilisation de tiers ou d'entités juridiques pour dissimuler la propriété","CorruptionIndicator","Indicator of foreign corruption.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("VagueOrFraudulentDocumentation","vague or fraudulent documentation","documents vagues ou frauduleux","CorruptionIndicator","Vague or incomplete payment details, or fraudulent documentation used to justify transfers.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("PEPIndicator","indicator related to politically exposed persons","indicateur lié aux personnes politiquement vulnérables","MLTFIndicator","Indicators for domestic and foreign politically exposed persons.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("UnexplainedNetWorthGrowth","unexplained growth in net worth","augmentation inexpliquée de la valeur nette","PEPIndicator","Indicator for politically exposed persons.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("PEPTravelLodgingPayments","payments for travel and lodging of a politically exposed person","paiements des frais de voyage et d'hébergement d'une personne politiquement vulnérable","PEPIndicator","Indicator for politically exposed persons.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("HighValueAssetTransactionIndicator","high-value asset transactions inconsistent with source of wealth","opérations portant sur des actifs de grande valeur","PEPIndicator","Asset transactions inconsistent with the reported source of wealth or normal lifestyle.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("NoCommercialPurposeEntities","ownership of entities with little or no commercial purpose","propriété d'entités ayant peu ou pas d'objet commercial","PEPIndicator","Indicator for politically exposed persons.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("MultipleAccountsNoJustification","use of multiple bank accounts without commercial justification","utilisation de plusieurs comptes bancaires sans justification commerciale","PEPIndicator","Indicator for politically exposed persons.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("TerroristFinancingIndicator","indicator specifically related to terrorist financing","indicateur spécifiquement lié au FT","MLTFIndicator","For example transactions in or near armed-conflict zones, accounts of entities linked to suspected terrorist organisations, or non-profit use of funds inconsistent with the stated purpose.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("VirtualCurrencyIndicator","virtual currency ML/TF indicator","indicateur de BA/FT lié à la monnaie virtuelle","MLTFIndicator","For example a portfolio mostly of privacy coins, large bitcoin-to-privacy-coin swaps, or unwillingness to explain the source of privacy coins.","FINTRAC-IND-VC","high")
t("TBMLIndicator","trade-based money laundering indicator","indicateur de blanchiment par le commerce international","MLTFIndicator","Red flags from FinCEN advisory FIN-2010-A001; none alone is clear evidence.","FINCEN-TBML","high")
t("ThirdPartyPaymentForGoods","third-party payment for goods or services","paiement par un tiers pour des biens ou services","TBMLIndicator","Payment by an intermediary unrelated to the seller or purchaser, possibly to obscure the origin of funds.","FINCEN-TBML","high")
t("AmendedLetterOfCredit","amended letter of credit without justification","lettre de crédit modifiée sans justification","TBMLIndicator","Trade finance red flag.","FINCEN-TBML","high")
t("MissingTradeDocumentation","inability to produce supporting trade documentation","incapacité de produire des pièces justificatives","TBMLIndicator","Customer cannot produce invoices to support the transaction.","FINCEN-TBML","high")
t("TradeDocumentDiscrepancy","discrepancies between trade documents","écarts entre les documents commerciaux","TBMLIndicator","Significant differences between descriptions of goods on the bill of lading, invoice and other documents.","FINCEN-TBML","high")
t("RoundDenominationInstruments","round-denomination instruments under USD 3,000","instruments de dénomination ronde inférieurs à 3 000 $ US","TBMLIndicator","Traveller's cheques, cashier's cheques or money orders in round amounts, sometimes sequentially numbered.","FINCEN-TBML","high")
t("SuddenOnsetCessationPayments","sudden onset and cessation of payments","début et arrêt soudains des paiements","TBMLIndicator","Account possibly used temporarily to launder illicit proceeds.","FINCEN-TBML","high")
t("PassThroughSameAmount","funds passed through in the same or nearly the same amounts","fonds transférés en des montants identiques ou presque","TBMLIndicator","Funds received and moved out at the same amounts, often involving high-risk jurisdictions.","FINCEN-TBML","high")
t("SanctionsEvasionIndicator","sanctions evasion indicator","indicateur de contournement des sanctions","MLTFIndicator","Characteristics of financial activity associated with suspected sanctions evasion, described in FINTRAC's special bulletin; an owner or controller link to listed persons or inconsistent responses prompt further investigation.","FINTRAC-SANC;GAC-SANC","medium")

# ===== G. Risk concepts =====
t("MLTFThreat","ML/TF threat","menace de BA/FT","GDC","Person, group or activity that can exploit vulnerabilities to launder proceeds or finance terrorism; rated low, medium, high or very high in Canadian assessments.","NRA-2023","high")
t("MLTFVulnerability","ML/TF vulnerability","vulnérabilité au BA/FT","GDC","Feature of a sector, product or system that threats can exploit; Canada assessed 33 sectors and products.","NRA-2023","high")
t("InherentRisk","inherent ML/TF risk","risque inhérent de BA/FT","GDC","Risk before mitigation, a function of threats, inherent vulnerabilities and consequences.","NRA-2023;NRA-2025","high")
t("ResidualRisk","residual ML/TF risk","risque résiduel de BA/FT","GDC","Risk remaining after mitigation measures; the 2025 assessment adds a residual risk lens.","NRA-2025","high")
t("RiskRating","risk rating","cote de risque","GDC","Qualitative level: low, medium, high or very high.","NRA-2023","high")
t("RiskAssessment","ML/TF risk assessment","évaluation des risques de BA/FT","GDC","Assessment of threats, vulnerabilities and consequences, national or at entity level. Reporting entities must assess risk as part of their compliance program.","NRA-2025","high")
t("ThreatAssessmentCriterion","threat assessment criterion","critère d'évaluation de la menace","GDC","Criteria used to rate an ML threat: sophistication, capability, scope and proceeds of crime.","NRA-2023","high")
t("ThreatActorRole","threat actor","auteur de la menace","ROLE","Role of an agent that carries out or enables laundering or terrorist financing.","NRA-2023","medium")

# ===== H. Roles and actors =====
t("Nominee","nominee","prête-nom","ROLE","Person who holds accounts or conducts transactions on behalf of another, hiding the real principal.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("Gatekeeper","gatekeeper","contrôleur d'accès","ROLE","Professional such as a lawyer or accountant whose services can give access to the financial system or lend credibility to transactions.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("MoneyMule","money mule","mule financière","ROLE","Person who receives and passes on illicit funds through their account.","EUROPOL-FIN","medium")
t("Smurf","smurf","« smurf » (déposant fractionné)","ROLE","Person making small structured deposits for another.","FINCEN-TBML","high")
t("StrawParty","straw party","homme de paille","ROLE","Account holder in name only who gives control to the real owner.","FINCEN-TBML","high")
t("ForeignPEP","politically exposed foreign person","étranger politiquement vulnérable","PoliticallyExposedPerson","Foreign person with a prominent public function.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("DomesticPEP","politically exposed domestic person","national politiquement vulnérable","PoliticallyExposedPerson","Domestic person with a prominent public function.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("HeadOfInternationalOrganisation","head of an international organisation","dirigeant d'une organisation internationale","PoliticallyExposedPerson","Person heading an international organisation, treated like a politically exposed person.","FINTRAC-IND-FIN","high")
t("ForeignPublicOfficial","foreign public official","agent public étranger","ROLE","Official whose bribery is criminalised by the OECD Convention and the CFPOA.","OECD-CONV;CFPOA-2013","high")
t("LegalEntityCustomer","legal entity customer","client personne morale","Customer","Company or other legal entity that opens an account; US CDD rule requires identifying its beneficial owners.","FINCEN-CDD","high")
t("LegalEntity","legal entity","personne morale","AGG","Organisation recognised as a legal person.","FINCEN-CDD;AMLR-OEIL","medium")
t("ShellCompany","shell company","société écran","LegalEntity","Company without real operations, used to move or hide funds.","EGMONT-BECA","medium")
t("FrontCompany","front company","société de façade","LegalEntity","Operating business used to commingle illicit and legitimate funds.","EGMONT-BECA","low")
t("LegalArrangement","trust or similar legal arrangement","fiducie ou construction juridique similaire","AGG","Arrangement covered by beneficial ownership transparency rules.","AMLR-OEIL","medium")
t("NonProfitOrganisation","non-profit organisation","organisme sans but lucratif","LegalEntity","Entity whose use of funds inconsistent with its purpose is a terrorist financing indicator.","FINTRAC-IND-FIN","high")
t("StateOwnedEntity","state-owned entity","entité appartenant à l'État","LegalEntity","Entity owned by a state; services to such entities in high-risk jurisdictions are a corruption indicator.","FINTRAC-IND-FIN","high")
t("CriminalOrganisation","criminal organisation","organisation criminelle","AGG","Group whose activity can aggravate laundering offences (Canada: 14 years).","CC-462.31;EUCRIM-6AMLD","high")
t("TerroristOrganisation","terrorist organisation","organisation terroriste","AGG","Group whose financing is the object of terrorist financing offences and listing measures.","GAC-SANC","medium")
t("InternationalOrganisation","international organisation","organisation internationale","AGG","Intergovernmental body such as the FATF, Egmont Group, OECD or United Nations.","FATF-REC","medium")
t("TaxAuthority","tax authority","autorité fiscale","CompetentAuthority","Authority that investigates tax evasion and tax fraud.","CRA-TAX","high")
t("ProsecutionAuthority","prosecution authority","autorité de poursuite","CompetentAuthority","Authority deciding whether to prosecute.","CRA-TAX","high")
t("CustomsAuthority","customs and border authority","autorité douanière et frontalière","CompetentAuthority","Authority enforcing sanctions and export controls at the border.","GAC-SANC","high")
t("IntelligenceService","security intelligence service","service de renseignement de sécurité","CompetentAuthority","Body that may receive disclosures about property of listed persons.","FINTRAC-SANC","high")
t("OrganisationOfFIUs","network of financial intelligence units","réseau de cellules de renseignements financiers","InternationalOrganisation","Association of FIUs for information exchange, such as the Egmont Group.","EGMONT-BECA","medium")

# ===== I. More reporting-entity types =====
t("FinancingOrLeasingEntity","financing or leasing entity","entité de financement ou de bail","ReportingEntity","Reporting entity since 10 July 2025.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("Factor","factor","affactureur","ReportingEntity","Reporting entity since 10 July 2025.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("ChequeCasher","cheque casher","entreprise d'encaissement de chèques","ReportingEntity","Reporting entity since 10 July 2025.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("TitleInsurer","title insurer","assureur de titres","ReportingEntity","Reporting entity since 1 October 2025.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("PrivateATMAcquirer","acquirer services for private automated banking machines","services d'un acquéreur de guichet automatique privé","ReportingEntity","Reporting entity since 1 October 2025.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("MoneyOrderSellingCrownAgent","Crown agent selling money orders","mandataire de Sa Majesté vendant des mandats-poste","ReportingEntity","Reporting entity.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("LoanCompany","loan company","société de prêt","FinancialEntity","Financial entity.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("CreditUnionCentral","credit union central","centrale de caisses de crédit","FinancialEntity","Reporting when offering financial services to anyone other than a member entity.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("FinancialServicesCooperative","financial services cooperative","coopérative de services financiers","FinancialEntity","Financial entity.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("UnregulatedTrustCompany","unregulated trust company","société de fiducie non réglementée","TrustCompany","Trust company outside prudential regulation, still a reporting entity.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("ForeignMSB","foreign money services business","entreprise de services monétaires étrangère","MoneyServicesBusiness","Money services business operating from abroad that serves Canada.","FINTRAC-WHO;FINTRAC-WHO-FR","high")
t("CoveredFinancialInstitution","US covered financial institution (CDD rule)","institution financière visée (règle américaine sur la diligence)","ReportingEntity","Banks, mutual funds, securities brokers or dealers, futures commission merchants and introducing brokers in commodities.","FINCEN-CDD","high")
t("EstateAgent","estate agent (EU)","agent immobilier (UE)","ReportingEntity","Obliged entity in the EU.","AMLR-OEIL","high")
t("AuditorOrTaxAdvisor","auditor or tax advisor (EU)","auditeur ou conseiller fiscal (UE)","ReportingEntity","Obliged entity in the EU.","AMLR-OEIL","high")
t("FootballClubOrAgent","professional football club or agent (EU)","club de football professionnel ou agent (UE)","ReportingEntity","Obliged entity for certain transactions with investors, sponsors, agents or transfers of players.","AMLR-OEIL","high")
t("CreditIntermediary","mortgage or consumer credit intermediary (EU)","intermédiaire en crédit hypothécaire ou à la consommation (UE)","ReportingEntity","Obliged entity in the EU.","AMLR-OEIL","high")
t("TrustOrCompanyServiceProvider","trust or company service provider","prestataire de services aux fiducies et aux sociétés","DNFBP","Provider forming or administering companies and trusts; applies enhanced measures for high-net-worth customers in the EU.","AMLR-OEIL;FATF-REC","medium")
t("AssetManager","asset management service (EU)","service de gestion d'actifs (UE)","ReportingEntity","Obliged entity; extended measures apply above EUR 5,000,000 managed for customers holding EUR 50,000,000 or more.","AMLR-OEIL","high")

# ===== J. More obligations, sanctions mechanics, reports, guidance =====
t("IdentityVerification","identity verification","vérification de l'identité","Obligation","Verify clients' identity for certain activities and transactions under the PCMLTFA regulations.","FINTRAC-WHO","medium")
t("PEPDetermination","PEP determination and enhanced measures","détermination du statut de personne politiquement vulnérable","Obligation","Determine whether a customer or beneficial owner is a politically exposed person and apply enhanced measures.","FATF-REC;FINTRAC-IND-FIN","medium")
t("ListedPersonPropertyReporting","listed person property reporting","déclaration des biens d'une personne inscrite","Obligation","Report property owned or controlled by listed persons or entities and disclose to the RCMP or CSIS.","FINTRAC-SANC","high")
t("MinisterialDirectiveCompliance","ministerial directive compliance","conformité aux directives ministérielles","Obligation","Apply ministerial directives and transaction restrictions made under the PCMLTFA.","FINTRAC-SANC","high")
t("BeneficialOwnerDiscrepancyReporting","reporting of beneficial ownership discrepancies","déclaration des écarts sur les bénéficiaires effectifs","Obligation","Report discrepancies between central registers and information collected (EU).","AMLR-OEIL","high")
t("MSBRegistration","money services business registration","inscription des entreprises de services monétaires","Obligation","Registration with the FIU (PCMLTFA Part 1) and, in the US, registration of money transmitting businesses (31 U.S.C. 5330).","PCMLTFA;BSA","medium")
t("StaffTraining","staff training and awareness","formation et sensibilisation du personnel","Obligation","Ensure staff are aware of AML/CFT requirements; 31 U.S.C. 5334 addresses AML/CFT training.","AMLR-OEIL;BSA","high")
t("SpecialMeasures","special measures for primary money laundering concern","mesures spéciales visant une juridiction préoccupante","Obligation","US power to impose special measures on jurisdictions, institutions, transactions or accounts of primary money laundering concern (31 U.S.C. 5318A, section 311 of the USA PATRIOT Act).","USC-5318A;TREAS-311","medium")
t("CustomerRiskProfile","customer risk profile","profil de risque du client","GDC","Profile built from understanding the nature and purpose of the customer relationship (US CDD rule).","FINCEN-CDD","high")
t("Designation","designation of a listed person","inscription d'une personne sur une liste","PROC","Act of adding a person or entity to sanctions regulations or consolidated lists, producing a dealings prohibition and asset freeze.","GAC-SANC","high")
t("Permit","sanctions permit","permis (sanctions)","GDC","Ministerial authorisation, case by case, of an activity otherwise prohibited under SEMA or JVCFOA.","GAC-SANC","high")
t("Certificate","sanctions certificate","certificat (sanctions)","GDC","Ministerial authorisation under the United Nations Act.","GAC-SANC","high")
t("WindDownPeriod","wind-down period","période de transition","GDC","Delay after entry into force before a prohibition takes effect.","GAC-SANC","high")
t("OwnershipAndControlTest","ownership and control test","critère de propriété et de contrôle","GDC","Rule deciding when a person owns or controls an entity for sanctions or beneficial ownership purposes.","GAC-SANC;OFAC-401;AMLR-OEIL;FINCEN-CDD","high")
t("ListedPersonPropertyReport","listed person or entity property report","rapport sur les biens d'une personne ou entité inscrite","Report","Report to FINTRAC of property owned or controlled by a listed person or entity.","FINTRAC-SANC","high")
t("GuidanceDocument","regulatory guidance or advisory","directive ou avis réglementaire","GDC","Non-binding guidance, bulletin or advisory with indicators and examples.","FINTRAC-IND-FIN;FINCEN-TBML","high")
t("LegalProvision","legal provision","disposition législative","LegalInstrument","Section of a statute or regulation.","CC-462.31","high")
t("Monetary_Instrument","monetary instrument","instrument monétaire","Property","Currency, cheques, money orders and similar negotiable instruments covered by US cash reporting and laundering law.","BSA;USC-1956","medium")
t("Cash","cash","espèces","Property","Currency; cash transactions at or above thresholds are reportable.","BSA;PCMLTFA","medium")
t("PrivacyCoin","privacy coin","cryptomonnaie à confidentialité renforcée","VirtualAsset","Virtual currency designed to obscure transaction details; a FINTRAC indicator when held in volume.","FINTRAC-IND-VC","high")
t("HighRiskJurisdictionCorruption","jurisdiction at high risk of corruption","territoire présentant un risque élevé de corruption","HighRiskJurisdiction","Jurisdiction scoring low on the Corruption Perceptions Index, with AML/CFT deficiencies or banking secrecy.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
t("HighRiskIndustryBribery","industry at high risk of bribery","secteur présentant un risque élevé de corruption","GDC","For example public works and construction, oil and gas, and mining.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")

# ===== individuals =====
i("CriminalCode","Criminal Code (Canada)","Code criminel (Canada)","Statute","Canadian criminal law; includes the laundering offence (s. 462.31), fraud (s. 380), identity theft (s. 402.2) and terrorist entity listing measures.","CC-462.31;CC-380","high")
i("CC_s462_31","Criminal Code s. 462.31 (laundering proceeds of crime)","Code criminel, art. 462.31 (recyclage des produits de la criminalité)","LegalProvision","Using, transferring, transporting or otherwise dealing with property or proceeds with intent to conceal or convert them, knowing, believing or reckless that they derive from a designated offence; up to 10 years, or 14 for a criminal organisation.","CC-462.31","high")
i("CC_s380","Criminal Code s. 380 (fraud)","Code criminel, art. 380 (fraude)","LegalProvision","Fraud over CAD 5,000: up to 14 years; minimum two years if over CAD 1 million; s. 380(2) covers affecting the public market.","CC-380","high")
i("CC_s402_2","Criminal Code s. 402.2 (identity theft)","Code criminel, art. 402.2 (vol d'identité)","LegalProvision","Obtaining, possessing or trafficking in identity information with intent to commit fraud-based offences; up to 5 years.","CC-402.2","high")
i("ITA_s239","Income Tax Act s. 239 (evasion)","Loi de l'impôt sur le revenu, art. 239 (évasion)","LegalProvision","Tax evasion offence; fines of up to 200% of the tax evaded and up to five years in jail.","ITA-239;CRA-TAX","high")
i("CFPOA_s3","CFPOA s. 3 (bribing a foreign public official)","LCAPE, art. 3 (corruption d'un agent public étranger)","LegalProvision","Up to 14 years since the 2013 amendment.","CFPOA-2013","high")
i("CFPOA_s4","CFPOA s. 4 (books and records)","LCAPE, art. 4 (livres et registres)","LegalProvision","Accounting offence; up to 14 years.","CFPOA-2013","high")
i("PCMLTFA_s77","PCMLTFA s. 77(1) (failure to report)","LRPCFAT, par. 77(1) (défaut de déclarer)","LegalProvision","Failure to report is an offence liable to a fine of up to CAD 1,000,000 on summary conviction.","GAC-SANC","high")
i("USC_18_1956","18 U.S.C. 1956 (laundering of monetary instruments)","18 U.S.C. 1956 (blanchiment d'instruments monétaires)","LegalProvision","US offence of laundering monetary instruments involving specified unlawful activity.","USC-1956","high")
i("USC_31_5324","31 U.S.C. 5324 (structuring prohibited)","31 U.S.C. 5324 (interdiction de structuration)","LegalProvision","Prohibits structuring transactions to evade reporting requirements.","BSA","high")
i("USC_31_5318A","31 U.S.C. 5318A (special measures)","31 U.S.C. 5318A (mesures spéciales)","LegalProvision","Special measures against primary money laundering concern.","USC-5318A","high")
i("CFR_31_1010_230","31 CFR 1010.230 (beneficial ownership of legal entity customers)","31 CFR 1010.230 (bénéficiaires effectifs des clients personnes morales)","LegalProvision","Identify and verify beneficial owners of legal entity customers: individuals owning 25% or more and one controlling individual.","FINCEN-CDD","high")
i("Directive_EU_2018_1673","Directive (EU) 2018/1673 (criminal law on money laundering)","Directive (UE) 2018/1673 (droit pénal et blanchiment)","Regulation","Harmonises predicate offences (22 categories), covers virtual currencies as property, punishes self-laundering, and requires a four-year maximum penalty; transposition by 3 December 2020.","EUCRIM-6AMLD","high")
i("Directive_EU_2024_1226","Directive (EU) 2024/1226 (violation of restrictive measures)","Directive (UE) 2024/1226 (violation des mesures restrictives)","Regulation","Minimum rules on criminal offences and penalties for violating or circumventing Union restrictive measures; amends Directive 2018/1673.","EU-2024-1226","medium")
i("FCPA","Foreign Corrupt Practices Act (US)","Foreign Corrupt Practices Act (États-Unis)","Statute","US law with anti-bribery provisions applying to issuers, domestic concerns and others, plus accounting provisions.","FCPA-DOJ","medium")
i("OECD_TenGlobalPrinciples","Fighting Tax Crime: the Ten Global Principles","Lutte contre la criminalité fiscale : les dix principes mondiaux","InternationalStandard","OECD guide, including making tax crimes a predicate offence for money laundering.","OECD-TAX","medium")
i("OECD_CRS","OECD Common Reporting Standard","Norme commune de déclaration de l'OCDE","InternationalStandard","Standard for automatic exchange of financial account information in tax matters.","OECD-CRS","medium")
i("ReportingOfGoodsRegulations","PCMLTF Reporting of Goods Regulations","Règlement sur la déclaration des marchandises (LRPCFAT)","Regulation","In force 1 April 2025; traders declare whether goods relate to laundering, terrorist financing or sanctions evasion.","GAC-SANC","high")
i("PCMLTF_STR_Regulations","PCMLTF Suspicious Transaction Reporting Regulations (SOR/2001-317)","Règlement sur la déclaration des opérations douteuses (DORS/2001-317)","Regulation","Regulation setting the content of suspicious transaction reports.","PCMLTFA","medium")
i("FINCEN_FIN_2010_A001","FinCEN Advisory FIN-2010-A001 (trade-based money laundering)","Avis FIN-2010-A001 de FinCEN (blanchiment par le commerce)","GuidanceDocument","Red flags for trade-based laundering and black market peso exchange.","FINCEN-TBML","high")
i("FINTRAC_FinancialEntitiesIndicators","FINTRAC ML/TF indicators: financial entities","Indicateurs de BA/FT de CANAFE : entités financières","GuidanceDocument","Indicators developed from a three-year review of cases and high-quality STRs; updated Nov 2025.","FINTRAC-IND-FIN;FINTRAC-IND-FIN-FR","high")
i("FINTRAC_VCIndicators","FINTRAC ML/TF indicators: virtual currency transactions","Indicateurs de BA/FT de CANAFE : monnaie virtuelle","GuidanceDocument","Published June 2021.","FINTRAC-IND-VC","high")
i("FINTRAC_STRGuidance","FINTRAC guidance on reporting suspicious transactions","Directive de CANAFE sur la déclaration des opérations douteuses","GuidanceDocument","Covers who must report and the reasonable grounds to suspect standard.","FINTRAC-STR","high")
i("FINTRAC_SanctionsGuidance","FINTRAC guidance: report suspected sanctions evasion","Directive de CANAFE : déclarer le contournement présumé des sanctions","GuidanceDocument","Report on STRs; one report per suspected offence if both laundering and sanctions evasion are suspected.","FINTRAC-SANC","high")
i("NRA_2023","Updated Assessment of Inherent Risks of ML/TF in Canada (2023)","Évaluation actualisée des risques inhérents de BA/FT au Canada (2023)","RiskAssessment","Assessed 23 profit-oriented crimes plus third-party laundering and 33 sectors and products.","NRA-2023","high")
i("NRA_2025","2025 Assessment of ML/TF Risks in Canada","Évaluation de 2025 des risques de BA/FT au Canada","RiskAssessment","Inherent assessment with an added residual risk lens; published 22 August 2025.","NRA-2025","high")
i("OFAC_50PercentRule","OFAC 50 Percent Rule","Règle des 50 % de l'OFAC","OwnershipAndControlTest","Entities directly or indirectly owned 50% or more in aggregate by blocked persons are themselves blocked.","OFAC-401","high")
i("SEMA_ControlTest","SEMA/JVCFOA ownership and control test","Critère de propriété et de contrôle LMES/LJVDEC","OwnershipAndControlTest","Control if a person holds 50% or more of shares or voting rights, can change the board, or can direct the entity's activities.","GAC-SANC","high")
i("EU_BO_Threshold","EU beneficial ownership indicator (25%)","Seuil de bénéficiaire effectif de l'UE (25 %)","OwnershipAndControlTest","Direct or indirect ownership of 25% or more of shares or voting rights, or control by other means.","AMLR-OEIL","high")
i("US_CDD_25Percent","US CDD rule ownership prong (25%)","Critère américain de propriété (25 %)","OwnershipAndControlTest","Any individual who owns 25% or more of a legal entity customer, plus one control individual.","FINCEN-CDD","high")
i("Rating_VeryHigh","very high","très élevé","RiskRating","Highest rating.","NRA-2023","high")
i("Rating_High","high","élevé","RiskRating","Second highest rating.","NRA-2023","high")
i("Rating_Medium","medium","moyen","RiskRating","Middle rating.","NRA-2023","high")
i("Rating_Low","low","faible","RiskRating","Lowest rating.","NRA-2023","high")
i("Crit_Sophistication","sophistication","degré de sophistication","ThreatAssessmentCriterion","Knowledge, skills and expertise of actors to launder and avoid detection.","NRA-2023","high")
i("Crit_Capability","capability","capacité","ThreatAssessmentCriterion","Resources and network of actors, such as access to facilitators and links to organised crime.","NRA-2023","high")
i("Crit_Scope","scope","portée","ThreatAssessmentCriterion","Extent to which actors use financial institutions and other sectors.","NRA-2023","high")
i("Crit_Proceeds","proceeds of crime magnitude","ampleur des produits de la criminalité","ThreatAssessmentCriterion","Estimated annual dollar value of proceeds generated.","NRA-2023","high")
i("FATF","Financial Action Task Force (FATF)","Groupe d'action financière (GAFI)","InternationalOrganisation","Sets the FATF Recommendations.","FATF-REC","medium")
i("EgmontGroup","Egmont Group of Financial Intelligence Units","Groupe Egmont des cellules de renseignements financiers","OrganisationOfFIUs","Network of FIUs; publishes best cases and typologies.","EGMONT-BECA","medium")
i("OECD","OECD","OCDE","InternationalOrganisation","Publishes the Anti-Bribery Convention, CRS and tax crime principles.","OECD-CONV;OECD-TAX","medium")
i("Europol","Europol","Europol","LawEnforcementAgency","EU law enforcement agency analysing financial and economic crime.","EUROPOL-FIN","medium")
i("UNODC","United Nations Office on Drugs and Crime","Office des Nations Unies contre la drogue et le crime","InternationalOrganisation","Publishes laundering typologies.","UNODC-ML","medium")
i("CRA","Canada Revenue Agency (Criminal Investigations Program)","Agence du revenu du Canada (Programme des enquêtes criminelles)","TaxAuthority","Investigates tax evasion and tax fraud and refers cases to prosecution.","CRA-TAX","high")
i("PPSC","Public Prosecution Service of Canada","Service des poursuites pénales du Canada","ProsecutionAuthority","Decides whether to prosecute cases referred by the CRA.","CRA-TAX","high")
i("CSIS","Canadian Security Intelligence Service","Service canadien du renseignement de sécurité","IntelligenceService","May receive disclosures of listed person property.","FINTRAC-SANC","high")
i("USTreasury","US Department of the Treasury","Département du Trésor des États-Unis","SanctionsAuthority","Houses FinCEN and OFAC.","TREAS-311","medium")
i("USDOJ","US Department of Justice","Département de la Justice des États-Unis","LawEnforcementAgency","Enforces the FCPA and laundering statutes.","FCPA-DOJ","medium")

# ===== extra properties =====
OP2 += [
 ("indicatesActivity","indicates activity","indique l'activité",None,None,"Relates an indicator or typology to the financial crime it may signal.","FINTRAC-IND-FIN","medium"),
 ("appliesToRole","applies to role","s'applique au rôle",None,None,"Relates an obligation to the role of the entity that must comply.","FINTRAC-WHO","medium"),
 ("publishedBy","published by","publié par",None,None,"Relates guidance or an assessment to its publishing authority.","FINTRAC-IND-FIN","medium"),
 ("hasPredicateOffence","has predicate offence","a pour infraction principale",None,None,"Relates a laundering process to the criminal activity that generated the proceeds.","CC-462.31","medium"),
 ("providedInProvision","provided in provision","prévu à la disposition",None,None,"Relates an offence, obligation or measure to the provision that creates it.","CC-462.31","medium"),
]
# ===== illustrative links =====
L2 += [
 ("FINTRAC_FinancialEntitiesIndicators","publishedBy","FINTRAC"),
 ("FINTRAC_VCIndicators","publishedBy","FINTRAC"),
 ("FINTRAC_STRGuidance","publishedBy","FINTRAC"),
 ("FINTRAC_SanctionsGuidance","publishedBy","FINTRAC"),
 ("FINCEN_FIN_2010_A001","publishedBy","FinCEN"),
 ("CC_s462_31","regulatedUnder","CriminalCode"),
 ("CC_s380","regulatedUnder","CriminalCode"),
 ("CC_s402_2","regulatedUnder","CriminalCode"),
 ("CFPOA_s3","regulatedUnder","CFPOA"),
 ("CFPOA_s4","regulatedUnder","CFPOA"),
 ("PCMLTFA_s77","regulatedUnder","PCMLTFA"),
 ("USC_31_5324","regulatedUnder","BankSecrecyAct"),
 ("CFR_31_1010_230","regulatedUnder","BankSecrecyAct"),
 ("ITA_s239","administeredBy","CRA"),
]

# ===== 0.2.1: additions from the FATF Glossary (text supplied by the user, 2026-11-26) =====
ACC2["FATF-GLOSS"] = "read in full (page text pasted by the user; direct fetch returned HTTP 403)"
T3 = []
def t3(*a): T3.append(a)
G="FATF-GLOSS"
for k,en,fr,d in [
 ("OrganisedCrimeParticipation","participation in an organised criminal group and racketeering","participation à un groupe criminel organisé et racket","FATF designated category of predicate offence."),
 ("MigrantSmuggling","migrant smuggling","trafic de migrants","FATF designated category, listed with trafficking in human beings."),
 ("SexualExploitation","sexual exploitation, including of children","exploitation sexuelle, y compris celle des enfants","FATF designated category of predicate offence."),
 ("IllicitArmsTrafficking","illicit arms trafficking","trafic illicite d'armes","FATF designated category of predicate offence."),
 ("StolenGoodsTrafficking","illicit trafficking in stolen and other goods","trafic illicite de biens volés et autres biens","FATF designated category of predicate offence."),
 ("EnvironmentalCrime","environmental crime","crime environnemental","FATF designated category: for example criminal harvesting, extraction or trafficking of protected species, precious metals and stones, other natural resources or waste."),
 ("CurrencyCounterfeiting","counterfeiting currency","contrefaçon de monnaie","FATF designated category of predicate offence."),
 ("Smuggling","smuggling (including customs, excise and taxes)","contrebande (y compris droits de douane, d'accise et taxes)","FATF designated category of predicate offence."),
 ("Forgery","forgery","faux et usage de faux","FATF designated category of predicate offence."),
 ("InsiderTradingMarketManipulation","insider trading and market manipulation","délit d'initié et manipulation de marché","FATF designated category of predicate offence."),
 ("RobberyOrTheft","robbery or theft","vol qualifié ou vol","FATF designated category of predicate offence."),
 ("KidnappingOrHostageTaking","kidnapping, illegal restraint and hostage-taking","enlèvement, séquestration et prise d'otages","FATF designated category of predicate offence."),
 ("ViolentCrimeAgainstPerson","murder and grievous bodily injury","meurtre et lésions corporelles graves","FATF designated category of predicate offence."),
 ("MaritimePiracy","piracy","piraterie","FATF designated category of predicate offence."),
]: t3(k,en,fr,"PredicateOffence",d,G,"high")
t3("TerroristActProcess","terrorist act","acte terroriste","PROC","Act that is an offence under listed counter-terrorism treaties, or any other act intended to kill or seriously injure a civilian or non-combatant to intimidate a population or compel a government or international organisation.",G,"high")
t3("Terrorist","terrorist","terroriste","ROLE","Natural person who commits or attempts terrorist acts, takes part as an accomplice, organises or directs others, or knowingly contributes to a group's commission of them.",G,"high")
t3("Nominator","nominator","mandant du prête-nom","ROLE","Individual or legal person that instructs a nominee, directly or indirectly, to act as director or shareholder on its behalf; sometimes called a shadow director or silent partner.",G,"high")
t3("NomineeShareholder","nominee shareholder","actionnaire prête-nom","Nominee","Exercises voting rights and may receive dividends on the nominator's instructions; never the beneficial owner by virtue of those shares.",G,"high")
t3("NomineeDirector","nominee director","administrateur prête-nom","Nominee","Routinely exercises a director's functions on behalf of and under instructions from the nominator; never the beneficial owner of the legal person.",G,"high")
t3("Settlor","settlor","constituant","ROLE","Natural or legal person who transfers assets to trustees by a trust deed or similar arrangement.",G,"high")
t3("Trustee","trustee","fiduciaire","ROLE","Person holding trust assets under control for a beneficiary or specified purpose; professional or non-professional.",G,"high")
t3("Beneficiary","beneficiary","bénéficiaire","ROLE","Person entitled to benefit under a trust, or paid the proceeds of a life or investment-linked insurance policy; meaning depends on context.",G,"high")
t3("SeniorManagingOfficial","senior managing official (fallback beneficial owner)","cadre dirigeant principal","ROLE","Where no natural person can be identified as owning or controlling a legal person, the senior managing official is identified and recorded as holding that position (Recommendation 10 fallback).",G,"high")
t3("ShellBank","shell bank","banque fictive","Bank","Bank with no physical presence (meaningful mind and management) in the country where it is licensed and not affiliated with a regulated group under effective consolidated supervision.",G,"high")
t3("MVTSProvider","money or value transfer service provider","fournisseur de services de transfert de fonds ou de valeurs","MoneyServicesBusiness","Provider accepting cash, cheques or other stores of value and paying a corresponding sum to a beneficiary through a message, transfer or clearing network; includes informal systems such as hawala.",G,"high")
t3("ExpressTrust","express trust","fiducie expresse","LegalArrangement","Trust clearly created by a settlor, usually in a written deed, as opposed to trusts arising by operation of law.",G,"high")
t3("SelfRegulatoryBody","self-regulatory body (SRB)","organisme d'autoréglementation","AGG","Body representing a profession that regulates entry and practice and may perform supervisory functions; not itself a competent authority under the FATF definition.",G,"high")
t3("CorrespondentBanking","correspondent banking","relation de correspondant bancaire","PROC","One bank (correspondent) providing banking services to another (respondent), such as cash management, wire transfers, cheque clearing, payable-through accounts and foreign exchange.",G,"high")
t3("Confiscation","confiscation (forfeiture)","confiscation","PROC","Permanent deprivation of funds or assets by order of a competent authority or court, transferring ownership to the State.",G,"high")
t3("NonConvictionBasedConfiscation","non-conviction based confiscation","confiscation sans condamnation","Confiscation","Confiscation through judicial procedures linked to a criminal offence but not requiring a criminal conviction.",G,"high")
t3("Seizure","seizure","saisie","PROC","Prohibition on transfer or disposal of property combined with a mechanism letting the authority or court take control; the property stays with its holder.",G,"high")
t3("TargetedFinancialSanctions","targeted financial sanctions","sanctions financières ciblées","SanctionsMeasure","Both asset freezing and prohibitions on making funds or other assets available, directly or indirectly, to designated persons and entities.",G,"high")
t3("FundsOrOtherAssets","funds or other assets","fonds ou autres biens","Property","Assets of any kind, including financial assets, economic resources, property and documents evidencing title, plus income or value derived from them.",G,"high")
t3("BearerNegotiableInstrument","bearer negotiable instrument","instrument négociable au porteur","Monetary_Instrument","Monetary instrument in bearer form, such as traveller's cheques or cheques endorsed without restriction or made out to a fictitious payee.",G,"high")
t3("BearerShare","bearer share","action au porteur","Property","Negotiable instrument giving ownership of a legal person to whoever holds the physical certificate; excludes registered or dematerialised shares.",G,"high")
t3("IdentificationData","identification data","données d'identification","GDC","Reliable, independent source documents, data or information used to identify a person.",G,"high")
T2 += T3
NEW3 = {r[0] for r in T3}
# existing terms the glossary supports: add it as a source and set confidence high
SRC_ADD = {k:"FATF-GLOSS" for k in "BeneficialOwner PoliticallyExposedPerson ForeignPEP DomesticPEP HeadOfInternationalOrganisation ProceedsOfCrime Property VirtualAsset CryptoAssetServiceProvider DNFBP TrustOrCompanyServiceProvider CompetentAuthority Supervisor TerroristFinancing TerroristOrganisation PredicateOffence LegalArrangement LegalEntity InternationalOrganisation Nominee AssetFreeze".split()}
CONF_UP = set("BeneficialOwner PoliticallyExposedPerson ProceedsOfCrime Property VirtualAsset CryptoAssetServiceProvider DNFBP TrustOrCompanyServiceProvider CompetentAuthority Supervisor TerroristFinancing TerroristOrganisation PredicateOffence LegalArrangement InternationalOrganisation".split())

# ===== 0.2.1b: FATF Recommendations (June 2026 update, PDF supplied by the user) =====
ACC2["FATF-REC"] = "read in full (PDF, 'Updated June 2026', supplied by the user; direct fetch returned HTTP 403)"
R="FATF-REC"
T4=[]
def t4(*a): T4.append(a)
t4("FATFRecommendation","FATF Recommendation","Recommandation du GAFI","GDC","One of the 40 numbered Recommendations of the FATF standard, which sets requirements for countries, financial institutions and DNFBPs.",R,"high")
t4("ProliferationFinancingRisk","proliferation financing risk","risque de financement de la prolifération","MLTFThreat","As used in Recommendation 1, strictly and only the potential breach, non-implementation or evasion of the targeted financial sanctions obligations under Recommendation 7.",R,"high")
t4("CriminalProperty","criminal property and property of corresponding value","biens criminels et biens de valeur correspondante","Property","Property that countries must be able to identify, trace, freeze, seize and confiscate under Recommendation 4, together with property of equivalent value.",R,"high")
t4("ProvisionalMeasure","provisional measure (freezing and seizing)","mesure provisoire (gel et saisie)","PROC","Measure taken expeditiously to prevent any dealing, transfer or disposal of criminal property pending confiscation.",R,"high")
t4("ConvictionBasedConfiscation","conviction-based confiscation","confiscation fondée sur une condamnation","Confiscation","Confiscation of criminal property following a criminal conviction.",R,"high")
t4("AssetRecovery","asset recovery","recouvrement d'avoirs","PROC","Policies and frameworks, domestic and international, that prioritise recovering criminal property (Recommendation 4).",R,"high")
t4("OccasionalTransaction","occasional transaction","opération occasionnelle","Transaction","Transaction outside an established business relationship; CDD applies above the designated threshold of USD/EUR 15,000 or for qualifying wire transfers.",R,"high")
t4("AnonymousAccountProhibition","prohibition of anonymous accounts","interdiction des comptes anonymes","Obligation","Financial institutions must not keep anonymous accounts or accounts in obviously fictitious names (Recommendation 10).",R,"high")
t4("SourceOfWealthAndFunds","source of wealth and source of funds measures","mesures relatives à l'origine du patrimoine et des fonds","Obligation","For foreign PEPs, reasonable measures to establish source of wealth and source of funds, alongside senior management approval and enhanced monitoring (Recommendation 12).",R,"high")
t4("PEPFamilyAndAssociates","family member or close associate of a PEP","membre de la famille ou proche associé d'une PPE","ROLE","Requirements applicable to PEPs also apply to their family members and close associates.",R,"high")
t4("TippingOffProhibition","tipping-off prohibition and protection for good-faith reporting","interdiction de divulgation et protection des déclarants de bonne foi","Obligation","Reporting staff are protected from liability for good-faith reports to the FIU and must not disclose that a report was filed (Recommendation 21).",R,"high")
T2 += T4
NEW3 |= {r[0] for r in T4}
RT=["Assessing risks and applying a risk-based approach","National cooperation and coordination","Money laundering offence","Confiscation and provisional measures","Terrorist financing offence","Targeted financial sanctions related to terrorism and terrorist financing","Targeted financial sanctions related to proliferation","Non-profit organisations","Financial institution secrecy laws","Customer due diligence","Record-keeping","Politically exposed persons","Correspondent banking","Money or value transfer services","New technologies","Payment transparency","Reliance on third parties","Internal controls and foreign branches and subsidiaries","Higher-risk countries","Reporting of suspicious transactions","Tipping-off and confidentiality","DNFBPs: customer due diligence","DNFBPs: other measures","Transparency and beneficial ownership of legal persons","Transparency and beneficial ownership of legal arrangements","Regulation and supervision of financial institutions","Powers of supervisors","Regulation and supervision of DNFBPs","Financial intelligence units","Responsibilities of law enforcement and investigative authorities","Powers of law enforcement and investigative authorities","Cash couriers","Statistics","Guidance and feedback","Sanctions","International instruments","Mutual legal assistance","Mutual legal assistance: freezing and confiscation","Extradition","Other forms of international cooperation"]
assert len(RT)==40
for n,ti in enumerate(RT,1):
    i(f"FATF_R{n}",f"FATF Recommendation {n}: {ti}",f"Recommandation {n} du GAFI : {ti} (titre à vérifier)","FATFRecommendation",f"Recommendation {n} of the FATF standard (June 2026 update): {ti}.",R,"high")
SRC_ADD.update({k:"FATF-REC" for k in "BeneficialOwner PoliticallyExposedPerson CustomerDueDiligence RecordKeeping SuspiciousTransactionReporting CorrespondentBanking MVTSProvider CryptoAssetServiceProvider VirtualAsset AssetFreeze TargetedFinancialSanctions Confiscation Seizure".split()})

# ===== 0.2.1c: FATF scam compounds report (2026 PDF supplied by the user) =====
ACC2["FATF-SCAM"] = "read in full (PDF supplied by the user, 90 pages)"
SC="FATF-SCAM"
T5=[]
def t5(*a): T5.append(a)
t5("ScamWorkforceVictimAcquisition","scam compound stage: workforce and victim acquisition","étape : recrutement de la main-d'œuvre et acquisition des victimes","PROC","Stage 2 of FATF's end-to-end model: recruitment of trafficked workers and approach of online victims through social media, messaging, dating, fake investment or gambling platforms.",SC,"high")
t5("ScamExecutionRevenueExtraction","scam compound stage: scam execution and revenue extraction","étape : exécution de la fraude et extraction des revenus","PROC","Stage 3: mainly investment fraud preceded by grooming, plus impersonation, phishing, business-email compromise and recovery scams, with repeated demands for fees or top-ups.",SC,"high")
t5("ScamCollectionInitialPlacement","scam compound stage: collection and initial placement","étape : collecte et placement initial","PROC","Stage 4: victim funds received in personal, corporate or mule accounts, digital or virtual-asset wallets, or in cash, sometimes moved onward within two minutes.",SC,"high")
t5("ScamLayeringObfuscation","scam compound stage: layering and obfuscation","étape : empilage et dissimulation","PROC","Stage 5: rapid dispersal through mule networks, wallets, informal MVTS, OTC brokers, VASPs and underground banking, with stablecoins, bridges, mixers and chain-hopping.",SC,"high")
t5("ScamCashOutIntegration","scam compound stage: cash-out and integration","étape : retrait en espèces et intégration","PROC","Stage 6: withdrawal as cash, conversion back to fiat, hawala, vaults, gambling platforms or investment in real estate, luxury goods, vehicles and precious metals.",SC,"high")
t5("ScamProfitReinvestment","scam compound stage: profit extraction and reinvestment","étape : extraction des profits et réinvestissement","PROC","Stage 7: proceeds kept as profit or recycled to pay operating costs and reinvested in premises, infrastructure, recruitment, corruption and new scams.",SC,"high")
t5("TraffickingIntoForcedCriminality","trafficking into forced criminality (scam work)","traite aux fins de criminalité forcée (travail d'arnaque)","HumanTrafficking","People recruited, transported and coerced into carrying out online scams, often via false job advertisements.",SC,"high")
t5("ApprovalPhishing","approval phishing","hameçonnage par approbation","Fraud","Victims are induced to sign blockchain approvals that let the scammer move tokens from the victim's wallet without a further transfer by the victim.",SC,"high")
t5("RecoveryScam","recovery or refund scam","arnaque au recouvrement ou au remboursement","Fraud","Re-victimisation in which a fraudster impersonates a recovery agent to extract more payments from an earlier victim.",SC,"high")
t5("CrimeAsAService","crime-as-a-service","criminalité en tant que service","PROC","Modular economy in which networks buy specialised capabilities (victim acquisition, infrastructure, payment collection, laundering), letting disrupted functions be replaced quickly.",SC,"high")
t5("ProfessionalMLServiceProvider","professional money laundering service provider","prestataire professionnel de services de blanchiment","ROLE","Operator that offers laundering as a service, for example by running networks of mule accounts (sometimes called 'motorcades').",SC,"high")
t5("UMerchant","U-merchant (OTC USDT exchanger)","« U-merchant » (courtier de gré à gré en USDT)","ROLE","Telegram-advertised over-the-counter exchanger of USDT, other virtual assets and fiat for money launderers, possibly bypassing KYC controls.",SC,"high")
t5("MuleNetwork","money mule network","réseau de mules financières","AGG","Network of recruited or exploited persons whose personal or corporate accounts and wallets link victims to payment channels and laundering; mule identities may be bought, sold or stolen.",SC,"high")
t5("GuaranteeMarketplace","guarantee marketplace","place de marché de garantie","AGG","Illicit online marketplace, often run through Telegram, offering shared criminal infrastructure and laundering-related services to scam operators.",SC,"high")
t5("OffshoreVASP","offshore virtual asset service provider (oVASP)","prestataire de services d'actifs virtuels extraterritorial","CryptoAssetServiceProvider","VASP operating from a jurisdiction other than where its users are; the subject of a separate 2026 FATF report on its risks.",SC,"medium")
t5("VirtualIBAN","virtual IBAN","IBAN virtuel","GDC","Virtual account number that can obscure the link between the identifier shown to a customer and the underlying account or financial institution.",SC,"high")
t5("StablecoinConversion","conversion of proceeds into stablecoins","conversion du produit en stablecoins","MoneyLaundering","Converting proceeds into stablecoins to move or store value, noted for liquidity and relative price stability.",SC,"high")
t5("ChainHopping","chain-hopping","passage d'une chaîne de blocs à l'autre","MoneyLaundering","Moving value across different blockchains or tokens to obscure the trail.",SC,"medium")
t5("CryptoATMUse","use of crypto ATMs for laundering","recours aux guichets automatiques de cryptomonnaies","MoneyLaundering","Cash-to-crypto or crypto-to-cash conversion through ATMs as an obfuscation step.",SC,"medium")
t5("HawalaCashOutUse","use of hawala for cash-out","recours au hawala pour le retrait","UndergroundBanking","Moving value through hawala and similar providers at the cash-out stage.",SC,"high")
t5("CasinoJunketUse","use of casinos, junkets and online gambling by scam networks","recours aux casinos, aux junkets et au jeu en ligne par les réseaux d'arnaque","MoneyLaundering","Casino and gambling infrastructure repurposed for scams, and junkets accepting USDT for chips.",SC,"high")
T2 += T5
NEW3 |= {r[0] for r in T5}
SRC_ADD.update({k:"FATF-SCAM" for k in "ScamCompoundOperation MoneyMuleActivity MoneyMule MixerUse".split()})

# ===== 0.2.2: Regulation (EU) 2024/1624 (French full text + English Art. 40-69, supplied by the user) =====
ACC2["AMLR"] = "read: French text of the whole Regulation and English text of Articles 40-69 (both supplied by the user); EUR-Lex fetch had returned empty"
A="AMLR"
T6=[]
def t6(*a): T6.append(a)
t6("ShellInstitution","shell institution (EU)","établissement écran","FinancialEntity","Under the EU AML Regulation, an institution without real presence where it is licensed; for crypto-asset service providers, an entity not on ESMA's register or a third-country entity offering crypto-asset services without authorisation. Obliged entities must not keep correspondent relationships with it.",A,"medium")
t6("SelfHostedAddress","self-hosted address","adresse auto-hébergée","VirtualAsset","Crypto-asset address not held by a crypto-asset service provider, as defined by reference to Regulation (EU) 2023/1113.",A,"high")
t6("SelfHostedAddressRiskMitigation","risk mitigation for transfers to or from self-hosted addresses","atténuation des risques liés aux transferts depuis ou vers une adresse auto-hébergée","Obligation","Crypto-asset service providers assess the risk of such transfers and apply measures such as identifying the originator or beneficiary, obtaining more information on origin and destination, or enhanced monitoring (Article 40).",A,"high")
t6("CryptoAsset","crypto-asset","crypto-actif","VirtualAsset","Crypto-asset as defined in Regulation (EU) 2023/1114, excluding the categories its Article 2(4) lists.",A,"high")
t6("CryptoAssetAccount","crypto-asset account","compte de crypto-actifs","GDC","Account for crypto-assets as defined in Regulation (EU) 2023/1113.",A,"high")
t6("BusinessRelationship","business relationship","relation d'affaires","GDC","Professional or commercial relationship between an obliged entity and a client, including without a written contract, expected at the outset to have an element of duration.",A,"high")
t6("LinkedTransactions","linked transactions","transactions liées","Transaction","Two or more transactions with the same or similar origin, destination, purpose or other relevant characteristics over a period.",A,"high")
t6("LegalEntityIdentifier","legal entity identifier (LEI)","identifiant d'entité juridique","GDC","Unique alphanumeric reference code based on ISO 17442 assigned to a legal entity.",A,"high")
t6("LegalPersonBasicInformation","basic information on a legal entity or arrangement","informations de base","GDC","Legal form and name, constitutive documents, registered address and country, legal representatives, shareholders where applicable and registration identifiers; for arrangements, name, instrument, purposes, assets and trustees' residence.",A,"high")
t6("ControlOfLegalEntity","control of a legal entity","contrôle d'une entité juridique","GDC","Possibility to exercise, directly or indirectly, significant influence and impose relevant decisions within the legal entity (Article 53).",A,"high")
t6("NomineeDisclosureObligation","nominee disclosure obligation","obligation de divulgation des prête-noms","Obligation","Nominee shareholders and directors keep accurate information on their nominator and its beneficial owners and disclose it, with their status, to the legal entity, which reports it to the central register and to obliged entities (Article 66).",A,"high")
t6("FIURequestResponseDuty","duty to answer FIU information requests","obligation de répondre aux demandes de la CRF","Obligation","Obliged entities reply to FIU requests for information within 5 working days, shorter in urgent cases, and report suspicions regardless of amount, including attempted transactions (Article 69).",A,"high")
t6("FamilyMemberOfPEP","family member of a politically exposed person","membre de la famille d'une personne politiquement exposée","PEPFamilyAndAssociates","Spouse or equivalent partner, child and child's spouse, parent and, for certain functions, sibling.",A,"high")
t6("CloseAssociateOfPEP","person known to be closely associated with a PEP","personne connue pour être étroitement associée à une personne politiquement exposée","PEPFamilyAndAssociates","Natural person who is joint beneficial owner of an entity with a PEP or has another close business relationship, or sole beneficial owner of an entity set up for a PEP's de facto benefit.",A,"high")
t6("SeniorManagementMember","member of senior management","membre d'un niveau élevé de la hiérarchie","ROLE","Management body member in its management function, or an executive or staff member with enough knowledge of the entity's ML/TF exposure and enough seniority to take decisions affecting it.",A,"high")
t6("ManagementBody","management body","organe de direction","AGG","Body of an obliged entity responsible for strategy, objectives and overall direction, and for overseeing management decisions.",A,"medium")
t6("InvestmentMigrationProvider","investment migration service provider","fournisseur de services d'immigration par l'investissement","ReportingEntity","Obliged entity authorised to represent third-country nationals seeking residence rights in a Member State in exchange for investment.",A,"high")
t6("CulturalGoodsDealer","cultural goods dealer or intermediary","négociant ou intermédiaire en biens culturels","ReportingEntity","Obliged entity trading or acting as intermediary in cultural goods, including galleries and auction houses.",A,"medium")
t6("CrowdfundingServiceProvider","crowdfunding service provider or intermediary","prestataire ou intermédiaire de services de financement participatif","ReportingEntity","Obliged entity under Article 3 of the EU AML Regulation.",A,"high")
t6("FootballAgent","football agent","agent de football","ReportingEntity","Obliged entity under Article 3; professional clubs are covered for transactions with investors, sponsors, agents and player transfers.",A,"high")
t6("NonFinancialMixedHolding","non-financial mixed holding company","compagnie holding mixte non financière","ReportingEntity","Holding company, not a subsidiary of another, whose subsidiaries include at least one obliged entity; itself an obliged entity.",A,"high")
t6("GamblingServiceProvider","gambling service provider","prestataire de services de jeux d'argent et de hasard","ReportingEntity","Provider of services involving a stake of monetary value in games of chance, including lotteries, casino games, poker and betting.",A,"high")
T2 += T6
NEW3 |= {r[0] for r in T6}
i("EU_LowerBOThreshold15","EU lower beneficial ownership threshold (up to 15%)","Seuil réduit de bénéficiaire effectif de l'UE (jusqu'à 15 %)","OwnershipAndControlTest","For higher-risk categories of corporate entities identified through a delegated act, a threshold of at most 15% unless the Commission sets a higher one still below 25% (Article 52(2)).",A,"high")
i("EU_ControlThreshold50","EU control through ownership (50% plus one)","Contrôle par participation de l'UE (50 % plus un)","OwnershipAndControlTest","Control through ownership interest means owning 50% plus one of the shares or voting rights (Article 53(2)(c)).",A,"high")
I2 = I2 + [r for r in []]
SRC_ADD.update({k:"AMLR" for k in "BeneficialOwner LegalArrangement TrustOrCompanyServiceProvider CryptoAssetServiceProvider EU_BO_Threshold PrivacyCoin VirtualIBAN CorrespondentBanking ExpressTrust CompetentAuthority PoliticallyExposedPerson".split()})
CONF_UP |= set("LegalArrangement TrustOrCompanyServiceProvider CryptoAssetServiceProvider EU_BO_Threshold PrivacyCoin VirtualIBAN".split())
FR_OVR = {"PrivacyCoin":"jeton à anonymat renforcé","LegalArrangement":"construction juridique","ExpressTrust":"trust exprès","TrustOrCompanyServiceProvider":"prestataire de services aux sociétés ou trusts","CryptoAssetServiceProvider":"prestataire de services sur crypto-actifs","CorrespondentBanking":"relation de correspondant","CompetentAuthority":"autorité compétente","VirtualIBAN":"IBAN virtuel","BeneficialOwner":"bénéficiaire effectif"}
FR_ALT = {"PoliticallyExposedPerson":"personne politiquement exposée","Cash":"argent liquide"}

# ===== 0.2.2b: Directive (EU) 2024/1226 (EN + FR texts supplied) and EU AMLR summary details =====
S2["EU-2024-1226"]="https://eur-lex.europa.eu/eli/dir/2024/1226/oj/eng"
ACC2["EU-2024-1226"]="read in full (English and French texts supplied by the user)"
ACC2["AMLR-OEIL"]="read in full (European Parliament summary, re-supplied by the user)"
D="EU-2024-1226"
T7=[]
def t7(*a): T7.append(a)
t7("UnionRestrictiveMeasures","Union restrictive measures","mesures restrictives de l'Union","SanctionsMeasure","Restrictive measures adopted by the EU under Article 29 TEU or Article 215 TFEU.",D,"high")
t7("EUDesignatedPerson","designated person, entity or body (EU)","personne, entité ou organisme désigné (UE)","ListedPerson","Natural or legal person, entity or body subject to Union restrictive measures.",D,"high")
t7("EconomicResources","economic resources","ressources économiques","Property","Assets of every kind, tangible or intangible, movable or immovable, that are not funds but can be used to obtain funds, goods or services.",D,"high")
t7("EUSanctionsViolationOffence","violation of Union restrictive measures (criminal offence)","violation des mesures restrictives de l'Union (infraction pénale)","SanctionsOffence","Intentional conduct in breach of a Union restrictive measure that Member States must criminalise under Directive 2024/1226; transposition due by 20 May 2025.",D,"high")
t7("MakingFundsAvailableToDesignated","making funds or economic resources available to a designated person","mise à disposition de fonds ou de ressources économiques à une personne désignée","EUSanctionsViolationOffence","Directly or indirectly making funds or economic resources available to or for the benefit of a designated person in breach of a prohibition.",D,"high")
t7("FailureToFreezeFunds","failure to freeze funds or economic resources","défaut de gel de fonds ou de ressources économiques","EUSanctionsViolationOffence","Failing to freeze assets belonging to, held or controlled by a designated person in breach of a freezing obligation.",D,"high")
t7("EnablingEntryOfDesignatedPerson","enabling a designated person to enter or transit","fait de permettre l'entrée ou le transit d'une personne désignée","EUSanctionsViolationOffence","Enabling a designated natural person to enter or transit through a Member State in breach of a prohibition.",D,"high")
t7("TransactionsWithThirdState","transactions with a restricted third State or its bodies","transactions avec un État tiers visé","EUSanctionsViolationOffence","Entering into or continuing transactions with a third State or entities it owns or controls, including public or concession contracts, where Union measures prohibit it.",D,"high")
t7("TradeInRestrictedGoods","trade in restricted goods and related services","commerce de biens soumis à restrictions et services connexes","EUSanctionsViolationOffence","Trading, importing, exporting, transporting or brokering goods, or providing technical assistance, where prohibited; also an offence if committed with serious negligence for military items and listed dual-use items.",D,"high")
t7("ProhibitedFinancialServices","providing prohibited financial services or activities","fourniture de services ou d'activités financières interdits","EUSanctionsViolationOffence","Providing financial services or performing financial activities where Union measures prohibit or restrict them.",D,"high")
t7("CircumventionOfRestrictiveMeasures","circumvention of Union restrictive measures","contournement des mesures restrictives de l'Union","EUSanctionsViolationOffence","Using, transferring or disposing of frozen assets to conceal them, giving false or misleading information about ultimate ownership, or failing to report or disclose assets as required.",D,"high")
t7("BreachOfAuthorisationConditions","breach of authorisation conditions","manquement aux conditions d'une autorisation","EUSanctionsViolationOffence","Breaching or failing to fulfil conditions of authorisations that allow otherwise prohibited activities.",D,"high")
t7("LegalPersonLiability","liability of legal persons for sanctions offences","responsabilité des personnes morales","GDC","Legal persons are liable for offences committed for their benefit by persons in leading positions, or through lack of supervision; fines up to 5% of worldwide turnover or EUR 40 million for the most serious offences and 1% or EUR 8 million for reporting offences (Articles 6 and 7).",D,"high")
t7("HumanitarianAssistanceCarveOut","humanitarian assistance carve-out","exclusion de l'aide humanitaire","GDC","Directive 2024/1226 does not criminalise humanitarian assistance for persons in need provided under the principles of impartiality, humanity, neutrality and independence (Article 3(5)).",D,"high")
t7("EUCDDThresholds","EU customer due diligence thresholds","seuils de vigilance à l'égard de la clientèle (UE)","GDC","Occasional transaction of at least EUR 10 000, EUR 1 000 for crypto-asset service providers, and at least EUR 3 000 for cash transactions; also on suspicion or doubts about earlier identification data.","AMLR-OEIL","high")
t7("ComplexOrUnusualTransactionScrutiny","scrutiny of complex or unusual transactions","examen des transactions complexes ou inhabituelles","Obligation","Examine origin, destination and purpose of transactions that are complex, unusually large, in an unusual pattern or without apparent economic or lawful purpose.","AMLR-OEIL","high")
t7("HighNetWorthEDD","enhanced measures for high-net-worth relationships (EUR 5M / 50M)","mesures de vigilance renforcée pour la clientèle fortunée","Obligation","For higher-risk relationships handling at least EUR 5 000 000 through personalised services for a customer holding at least EUR 50 000 000 in total assets.","AMLR-OEIL","high")
T2 += T7
NEW3 |= {r[0] for r in T7}
FR_OVR.update({"UnionRestrictiveMeasures":"mesures restrictives de l'Union","EconomicResources":"ressources économiques"})
SRC_ADD.update({"SanctionsOffence":"EU-2024-1226","Directive_EU_2024_1226":"EU-2024-1226"})
CONF_UP.add("Directive_EU_2024_1226")

# ===== 0.2.2c: Europol page (text pasted by the user) =====
ACC2["EUROPOL-FIN"]="read in full (page text pasted by the user; the news list shows headlines only)"
EP="EUROPOL-FIN"
t("AssetRecoveryNetwork","asset recovery inter-agency network","réseau interagences de recouvrement d'avoirs","AGG","Network of practitioners that helps with tracing, freezing, seizure, management and confiscation of criminal proceeds.",EP,"high")
T2.append(T2.pop())  # keep order
i("ECAB","Europol Criminal Assets Bureau (ECAB)","Bureau européen des avoirs d'origine criminelle d'Europol (ECAB)","LawEnforcementAgency","Europol unit that helps Member States' financial investigators trace proceeds of crime concealed beyond their jurisdiction.",EP,"high")
i("CARIN","Camden Asset Recovery Inter-Agency Network (CARIN)","Réseau interagences de recouvrement d'avoirs de Camden (CARIN)","AssetRecoveryNetwork","Network hosted by ECAB's secretariat; per the page it brings together practitioners from 54 jurisdictions and 9 international organisations.",EP,"high")
SRC_ADD.update({"ProfessionalMLServiceProvider":"EUROPOL-FIN","Europol":"EUROPOL-FIN"})
CONF_UP.add("Europol")

# ===== 0.2.3: Egmont BECA III, OECD Ten Global Principles, literature-review chapter (PDFs supplied by the user) =====
ACC2["EGMONT-BECA"]="read in part (contents, introduction, case 8, 14 and 24 indicators, FIU analysis passages; other cases known from titles)"
ACC2["OECD-TAX"]="read in part (contents and Principle 1 introduction); full PDF supplied by the user"
ACC2["UNODC-ML"]="read in full (51-page 'Chapter II: Review of literature' PDF hosted on the UNODC ROSEAP site; the file names no author, and its methods list is attributed there to the Asia/Pacific Group)"
S2["UNODC-ML"]="https://www.unodc.org/roseap/uploads/archive/documents/2009/02/TOCAMLO/07-CHAPTER_II.pdf"
EG="EGMONT-BECA"; UN="UNODC-ML"; OT="OECD-TAX"
T8=[]
def t8(*a): T8.append(a)
t8("DummyAccountUse","use of dummy bank accounts","recours à des comptes bancaires fictifs","MoneyLaundering","Accounts held by unrelated owners, collected systematically and used by or for criminals; in the Taiwan case most stayed dormant, active ones lived one to six months and mostly moved funds via third-party payment processors.",EG,"high")
t8("ChildExploitationRemittanceIndicator","indicator of remittances linked to child sexual exploitation","indicateur de transferts liés à l'exploitation sexuelle d'enfants","MLTFIndicator","Low-value remittances below reporting thresholds, sent through MSBs to many mostly non-familial and low-income beneficiaries in known hotspots, with sudden volume increases (Philippine AMLC study).",EG,"high")
t8("ShellCompanyCashWithdrawalTaxEvasion","cash withdrawals from shell companies for tax evasion","retraits d'espèces de sociétés écrans à des fins d'évasion fiscale","TaxEvasion","Case type in the Egmont set: large cash withdrawals in Italy from Hungarian shell companies to evade tax.",EG,"medium")
t8("CryptoTerroristFinancing","terrorist financing through crypto-asset transfers","financement du terrorisme par transferts de crypto-actifs","TerroristFinancing","Case type in the Egmont set: crypto transfers to a terrorist organisation, uncovered by French FIU analysis.",EG,"medium")
t8("NPOTerroristFinancingAbuse","abuse of a non-profit organisation for terrorist financing","détournement d'un organisme sans but lucratif à des fins de financement du terrorisme","TerroristFinancing","Case type in the Egmont set: a terrorist group generated resources from an NPO.",EG,"medium")
t8("StructuralLaundromat","structural laundromat mechanism","mécanisme structurel de blanchisserie (« laundromat »)","ThirdPartyMoneyLaundering","Large-scale laundering mechanism run through networks of legal entities and a bank, dismantled in the Latvian case.",EG,"medium")
t8("ForexFraud","forex fraud","fraude liée au marché des changes","Fraud","Case type in the Egmont set: fraud involving foreign-exchange trading.",EG,"medium")
t8("FIUStrategicAnalysis","FIU strategic analysis","analyse stratégique de la CRF","PROC","FIU analysis of its databases to detect ML/TF typologies and emerging trends, which can lead to cases.",EG,"high")
t8("CurrencyExchangeCashConversion","currency exchange and cash conversion","change de devises et conversion d'espèces","MoneyLaundering","Method on the APG typologies list: converting cash through exchanges.",UN,"high")
t8("CommodityBarterLaundering","laundering through commodity exchanges (barter)","blanchiment par échange de marchandises (troc)","MoneyLaundering","Method on the APG typologies list.",UN,"high")
t8("CapitalMarketInvestmentLaundering","laundering through investment in capital markets","blanchiment par investissement sur les marchés de capitaux","MoneyLaundering","Method on the APG typologies list.",UN,"high")
t8("OffshoreBankOrBusinessUse","use of offshore banks and businesses","recours à des banques et entreprises extraterritoriales","MoneyLaundering","Method on the APG typologies list, including trust and company service providers.",UN,"high")
t8("ForeignBankAccountUse","use of foreign bank accounts","recours à des comptes bancaires étrangers","MoneyLaundering","Method on the APG typologies list.",UN,"high")
t8("CreditInstrumentUse","use of credit cards, cheques and promissory notes","recours aux cartes de crédit, chèques et billets à ordre","MoneyLaundering","Method on the APG typologies list.",UN,"high")
t8("NPOAbuse","abuse of non-profit organisations","détournement d'organismes sans but lucratif","MoneyLaundering","Method on the APG typologies list, relevant to both ML and TF.",UN,"high")
t8("NewPaymentTechnologyAbuse","abuse of new payment technologies","utilisation abusive de nouvelles technologies de paiement","MoneyLaundering","Method on the APG typologies list.",UN,"high")
t8("TaxCrimePrinciple","tax crime principle (OECD)","principe de lutte contre la criminalité fiscale (OCDE)","GDC","One of the ten principles of OECD's 'Fighting Tax Crime' guidance for jurisdictions.",OT,"high")
T2 += T8
NEW3 |= {r[0] for r in T8}
for n,ti in enumerate(["Ensure tax offences are criminalised","Devise an effective strategy for addressing tax crimes","Have adequate investigative powers","Have effective powers to freeze, seize and confiscate assets","Put in place an organisational structure with defined responsibilities","Provide adequate resources for tax crime investigation","Make tax crimes a predicate offence for money laundering","Have an effective framework for domestic inter-agency co-operation","Ensure international co-operation mechanisms are available","Protect suspects' rights"],1):
    i(f"OECD_TaxPrinciple{n}",f"OECD tax crime principle {n}: {ti}",f"Principe {n} de l'OCDE sur la criminalité fiscale : {ti} (titre à vérifier)","TaxCrimePrinciple",f"Principle {n} of the OECD Ten Global Principles (second edition, 2021): {ti}.",OT,"high")
DEF_OVR={"UndergroundBanking":"Informal value transfer outside the regulated sector, such as hawala or hundi; listed among money laundering methods in the APG typologies list quoted in the literature-review chapter.","CasinoLaundering":"Laundering through gaming activities (casinos, horse racing, internet gambling), a method on the APG typologies list."}
CONF_UP |= {"UndergroundBanking","CasinoLaundering","ShellCompanyUse","NomineeUse","GatekeeperUse","HighValueAssetPurchase","CashCourierSmuggling"} if False else {"UndergroundBanking","CasinoLaundering"}
