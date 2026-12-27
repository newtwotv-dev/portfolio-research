# Inter & Co (INTR) – dossier

_Poslední aktualizace: 27. 12. 2026 · Tier: A · Skupina: Fintech · Quartr: [14505](https://web.quartr.com/m/companies/14505) · IR: [investors.inter.co](https://investors.inter.co/en/)_
_Poslední deep dive: [v1 – 27. 12. 2026](deep-dive-v1.md) · [Claude Doc](https://claude.ai/artifact/RnFpay1ND1HRvYF5fPrtC4) · výpočty [valuation-v1.py](valuation-v1.py) · refresh po Q4 (trigger 26. 2. 2027)_

## Signál

**Aktuální:** ⚡ **Ke zvážení: přikoupit malou částí** z 0,4 % k ~1 % (strop 1,5 %) Tomášova portfolia, ve dvou krocích: polovinu pod hranicí Buy 4,39 USD, druhou po Q4 (25. 2. 2027), pokud ukáže ROE ≥ 16,5 % a cost of risk ≤ 6,0 %. Důvod: za 4,07 USD (0,92× knihy, ~6× zisku 2026E) trh oceňuje trvalé ROE ~16–17 %, tedy žádné další zlepšení. Vážený výnos scénářů ~27 % p. a. je nad požadovanými 16–20 % a cena je 7 % pod hranicí Buy. Conviction nízká až střední, výsledek je citlivý na exit P/B a BRL. U Michala nekupovat. [Názor/Odhad, [deep-dive-v1](deep-dive-v1.md), `valuation-v1.py`] · _od 27. 12. 2026_
**Co by ho zvrátilo:** 🟡 (držet bez přikupování): cena nad 4,90 USD bez nových dat, nebo smíšený Q4 (ROE 15–16,5 %, cost of risk 6,0–6,5 %). 🟢: Q4 a Q1 splní body Potvrdí (pak pravděpodobnosti 25/50/25, vážený cíl ~7,0 USD). 🔴: ROE < 15 % ve dvou kvartálech, cost of risk > 6,5 %, NPL 90+ > 5,8 %, opuštění Rule of 50, USD/BRL trvale > 6,2 nebo emise akcií pod knihou. Definitivně by tezi rozbilo ROE FY27 < 15 % spolu s cost of risk > 6,5 %.

| Datum | Signál | Důvod | Zdroj |
|---|---|---|---|
| 27. 12. 2026 | ⚡ Ke zvážení: přikoupit (k ~1 %, max 1,5 %) | Deep dive v1: scénáře 2,95 / 6,89 / 11,31 USD (30/50/20 %), vážený cíl 6,59 USD (~27 % p. a. vs. požadovaných 16–20 %), hranice Buy 4,39 USD, cena 4,07 USD. Trh oceňuje stagnaci ROE, base počítá ROE 2029 jen 20 % (plán 28 %) | [deep-dive-v1](deep-dive-v1.md), [Claude Doc](https://claude.ai/artifact/RnFpay1ND1HRvYF5fPrtC4) |
| 18. 11. 2026 | 🟡 Sledovat | Založení dossieru (onboarding); solidní 3Q26, ale makro Brazílie a kvalita aktiv, čeká na deep dive | [Quartr Q3 2026](https://web.quartr.com/m/events/713120) |

## Pozice

| Účet | Vlastník | Počet | Prům. cena | Měna | Váha v portfoliu vlastníka |
|---|---|---|---|---|---|
| Trading 212 (t212_tomas) | Tomáš | 6,26802189 | 5,65 | USD | 0,4 % (tools/portfolio.py, ceny k 24. 12. 2026; P&L −28,0 %) |
| – | Michal | – | – | – | 0 % |

## Snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Diversified Banks (GICS); digitální banka / super app, Brazílie [Fakt] | [Quartr](https://web.quartr.com/m/companies/14505) |
| Země HQ, listingy | Provoz v Brazílii (Banco Inter), holding Inter & Co; Nasdaq (INTR); BDR program v Brazílii se mění [Fakt] | [Quartr](https://web.quartr.com/m/companies/14505), [IR – BDR](https://investors.inter.co/en/bdr/) |
| Market cap / EV | ~1,83 mld. USD [Fakt] ([Quartr](https://web.quartr.com/m/companies/14505)); ~1,75 mld. USD k 18. 11. 2026 [Fakt] ([Gotrade](https://www.heygotrade.com/en/us-stock/intr/)); 441,5 mil. akcií [Fakt] ([Fintel](https://fintel.io/s/us/intr)). EV u banky nedává smysl. P/B ~0,9x (vlastní kapitál 11,2 mld. BRL při USD/BRL 5,64 ≈ 2,0 mld. USD) [Odhad] | [Quartr Q3](https://web.quartr.com/m/events/713120), USD/BRL: GS, 13. 11. 2026 |
| Cena, 52W low–high (k 27. 12.) | **4,07 USD** (close 24. 12., `state/prices.json`), 52W 3,58–10,36 USD, SMA50 4,60, SMA200 5,91; P/B 0,92×, P/TBV 1,14×, P/E 2026E 6,0× [Fakt/Odhad] ([MarketBeat 23. 12.](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/), `valuation-v1.py`) | |
| Cena, 52W low–high (onboarding) | 3,92 USD (−1,01 % d/d, poslední close, s největší pravděpodobností 17. 11. 2026) [Fakt] ([base.report](https://base.report/ticker/INTR)); close 16. 11. 2026 3,96 USD (−4,58 %); 52W 3,75–10,36 USD [Fakt] ([Gotrade](https://www.heygotrade.com/en/us-stock/intr/)) | |
| Free float / insider ownership | Rodina Menin (Costellis, R. Menin) 26,2 % kapitálu / 78 % hlasů (třída B = 10 hlasů), SBLA Holdings 13,7 %, Hottaire (J. F. Diniz) 3,7 %, free float ~56 % [Fakt] | [Quartr 20-F s. 107](https://web.quartr.com/m/sources/s65463241953) |
| Tržby (TTM) | 3Q26 čisté výnosy 2,718 mld. BRL (+25,7 % r/r), run-rate ~10,9 mld. BRL čistých výnosů ročně [Fakt] | [Quartr Q3](https://web.quartr.com/m/events/713120), [transcript](https://web.quartr.com/m/sources/s60095764246406030291507) |
| Gross / EBIT / FCF / net margin | u banky místo marží: ROE 15,8 %, efficiency ratio 41,9 %, NIM 10,0 % (IEP), čistý zisk 3Q26 425 mil. BRL [Fakt] | [Quartr Q3](https://web.quartr.com/m/events/713120) |
| Net debt / EBITDA | n/a (banka). Kapitál: Basel 15,6 %, Tier 1 13,4 %, CET1 Banco Inter 12,2 %, přebytečný kapitál v holdingu 2,1–2,6 mld. BRL [Fakt] | [Quartr Q3](https://web.quartr.com/m/events/713120), [transcript](https://web.quartr.com/m/sources/s49950879940532290920550) |
| CEO | João Vitor Menin (CEO), Santiago Stel (CFO); nově Alexandre Riccio (COO), Francisco Santos (Chief Growth Officer) [Fakt] | [Quartr Q3](https://web.quartr.com/m/events/713120) |
| Konsenzus (k 23. 12. 2026) | Moderate Buy (3 Buy, 1 Hold), průměrný cíl **7,15 USD** [Fakt] ([MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/)) | |
| Konsenzus (onboarding) | Buy (11 analytiků), cíl 9,16 USD (k 30. 10. 2026) [Fakt] ([StockAnalysis](https://stockanalysis.com/stocks/intr/)); průměr 8,59 USD, rozpětí 4,54–12,18 USD (k 2. 11. 2026) [Fakt] ([Fintel](https://fintel.io/s/us/intr)). P/E TTM 6,1x, fwd 4,9x (při 4,01 USD, 30. 10. 2026) [Fakt] ([StockAnalysis](https://stockanalysis.com/stocks/intr/)) | |
| Denní likvidita | průměrný objem ~14,8 mil. ks (~58 mil. USD/den) [Fakt] ([Gotrade](https://www.heygotrade.com/en/us-stock/intr/)); vůči velikosti firmy nadprůměrná [Odhad] | |
| Dividenda | 0,113 USD, ex-date 20. 2. 2026 [Fakt] | [Yahoo Finance](https://finance.yahoo.com/quote/INTR/history/) |

## Byznys v kostce

Inter je brazilská digitální banka se super appkou: běžné účty, Pix a karty, úvěry (hypotéky a home equity, payroll půjčky, SMB, kreditky), investice, pojištění, marketplace Intershop a globální účet v USA. Zhruba 78 % výnosů tvoří čistý úrokový výnos, zbytek poplatky [Fakt, [transcript](https://web.quartr.com/m/sources/s60095764246406030291507)]. Má 46,8 mil. klientů, z toho 27,1 mil. aktivních, a úvěrové portfolio 58,1 mld. BRL roste ~3× rychleji než brazilský trh [Fakt, [Quartr](https://web.quartr.com/m/events/713120)]. Výhodou jsou levné vklady (cost of funding ~70 % CDI), nízké náklady na obsluhu (85 % kontaktů řeší AI) a vysoký podíl zajištěných úvěrů. Na rozdíl od Nu jde o regulovanou banku s plnou licencí a silnějším segmentem hypoték, ale s nižší ziskovostí. [Názor]

## Investiční teze

**Tomášova teze:** (doplnit)

**Pracovní teze / variant perception (deep dive v1, 27. 12. 2026):** Za 4,07 USD trh platí 0,92× knihy a ~6× zisku 2026E, což podle Gordonova modelu odpovídá trvalému ROE ~16–17 %, tedy tomu, že se ziskovost od dneška už nezlepší. Ziskovost ale má mechanické páky nezávislé na makru: nové úvěry se dělají s mezním ROE ~19–22 % (kniha jako celek ~12 %), páka 9,6× → ~11× a treasury. Holding má 2,1–2,6 mld. BRL přebytečného kapitálu (~21–26 % market capu). Base počítá jen s ROE 17 / 18,5 / 20 % (2027–29), o 8 p. b. pod plánem Rule of 50 (28 % v 2029), a i tak vychází +69 % za 2 roky. Proti: plán zaostává (Rule of 50 ve 3Q26 41,5 % vs. ~50 %), management už jednou posunul cíl (60-30-30), Selic 13,75 % bez signálu ke snižování, governance (78 % hlasů rodiny Menin, úvěry spřízněným firmám) a překryv s NU. [Názor/Odhad, [deep-dive-v1](deep-dive-v1.md)]

_Původní pracovní teze (onboarding 18. 11. 2026):_ Po výprodeji kvůli Lulovu vítězství trh oceňuje Inter na ~0,9x book a ~5x forward P/E, tedy jako by se ROE zastavilo kolem 15 % a Brazílie čekala úvěrovou krizi. Firma přitom má 14 kvartálů růstu zisku po sobě, efficiency ratio kleslo z 62 % na 42 % za 3,5 roku a management slibuje další operační páku v roce 2027. Pokud ROE dojde k ~20 % a valuace se vrátí k ~1,3–1,5x book, je potenciál +50 až +100 % za 1–3 roky. Proti tomu stojí Selic dlouho vysoko (GS čeká pomalejší uvolňování), NPL na výšinách a politické riziko. [Názor]

**Scénáře** (deep dive v1, 27. 12. 2026; cíl k 12/2028 = BVPS 12/2028 × exit P/B ÷ USD/BRL + dividendy; požadovaný výnos 16–20 % p. a.):

| Scénář | Pravděpodobnost | Cílová cena | Klíčový předpoklad |
|---|---|---|---|
| Bear | 30 % | **2,95 USD** (−28 %) | ROE 13,5 / 12,5 / 12,5 %, cost of risk > 7 %, Selic 13,75 % celý 2027, USD/BRL 6,40, exit 0,55× knihy |
| Base | 50 % | **6,89 USD** (+69 %) | ROE 17 / 18,5 / 20 %, úvěry +20–25 %, cost of risk ~6 %, Selic dolů od 2H27, USD/BRL 5,80, exit 1,1× knihy (~5× fwd P/E) |
| Bull | 20 % | **11,31 USD** (+178 %) | ROE 18,5 / 21,5 / 24,5 % (Rule of 50 zhruba plněn), USD/BRL 5,25, exit 1,6× knihy |
| **Vážený** | | **6,59 USD** (+62 %, ~27 % p. a.) | hranice Buy 4,39 USD · laťka 16 / 18 / 20 % = 4,90 / 4,73 / 4,58 USD · rámec pozice Tomáš 0,5–1,5 %, Michal 0 % |

**Potvrdí:** Q4 2026 (25. 2.): ROE ≥ 16,5 %, cost of risk ≤ 6,0 %, NPL 90+ (rozšířené) ≤ 5,3 % a NPL 15–90 ≤ 4,3 %, úvěry ≥ +20 % r/r, efficiency ≤ 41,5 % · ROE ≥ 17,5 % v 1H27 a ≥ 18 % za FY27 · Rule of 50 za FY26 ≥ 45 % a potvrzený cíl ROE 2029 26–30 % · snížení Selic do 6/2027, USD/BRL ≤ 5,6 · dividenda ≥ 0,11 USD nebo buyback, CET1 ≥ 11,5 % bez emise akcií.

**Vyvrátí:** ROE < 15 % ve dvou kvartálech nebo ROE FY27 < 16 % · cost of risk > 6,5 % nebo NPL 90+ > 5,8 % · růst úvěrů < 18 % nebo snížení či opuštění cíle Rule of 50 · USD/BRL trvale > 6,2, Selic nahoru · emise akcií pod knihou, nové významné transakce se spřízněnými stranami.

## KPI ke sledování

| KPI | Poslední hodnota | Předchozí | Trend | Zdroj |
|---|---|---|---|---|
| Rule of 50 (růst čistých výnosů + ROE) | 41,5 % (3Q26: 25,7 + 15,8) | 48,0 % (2Q26) | ↓, cíl ~50 % každý rok do 2029 | [Quartr 2Q26 slide](https://web.quartr.com/m/sources/s69303938839), výpočet |
| ROE (anualizované) | 15,8 % (3Q26) | 14,2 % (3Q25, +160 bp r/r); 16,3 % (2Q26, s jednorázovým IPCA efektem) | ↑ r/r, ↓ q/q | [Quartr Q3](https://web.quartr.com/m/events/713120) |
| NIM 2.0 (IEP) / risk-adjusted NIM | 10,0 % / 5,7 % | 9,3 % / 5,6 % (3Q25) | ↑ | [Quartr Q3](https://web.quartr.com/m/events/713120) |
| NPL 90+ / early NPL 15–90 | 5,3 % / 4,2 % | early NPL 4,5 % (2Q26) | 90+ vysoko, early ↓ | [Quartr Q3](https://web.quartr.com/m/events/713120) |
| Cost of risk (all-in) | 5,9 % | 5,9 % (2Q26) | → | [Quartr Q3](https://web.quartr.com/m/events/713120) |
| Efficiency ratio | 41,9 % | 45,2 % (3Q25) | ↓ (lepší) | [Quartr Q3](https://web.quartr.com/m/events/713120) |
| Aktivní klienti / net ARPAC | 27,1 mil. / 35,6 BRL | ARPAC +7 % r/r | ↑ | [Quartr Q3](https://web.quartr.com/m/events/713120) |
| Cost of funding | 70,0 % CDI (normalizováno 65,9 %) | 68,2 % CDI (3Q25) | ↑ (horší, vysoký Selic) | [Quartr Q3](https://web.quartr.com/m/events/713120) |
| CET1 (Banco Inter) | 12,2 % | 11,5 % (2Q26) | ↑ | [transcript](https://web.quartr.com/m/sources/s64197242880197262435515) |
| Růst úvěrů r/r | +25,1 % (58,1 mld. BRL) | +29 % (2Q26) | ↓ (cíl 2027 20–25 %) | [Quartr Q3](https://web.quartr.com/m/sources/s62892119029) |
| Selic / USD/BRL | 13,75 % / 5,65 | 13,75 % (pauza od 11/2026) | → | [Suno](https://www.suno.com.br/noticias/copom-mantem-selic-dezembro-2026/), [Canal Rural 23. 12.](https://www.canalrural.com.br/economia/ibovespa-fecha-em-alta-de-063-e-dolar-comercial-recua-a-r-56476/) |

## Poslední výsledky

**3Q 2026 (6-K 12. 11., call 13. 11. 2026):** čistý zisk 425 mil. BRL (+26,4 % r/r, 14. kvartál růstu v řadě), čisté výnosy 2,718 mld. BRL (+25,7 %), NII 2,107 mld. BRL (+29,8 %), poplatky +13 %; opex +17 % r/r, tedy pod růstem výnosů; úvěry 58,1 mld. BRL (+25,1 %), vklady 81,0 mld. BRL (+19,1 %) [Fakt, [Quartr](https://web.quartr.com/m/events/713120)]. Proti konsenzu mírně pod: EPS 0,18 vs. odhad 0,19 USD [Fakt, [base.report](https://base.report/ticker/INTR); Zacks titulek „lags Q3 estimates“ přes [Gotrade](https://www.heygotrade.com/en/us-stock/intr/)]. Přechodné: q/q pokles ROE kvůli vyššímu průměrnému kapitálu (přecenění státních dluhopisů) a inflaci; program Desenrola snížil cost of risk o ~20 bp, ale přidal ~30 bp do tvorby Stage 3 [Fakt]. Strukturální: operační páka a růst NIM; zhoršení NPL táhnou soukromé payroll půjčky (portfolio 3,1 mld. BRL, +147 %) a kreditky [Fakt].

## Guidance a management

- Roční guidance nedávají. Pro 2027 naznačili růst úvěrů 20–25 %, další zisky tržního podílu a operační páku; 4Q26 sezónně vyšší náklady [Fakt, [transcript](https://web.quartr.com/m/sources/s91341403979170207339140)].
- NIM má skončit rok 2026 kolem 10 % (+~40 bp za rok); risk-adjusted NIM chtějí udržet aspoň na dnešní úrovni podle mixu [Fakt, [transcript](https://web.quartr.com/m/sources/s63732150025905816457540)].
- Přebytečný kapitál chtějí primárně investovat do růstu, ne do vyšších výplat; o dividendách rozhodnou akcionáři [Fakt, [transcript](https://web.quartr.com/m/sources/s72057081277373731322579)].
- Tón: CEO otevřeně připustil, že makro „není v nejlepším“, banka zpomaluje kreditky (+18 % r/r vs. 30 % před rokem) a sází na zajištěné úvěry; delikvence u kreditek se podle nich blíží vrcholu [Fakt]. Na roční cíle typu „zisk +20 % v 2027“ odmítli odpovědět přímo [Fakt]. Ověřeno v deep dive v1: 60-30-30 (leden 2023) nahradil na Investor Day 11. 5. 2026 plán **Rule of 50** (růst čistých výnosů + ROE ≥ ~50 % ročně do 2029, ROE 2029 ~28 %, pásmo 26–30 %, efficiency ~35 %). Ve 3Q26 byl součet 41,5 % (2Q26 48 %), plán tedy zaostává [Fakt, [Investor Day](https://web.quartr.com/m/sources/s75343745767847536932038), [deep-dive-v1](deep-dive-v1.md)].
- Strategické partnerství se SpaceXAI na AI, >700 AI modelů v produkci, asistent Seven řeší ~85 % požadavků [Fakt, [Quartr](https://web.quartr.com/m/events/713120)].

## Katalyzátory

| Datum | Událost | Proč na tom záleží |
|---|---|---|
| 27. 1. 2027 | Copom | tón ke snižování Selic (13,75 %) |
| únor 2027 | návrh dividendy (loni ex 20. 2.) | ≥ 0,11 USD, případně buyback |
| **25. 2. 2027** | [Výsledky 4Q 2026](https://web.quartr.com/m/events/775726) (Quartr; dříve tu chybně stálo 8. 2.) | ROE ≥ 16,5 %, cost of risk ≤ 6 %, NPL 90+ a 15–90, Rule of 50 za FY26, CET1, komentář k 2027; **spouštěč refresh v2** |
| 17. 3. 2027 | Copom | první snížení Selic? |
| ~5/2027 | Q1 2027 (sezónně slabší úvěrová kvalita), případně Owners' Day (datum nepotvrzeno) | ROE ≥ 17 %, aktualizace Rule of 50 |
| 2027 | Politika nové Lulovy vlády a cesta Selic | GS čeká Selic 12,5 % koncem 2027, SG snižování až od 3Q27 – pomalé uvolňování drží cost of funding vysoko |
| průběžně | Měsíční data BCB o úvěrech a delikvenci | Předstihový signál kvality aktiv |

## Rizika

1. **Kvalita aktiv:** NPL 90+ 5,3 %, cost of risk 5,9 %, rychlý růst soukromých payroll půjček s provozními problémy [Fakt/Názor].
2. **Sazby a makro Brazílie:** Selic ~13,75–13,8 % a pomalé snižování drží drahý funding a tlačí na dlužníky (GS: HDP 2027 0,6 %) [Fakt – GS, 13. 11. 2026; SG, 16. 11. 2026].
3. **Politika a fiskál:** Lulovo vítězství 25. 10. 2026 spustilo výprodej brazilských fintechů (INTR −34,9 % 26. 10. 2026) [Fakt, [StockAnalysis](https://stockanalysis.com/stocks/intr/history/), [TIKR](https://www.tikr.com/blog/stoneco-sinks-29-inter-co-down-36-pagseguro-down-25-on-lulas-unexpected-election-win)].
4. **Měna:** výsledky v BRL, akcie v USD, Tomáš v CZK – dvojí kurzové riziko [Fakt].
5. **Konkurence a governance:** Nu, Itaú, Mercado Pago. Rodina Menin má 78 % hlasů (26 % kapitálu), Banco Inter financuje dodavatele firem kontrolního akcionáře (MRV, Atlético Mineiro aj., ~275 mil. BRL ≈ 2,7 % VK k 31. 12. 2025) [Fakt, [20-F s. 109](https://web.quartr.com/m/sources/s45271691502)].
6. **ROE se nezvedne (deep dive v1: hlavní riziko):** 3Q26 zisk +1 % q/q, RA NIM 5,9 → 5,7 %, Rule of 50 41,5 %. ROE FY27 pod ~17 % by rozbilo base [Názor].
7. **Kapitál:** Genial čeká CET1 11 % koncem 2027, kapitál se doplňuje podřízeným dluhem [Fakt, Genial 13. 11. 2026].

## Broker views a zmínky

| Datum | Instituce | Co říká | Odkaz do logu |
|---|---|---|---|
| 23. 12. 2026 | konsenzus (MarketBeat) | Moderate Buy (3 B / 1 H), průměrný cíl **7,15 USD** (před volbami 9,16 podle StockAnalysis); Weiss hold (c) → (c−) | web: [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/) |
| 25. 11. 2026 | UBS | Buy, cíl **10,00 → 6,60 USD** ⬇️ | web: MarketBeat (tamtéž) |
| 17. 11. 2026 | JPMorgan | Overweight, cíl **11,00 → 7,50 USD** ⬇️ | web: MarketBeat (tamtéž) |
| 16. 11. 2026 | Goldman Sachs | Buy, cíl **9,00 → 8,00 USD** ⬇️ | web: MarketBeat (tamtéž) |
| 13. 11. 2026 | Genial | Buy, cíl 36 BRL za BDR (~6,4 USD); ROE 2027E 18,1 %, P/E 4,0× 2027E, ke 17,35 %, CET1 → 11 % koncem 2027 jako hlavní téma | web: [Genial](https://analisa.genialinvestimentos.com.br/acoes/INBR34/Inter-INBR34--Resultado-3T26-Lucro-Recorde-ROE-Menor-e-Primeiros-Sinais-de-Alivio-no-Credito/) |
| 13. 11. 2026 | BB Investimentos | Neutral, cíl 41 BRL (2027, ~7,3 USD); ROE daleko od ~20 %, levná cena sama nestačí | web: [BB Investimentos](https://investalk.bb.com.br/noticias/mercado/INBR3T26) |
| 11. 12. 2026 | GS (EM Kickstart) / Hawkeye | Brazílie −3 % za týden, sazbově citlivé tituly cca −4,3 %, fiskální obavy trvají; IPCA listopad 4,82 % r/r (nad odhady) [Fakt] | log 2026-12 · GS 11. 12. (EM Weekly Kickstart), Hawkeye 11. 12. |
| 9. 12. 2026 | GS (Top of Mind) | Brazilský 10Y na cyklických maximech, úleva až s fiskálním pokrokem; BRL s rizikovou prémií | log 2026-12 · GS 9. 12. (Top of Mind) |
| 13. 11. 2026 | GS | Makro kontext, ne jmenovitá zmínka: EM Kickstart snížil Brazílii OW → MW; HDP 2027 0,6 % (konsenzus 1,5 %), Selic 12,5 % koncem 2027 (konsenzus 11,9 %), tedy pomalejší uvolňování | research/log/2026-11.md · GS 13. 11. |
| 16. 11. 2026 | SG | Makro kontext: Selic 13,75 %, snižování od 3Q27 (na 12,75 %), USD/BRL 5,25 koncem 2027, BRL mírně konstruktivní | research/log/2026-11.md · SG 16. 11. |
| 18. 5. 2026 | Citi | Downgrade Buy → Neutral, cíl 12 → 6,50 USD (zhoršení kvality aktiv, růst nákladů) | web: [StreetInsider](https://www.streetinsider.com/rating_history.php?q=intr), [EuQueroInvestir](https://euqueroinvestir.com/acoes/inter-citi-derruba-preco-alvo-e-acoes-voltam-a-cair) |
| 20. 10. 2026 | UBS | Buy potvrzeno (před volbami) | web: [Fintel](https://fintel.io/s/us/intr) |

**Rozpor BB vs. Genial:** BB má Neutral s vyšším cílem (41 BRL) než Genial s Buy (36 BRL). Liší se ve víře ve zrychlení ROE, ne v ocenění. Klíčová proměnná je ROE 2027.

**Rozpor GS vs. SG:** GS je k Selic jestřábí (12,5 % koncem 2027, pomalejší uvolňování), SG čeká začátek snižování až od 3Q27, ale končí na podobné úrovni (12,75 %); obě banky se shodnou na USD/BRL 5,25 koncem 2027.

## Deník změn

| Datum | Změna | Zdroj |
|---|---|---|
| 27. 12. 2026 | **Deep dive v1.** Signál 🟡 → ⚡ ke zvážení přikoupit (k ~1 %, max 1,5 %). Scénáře 2,95 / 6,89 / 11,31 USD (30/50/20 %), vážený cíl 6,59 USD (~27 % p. a.), požadovaný výnos 16–20 % p. a., hranice Buy 4,39 USD. Rámec pozice Tomáš 0,5–1,5 % (dnes 0,4 %), Michal 0 %. Nově: plán Rule of 50 (ROE 2029 ~28 %) zaostává (3Q26 41,5 %), governance (78 % hlasů Menin, úvěry spřízněným firmám ~275 mil. BRL), datum Q4 opraveno na 25. 2. 2027. Refresh po Q4 (trigger 26. 2. 2027) | [deep-dive-v1](deep-dive-v1.md), `valuation-v1.py` |
| 4. 12. 2026 | **Emise dluhu:** 3. 12. Banco Inter vydal podřízené finanční směnky za 350,1 mil. BRL (150 mil. perpetual Tier I + 200,1 mil. Tier II, soukromé umístění), kapitálová přiměřenost podle firmy +~0,7 p. b. 1. 12. dokončen odkup zbylých 39,75 % Inter Seguros (100% vlastnictví, cena nezveřejněna). Posílení kapitálu pro růst úvěrů, malé vůči rozvaze. Brazilské banky 3. 12. slabé (Ibovespa −1,1 %). Signál 🟡 beze změny | [SEC 6-K](https://www.sec.gov/Archives/edgar/data/1864163/000186416326000095/a20261203-6xkissuanceofs.htm), [SEC 6-K](https://www.sec.gov/Archives/edgar/data/0001864163/000186416326000093/a6k_closinginsuranceacqu.htm) |
| 18. 11. 2026 | Založen dossier (onboarding), signál 🟡 Sledovat, quartr_id 14505 ověřen | [Quartr](https://web.quartr.com/m/companies/14505) |
| 18. 11. 2026 | Novinky 11.–18. 11.: výsledky 3Q26 (zisk +26 % r/r, EPS mírně pod konsenzem, NPL 90+ 5,3 %) | [Quartr Q3 2026](https://web.quartr.com/m/events/713120) |
| 28. 11. 2026 | 27. 11. +16,2 % na 4,66 USD (od weekly 20. 11. +29 %): brazilská rally po jmenování předsedy Bradesca L. C. Trabuca ministrem financí (od 2027), trh to čte jako signál fiskální disciplíny; EWZ +9,8 %, Bradesco BBI zvýšil brazilské akcie na OW. Firemní zpráva žádná. Zároveň Gavekal (27. 11.): Brazílie hrozí odvetou za US cla, BÚ 12M −2,3 % HDP. Signál 🟡 beze změny (pohyb je makro, ne fundamenty; přesto posun směrem k 🟢 podmínce „fiskál nevyžene sazby výš“) [Názor] | [StockTitan](https://www.stocktitan.net/articles/stock-market-today-live-november-27-2026), [Longbridge](https://longbridge.com/en/news/307048010), log 2026-11 · Gavekal 27. 11. |
| 2. 12. 2026 | Banco Inter 1. 12. dokoupil zbylých 39,75 % Inter Seguros od Wiz a je jediným vlastníkem (cena nezveřejněna). Ibovespa 1. 12. −2,08 % na 174 631 (fiskální projev ministra Trabuca), USD/BRL 5,586; HDP Q3 2. 12. Close 1. 12. ~4,76 USD (nepotvrzeno). Bez dopadu na signál | [TipRanks](https://www.tipranks.com/news/company-announcements/banco-inter-becomes-sole-shareholder-of-inter-seguros), [Brasil Inovador](https://brasilinovador.com.br/ibovespa-b3-recua-208-aos-174-631-pontos-com-cautela-fiscal-e-dolar-fecha-a-r-558/) |

## Zdroje

- Quartr – firma: https://web.quartr.com/m/companies/14505
- Quartr – Q3 2026 (event, summary, transcript): https://web.quartr.com/m/events/713120
- Quartr – earnings release 6-K 3Q26: https://web.quartr.com/m/documents/3872872 · slides: https://web.quartr.com/m/documents/4265753
- Deep dive v1 (27. 12. 2026): companies/INTR/deep-dive-v1.md · výpočty companies/INTR/valuation-v1.py
- Quartr – Q4 2026 (upcoming 25. 2. 2027): https://web.quartr.com/m/events/775726
- Quartr – Investor Day 11. 5. 2026 (Rule of 50): https://web.quartr.com/m/events/545989 · 20-F 2025: https://web.quartr.com/m/documents/3273983
- Research log: research/log/2026-11.md (GS EM Kickstart 13. 11. 2026, SG EM Outlook 16. 11. 2026)
- Gotrade (close 16. 11. 2026, 52W, objem): https://www.heygotrade.com/en/us-stock/intr/
- base.report (poslední close, EPS vs. odhad): https://base.report/ticker/INTR
- StockAnalysis (konsenzus, P/E, historie cen): https://stockanalysis.com/stocks/intr/ · https://stockanalysis.com/stocks/intr/history/
- Fintel (cílové ceny, počet akcií): https://fintel.io/s/us/intr
- TIKR (reakce na volby 26. 10. 2026): https://www.tikr.com/blog/stoneco-sinks-29-inter-co-down-36-pagseguro-down-25-on-lulas-unexpected-election-win
- IR: https://investors.inter.co/en/
