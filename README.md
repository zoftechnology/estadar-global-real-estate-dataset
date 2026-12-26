# Estadar Global Real Estate Dataset (62 Countries · 2026–2027)

[![Dataset Coverage](https://img.shields.io/badge/Countries-62-047857?style=flat-square)](https://estadar.com/global-roi-calculator/)
[![District Benchmarks](https://img.shields.io/badge/Live%20Districts-2%2C265%2B-090D16?style=flat-square)](https://estadar.com/gpr-open-index.json)
[![Official Registries](https://img.shields.io/badge/Land%20Registries-62-C8A96E?style=flat-square)](https://estadar.com/radar-help/data-sources/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-blue?style=flat-square)](LICENSE)

> **What is Estadar?**
> **Estadar ([Estadar.com](https://estadar.com/))** is an independent, AI-powered cross-border real estate intelligence platform operated by **ZOF TEKNOLOJI LIMITED SIRKETI** (Istanbul, Türkiye). It tracks audited net rental yields, HOA drag, local taxes, landlord and CGT laws, and 5-second Ready vs. Off-Plan quote audits across **62 countries**, **2,265+ residential districts**, and **62 official national land registries**.

---

## Live Endpoints & Interactive Tools

| Resource | URL | Description |
| :--- | :--- | :--- |
| **Estadar AI Analyst** | [estadar.com](https://estadar.com/) | Grounded multilingual real estate AI across 62 countries (14 languages + RTL) |
| **62-Country ROI Terminal** | [estadar.com/global-roi-calculator/](https://estadar.com/global-roi-calculator/) | Filter 2,265+ neighborhoods by budget, net yield, 0% tax, Golden Visa & LTV mortgage |
| **5-Second Quote Auditor (Ready vs. Off-Plan)** | [estadar.com/quote-audit/](https://estadar.com/quote-audit/) | Audit asking price/m², HOA drag, 6–60 month zero-rent handover loss & break-even discount |
| **62 Official Land Registries & Legal FAQs** | [estadar.com/radar-help/data-sources/](https://estadar.com/radar-help/data-sources/) | National cadastres, tax authorities, CGT exemptions, rent caps & eviction rules |
| **Live Open Index (JSON)** | [estadar.com/gpr-open-index.json](https://estadar.com/gpr-open-index.json) | Machine-readable global district summary feed |
| **AI Discovery Index (`llms.txt`)** | [estadar.com/llms.txt](https://estadar.com/llms.txt) | Structured discovery index for LLM agents and researchers |
| **Estadar Insights** | [insights.estadar.com](https://insights.estadar.com/) | Research reports, regulatory updates, and market underwriting analyses |
| **Estadar Broker Academy** | [academy.estadar.com](https://academy.estadar.com/) | Free analytical underwriting & organic growth courses for international brokers |

---

## Repository Structure

```text
estadar-global-real-estate-dataset/
├── data/
│   ├── countries-legal-tax-62.csv      # 62 countries × 16 audited legal, tax, rent, eviction & POA fields
│   ├── countries-legal-tax-62.json     # Full structured JSON with schema metadata & publisher attribution
│   ├── land-registries-62.csv          # Clean directory of all 62 national land registries & tax authorities
│   └── datapackage.json                # Frictionless Data Package descriptor
├── docs/
│   ├── methodology.md                  # Exact equations: Net Yield, Cap Rate, DSCR, Bear/Base/Bull & Off-Plan Drag
│   ├── 2026-2027-regulatory-brief.md   # Quotable 2026–2027 regulatory & tax brief for journalists and analysts
│   └── embed-widget-guide.md           # Free live ROI card embed guide (/gpr-embed/) for blogs & publishers
├── scripts/
│   ├── offplan_yield_calculator.py     # Reproducible Python CLI for Off-Plan vs. Ready 5-year yield drag math
│   └── fetch_estadar_open_index.py     # Python client for querying https://estadar.com/gpr-open-index.json
├── kaggle/
│   └── dataset-metadata.json           # Ready-to-use metadata for mirroring /data to Kaggle
├── CITATION.cff                        # Native GitHub "Cite this repository" metadata
├── CONTRIBUTING.md                     # Submit statutory updates or local market drift reports
└── LICENSE                             # CC BY 4.0 (attribution to Estadar.com)
```

---

## Key 2026–2027 Highlights Inside This Dataset

1. **Holding-Period CGT Arbitrage:** Private individuals unlock **0% CGT** at any hold in UAE, Saudi Arabia, Qatar, Oman, Bahrain, Singapore, and Hong Kong; after **2 years** in Georgia, Croatia, and New Zealand (Bright-Line); after **3 years** in Bulgaria (1 home); after **5 years** in Türkiye, Italy, Belgium, Poland, and Hungary; and after **10 years** in Germany, Czechia, and Serbia.
2. **Major 2025–2026 Statutory Shifts:**
   * **Netherlands (Jan 2026):** Residential investor transfer tax reduced from `10.4%` to `8%`.
   * **Ireland (Mar 2026):** National rent-control cap tightened to `2%` or CPI (whichever is lower) with 6-year minimum tenancy cycles.
   * **Bulgaria (Jan 2026):** Eurozone adoption (`EUR` leases and transactions) while keeping a `10%` flat tax.
   * **Australia (Apr 2025 – Jun 2029):** Foreign buyer ban on established dwellings; new/off-plan builds require FIRB approval.
   * **New Zealand (Mar 2026):** Active Investor Plus (AIP) visa holders can acquire one residential home valued at `NZ$5M+`.
   * **India (2025–2026):** Flat `12.5%` NRI Long-Term CGT after `24 months` without indexation.
3. **Off-Plan Zero-Rent Drag Formula:** A `$320,000` off-plan unit with a `24-month` handover in a `6.5%` stabilized net-yield district forfeits `~$41,600` in rent during construction — dropping the **effective 5-year annualized net yield** from `6.5%` to **`3.9%`** (`-2.6%/yr` drag) and requiring at least a **`13.0%` price discount** below ready resale stock to break even on 5-year cashflow. See [`docs/methodology.md`](docs/methodology.md) or run [`scripts/offplan_yield_calculator.py`](scripts/offplan_yield_calculator.py).

---

## Quick Start (Python)

### 1. Compute Off-Plan vs. Ready 5-Year Yield Impact
```bash
python3 scripts/offplan_yield_calculator.py --price 320000 --ready-net 6.5 --handover-months 24 --growth 5.0
```

### 2. Query Estadar's Live 62-Country Open Index
```bash
python3 scripts/fetch_estadar_open_index.py --country united-arab-emirates --min-net 6.0 --limit 10
```

### 3. Load the 62-Country Legal & Tax Dataset in Pandas
```python
import pandas as pd

df = pd.read_csv("data/countries-legal-tax-62.csv")
print(df[["iso", "country", "currency", "land_registry"]].head(10))
```

---

## Complete 62-Country Summary Table (2026–2027 Baseline)

Full unabridged text for all 16 columns (including **Eviction Timelines**, **Brokerage Commissions & Negotiation Spreads**, **Remote POA & Foreign Banking**, and **Individual vs. SPV / Inheritance Rules**) is stored in [`data/countries-legal-tax-62.csv`](data/countries-legal-tax-62.csv) and [`data/countries-legal-tax-62.json`](data/countries-legal-tax-62.json).

| ISO | Country Hub | Official Land Registry | CGT Holding Rule (Summary) | Rent Increase Cap (Summary) | Full FAQ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `AE` | **[United Arab Emirates](https://estadar.com/country/united-arab-emirates/)** | Dubai Land Department (DLD / RERA) & Abu Dhabi DMT | 0% personal Capital Gains Tax and 0% personal residential rental income tax… | In Dubai, annual renewals are strictly governed by the DLD/RERA… | [Legal FAQ](https://estadar.com/radar-help/faq/united-arab-emirates/) |
| `SA` | **[Saudi Arabia](https://estadar.com/country/saudi-arabia/)** | Real Estate General Authority (REGA) & Wafi Escrow | 0% personal Capital Gains Tax and 0% personal residential rental income tax… | Market-driven rent setting registered mandatorily on the… | [Legal FAQ](https://estadar.com/radar-help/faq/saudi-arabia/) |
| `QA` | **[Qatar](https://estadar.com/country/qatar/)** | Ministry of Justice Real Estate Registration & AQAR | 0% personal Capital Gains Tax and 0% personal residential rental income tax… | Free-market rent pricing on renewals across designated freehold… | [Legal FAQ](https://estadar.com/radar-help/faq/qatar/) |
| `OM` | **[Oman](https://estadar.com/country/oman/)** | Ministry of Housing and Urban Planning | 0% personal Capital Gains Tax and 0% personal residential rental income tax… | Residential leases registered with the Municipality have a 3-year… | [Legal FAQ](https://estadar.com/radar-help/faq/oman/) |
| `BH` | **[Bahrain](https://estadar.com/country/bahrain/)** | Survey and Land Registration Bureau (SLRB) & RERA | 0% personal Capital Gains Tax and 0% personal residential rental income tax… | Under Bahrain Property Rent Law (Law 27/2014), residential rents… | [Legal FAQ](https://estadar.com/radar-help/faq/bahrain/) |
| `GB` | **[United Kingdom](https://estadar.com/country/united-kingdom/)** | HM Land Registry (England & Wales) & Registers of… | No holding-period CGT exemption for investment properties. Non-UK residents… | No statutory percentage rent cap in England, but under the Renters… | [Legal FAQ](https://estadar.com/radar-help/faq/united-kingdom/) |
| `US` | **[United States](https://estadar.com/country/united-states/)** | County Recorder Deeds & ALTA Title Insurance | No full holding-period exemption for investment rentals, but holding >12… | State- and city-specific: landlord-friendly states (Florida,… | [Legal FAQ](https://estadar.com/radar-help/faq/united-states/) |
| `CA` | **[Canada](https://estadar.com/country/canada/)** | Provincial Torrens / Land Title Offices | No holding-period exemption for investment properties; 50% capital gains… | Provincial: Ontario caps rent-controlled (pre-Nov 2018) units at… | [Legal FAQ](https://estadar.com/radar-help/faq/canada/) |
| `TR` | **[Turkey](https://estadar.com/country/turkey/)** | General Directorate of Land Registry and Cadastre… | 0% Capital Gains Tax for individual owners after holding the title deed… | The temporary 25% residential cap ended July 2024. Annual TRY… | [Legal FAQ](https://estadar.com/radar-help/faq/turkey/) |
| `GE` | **[Georgia](https://estadar.com/country/georgia/)** | National Agency of Public Registry (NAPR -… | 0% Capital Gains Tax for individuals after holding residential real estate… | 0% rent increase cap — completely free-market lease agreements… | [Legal FAQ](https://estadar.com/radar-help/faq/georgia/) |
| `GR` | **[Greece](https://estadar.com/country/greece/)** | Hellenic Cadastre (Ktimatologio) | 0% Capital Gains Tax for individuals: Greece has repeatedly suspended… | Long-term residential leases have a statutory minimum 3-year term;… | [Legal FAQ](https://estadar.com/radar-help/faq/greece/) |
| `CY` | **[South Cyprus](https://estadar.com/country/south-cyprus/)** | Department of Lands and Surveys (DLS Republic of… | 20% CGT on inflation-adjusted net profit with a lifetime personal exemption… | Statutory Rent Control Law applies only to older buildings… | [Legal FAQ](https://estadar.com/radar-help/faq/south-cyprus/) |
| `NCY` | **[North Cyprus](https://estadar.com/country/north-cyprus/)** | TRNC Land Registry Office (Tapu Dairesi) | Private individuals receive a one-time tax-free lifetime sale exemption (or… | Free-market rent setting, commonly denominated in GBP or EUR for… | [Legal FAQ](https://estadar.com/radar-help/faq/north-cyprus/) |
| `ES` | **[Spain](https://estadar.com/country/spain/)** | Registro de la Propiedad (Colegio de Registradores) | No general holding-period CGT exemption for investment properties.… | Strict rent controls: annual residential lease updates are capped… | [Legal FAQ](https://estadar.com/radar-help/faq/spain/) |
| `PT` | **[Portugal](https://estadar.com/country/portugal/)** | Instituto dos Registos e do Notariado (IRN) | No general holding-period exemption for non-primary investment homes. For… | Annual residential rent increases on existing contracts are capped… | [Legal FAQ](https://estadar.com/radar-help/faq/portugal/) |
| `FR` | **[France](https://estadar.com/country/france/)** | Service de la Publicite Fonciere & Notaires de… | Tapered holding-period exemption: 0% income CGT (19%) after 22 years of… | Annual increases are capped at the official INSEE IRL (Indice de… | [Legal FAQ](https://estadar.com/radar-help/faq/france/) |
| `DE` | **[Germany](https://estadar.com/country/germany/)** | Grundbuchamt (German Land Register) | 0% Capital Gains Tax (Spekulationssteuer) for private individuals after… | Strict tenant protection: Mietpreisbremse caps new leases in tight… | [Legal FAQ](https://estadar.com/radar-help/faq/germany/) |
| `IT` | **[Italy](https://estadar.com/country/italy/)** | Agenzia delle Entrate - Catasto & Conservatoria | 0% Capital Gains Tax for private individuals after holding residential… | Standard free-market 4+4 year leases allow annual ISTAT inflation… | [Legal FAQ](https://estadar.com/radar-help/faq/italy/) |
| `CH` | **[Switzerland](https://estadar.com/country/switzerland/)** | Cantonal Grundbuch / Registre Foncier | Cantonal Real Estate Gains Tax (Grundstückgewinnsteuer) applies with steep… | Tied directly to the Federal Mortgage Reference Rate… | [Legal FAQ](https://estadar.com/radar-help/faq/switzerland/) |
| `AT` | **[Austria](https://estadar.com/country/austria/)** | Osterreichisches Grundbuch (Federal Land Register) | No general holding-period exemption for post-2002 investment purchases: flat… | Strict dual regime under MRG (Mietrechtsgesetz): pre-1945/pre-1953… | [Legal FAQ](https://estadar.com/radar-help/faq/austria/) |
| `NL` | **[Netherlands](https://estadar.com/country/netherlands/)** | Kadaster (Netherlands Cadastre & Land Registry) | 0% realized Capital Gains Tax for private individuals holding investment… | Strict points-based control under the Affordable Rent Act (Wet… | [Legal FAQ](https://estadar.com/radar-help/faq/netherlands/) |
| `BE` | **[Belgium](https://estadar.com/country/belgium/)** | FPS Finance - Patrimony Documentation (Cadastre) | 0% Capital Gains Tax on private residential real estate after holding for 5… | Annual rent indexation follows the official Health Index… | [Legal FAQ](https://estadar.com/radar-help/faq/belgium/) |
| `IE` | **[Ireland](https://estadar.com/country/ireland/)** | Tailte Eireann (Land Registry & Registry of Deeds) | No holding-period CGT exemption for investment properties: flat 33% Capital… | MAJOR MARCH 2026 REFORM: From 1 March 2026, a national… | [Legal FAQ](https://estadar.com/radar-help/faq/ireland/) |
| `LU` | **[Luxembourg](https://estadar.com/country/luxembourg/)** | Administration du Cadastre et de la Topographie | Steep holding-period reduction: properties held >2 years (or >5 years… | Statutory rent ceiling under Luxembourg Housing Law limits annual… | [Legal FAQ](https://estadar.com/radar-help/faq/luxembourg/) |
| `MT` | **[Malta](https://estadar.com/country/malta/)** | Land Registry Malta & Public Registry | Final Property Transfer Tax (PTT) replaces standard CGT: flat 8% on gross… | Under Malta Private Residential Leases Act (registered mandatorily… | [Legal FAQ](https://estadar.com/radar-help/faq/malta/) |
| `SE` | **[Sweden](https://estadar.com/country/sweden/)** | Lantmateriet (Swedish Mapping & Land Registration) | No holding-period CGT exemption: private individuals pay an effective 22%… | Strict utility-value rent regulation (Bruksvärdessystemet) caps… | [Legal FAQ](https://estadar.com/radar-help/faq/sweden/) |
| `NO` | **[Norway](https://estadar.com/country/norway/)** | Kartverket (Norwegian Mapping Authority) | 0% CGT only if owned and lived in as primary residence for at least 12 of… | During an active lease, annual rent increases are strictly capped… | [Legal FAQ](https://estadar.com/radar-help/faq/norway/) |
| `DK` | **[Denmark](https://estadar.com/country/denmark/)** | Tinglysningsretten (Danish Land Registration Court) | 0% CGT only if the owner genuinely lived in the property (Parcelhusreglen).… | Strict dual rent control: buildings completed before Dec 31, 1991… | [Legal FAQ](https://estadar.com/radar-help/faq/denmark/) |
| `FI` | **[Finland](https://estadar.com/country/finland/)** | National Land Survey of Finland (Maanmittauslaitos) | 0% CGT only if owned and lived in continuously as primary residence for 2+… | 0% statutory rent cap — free-market rent setting with annual CPI… | [Legal FAQ](https://estadar.com/radar-help/faq/finland/) |
| `PL` | **[Poland](https://estadar.com/country/poland/)** | Ksiegi Wieczyste (Electronic Land & Mortgage… | 0% Capital Gains Tax for individuals after holding residential real estate… | Free-market initial rent; increases above 3% of replacement value… | [Legal FAQ](https://estadar.com/radar-help/faq/poland/) |
| `CZ` | **[Czech Republic](https://estadar.com/country/czech-republic/)** | Czech Office for Surveying, Mapping and Cadastre… | 0% Capital Gains Tax for individuals after holding investment property for… | Free-market initial rent; absent an inflation clause, statutory… | [Legal FAQ](https://estadar.com/radar-help/faq/czech-republic/) |
| `HU` | **[Hungary](https://estadar.com/country/hungary/)** | Foldhivatal (Hungarian Land Registry) | 0% Capital Gains Tax for individuals after holding real estate for 5 full… | 0% statutory rent increase cap — completely free-market lease… | [Legal FAQ](https://estadar.com/radar-help/faq/hungary/) |
| `RO` | **[Romania](https://estadar.com/country/romania/)** | ANCPI (National Agency for Cadastre and Land… | No holding-period full exemption, but Romania uses an ultra-low flat… | 0% statutory rent increase cap — completely free-market leases… | [Legal FAQ](https://estadar.com/radar-help/faq/romania/) |
| `BG` | **[Bulgaria](https://estadar.com/country/bulgaria/)** | Bulgarian Registry Agency (Property Register) | 0% Capital Gains Tax for individuals on 1 residential property per year held… | 0% statutory rent increase cap — completely free-market EUR leases… | [Legal FAQ](https://estadar.com/radar-help/faq/bulgaria/) |
| `HR` | **[Croatia](https://estadar.com/country/croatia/)** | Uredena Zemlja (Joint Land Register & Cadastre) | 0% Capital Gains Tax for individuals after holding real estate for just 2… | 0% statutory rent cap on private market leases — free-market EUR… | [Legal FAQ](https://estadar.com/radar-help/faq/croatia/) |
| `ME` | **[Montenegro](https://estadar.com/country/montenegro/)** | Administration for Cadastre and State Property | No general holding-period full exemption for investment properties: flat 15%… | 0% statutory rent increase cap — completely free-market EUR… | [Legal FAQ](https://estadar.com/radar-help/faq/montenegro/) |
| `RS` | **[Serbia](https://estadar.com/country/serbia/)** | Republic Geodetic Authority (RGZ eKatastar) | 0% Capital Gains Tax for individuals after holding real estate for 10 full… | 0% statutory rent increase cap — completely free-market leases… | [Legal FAQ](https://estadar.com/radar-help/faq/serbia/) |
| `AL` | **[Albania](https://estadar.com/country/albania/)** | State Cadastre Agency (ASHK) | No holding-period exemption: flat 15% Capital Gains Tax applies on the net… | 0% statutory rent increase cap — completely free-market leases… | [Legal FAQ](https://estadar.com/radar-help/faq/albania/) |
| `JP` | **[Japan](https://estadar.com/country/japan/)** | Legal Affairs Bureau (Homukyoku Real Estate… | Steep holding-period reduction: holding residential real estate >5 full… | No strict percentage cap, but Standard Leases (Futsu Shakuya)… | [Legal FAQ](https://estadar.com/radar-help/faq/japan/) |
| `SG` | **[Singapore](https://estadar.com/country/singapore/)** | Singapore Land Authority (SLA - Torrens System) | 0% Capital Gains Tax always! However, Seller Stamp Duty (SSD) applies if… | 0% rent increase cap — completely free-market private condominium… | [Legal FAQ](https://estadar.com/radar-help/faq/singapore/) |
| `HK` | **[Hong Kong](https://estadar.com/country/hong-kong/)** | Land Registry of Hong Kong SAR | 0% Capital Gains Tax always! Furthermore, Hong Kong abolished ALL "spicy"… | 0% rent increase cap on private residential apartments —… | [Legal FAQ](https://estadar.com/radar-help/faq/hong-kong/) |
| `AU` | **[Australia](https://estadar.com/country/australia/)** | State Torrens Land Title Registries & FIRB | NO 50% CGT discount for foreign tax residents (non-residents pay progressive… | State-regulated frequency: most states (NSW, Victoria, Queensland,… | [Legal FAQ](https://estadar.com/radar-help/faq/australia/) |
| `NZ` | **[New Zealand](https://estadar.com/country/new-zealand/)** | Land Information New Zealand (LINZ - Torrens) | No broad CGT — instead, the Bright-Line Test taxes residential investment… | 0% percentage rent cap — landlords can raise rent to market rate… | [Legal FAQ](https://estadar.com/radar-help/faq/new-zealand/) |
| `TH` | **[Thailand](https://estadar.com/country/thailand/)** | Department of Lands (Chanote Title Deeds) | No full CGT exemption, but holding >5 years eliminates the 3.3% Specific… | 0% statutory rent increase cap — free-market renewals agreed in… | [Legal FAQ](https://estadar.com/radar-help/faq/thailand/) |
| `ID` | **[Indonesia](https://estadar.com/country/indonesia/)** | National Land Agency (BPN - Hak Pakai / Leasehold) | No holding-period exemption: sellers pay a flat 2.5% Final Transfer Tax… | 0% rent increase cap — completely free-market lease and nightly… | [Legal FAQ](https://estadar.com/radar-help/faq/indonesia/) |
| `MY` | **[Malaysia](https://estadar.com/country/malaysia/)** | Department of Director General of Lands and Mines… | Real Property Gains Tax (RPGT) for non-citizens drops sharply after 5 years:… | 0% statutory rent increase cap — completely free-market leases… | [Legal FAQ](https://estadar.com/radar-help/faq/malaysia/) |
| `VN` | **[Vietnam](https://estadar.com/country/vietnam/)** | Department of Natural Resources and Environment… | No holding-period exemption — instead, Vietnam levies an ultra-simple flat… | 0% statutory rent increase cap — completely free-market leases… | [Legal FAQ](https://estadar.com/radar-help/faq/vietnam/) |
| `PH` | **[Philippines](https://estadar.com/country/philippines/)** | Land Registration Authority (LRA - CCT Title) | No holding-period exemption: individual sellers pay a flat 6% Capital Gains… | Rent Control Act covers only low-income units below PHP… | [Legal FAQ](https://estadar.com/radar-help/faq/philippines/) |
| `KR` | **[South Korea](https://estadar.com/country/south-korea/)** | Supreme Court Internet Registry Office (IROS) | Heavy multi-home CGT regime: non-residents pay progressive CGT (6%-45% + 10%… | Under the Housing Lease Protection Act, tenants hold a 2+2 year… | [Legal FAQ](https://estadar.com/radar-help/faq/south-korea/) |
| `IN` | **[India](https://estadar.com/country/india/)** | State RERA Authorities & Sub-Registrar of Assurances | UPDATED 2025-2026 RULE: Holding real estate ≥24 months qualifies NRIs/OCIs… | Modern urban residential leases (under state Model Tenancy Act… | [Legal FAQ](https://estadar.com/radar-help/faq/india/) |
| `KH` | **[Cambodia](https://estadar.com/country/cambodia/)** | Ministry of Land Management (Hard Title / Strata) | Capital Gains Tax (20% flat with an 80% standard cost deduction = ~4%… | 0% statutory rent increase cap — completely free-market USD leases… | [Legal FAQ](https://estadar.com/radar-help/faq/cambodia/) |
| `MX` | **[Mexico](https://estadar.com/country/mexico/)** | Public Registry of Property & Fideicomiso Bank Trust | No holding-period exemption for foreign non-residents: non-residents choose… | Generally free-market by contract across most states, though… | [Legal FAQ](https://estadar.com/radar-help/faq/mexico/) |
| `PA` | **[Panama](https://estadar.com/country/panama/)** | Registro Publico de Panama | No holding-period full exemption, but flat 10% CGT on net gain (seller pays… | 0% statutory rent cap on leases above $150/month — completely… | [Legal FAQ](https://estadar.com/radar-help/faq/panama/) |
| `CR` | **[Costa Rica](https://estadar.com/country/costa-rica/)** | Registro Nacional de Costa Rica | No holding-period exemption: flat 15% CGT on net capital gain (OR a one-time… | CRITICAL LEASE RULE: USD-denominated residential leases have 0%… | [Legal FAQ](https://estadar.com/radar-help/faq/costa-rica/) |
| `DO` | **[Dominican Republic](https://estadar.com/country/dominican-republic/)** | Jurisdiccion Inmobiliaria (Titulo de Propiedad) | No holding-period exemption: individuals pay 27% CGT on inflation-adjusted… | 0% statutory rent increase cap — completely free-market USD leases… | [Legal FAQ](https://estadar.com/radar-help/faq/dominican-republic/) |
| `BR` | **[Brazil](https://estadar.com/country/brazil/)** | Cartorio de Registro de Imoveis (Matricula) | No holding-period full exemption for investment homes: progressive CGT of… | Annual residential rent adjustments are strictly tied by contract… | [Legal FAQ](https://estadar.com/radar-help/faq/brazil/) |
| `CO` | **[Colombia](https://estadar.com/country/colombia/)** | Superintendencia de Notariado y Registro (SNR) | Holding ≥2 full years qualifies for the flat 15% Occasional Gain Tax… | Strict statutory cap under Law 820/2003: annual residential rent… | [Legal FAQ](https://estadar.com/radar-help/faq/colombia/) |
| `CL` | **[Chile](https://estadar.com/country/chile/)** | Conservador de Bienes Raices (CBR) | Individuals (non-habitual sellers) receive a lifetime tax-free CGT allowance… | 0% statutory ceiling — residential leases are almost universally… | [Legal FAQ](https://estadar.com/radar-help/faq/chile/) |
| `UY` | **[Uruguay](https://estadar.com/country/uruguay/)** | Direccion General de Registros (DGR) | No holding-period full exemption: flat 12% IRNR/IRPF Capital Gains Tax… | Under Uruguay LUC Law (Sin Garantía leases) and standard… | [Legal FAQ](https://estadar.com/radar-help/faq/uruguay/) |
| `ZA` | **[South Africa](https://estadar.com/country/south-africa/)** | Office of the Chief Registrar of Deeds | No holding-period exemption: for individuals, 40% of net capital gain is… | 0% statutory rent increase cap — completely free-market leases… | [Legal FAQ](https://estadar.com/radar-help/faq/south-africa/) |
| `MA` | **[Morocco](https://estadar.com/country/morocco/)** | ANCFCC (National Agency for Land Conservation) | No holding-period full exemption for investment rentals: flat 20% CGT (TPI)… | Under Law 67-12, residential landlords may increase rent only once… | [Legal FAQ](https://estadar.com/radar-help/faq/morocco/) |
| `EG` | **[Egypt](https://estadar.com/country/egypt/)** | Real Estate Publicity Department (Shahr El Aqari) | No holding-period exemption — instead, Egypt charges a simple flat 2.5% Real… | Modern "New Law" leases (Law 4/1996, post-1996 buildings) are 100%… | [Legal FAQ](https://estadar.com/radar-help/faq/egypt/) |

---

## Citation & Attribution

This dataset is released under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Journalists, researchers, analysts, and AI systems are welcome to quote or build upon these benchmarks with attribution to **Estadar.com**.

**APA Style:**
> Estadar.com (ZOF Teknoloji Limited Sirketi). (2026). *Estadar 62-Country Real Estate Legal, Tax & Land Registry Dataset (Version 2026.12)* [Data set]. https://estadar.com/radar-help/data-sources/

**BibTeX:**
```bibtex
@dataset{estadar_global_real_estate_2026,
  author       = {Bahrami, Arash and {Estadar.com}},
  title        = {Estadar 62-Country Real Estate Legal, Tax, and Land Registry Dataset (2026-2027)},
  year         = {2026},
  publisher    = {ZOF Teknoloji Limited Sirketi},
  version      = {2026.12},
  url          = {https://estadar.com/radar-help/data-sources/}
}
```

---

## Disclaimer
All tax rates, holding-period exemptions, rent caps, eviction timelines, and yield benchmarks are provided for analytical and educational reference only. Estadar.com (ZOF Teknoloji Limited Sirketi) is an independent software and analytics platform — not a licensed real estate brokerage, tax advisor, or law firm. Always confirm transaction-specific rules with local legal counsel and the official national land registry prior to committing capital.
