# Pfizer (PFE) – dossier

_Poslední aktualizace: 26. 12. 2026 · Tier: A · Skupina: Farmacie & biotech · Quartr: [Pfizer (id 4144)](https://web.quartr.com/m/companies/4144) · IR: [investors.pfizer.com](https://investors.pfizer.com/)_
_Poslední deep dive: [v1 – 26. 12. 2026](deep-dive-v1.md) · [Claude Doc](https://claude.ai/artifact/BgUnS9EGBTXU3ucENT5NaG) · výpočty `companies/PFE/valuation-v1.py`_

## Signál

**Aktuální:** 🟡 **Sledovat: držet, nepřikupovat** (deep dive v1, 26. 12. 2026). Dovětek „blíž k 🔴“ z 16. 12. ruším: slabý výhled 2027 je v ceně (za dva dny −8,8 %, dnes 9,5× EPS 2027 a výnos 6,4 %) a dno EPS 2028 ~2,2–2,4 USD je už konsenzus. Na Buy to ale nestačí: vážený výnos ~7,0 % p. a. vč. dividend proti požadovaným 9–11 %. FCF výnos ~6 % jde skoro celý na dividendu (krytí ~1,0×), takže bez úspěchu pipeline v 2027 není z čeho růst. Bez ⚡. [Názor/Odhad, Python] · _🟡 od 20. 11. 2026, přehodnoceno 16. 12. a 26. 12. 2026_
**Co by ho zvrátilo:** 🟢 výhled 2027 potvrzen 2. 2. a FCF ≥ dividenda (~9,8 mld. USD), pozitivní MEVPRO-1 (Q1 2027), nové produkty +≥ 20 %, konsenzus EPS 2028 ≥ 2,30, úspěch SOLIS-1 (2H 2027) nebo VESPER-4/5 (4Q 2027); cena pod ~25 USD by sama zvedla vážený výnos k laťce. 🔴 snížení výhledu 2027, FCF < 9 mld. nebo páka > 2,8×, náznak změny dividendy, konsenzus EPS 2028 < 2,10 nebo posun dna do 2029, negativní MEVPRO-1 spolu se slabým SOLIS-1, MFN v zákoně, další drahá akvizice na dluh.

| Datum | Signál | Důvod | Zdroj |
|---|---|---|---|
| 26. 12. 2026 | 🟡 Sledovat: držet, nepřikupovat (deep dive v1, barva beze změny, zrušen dovětek „blíž k 🔴“) | Scénáře 20,44 / 31,62 / 40,53 USD (25/55/20 %), vážený 30,60 USD = ~7,0 % p. a. vč. dividend vs. požadovaných 9–11 %. Laťka pod ~24,8–25,8 USD, Buy pod ~20,4 USD. FCF ≈ dividenda [Názor/Odhad] | [deep-dive-v1.md](deep-dive-v1.md), [Quartr](https://web.quartr.com/m/events/828765) |
| 16. 12. 2026 | 🟡 Sledovat (přehodnoceno, beze změny) | Výhled 2027 pod konsenzem (EPS střed −5 %), LOE ~5 mld. (2027) a ~7,5 mld. USD (2028), dno 2028. Propad EPS ~7 % < hranice 15 %, dividenda drží [Názor] | [Quartr](https://web.quartr.com/m/events/828765), briefs/alerts/2026-12-16.md |
| 20. 11. 2026 | 🟡 Sledovat | Onboarding. Zvýšená guidance 2026 a růst nových produktů, ale LOE do 2028 a klíčová data až 2027+. Výchozí stav do deep dive | [Quartr Q3 2026](https://web.quartr.com/m/events/723766) |

## Pozice

| Účet | Vlastník | Počet | Prům. cena | Měna | Váha v portfoliu vlastníka |
|---|---|---|---|---|---|
| t212_tomas (Trading 212) | Tomáš | 1,867551 | 39,86 | USD | **0,8 %** (ceny k 24. 12. 2026, `tools/portfolio.py`) |

Michal PFE nedrží. Nerealizovaný P&L při 26,71 USD (close 24. 12.) je −33,0 % v USD (dřív −31 % při 27,57 USD 19. 11.). [Fakt, `tools/portfolio.py`] Rámec z deep dive v1: Tomáš 0,5–1 % (v pásmu), Michal nekupovat (Pfizer už má v ETF, jednotlivá akcie s útesem se do konzervativního portfolia nehodí). [Názor]

## Snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Pharmaceuticals (GICS). Diverzifikovaná big pharma: onkologie, kardiometabolika (Eliquis, Vyndaqel), vakcíny (Prevnar, Comirnaty), migréna (Nurtec), záněty a imunologie, nově obezita [Fakt] | [Quartr](https://web.quartr.com/m/companies/4144), [Quartr Q3](https://web.quartr.com/m/events/723766) |
| Země HQ, listingy | USA (New York). NYSE (PFE, ISIN US7170811035) [Fakt] | universe.yaml |
| Market cap / EV | 162,3 mld. USD (19. 11. 2026) [Fakt] ([INDmoney](https://www.indmoney.com/us-stocks/pfizer-inc-share-price-pfe)). Quartr uvádí 164,7 mld. USD ([Quartr](https://web.quartr.com/m/companies/4144)), 5,70 mld. akcií ([StockAnalysis](https://stockanalysis.com/stocks/pfe)). EV doplnit v deep dive | |
| Cena, 52W low–high | **27,57 USD** (close 19. 11. 2026, −1,73 % d/d), 52W 23,62–31,44 USD [Fakt] | [INDmoney](https://www.indmoney.com/us-stocks/pfizer-inc-share-price-pfe), [StockAnalysis](https://stockanalysis.com/stocks/pfe) |
| Free float / insider ownership | doplnit v deep dive (široce držená, institucionální vlastníci) | – |
| Tržby (TTM) | 63,6 mld. USD (Q4 25 až Q3 26), čistý zisk TTM 4,0 mld. USD [Fakt, výpočet] | [Quartr: Q3 26](https://web.quartr.com/m/documents/3954615), [Q2 26](https://web.quartr.com/m/documents/3669699), [Q1 26](https://web.quartr.com/m/documents/3284569), [Q4 25](https://web.quartr.com/m/documents/2736902) |
| Gross / EBIT / FCF / net margin | TTM hrubá marže 73,4 % a čistá 6,3 % (reportovaně, zatížené odpisy 4,3 mld. USD za 9M) [Fakt, výpočet z Quartr]. Q3 upravená hrubá marže 77 % a upravená provozní 36 % [Fakt] ([Quartr](https://web.quartr.com/m/sources/s44762532299)). Provozní CF 9M 8,8 mld. USD [Fakt] ([Quartr](https://web.quartr.com/m/sources/s63128801592)). FCF doplnit v deep dive | |
| Net debt / EBITDA | Zadlužení 2,6x ke konci Q3 (cíl pro 2026 2,7x). Během LOE má zůstat podobné nebo mírně vyšší [Fakt] | [Quartr](https://web.quartr.com/m/sources/s52148118236) |
| CEO | Albert Bourla (předseda a CEO). CFO Cecile Guegan od 1. 11. 2026 [Fakt] | [Quartr](https://web.quartr.com/m/sources/s61112656096) |
| Konsenzus (rating, cílová cena) | Hold, 28 analytiků, průměrný cíl 30,22 USD (k 14. 11. 2026, tj. +9,6 % k 27,57) [Fakt] ([StockAnalysis](https://stockanalysis.com/stocks/pfe)). Rozpětí cílů 25–36 USD [Fakt] ([INDmoney](https://www.indmoney.com/us-stocks/pfizer-inc-share-price-pfe)). Forward P/E 10,2x při 28,89 USD [Fakt] ([StockAnalysis](https://stockanalysis.com/stocks/pfe)), při 27,57 USD a středu guidance 3,00 USD cca 9,2x [Odhad, výpočet]. Dividenda 1,72 USD ročně, výnos ~6,2 % při 27,57 USD [Fakt/Odhad, výpočet] | |
| Denní likvidita | 21,6–53,1 mil. ks denně (2.–13. 11. 2026) [Fakt], tedy cca 0,6–1,6 mld. USD denně [Odhad]. Vůči velikosti firmy průměrná až nadprůměrná [Odhad] | [StockAnalysis – historie](https://stockanalysis.com/stocks/pfe/history/) |

## Byznys v kostce

Pfizer je jedna z největších farmaceutických firem světa s tržbami ~63 mld. USD. Po covidovém boomu prochází obdobím ztráty exkluzivity klíčových léků (Eliquis mimo US koncem 2026, v US 2027 Ibrance a Xtandi, LOE období potrvá do 2028). [Fakt, [Quartr](https://web.quartr.com/m/sources/s88719764388669426303097), [Quartr Jefferies](https://web.quartr.com/m/sources/s195336531172310098481)] Výpadek mají pokrýt akvizice za ~80 mld. USD (hlavně Seagen, Metsera, Biohaven). Uvedené a akvírované produkty dnes dělají 3,8 mld. USD za kvartál (+32 %) a ročně 15–16 mld. USD. [Fakt, [Quartr](https://web.quartr.com/m/sources/s81593141509389430876688), [Quartr Jefferies](https://web.quartr.com/m/sources/s337192699140889028412)] Tahouny jsou Eliquis (+25 %), Vyndaqel (+12 %), Padcev (+55 %), Nurtec (+33 %) a Lorbrena (+43 %), naopak klesají Paxlovid (−63 %), Comirnaty (−29 %) a Prevnar (−10 %). [Fakt, [Quartr](https://web.quartr.com/m/sources/s82559226447), [Quartr](https://web.quartr.com/m/sources/s70059562733)] Moat stojí na škále, komerční síle v primární péči, onkologické platformě ADC ze Seagenu a výrobě. Vlastní R&D má historicky slabší návratnost, nejlepší produkty přišly akvizicemi. [Názor]

## Investiční teze

**Tomášova teze:** (doplnit)

**Teze (deep dive v1, 26. 12. 2026):** P/E 9,5× a dividenda 6,4 % vypadají levně, jenže FCF výnos je taky jen ~6 % (FCF 2025 9,1 mld. vs. dividenda ~9,8 mld. USD, 9M 2026 krytí 1,0×), takže skoro celý volný cash jde na dividendu a buyback ani růst dividendy před 2029 nebude. Reverse DCF při Ke 9 % chce růst FCFE ~9 % ročně 2030–34, zhruba plán managementu. Edge je úzký a hlavně defenzivní: omezený downside (bear −23 % i s dividendou) a levná opce na data 2027 (MEVPRO-1, SOLIS-1, VESPER-4/5), za která trh nedává skoro nic. Výnos v base tvoří hlavně dividenda. [Názor/Odhad, Python]

**Předchozí pracovní teze (onboarding 20. 11. 2026) / variant perception:** Trh oceňuje Pfizer na ~9–10x upraveného zisku s 6% dividendou. Čeká tedy, že patentový útes 2026–2028 zisky vymaže a pipeline to nenahradí (konsenzus Hold, cíl jen ~+10 %). Management naopak tvrdí, že vidí cestu k rizikově váženému vysokému jednocifernému CAGR tržeb 2028–2033 a že konsenzus podceňuje Nurtec, Elrexfio, obezitu (měsíční berobenatide, první schválení 2028), CDK4 a PD-1/VEGF. K tomu přidává úspory 7,2 mld. USD plus další 1,5–2,5 mld. Pokud se v letech 2027–2028 potvrdí aspoň část pipeline (MEVPRO, SOLIS-1, tilrekimig), může se akcie přecenit z dna násobků a dividenda dává polštář. Protiargument: Pfizer je v obezitě pozdě (Lilly, Novo, levné čínské GLP-1), vlastní R&D často zklamalo (odpis sigvotatug vedotinu 3,8 mld. USD), zadlužení 2,6x omezuje buybacky a cenová politika v US (MFN, IRA od 2027, 340B) tlačí na marže. [Názor]

**Scénáře** (deep dive v1, 26. 12. 2026; horizont 2 roky, cíl k 12/2028 = P/E × upr. EPS 2029E + dividendy 2027–28, cena 26,71 USD):

| Scénář | Pravděpodobnost | Cílová cena vč. div. | Klíčový předpoklad |
|---|---|---|---|
| Bear | 25 % | **20,44 USD** (−23 %) | EPS 2,70 / 2,10 / 2,00, 8,5×: LOE hlouběji, MEVPRO/SOLIS/VESPER zklamou, MFN v zákoně, dno za 2028, trh čeká škrt dividendy |
| Base | 55 % | **31,62 USD** (+18 %, 8,8 % p. a.) | EPS 2,80 / 2,30 / 2,45, 11,5×: výhled splněn, dno 2028 ~2,30, od 2029 mírný růst, 1–2 úspěchy pipeline, dividenda drží |
| Bull | 20 % | **40,53 USD** (+52 %) | EPS 2,90 / 2,50 / 2,85, 13×: MEVPRO-1 a obezita vyjdou, berobenatide 2028, trh uvěří vysokému jednocifernému CAGR |
| **Vážený** | | **30,60 USD** (+14,6 % za 2 roky, ~7,0 % p. a.) | požadováno 9–11 % p. a. → laťka pod ~24,8–25,8 USD, hranice Buy ~20,4 USD |

[Odhad, Python `valuation-v1.py`] Citlivost: násobky ±1× → 2,7 / 11,2 % p. a. DCF (FCFE, Ke 9 %) 22,52 USD, s normalizovaným FCFE 27,29 USD.

**Potvrdí (v1):** výhled 2027 potvrzen 2. 2. (EPS 2,70–2,90, tržby 58–61 mld.), FCF ≥ dividenda (~9,8 mld. USD) a páka ≤ 2,7×, pozitivní MEVPRO-1, nové produkty +≥ 20 % op., konsenzus EPS 2028 ≥ 2,30, úspěch SOLIS-1 nebo VESPER-4/5. · **Vyvrátí (v1):** snížení výhledu 2027, FCF < 9 mld. nebo páka > 2,8×, náznak změny dividendy, konsenzus EPS 2028 < 2,10 nebo posun dna do 2029, negativní MEVPRO-1 spolu se slabým SOLIS-1, MFN v zákoně. [Názor]

_Předchozí (onboarding):_ Potvrdí: guidance 2027 se stabilním EPS, pozitivní MEVPRO-1/2, SOLIS-1 s konkurenceschopným úbytkem váhy při měsíčním dávkování, tilrekimig lepší než Dupixent ve fázi 3, zadlužení pod 2,7x. · Vyvrátí: propad EPS 2027 nad ~15 %, selhání klíčových studií, škrt dividendy, velká akvizice financovaná dluhem. [Názor]

## KPI ke sledování

| KPI | Poslední hodnota | Předchozí | Trend | Zdroj |
|---|---|---|---|---|
| Uvedené a akvírované produkty | 3,8 mld. USD v Q3 (+32 % op.) | – | ↑ [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s48361673834) |
| Tržby mimo covid (op. růst) | +7 % v Q3 | – | ↑ [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s82504540618) |
| Covidové produkty | ~4 mld. USD za FY 2026 (guidance). Paxlovid 449 mil. USD (−63 %), Comirnaty 808 mil. USD (−29 %) v Q3 | – | ↓ [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s70059562733), [guidance](https://web.quartr.com/m/sources/s44762532299) |
| Upravené EPS | 0,87 USD v Q3, FY guidance 2,95–3,05 USD | 0,87 (Q3 25), guidance dřív 2,80–3,00 | → / guidance ↑ [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s83487350293), [guidance](https://web.quartr.com/m/sources/s67883972206) |
| Zadlužení (leverage) | 2,6x | cíl 2026 2,7x | → [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s52148118236) |
| Dopad LOE / pipeline milníky | LOE 2026 −1,1 mld., 2027 ~−5 mld., 2028 ~−7,5 mld. USD. Berobenatide 13 studií fáze 3, MEVPRO-1 Q1 2027, SOLIS-1 2H 2027, VESPER-4/5 4Q 2027 | LOE dřív 3+ / 6+ mld. | ↓ [Fakt] | [Quartr](https://web.quartr.com/m/sources/s50013275339), [Quartr](https://web.quartr.com/m/sources/s91966821764569470652828), [Quartr](https://web.quartr.com/m/sources/s50009142195728621705387) |
| FCF vs. dividenda (🆕 v1) | 9M 2026 FCF 7,3 mld. vs. dividendy 7,3 mld. (1,0×); FY 2025 FCF 9,1 vs. ~9,8 mld. (0,93×). Laťka: FCF ≥ dividenda | – | → [Fakt, výpočet] | [Quartr Q3](https://web.quartr.com/m/documents/3954615), [Quartr FY25](https://web.quartr.com/m/documents/2938502), [Quartr](https://web.quartr.com/m/sources/s92191731401973522886540) |
| Upravená hrubá marže (🆕 v1) | 2027 „v polovině 70 %“, 2028 o pár p. b. níž (Eliquis) | Q3 2026 77 % | ↓ [Fakt] | [Quartr](https://web.quartr.com/m/sources/s70057450473891761706947) |
| Konsenzus EPS 2028 (🆕 v1) | před callem 2,43, BofA 2,19, HSBC 2,66 (před výhledem). Laťka: ≥ 2,30 / vyvrátí < 2,10 | – | ↓ [Fakt] | [Investing.com – BofA](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-27-by-bofa-on-weak-fy27-outlook-93CH-5089457), log 2026-12 · HSBC 10. 12. |

## Poslední výsledky

**Q3 2026 (3. 11. 2026):** tržby 16,58 mld. USD (r/r beze změny), tržby mimo covid +7 % operačně, uvedené a akvírované produkty +32 %. Reportované EPS 0,56 USD (0,62 před rokem), upravené EPS 0,87 USD (stejně jako před rokem). [Fakt, [Quartr](https://web.quartr.com/m/sources/s60066649393), [Quartr](https://web.quartr.com/m/sources/s83487350293)] Podle managementu firma porazila odhady EPS 11 kvartálů po sobě. [Fakt, [Quartr Jefferies](https://web.quartr.com/m/sources/s337192699140889028412)] Guidance FY zvýšena (viz níže), přesto akcie v dalších dnech klesla z 30,79 USD (4. 11.) na 28,06 USD (18. 11.). [Fakt, [StockAnalysis – historie](https://stockanalysis.com/stocks/pfe/history/), [Fool](https://www.fool.com/investing/2026/11/19/pfizer-will-pay-its-352nd-straight-quarterly-divid/)] Přechodné: nákup IPR&D od Innoventu za 650 mil. USD, restrukturalizace 940 mil. USD v Q3, jednorázový zisk 1,87 mld. USD z prodeje podílu ve ViiV (poslední dividenda z ViiV). [Fakt, [Quartr](https://web.quartr.com/m/sources/s72211447171), [Quartr](https://web.quartr.com/m/sources/s46202424864)] Strukturální: R&D upravené +18 % (obezita, onkologie) a erozi covidu a Prevnaru vyrovnávají nové produkty. Odpisy za 9M 4,3 mld. USD (sigvotatug vedotin 3,8 mld., Oxbryta). [Fakt, [Quartr](https://web.quartr.com/m/sources/s81654430027), [Quartr](https://web.quartr.com/m/sources/s82845029042)]

## Guidance a management

- FY 2026: tržby **62–64 mld. USD (střed +1,5 mld.)**, upravené EPS **2,95–3,05 USD (dřív 2,80–3,00)**, daň ~15 %, LOE −1,1 mld. USD, bez buybacků. [Fakt, [Quartr](https://web.quartr.com/m/sources/s67883972206), [Quartr](https://web.quartr.com/m/sources/s50013275339)]
- **FY 2027 (15. 12. 2026):** tržby **58–61 mld. USD**, upravené EPS **2,70–2,90 USD**, SI&A 12–13 mld., R&D 11–12 mld., daň ~15 %, hrubá marže v polovině 70 %, capex ~2,5 mld., bez buybacku. Předpoklady: nové a koupené produkty +~20 % op., LOE −~5 mld., FX −0,7 mld., konec evropského kontraktu na Comirnaty −~1 mld. [Fakt, [Quartr](https://web.quartr.com/m/sources/s48506679750), [Quartr](https://web.quartr.com/m/sources/s62950048679), [Quartr](https://web.quartr.com/m/sources/s87918193075692068080414)]
- **2028:** další LOE ~7,5 mld. USD (Eliquis v US, skoro 100% marže), hrubá marže o pár p. b. níž, dno tržeb i EPS; růst od 2029. [Fakt, [Quartr](https://web.quartr.com/m/sources/s63462416332511681968718), [Quartr](https://web.quartr.com/m/sources/s61878078316381182320625), [Quartr](https://web.quartr.com/m/sources/s80379290956862298970344)]
- **FY 2026** potvrzeno 15. 12., čeká se horní část rozpětí i po nákladu 0,05 USD za Starna. [Fakt, [Quartr](https://web.quartr.com/m/sources/s52550081371951574687370)]
- Na callu se management vyhnul potvrzení provozní marže 2028 (dotaz JPM: 27–30 %), samostatnému výhledu covidových produktů i číslům po 2028. Dividendu potvrdil (Q1 2027 0,43 USD). [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s94314291784290133689590), [Quartr](https://web.quartr.com/m/sources/s84246821165741717270939)]
- Dlouhodobě: rizikově vážený vysoký jednociferný CAGR tržeb od konce 2028 do konce 2033. Druhá fáze úspor 2,5 mld. USD má tlumit erozi marží v letech 2027–2029. [Fakt, [Quartr](https://web.quartr.com/m/sources/s71647800420179839319477), [Quartr](https://web.quartr.com/m/sources/s90226269486507799715301)]
- Alokace kapitálu: reinvestice, držet a zvyšovat dividendu, oddlužení, kapacita na BD ~6 mld. USD. Buybacky až po LOE. [Fakt, [Quartr](https://web.quartr.com/m/sources/s91683392016299657339919)]
- Tón: Bourla po midterms nečeká změny MFN ani tarifů („rozdělená vláda“), čeká ale vyšetřování v Kongresu. Na Jefferies (17. 11.) řekl, že tlak na ceny v US přijde pod oběma stranami, a za hlavní konkurenty do 2030 označil čínské biotechy. Vyhýbal se konkrétním číslům k 2027. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s91054937666210327281665), [Quartr Jefferies](https://web.quartr.com/m/sources/s195726264020109014891), [Quartr Jefferies](https://web.quartr.com/m/sources/s289379623018156803151)]

## Katalyzátory

| Datum | Událost | Proč na tom záleží |
|---|---|---|
| konec 2026 | Update fáze 1/2a amylin + berobenatide (bezpečnost/PK, ne účinnost) a data STAT6 | První signál z obezitní kombinace a z I&I ([Quartr](https://web.quartr.com/m/sources/s83111558095401528579359), [Quartr](https://web.quartr.com/m/sources/s76611794100592081375181)) |
| ~~polovina 12.~~ **15. 12. 2026 – proběhlo** | Guidance 2027: EPS 2,70–2,90 USD, tržby 58–61 mld. | Pod konsenzem, akcie −4,9 % na 26,59 USD ([Quartr](https://web.quartr.com/m/events/828765)) |
| 7. 12. 2026 | Výplata 352. čtvrtletní dividendy | Kontinuita dividendy ([Fool](https://www.fool.com/investing/2026/11/19/pfizer-will-pay-its-352nd-straight-quarterly-divid/)) |
| konec 2026 | LOE Eliquisu mimo US | Začátek hlavní vlny útesu |
| 22. 1. 2027 | Ex-dividenda 0,43 USD (výplata 5. 3.) | Kontinuita dividendy ([MarketBeat](https://www.marketbeat.com/instant-alerts/guidance-pfizer-nyse-pfe-issues-fy-2027-earnings-guidance-2026-12-15/)) |
| **2. 2. 2027** | [Výsledky Q4 2026](https://web.quartr.com/m/events/791903) | Potvrzení výhledu 2027. Laťky v1: 🟢 FY26 upr. EPS ≥ 3,00, výhled 2027 potvrzen, FCF ≥ dividenda, páka ≤ 2,7×; 🔴 snížení výhledu, FCF < 9 mld., páka > 2,8×, zmínka o dividendě. Spouštěč refresh v2 |
| Q1 2027 | MEVPRO-1 (mevrometostat, rakovina prostaty) | Podle managementu trh až 4x větší než Xtandi ([Quartr](https://web.quartr.com/m/sources/s278204656340172565151), [Quartr Jefferies](https://web.quartr.com/m/sources/s331043889579054900397)). HSBC pravděpodobnost 41 %, dopad ±4 % (log 2026-12 · HSBC 15. 12.) |
| 4Q 2027 | VESPER-4/5 (berobenatide, obezita) | HSBC 51 %, dopad −13 / +11 %, peak ~9,9 mld. USD (log 2026-12 · HSBC 10. a 15. 12.) |
| 2H 2027 | PDUFA Litfulo (vitiligo), FDA Lyme vakcína | Menší opce (dossier 3. 12., log 2026-12 · HSBC 10. 12.) |
| 2027 | LOE Ibrance a Xtandi v US, 2 produkty v IRA MFP | Tlak na tržby a marže |
| 2H 2027 | SOLIS-1 (fáze 2b, amylin ± berobenatide), MEVPRO-2 v Q4 2027 | Klíčová data účinnosti v obezitě ([Quartr](https://web.quartr.com/m/sources/s83111558095401528579359)) |
| 2027 | Elrexfio: rozšíření FDA na monoterapii od 2. linie myelomu (MagnetisMM-5 a MM-32) | Management vidí velký rozdíl proti konsenzu ([Quartr](https://web.quartr.com/m/events/838863)) |
| 2028 | První schválení berobenatide (měsíční GLP-1) | Vstup na trh obezity ([Quartr](https://web.quartr.com/m/sources/s83161719750966641977485)) |
| 2028–2029 | Fáze 3 tilrekimig (AD vč. head-to-head s Dupixentem, CHOPN, astma) | Potenciální blockbuster v I&I ([Quartr](https://web.quartr.com/m/sources/s83111558095401528579359)) |

## Rizika

1. **Patentový útes:** LOE do 2028 (Eliquis, Ibrance, Xtandi a další). Konsenzus nevěří, že nové produkty výpadek pokryjí. [Fakt/Názor, [Quartr Jefferies](https://web.quartr.com/m/sources/s195336531172310098481)]
2. **Pipeline a pozdní vstup do obezity:** berobenatide až 2028 proti zavedeným Lilly a Novo a levným čínským GLP-1. Historie odpisů (sigvotatug vedotin 3,8 mld. USD). [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s82845029042)]
3. **Ceny léků v US:** MFN dohoda, IRA od 2027, změny 340B. Politicky demokratický Kongres a debata o „Medicare for all“ (Gavekal 9. 11. 2026). [Fakt, [Quartr](https://web.quartr.com/m/sources/s73376990562864722209443)]
4. **Kapitál a akvizice:** zadlužení 2,6x, dividenda ~7,3 mld. USD za 9M při provozním CF 8,8 mld. USD. Firma pokračuje v dealech (Metsera 8,0 mld. USD, Starna, Blackstone). [Fakt, [Quartr](https://web.quartr.com/m/sources/s63128801592), [Quartr](https://web.quartr.com/m/sources/s44494987287)]
5. **Covid a vakcíny:** sezónní a klesající poptávka (Paxlovid, Comirnaty), Prevnar ztrácí podíl u dospělých. [Fakt, [Quartr](https://web.quartr.com/m/sources/s65847896526)]
6. **Měna:** USD vůči CZK. [Fakt]

## Broker views a zmínky

| Datum | Instituce | Co říká | Odkaz do logu |
|---|---|---|---|
| 23. 12. 2026 | Hawkeye Terminal | PFE +1,3 %: partnerství s HitGen na léky typu induced proximity, potenciální platby přes 250 mil. USD na program [Fakt] | log 2026-12 · Hawkeye 23. 12. |
| 16. 12. 2026 | GS / MS / BofA / Guggenheim | Cíle **24 (z 28) / 24 (z 26) / 27 (z 28) / 33 USD**, ratingy Neutral / EW / Neutral / Buy beze změny. BofA: EPS 2028 2,19 USD (konsenzus před callem 2,43), dno tržeb 2028–29, málo katalyzátorů do pol. 2028, dividenda drží cenu | web: [Investing.com BofA](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-27-by-bofa-on-weak-fy27-outlook-93CH-5089457), [MS](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-24-by-morgan-stanley-on-2027-guidance-93CH-5089455), [GS](https://www.marketscreener.com/news/goldman-sachs-adjusts-price-target-on-pfizer-to-24-from-28-ce7850dfd08df620), [everhint](https://www.everhint.com/analyst-ratings-december-16-2026-evening-update-last-24-hours-pacific-time/) |
| 15. 12. 2026 | HSBC (Kumar) | Buy, cíl 35 USD beze změny (před výhledem 2027). Klíčové otázky: co nahradí Ibrance, Xtandi a Eliquis, VEGF bispecifikum, obezita. VESPER-4/5 (4Q27): pravděpodobnost 64 %, po kontrole dat 51 %, dopad −13 / +11 %; MEVPRO-1 43 %, ±4 % | log 2026-12 · HSBC 15. 12. |
| 11. 12. 2026 | HSBC (client feedback) | Klienti rozděleni před guidance 2028 (15. 12.): EU LO vidí „kitchen-sink“ dno (trough EPS cca 2,25 USD ve 2H28/1H29, 13–14×) a podceněný pipeline (VEGF bispecifika, atirmocyclib, MEVPRO1 v 1Q); US L/S nevěří v páky obratu a vadí jim změna ve vedení financí [Názor klientů]. Nejde o změnu ratingu HSBC (Buy, TP 35) | log 2026-12 · HSBC 11. 12. (Around the clients) |
| 10. 12. 2026 | HSBC (Kumar) | **Upgrade Hold → Buy, cíl 30 → 35 USD** (+21 % z 28,92). Trh podle HSBC nedává nic za návrat k růstu, konsenzus podceňuje onkologii (atirmociclib, VEGF bispecifikum) a tilrekimig, obezita (VESPER-4/5, 4Q27) jen opce; EPS 2028e +9 % nad konsenzem, div. výnos 6,1 %, LOE 30 % tržeb 2028. **Rozpor** s GS 13F/HFTM (podvážení, shorty) a MS EW | log 2026-12 · HSBC 10. 12. (Healthcare in 2027); [Investing.com](https://www.investing.com/news/stock-market-news/hsbc-upgrades-astrazeneca-pfizer-gsk-and-novartis-to-buy-5079939) |
| 9. 12. 2026 | GS (Top of Mind) | Změny cen léků (Medicare vyjednávání, uzákonění MFN) téměř jistě součástí zdravotní dohody demokratů s Trumpem v 2027 | log 2026-12 · GS 9. 12. (Top of Mind) |
| 30. 11. 2026 | Jefferies | Cíl 36 → 37 USD | web: [MarketScreener](https://www.marketscreener.com/news/jefferies-adjusts-pfizer-price-target-to-37-from-36-ce7851ded18ef220) |
| 27. 11. 2026 | MS (Quant, Ho) | Č. 11 v US kvantovém screenu 2027 (celkové skóre 0,94: Low PEG 0,96, R&D/MCap 0,96, ale EPS revize jen 0,37); rating MS EW. **Rozpor** s GS 13F (19. 11.: PFE mezi největšími podváženími fondů) a GS HFTM (20. 11.: v koši největších shortů) | log 2026-11 · MS 27. 11. (Quant Outlook 2027) |
| 20. 11. 2026 | GS (HFTM) | V koši 50 největších shortů v USD (short 4,1 mld. USD, 2 % floatu), YTD +18 % | log 2026-11 · GS 20. 11. (HFTM) |
| 20. 11. 2026 | Gavekal (L. Gave) | Nápad short biotech / long pharma: AI a Čína zlevňují vývoj, Big Pharma si ho bere zpět (nepřímo pozitivní) | log 2026-11 · Gavekal 20. 11. |
| 19. 11. 2026 | GS (13F) | PFE nově v koši největších podvážení fondů (−6 bp) | log 2026-11 · GS 19. 11. |
| 19. 11. 2026 | BCA (Berezin) | Healthcare 12M strong buy (nepřímo) | log 2026-11 · BCA 19. 11. (Berezin) |
| 16. 11. 2026 | MS (BluePaper) | PFE jako licenční partner čínských biotech (3SBio, Innovent); Big Pharma řeší patentový útes (115 mld. USD do 2035) licencemi z Číny | log 2026-11 · MS 16. 11. (BluePaper) |
| 19. 11. 2026 | Tracker | Licence in vivo CAR-T od Starna (18. 11.): 330 mil. USD předem, až 2,3 mld. v milnících, preklinika | state.json pending_mentions · briefs/alerts/2026-11-19.md |
| 19. 11. 2026 | GS | GOAL 2027: defenzivy Health Care jako vyvážení (nepřímo) | log 2026-11 · GS 19. 11. (GOAL) |
| 18. 11. 2026 | Hawkeye | PFE −1,4 % po licenci od Starna („až 2,6 mld. USD“ celkem) | log 2026-11 · Hawkeye 18. 11. |
| 18. 11. 2026 | GS | Top of Mind: vyvážit AI trade defenzivami (Health Care, Staples) | log 2026-11 · GS 18. 11. |
| 18. 11. 2026 | Tracker | Tilrekimig fáze 2 AD: EASI-75 61 % vs. 9,1 % (12. 11.). Blackstone až 1,5 mld. USD na berobenatide (11. 11.) | state.json pending_mentions · briefs/alerts/2026-11-18.md |
| 17. 11. 2026 | GS | US Equity Outlook 2027: diverzifikace přes Health Care (biopharma), pro PFE pozitivní | log 2026-11 · GS 17. 11. (US Equity Outlook) |
| 11. 11. 2026 | UBP | House View: Healthcare 3 → 2 (UW) kvůli valuaci | log 2026-11 · UBP 11. 11. |
| 11. 11. 2026 | BCA | US IG kredit: UW Pharmaceuticals (kreditní pohled) | log 2026-11 · BCA 11. 11. |
| 9. 11. 2026 | SG | Earnings Pulse: Pfizer zvýšil výhled tržeb i zisku, tržby mimo covid +7 %, farma je defenzivní zdroj upgradů | log 2026-11 · SG 9. 11. |
| 9. 11. 2026 | Gavekal | Noví zákonodárci se kloní k „Medicare for all“ (#us-drug-pricing) | log 2026-11 · Gavekal 9. 11. |

**Rozpor:** GS (17., 18. a 19. 11.) doporučuje US Health Care a biopharmu jako defenzivu a SG (9. 11.) vidí farmu jako zdroj upgradů. UBP (11. 11.) naopak Healthcare snižuje na UW kvůli valuaci a BCA (11. 11.) drží Pharmaceuticals v US IG kreditu UW. Jmenovité ratingy bank na PFE v logu chybí, konsenzus na webu je Hold. [Fakt]

## Deník změn

| Datum | Změna | Zdroj |
|---|---|---|
| 26. 12. 2026 | **Deep dive v1** (na povel Tomáše). Signál 🟡 Sledovat: držet, nepřikupovat (barva beze změny, zrušen dovětek „blíž k 🔴“). Scénáře 20,44 / 31,62 / 40,53 USD (25/55/20 %), vážený 30,60 USD = ~7,0 % p. a. vč. dividend vs. požadovaných 9–11 %; laťka pod ~24,8–25,8 USD, Buy pod ~20,4 USD. Nová teze: FCF ≈ dividenda (krytí ~1,0×), P/E klame. Rámec Tomáš 0,5–1 % (dnes 0,8 %), Michal nekupovat. Změněny: hlavička, Signál, Pozice, Teze, Scénáře, Potvrdí/Vyvrátí, KPI, Katalyzátory, Zdroje [Názor/Odhad] | [deep-dive-v1.md](deep-dive-v1.md), [Claude Doc](https://claude.ai/artifact/BgUnS9EGBTXU3ucENT5NaG), `valuation-v1.py` |
| 25. 12. 2026 | Close 23. 12. 26,45, 24. 12. **26,71 USD (+1,0 %)**. Partnerství s HitGen (induced proximity, milníky přes 250 mil. USD na program) = drobná licenční dohoda v rané fázi, tezi nemění. Signál beze změny [Fakt/Názor] | log 2026-12 · Hawkeye 23. 12., [GuruFocus](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally) |
| 18. 12. 2026 | Argus 17. 12.: Buy potvrzen, **cíl 40 → 34 USD** (další škrt po guidance 2027). Akcie +2,0 % na 26,02. Signál beze změny | [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-argus-has-lowered-expectations-for-pfizer-nyse-pfe-stock-price-2026-12-17/) |
| 17. 12. 2026 | Druhý den po výhledu další **−4,1 % na 25,50 USD** (za dva dny −8,8 %). GS, MS a BofA snížily cíle na 24 / 24 / 27 USD, ratingy beze změny [Fakt]. BofA čeká EPS 2028 2,19 USD, těsně pod naší hranicí 2,25; dividenda 1,72 USD by z toho vzala ~79 %, výnos dnes 6,7 %, P/E 2027 ~9,1× [Výpočet]. Jde o odhad brokera, ne nová firemní data → 🟡 (blíž k 🔴) beze změny, nepřikupovat [Názor] | [bullstory](https://bullstory.io/en/markets/us/movers/2026-12-16), [Investing.com – BofA](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-27-by-bofa-on-weak-fy27-outlook-93CH-5089457), briefs/alerts/2026-12-17.md |
| 16. 12. 2026 | **Výhled 2027 (15. 12.) pod konsenzem**, akcie **−4,9 % na 26,59 USD** (close 14. 12. 27,96) při trojnásobném objemu [Fakt]. Elrexfio: MagnetisMM-5 riziko progrese −44 % (HR 0,56), MM-32 −59 %, podání na FDA [Fakt]. Změněny Signál (🟡 beze změny), Guidance, Katalyzátory | [Quartr guidance](https://web.quartr.com/m/events/828765), [Quartr Elrexfio](https://web.quartr.com/m/events/838863), [Yahoo](https://finance.yahoo.com/markets/stocks/articles/stock-market-today-dec-15-225802932.html), briefs/alerts/2026-12-16.md |
| 11. 12. 2026 | HSBC upgrade Hold → Buy, cíl 30 → 35 USD (10. 12.) [Fakt]; akcie v řádném obchodu ~0 %, after-hours +3,9 % (~29,50) [Fakt]. Upside 21 % je pod naší laťkou Buy (+50 %) [Názor]. Signál 🟡 beze změny, rozhodne guidance 2027 (15. 12.). Alert 11. 12. | [Investing.com](https://www.investing.com/news/stock-market-news/hsbc-upgrades-astrazeneca-pfizer-gsk-and-novartis-to-buy-5079939), [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64050085/pfizer-stock-in-focus-after-analyst-upgrade-whats-happening), log 2026-12 · HSBC 10. 12. |
| 3. 12. 2026 | FDA přijala sNDA k rozšíření LITFULO (ritlecitinib) na nesegmentální vitiligo, PDUFA ve 2H 2027 (oznámeno 2. 12.) [Fakt]. Malá opce v imunologii, guidance 2027 kolem 15. 12. rozhoduje víc [Názor]. Signál beze změny | [Investing.com](https://www.investing.com/news/company-news/fda-accepts-pfizers-litfulo-application-for-vitiligo-treatment-93CH-5061142), [GSM](https://gsmglobalnews.com/article/d20261202-mail-pfizerlitfulo1.html) |
| 1. 12. 2026 | Jefferies cíl 36 → 37 USD; FDA formálně stáhla registraci Oxbryta (mimo trh od 9/2024, bez finančního dopadu). Signál beze změny | [MarketScreener](https://www.marketscreener.com/news/jefferies-adjusts-pfizer-price-target-to-37-from-36-ce7851ded18ef220), [Federal Register](https://www.federalregister.gov/documents/2026/11/30/2026-24166/global-blood-therapeutics-withdrawal-of-approval-of-new-drug-application-for-oxbryta-voxelotor) |
| 20. 11. 2026 | Onboarding (rychlý dossier) | Tracker |
| 20. 11. 2026 | Novinky od 18. 11.: close 19. 11. 27,57 USD (−1,73 %), od 4. 11. −10 %. Bez nových firemních zpráv po licenci od Starna (18. 11.) | [INDmoney](https://www.indmoney.com/us-stocks/pfizer-inc-share-price-pfe) |

## Zdroje

- Quartr: [firma](https://web.quartr.com/m/companies/4144) · [Q3 2026 event](https://web.quartr.com/m/events/723766) · [Q3 report](https://web.quartr.com/m/documents/3954615) · [Investor presentation 12. 11. (tilrekimig)](https://web.quartr.com/m/events/801974) · [Jefferies Healthcare 17. 11.](https://web.quartr.com/m/events/799301) · [Q4 2026 (2. 2. 2027)](https://web.quartr.com/m/events/791903)
- Research log: research/log/2026-11.md (Gavekal 9. 11., SG 9. 11., UBP 11. 11., BCA 11. 11., GS 17., 18. a 19. 11., Hawkeye 18. 11.), state.json pending_mentions, briefs/alerts/2026-11-18.md a 2026-11-19.md, research/themes.md (#us-drug-pricing, #glp1)
- Web: [INDmoney (close 19. 11.)](https://www.indmoney.com/us-stocks/pfizer-inc-share-price-pfe) · [StockAnalysis (konsenzus, P/E)](https://stockanalysis.com/stocks/pfe) · [StockAnalysis – historie](https://stockanalysis.com/stocks/pfe/history/) · [Motley Fool 19. 11. (dividenda, close 18. 11.)](https://www.fool.com/investing/2026/11/19/pfizer-will-pay-its-352nd-straight-quarterly-divid/)
- Deep dive v1 (26. 12. 2026): [companies/PFE/deep-dive-v1.md](deep-dive-v1.md) (krok 14 = úplný seznam zdrojů) · [Claude Doc](https://claude.ai/artifact/BgUnS9EGBTXU3ucENT5NaG) · `companies/PFE/valuation-v1.py` · [Quartr guidance 2027](https://web.quartr.com/m/events/828765) · [GuruFocus 24. 12.](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally) · [MarketBeat 15. 12.](https://www.marketbeat.com/instant-alerts/guidance-pfizer-nyse-pfe-issues-fy-2027-earnings-guidance-2026-12-15/)
