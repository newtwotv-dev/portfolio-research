# Vitesse Energy (VTS) – dossier

_Poslední aktualizace: 15. 12. 2026 · Tier: A · Skupina: Energie · Quartr: [Vitesse (id 14225)](https://web.quartr.com/m/companies/14225) · IR: [vitesse-energy.com](https://www.vitesse-energy.com)_
_Poslední deep dive: [v1 – 14. 12. 2026](deep-dive-v1.md) · [Claude Doc](https://claude.ai/artifact/9BuFddieGTfVpvEYRcSDBw)_

## Signál

**Aktuální:** 🔴 **Teze oslabena** + ⚡ **ke zvážení vystoupit nebo redukovat na polovinu** (deep dive v1). FCF po capexu kryje dividendu 1,75 USD trvale pod 100 % (2025 ~54 %, 9M 2026 ~68 %). Hedge zamyká ~57 % ropy 2027 za 68,42 USD a ~47 % 2028 za 71,63 USD. Break-even WTI pro krytí dividendy je ~89 USD (2027) a ~81 USD (2028). Dividenda se platí z revolveru a páka roste (base: 1,4× koncem 2028). Scénáře 7,20 / 14,04 / 19,39 USD (30/50/20), vážený 13,06 USD vč. dividend = ~1,4 % p. a. proti požadovaným 12–14 %. Laťka pod ~10,0–10,4 USD, Buy pod ~8,7 USD. Rámec pozice 0–1 % (dnes ~2,0 %). [Názor/Odhad, `deep-dive-v1.md`, `valuation-v1.py`] · _od 14. 12. 2026_
**Co by ho zvrátilo:** 🟢 guidance 2027 (1. 3. 2027) s FCF krytím dividendy při stripu a pákou ≤ 1,1×, nabídka na převzetí, WTI trvale nad ~85 USD, cena pod ~10 USD. 🔴 dál: škrt dividendy, páka ≥ 1,4–1,5×, snížení borrowing base, akvizice v akciích, produkce pod 16 MBoe/d.

| Datum | Signál | Důvod | Zdroj |
|---|---|---|---|
| 14. 12. 2026 | 🔴 Teze oslabena + ⚡ vystoupit/redukovat ke zvážení (deep dive v1) | Dividenda nekrytá FCF ani při WTI ~77, hedge pod break-even, páka roste; vážený výnos ~1,4 % p. a. vs. 12–14 % | [deep-dive-v1.md](deep-dive-v1.md) |
| 20. 11. 2026 | 🟡 Sledovat | Onboarding. Dividenda 1,75 USD drží, hedging do 2030, ale FCF Q3 pod dividendou, páka 1,3x a medvědí konsenzus bank na ropu 2027. Výchozí stav do deep dive | [Quartr Q3 2026](https://web.quartr.com/m/events/723851) |

## Pozice

| Účet | Vlastník | Počet | Prům. cena | Měna | Váha v portfoliu vlastníka |
|---|---|---|---|---|---|
| t212_tomas (Trading 212) | Tomáš | 9,427203 | 21,56 | USD | **2,2 %** (k 18. 11. 2026, `tools/portfolio.py`) |

Michal VTS nedrží.

Nerealizovaný P&L při 14,55 USD (close 19. 11.): Tomáš cca −32,5 % (v USD, bez kurzu a bez přijatých dividend). [Fakt, výpočet]

## Snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Oil & Gas E&P (GICS). Převážně non-operated upstream: menšinové pracovní podíly (průměr 3,5 % WI) ve vrtech jiných operátorů, hlavně Williston/Bakken, dál Powder River a DJ Basin [Fakt] | [Quartr](https://web.quartr.com/m/companies/14225), [Quartr Southwest IDEAS](https://web.quartr.com/m/sources/s231708245284150966790) |
| Země HQ, listingy | USA (Colorado), NYSE (VTS), ISIN US92852X1037. Samostatně od spin-offu v lednu 2023 [Fakt] | universe.yaml, [Quartr Q3](https://web.quartr.com/m/sources/s56409323532615342476916) |
| Market cap / EV | 613 mil. USD (Yahoo, 19. 11. 2026); Quartr uvádí 650 mil. USD ([Quartr](https://web.quartr.com/m/companies/14225)). 42,80 mil. akcií k 30. 9. [Fakt] ([Q3 release přes Finviz](https://finviz.com/news/413530/vitesse-energy-announces-third-quarter-2026-results)). EV cca 0,80 mld. USD (market cap + čistý dluh 189,8 mil.) [Odhad, výpočet] | [Yahoo](https://finance.yahoo.com/quote/VTS?p=VTS) |
| Cena, 52W low–high | **14,55 USD** (close 19. 11. 2026, −0,4 % d/d), 52W 14,40–22,91 USD [Fakt] | [Yahoo](https://finance.yahoo.com/quote/VTS?p=VTS), [FinancialContent](https://markets.financialcontent.com/wss/quote?Symbol=ny%3Avts) |
| Free float / insider ownership | insideři cca 12 % [Fakt] ([Quartr Southwest IDEAS](https://web.quartr.com/m/sources/s331801172513821447695)). Free float doplnit v deep dive | |
| Tržby (TTM) | 9M 2026: 241,4 mil. USD (Q1 67,4 / Q2 91,0 / Q3 83,0) [Fakt, výpočet]. FY 2025: 274,0 mil. USD [Fakt]. TTM doplnit v deep dive (Quartr nemá Q4 2025 samostatně) | [Quartr financials Q3](https://web.quartr.com/m/documents/3954882), [Q2](https://web.quartr.com/m/documents/3675808), [Q1](https://web.quartr.com/m/documents/3282931), [FY25](https://web.quartr.com/m/documents/2976720) |
| Gross / EBIT / FCF / net margin | Q3 2026: EBIT marže cca 20 % (16,3/83,0), upr. EBITDA marže cca 47 % (39,3/83,0), FCF marže cca 11 % (9,4/83,0) [Fakt, výpočet]. Čistá marže záporná (ztráta 36,4 mil. USD kvůli nerealizované ztrátě z derivátů 46,6 mil.) [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s66904960156), [Quartr Q3 – CFO](https://web.quartr.com/m/sources/s64862878260920084168614) |
| Net debt / EBITDA | 1,3x (čistý dluh 189,8 mil. USD, upr. EBITDA TTM 149,6 mil.), cíl pod 1x. Likvidita po navýšení revolveru na 290 mil. cca 100 mil. USD [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s60384337332), [Quartr](https://web.quartr.com/m/sources/s83847487390) |
| CEO | Jamie Benard (President a CEO), CFO Jimmy Henderson [Fakt] | [Quartr Q3 transcript](https://web.quartr.com/m/sources/s56409323532615342476916) |
| Konsenzus (rating, cílová cena) | Yahoo: 1Y cíl 21,50 USD (+48 % k 14,55) [Fakt] ([Yahoo](https://finance.yahoo.com/quote/VTS?p=VTS)). StockAnalysis (stav k 9. 3. 2026, starší): Buy, 2 analytici, cíl 26,50 USD [Fakt] ([StockAnalysis](https://stockanalysis.com/stocks/vts/ratings/)). Northland 9. 3. 2026 Market Perform, cíl 20 → 19 USD [Fakt] ([Pulse](https://www.pulse.bot/energy/news/northland-cuts-pt-on-vitesse-energy-inc-vts-to-19-from-20-heres-why-cdd55014-a8ea-40ab-9d3c-528a2f5f0d1a/)). Aktuální přehled ratingů doplnit v deep dive. Dividendový výnos 12,0 % (1,75 USD) [Fakt, výpočet]. EV/upr. EBITDA TTM cca 5,4x [Odhad, výpočet] | |
| Denní likvidita | průměr cca 0,50 mil. ks denně (3M) [Fakt] ([Yahoo](https://finance.yahoo.com/quote/VTS?p=VTS), [FinancialContent](https://markets.financialcontent.com/wss/quote?Symbol=ny%3Avts)), tedy cca 7 mil. USD denně [Odhad]. Vůči velikosti firmy průměrná [Odhad] | |

## Byznys v kostce

Vitesse kupuje menšinové pracovní podíly ve vrtech, které vrtají a provozují jiní (non-operated model). Má podíly v 8 700+ vrtech u 30+ operátorů, ve Willistonu 53 tis. akrů, v Powder River 6 tis. a v DJ Basin 2 tis. Firma má jen 33 zaměstnanců. [Fakt, [Quartr Southwest IDEAS](https://web.quartr.com/m/sources/s231708245284150966790), [Quartr Q3](https://web.quartr.com/m/sources/s76484200203)] Vydělává na prodeji ropy a plynu ze svého podílu. Produkce je ze 60 % ropa, ale ropa tvoří cca 90 % tržeb, takže firma je v podstatě sázka na WTI. [Fakt, [Quartr](https://web.quartr.com/m/sources/s330239609699164283399)] Akvizicí Luceru získala i vlastní operatorství (60 vrtů ve Willistonu, cca 18 % produkce). Plán vlastního vrtání má být jasný v Q1 2027. [Fakt, [Quartr Q3](https://web.quartr.com/m/sources/s76682195247604240318171)] Výhodou modelu jsou nízké režie, diverzifikace přes operátory a vlastní data z tisíců vrtů pro výběr projektů. Klasický moat ale chybí: jde o price takera s kapitálovou disciplínou a hedgingem, který chrání dividendu (priorita č. 1). [Fakt/Názor]

## Investiční teze

**Tomášova teze:** doplnit

**Pracovní teze / variant perception:** Trh oceňuje VTS na ~12% dividendový výnos a cca 5,4x EV/EBITDA, a implicitně tak čeká další škrt dividendy a pokles ropy (GS: WTI 70 USD koncem 2027, MS: Brent UW). Proti tomu: dividenda už byla v 2026 snížena z 2,50 na 1,75 USD, takže break-even WTI je nižší. Hedge book jistí cca 50 % ropy 2027 a přes 40 % 2028 a management ho dál prodlužuje. Akvizice za méně než 3x EBITDA s 85 % PDP zajištěnými do 2030 jsou akretivní. Pokud Q4 ukáže, že FCF po capexu dividendu pokryje, může se valuace vrátit ke konsenzuálním ~21 USD, což s dividendami dává za 2 roky zhruba +60 % celkového výnosu. To by splnilo laťku pro Buy, ale jen v příznivém scénáři ropy. Protiargument: produkce r/r klesá, LOE a capex rostou (guidance 80–90 mil. z 65–80), FCF Q3 nepokryl dividendu a akvizice se financují revolverem. Konsenzus bank na ropu 2027 je navíc spíš medvědí. [Názor]

**Scénáře** (z posledního deep dive):

| Scénář | Pravděpodobnost | Cílová cena | Klíčový předpoklad |
|---|---|---|---|
| Bear | 30 % | 7,20 USD | WTI 60/58, dividenda od 2028 1,00, čistý dluh 237 mil. (1,7×), 3,5× EBITDA 2029 |
| Base | 50 % | 14,04 USD | WTI 76/70 (GS cesta), dividenda držena na dluh, čistý dluh 226 mil. (1,4×), 4,5× EBITDA |
| Bull | 20 % | 19,39 USD | WTI 88/82, dividenda téměř krytá, čistý dluh 189 mil., 5,0× EBITDA |

Cíl k 12/2028 vč. vyplacených dividend. Vážený 13,06 USD (+3 % za 2 roky, ~1,4 % p. a.). Laťka 12–14 % p. a. pod ~10,0–10,4 USD, Buy pod ~8,7 USD. [Odhad, `valuation-v1.py`]

**Potvrdí:** Q4 2026 (1. 3. 2027) s FCF nad dividendou a pákou ≤1x, guidance 2027 „flat to modestly higher“ při podobném capexu, LOE zpět pod ~11 USD/Boe, další akretivní akvizice bez emise akcií. · **Vyvrátí:** další škrt dividendy, páka nad ~1,5x, produkce pod 16 MBOE/d, akvizice placené akciemi pod NAV, WTI trvale pod ~70 USD. [Názor]

## KPI ke sledování

| KPI | Poslední hodnota | Předchozí | Trend | Zdroj |
|---|---|---|---|---|
| Produkce (Boe/d), podíl ropy | 16 824 Boe/d (Q3), 60 % ropa. Guidance FY26 16 600–17 200 | 17 354 (Q2). Q3 r/r −7 %, ropa −14 % | ↓ [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s46010572090), [Finviz/EW](https://finviz.com/news/414957/vitesse-energy-matches-eps-consensus-as-dj-deal-lifts-guidance-but-leverage-free-cash-flow-and-hedges-complicate-the-quarter) |
| Realizovaná cena ropy (bez / s hedgem) | 82,56 / 68,33 USD/bbl (Q3), hedge −14,23 USD/bbl | – | hedge drží realizaci pod trhem [Fakt] | [Finviz/EW](https://finviz.com/news/414957/vitesse-energy-matches-eps-consensus-as-dj-deal-lifts-guidance-but-leverage-free-cash-flow-and-hedges-complicate-the-quarter), [Quartr](https://web.quartr.com/m/sources/s62806469595) |
| FCF vs. dividenda | FCF 9,4 mil. USD vs. dividenda cca 18,7 mil. za kvartál | FCF 16,3 (Q2), 12,0 (Q1) | ↓ [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s64862878260920084168614), [Finviz/EW](https://finviz.com/news/414957/vitesse-energy-matches-eps-consensus-as-dj-deal-lifts-guidance-but-leverage-free-cash-flow-and-hedges-complicate-the-quarter) |
| Čistý dluh / upr. EBITDA TTM | 1,3x (cíl <1x) | – | ↑ (horší, kvůli DJ akvizici) [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s63815673629908215975955) |
| Hedging ropy | ~70 % zbytku 2026, >50 % 2027, >40 % 2028, ~25 % 2029; swapy ~68 USD/bbl | 64 % zbytku 2026 (k Q3) | prodlužuje se [Fakt] | [Quartr Southwest IDEAS](https://web.quartr.com/m/sources/s345437422692316652118), [Quartr Q3](https://web.quartr.com/m/sources/s73609479394799528383830) |
| LOE / Boe | 12,42 USD (Q3, +12 %) | management čeká návrat na předchozí úroveň | ↑ (přechodně) [Fakt] | [Finviz/EW](https://finviz.com/news/414957/vitesse-energy-matches-eps-consensus-as-dj-deal-lifts-guidance-but-leverage-free-cash-flow-and-hedges-complicate-the-quarter), [Quartr](https://web.quartr.com/m/sources/s49450782387152661021876) |

## Poslední výsledky

**Q3 2026 (zveřejněno 2. 11. 2026, call 3. 11.):** tržby 83,0 mil. USD (+23 % r/r), EBIT 16,3 mil. (vs. 0,1 mil. v Q3 25), upr. EBITDA 39,3 mil., upr. čistý zisk 2,5 mil. GAAP ztráta 36,4 mil. USD je celá z nerealizované ztráty na derivátech (46,6 mil.). [Fakt, [Quartr Q3](https://web.quartr.com/m/events/723851)] Proti konsenzu: tržby 82,95 vs. 85,1 mil. USD (−2,5 %), upr. EPS 0,01 USD v souladu. [Fakt, [Finviz/Earnings Whispers](https://finviz.com/news/414957/vitesse-energy-matches-eps-consensus-as-dj-deal-lifts-guidance-but-leverage-free-cash-flow-and-hedges-complicate-the-quarter)] Před výsledky stála akcie na 17,24 USD, dnes 14,55 (−16 %), pomohl tomu i pokles ropy v listopadu. [Fakt, tamtéž; Yahoo] Přechodné: mechanické poruchy na operovaných vrtech v červenci a srpnu a drahé 24hodinové workovery zvedly LOE. [Fakt, [Quartr](https://web.quartr.com/m/sources/s49450782387152661021876)] Strukturální: produkce ropy r/r klesá a na udržení produkce je potřeba vyšší capex. DJ akvizice (25,9 mil. USD, uzavřena v září, v Q3 jen 1 měsíc) a zrychlení vrtů v Q4 mají trend otočit. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s285025580795943359765)]

## Guidance a management

- FY 2026: produkce 16 600–17 200 Boe/d (dřív 16 300–17 200), 60–62 % ropa, D&C capex 80–90 mil. USD (dřív 65–80), bez akvizic. [Fakt, [Quartr](https://web.quartr.com/m/sources/s81403753046), [Q3 release](https://finviz.com/news/413530/vitesse-energy-announces-third-quarter-2026-results)]
- 2027 předběžně: produkce plochá až mírně vyšší, capex podobný jako 2026, pokud vydrží strip. [Fakt, [Quartr](https://web.quartr.com/m/sources/s86590997312719792131868), [Quartr](https://web.quartr.com/m/sources/s86485439574653204356843)]
- Páka: s plným kvartálem DJ a zrychlenými vrty forwardově zpět na 1x a dál dolů. Revolver navýšen na 290 mil. USD. [Fakt, [Quartr](https://web.quartr.com/m/sources/s63815673629908215975955)]
- Alokace kapitálu: 1. dividenda, 2. organický capex, 3. akvizice (development, pak PDP), 4. splácení dluhu. Buyback 60 mil. USD (59,8 mil. volných), zatím nevyužívá. [Fakt, [Quartr](https://web.quartr.com/m/sources/s73899154983), [Quartr](https://web.quartr.com/m/sources/s69410417363)]
- Tón (Q3 call a Southwest IDEAS 18. 11.): sebevědomý ohledně dividendy, hedging řídí podle ceny, při které distribuovatelný cash flow pokryje dividendu. Vidí silný pipeline akvizic od PE fondů a uvádí, že má podíl zhruba v polovině rigů ve Willistonu. Otázce krytí dividendy z FCF v Q3 se na callu přímo nevěnoval, CFO jen vysvětloval páku. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s70743344249294323330755), [Quartr Southwest IDEAS](https://web.quartr.com/m/events/789981)]

## Katalyzátory

| Datum | Událost | Proč na tom záleží |
|---|---|---|
| 8.–9. 12. 2026 | FOMC (Waller žádá +50 bp nebo rychlejší utahování) | #us-rates: vysoký dividendový výnos soutěží s 10Y UST ~5 % |
| 15. 12. 2026 | Record/ex-date dividendy 0,4375 USD (výplata 31. 12.) | 17. kvartální dividenda v řadě, potvrzení 1,75 USD p.a. ([Q3 release](https://finviz.com/news/413530/vitesse-energy-announces-third-quarter-2026-results), [Yahoo](https://finance.yahoo.com/quote/VTS?p=VTS)) |
| Q1 2027 | Rozhodnutí o vlastním (operovaném) vrtání na akreáži Lucero | nová páka růstu vs. vyšší kapitálová náročnost ([Quartr](https://web.quartr.com/m/sources/s76682195247604240318171)) |
| 1. 3. 2027 (po zavření US trhu) | [Výsledky Q4 2026](https://web.quartr.com/m/events/772987) + guidance 2027 | plný kvartál DJ, FCF vs. dividenda, páka, capex 2027 |
| průběžně | Ropa: Írán/Hormuz, mírová jednání, OPEC+ | GS WTI 4Q26 91 → konec 2027 70 USD, SG drží prémii déle, BCA tail risk 150 USD |

## Rizika

1. **Cena ropy:** cca 90 % tržeb je z ropy. Banky čekají normalizaci v 2027 (GS WTI 70 USD koncem 2027, MS Brent UW, BCA a Alpine normalizace energie do 1H27). Hedging kryje jen cca 50 % ropy na 2027 a méně dál. [Fakt, research log]
2. **Krytí dividendy:** FCF Q3 9,4 mil. USD vs. dividenda cca 18,7 mil. za kvartál. Dividenda už byla v 2026 jednou snížena (2,50 → 1,75 USD). [Fakt, [Quartr Southwest IDEAS](https://web.quartr.com/m/sources/s277006465794689168077)]
3. **Páka a akvizice:** 1,3x nad cílem, akvizice financované revolverem, nižší likvidita (85,2 mil. k 30. 9. vs. 130 mil. v Q1). [Fakt, [Finviz/EW](https://finviz.com/news/414957/vitesse-energy-matches-eps-consensus-as-dj-deal-lifts-guidance-but-leverage-free-cash-flow-and-hedges-complicate-the-quarter)]
4. **Závislost na operátorech:** tempo vrtání a náklady neřídí. Tři operátoři dělají 46 % tržeb z ropy a plynu. Produkce ropy r/r −14 %. [Fakt, [Quartr](https://web.quartr.com/m/sources/s67015826359)]
5. **Infrastruktura a regulace:** spory kolem Dakota Access Pipeline, regionální diferenciály v Bakkenu, demokratický Kongres od 1/2027 (tlak na fosilní producenty, ING 4. 11.). [Fakt, [Quartr](https://web.quartr.com/m/sources/s84060568519)]
6. **Sazby a měna:** dividendový titul citlivý na 10Y UST (~5 %), pozice v USD, Tomáš počítá v CZK. [Fakt]

## Broker views a zmínky

VTS jmenovitě v research logu nefiguruje. Níže jen makro kontext ropy a plynu a zmínky z Trackeru.

| Datum | Instituce | Co říká | Odkaz do logu |
|---|---|---|---|
| 14. 12. 2026 | Gavekal (Holland) | Brent podlaha 70 USD, průměr cca 80 USD v 1H27 (válečná prémie, obnova zásob) [Názor autora]. WTI by tak zůstala pod break-even dividendy ~89 USD (2027) [Názor] | log 2026-12 · Gavekal 14. 12. (After Oil's Fall) |
| 14. 12. 2026 | Gerdes Energy Research | **Neutral → Buy, cíl 16 USD** (+25 %). Konsenzus MarketBeat Buy, cíl 18,25 USD [Fakt]. **Rozpor** s naším deep dive (vážený 13,06 USD vč. dividend, base 14,04) | web: [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-vitesse-energy-nyse-vts-stock-rating-upgraded-by-gerdes-energy-research-2026-12-14/) |
| 11. 12. 2026 | GS / MS (sales) / TD / Hawkeye | GS Oil Analyst: frachty cca 15 USD/bbl drží širší Brent–WTI (horší relativní realizace WTI); GS ToM: Brent 1Q27 96 beze změny, NYMEX plyn 3,97 → 2,95 v 1Q27. MS McDermott: US Energy Majors & E&Ps → In-Line (šok nabídky odeznívá) vs. TD Parham: ropa před plynem v 2027, soukromé firmy +94 ropných souprav. WTI 11. 12. −6,05 % na 76,95, za týden −7,5 % [Fakt / Názor autora] | log 2026-12 · GS 11. 12. (Oil Analyst, ToM), MS (sales) 11. 12., TD (sales) 11. 12., Hawkeye 11. 12. |
| 11. 12. 2026 | Gavekal (Holland) / GS (Europe Kickstart) | Gavekal: OPEC nemusí 2027 přežít jako významná síla (SAE venku, Irák chce vyšší kvótu) → víc nabídky a dlouhodobě nižší ceny. GS: valuace evropských majors implikují dlouhodobý Brent 76 USD (konsenzus 81–83). Pro VTS negativní [Názor] | log 2026-12 · Gavekal 11. 12., GS 11. 12. |
| 19. 11. 2026 | Tracker | Southwest IDEAS 18. 11.: produkce ~17 MBOE/d, dividenda 1,75 USD, capex 80–90 mil., hedging ropy ~70 % 2026, >50 % 2027, >40 % 2028 | state.json → pending_mentions · [Quartr](https://web.quartr.com/m/events/789981) |
| 19. 11. 2026 | GS | GOAL 2027: Brent ⌀ 2027 88 USD (12M cíl 80), komodity N, normalizace energie (nepřímo VTS) | log 2026-11 · GS 19. 11. |
| 18. 11. 2026 | Hawkeye | WTI −4,8 % na 81,89 USD po nečekaném růstu US zásob, energie nejslabší sektor | log 2026-11 · Hawkeye 18. 11. |
| 16. 11. 2026 | MS | Oil Manual: fyzický trh změkl, cenu drží geopolitická nejistota (mírně negativní pro VTS) | log 2026-11 · MS 16. 11. |
| 16. 11. 2026 | Alpine | Plateau břidlic, nejnižší zásoba DUC od 2013. Deeskalace může spustit výraznou korekci ropy. Henry Hub podporují LNG a AI | log 2026-11 · Alpine 16. 11. |
| 15. 11. 2026 | GS | Oil 2027: WTI ⌀ 2027 78 USD, konec 2027 70. Producentům doporučuje zajištění (puty/collary) | log 2026-11 · GS 15. 11. |
| 15. 11. 2026 | MS | 2027 Outlook: Brent → UW, 75 USD ve 4Q27 | log 2026-11 · MS 15. 11. |
| 13. 11. 2026 | SG | Brent 1Q27 101, 4Q27 80 USD, geopolitickou prémii drží výš a déle než GS | log 2026-11 · SG 13. 11. |
| 13. 11. 2026 | GS | Europe/EM strategie: Energy ↓ UW | log 2026-11 · GS 13. 11. |
| 11. 11. 2026 | UBP | Ropa a energie 3 → 4 (OW), Brent 90–120 USD | log 2026-11 · UBP 11. 11. |
| 9. 11. 2026 | JPM | Energy UW | log 2026-11 · JPM 9. 11. |
| 8. 11. 2026 | MS | Global Thematics: doporučuje plynové tituly (#natgas) | log 2026-11 · MS 8. 11. |
| 6. 11. 2026 | GS | E&P levné i na mid-cycle 73/68 USD Brent/WTI: FCF yield ~14 % (2027/28) | log 2026-11 · GS 6. 11. |
| 2. 11. 2026 | BCA | Vrchol Brentu 120–130 USD během úderů na Írán, P(≥150 USD) 30 % | log 2026-11 · BCA 2. 11. |

**Rozpor:** UBP (OW energie, Brent 90–120) a BCA (tail risk 150 USD) jsou býčí. MS (Brent UW, 75 USD), JPM a GS strategie (Energy UW) jsou medvědí. GS komodity jsou uprostřed (WTI 70 koncem 2027) a GS equity zároveň vidí E&P levné i na mid-cycle cenách. Pro VTS to znamená, že krátkodobě drží cenu geopolitika, kdežto střednědobý konsenzus mluví o poklesu. Proto záleží na tom, jak daleko sahá hedging. [Fakt/Názor]

## Deník změn

| Datum | Změna | Zdroj |
|---|---|---|
| 1. 1. 2027 | Ropa 31. 12. prudce nahoru po zprávě NYT, že Trump zvažuje nové údery na Írán: **WTI +5,9 % na 80,87 USD**, Brent +7,1 % na 90,33 (30. 12. ještě WTI 77,43). Pořád pod spouštěčem zvratu „WTI trvale nad ~85 USD“ a pod break-even krytí dividendy (~89 USD pro 2027); ~57 % produkce 2027 zajištěno za 68,42 USD, takže přínos je omezený. Close VTS 31. 12. nedohledán. 🔴 + ⚡ beze změny [Fakt/Názor] | [StockTitan 31. 12.](https://www.stocktitan.net/articles/stock-market-today-live-december-31-2026), [WPTF/AP 31. 12.](https://www.wptf.com/2026/12/31/20344/) |
| 15. 12. 2026 | Gerdes upgrade na Buy (cíl 16 USD, důvod nedohledán), akcie 14. 12. vnitrodenně 12,85 USD (+1,2 %) [Fakt]. Cíl leží mezi base (14,04) a bull (19,39), krytí dividendy z FCF neřeší → 🔴 + ⚡ vystoupit/redukovat beze změny [Názor] | briefs/alerts/2026-12-15.md, [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-vitesse-energy-nyse-vts-stock-rating-upgraded-by-gerdes-energy-research-2026-12-14/) |
| 14. 12. 2026 | **Deep dive v1** (na povel z chatu): 🔴 + ⚡ vystoupit/redukovat ke zvážení; scénáře 7,20/14,04/19,39 USD (30/50/20), vážený 13,06 USD ~1,4 % p. a.; break-even WTI pro dividendu ~89 (2027) / ~81 (2028); close 11. 12. **12,70 USD (−7,2 %, nové 52W minimum)**, prices.json opraven z 13,69; insideři za 12M čistě prodávají (9,4 vs. 2,0 mil. USD); do refresh_queue (2. 3. 2027) | [deep-dive-v1.md](deep-dive-v1.md), [IR](https://ir.vitesse-vts.com/stock-data/quote), [Massive](https://massive.com/quote/vts) |
| 20. 11. 2026 | Onboarding (rychlý dossier) | Deep dive – onboarding |
| 20. 11. 2026 | Novinky od 18. 11.: bez firemních zpráv. Close 19. 11. 14,55 USD (−0,4 %), 18. 11. 14,61 USD. Těsně nad 52W minimem 14,40 | [Yahoo](https://finance.yahoo.com/quote/VTS?p=VTS) |
| 30. 11. 2026 | OPEC+ 29. 11.: kvóty na 2027 nestanovil (rozhodnutí do 6. 6. 2027), dobrovolné škrty 7 zemí podle neověřených zpráv beze změny; ropa v pondělí v Asii jen mírně (WTI ~83 USD, listopad ~−20 %). Nejistota nabídky 2027 trvá, signál beze změny | [digg/OPEC](https://digg.com/world-business/lh71mxdw), [tradersagency](https://tradersagency.com/blog/opec-defers-2027-oil-quota-decision-to-june-after-reports-signaled-unchanged-targets), [Business Recorder](https://www.brecorder.com/news/40451259/oil-heads-for-first-monthly-loss-in-five-on-middle-east-exports) |

## Zdroje

- Quartr: [firma](https://web.quartr.com/m/companies/14225) · [Q3 2026 event](https://web.quartr.com/m/events/723851) · [10-Q Q3](https://web.quartr.com/m/documents/3954882) · [Q3 earnings release](https://web.quartr.com/m/documents/3954883) · [Q3 slides](https://web.quartr.com/m/documents/4265496) · [Southwest IDEAS 18. 11.](https://web.quartr.com/m/events/789981) · [Q4 2026 (1. 3. 2027)](https://web.quartr.com/m/events/772987)
- Research log: research/log/2026-11.md (BCA 2. 11., GS 6. 11., MS 8. 11., JPM 9. 11., UBP 11. 11., SG a GS 13. 11., GS a MS 15. 11., MS a Alpine 16. 11., Hawkeye 18. 11., GS 19. 11.), research/themes.md (#oil/#natgas), state.json → pending_mentions
- Web: [Yahoo (close 19. 11., cíl, ex-div)](https://finance.yahoo.com/quote/VTS?p=VTS) · [FinancialContent (close 17. 11., 52W)](https://markets.financialcontent.com/wss/quote?Symbol=ny%3Avts) · [Finviz/Earnings Whispers – Q3 vs. konsenzus](https://finviz.com/news/414957/vitesse-energy-matches-eps-consensus-as-dj-deal-lifts-guidance-but-leverage-free-cash-flow-and-hedges-complicate-the-quarter) · [Finviz – Q3 release](https://finviz.com/news/413530/vitesse-energy-announces-third-quarter-2026-results) · [StockAnalysis – ratingy (stav 3/2026)](https://stockanalysis.com/stocks/vts/ratings/) · [Pulse – Northland 9. 3. 2026](https://www.pulse.bot/energy/news/northland-cuts-pt-on-vitesse-energy-inc-vts-to-19-from-20-heres-why-cdd55014-a8ea-40ab-9d3c-528a2f5f0d1a/)
