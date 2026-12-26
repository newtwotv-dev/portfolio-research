# Deep dive: Pfizer (PFE) – v1 – 26. 12. 2026

_Claude Doc: https://claude.ai/artifact/BgUnS9EGBTXU3ucENT5NaG_

## Verdikt

- **Signál:** 🟡 **Sledovat: držet, nepřikupovat.** Barva beze změny, ale ruším dovětek „blíž k 🔴“ z 16. 12. Špatný výhled 2027 je v ceně: za dva dny −8,8 % a dnes 9,5× zisku 2027. Dno EPS 2028 ~2,2–2,4 USD je už konsenzus. Model ale dává vážený výnos jen **~7 % p. a.** proti požadovaným 9–11 %. Na Buy to nestačí. Bez ⚡. [Názor/Odhad, Python]
- **Teze v jedné větě:** P/E 9,5× a dividenda 6,4 % vypadají levně, jenže FCF výnos je taky jen ~6 %, takže skoro celý volný cash odchází na dividendu. Bez úspěchu pipeline v 2027–28 akcie nemá z čeho růst a výnos zůstane u dividendy. Edge je úzký: trh nedává nic za pipeline (MEVPRO, obezita, VEGF, tilrekimig), ale levné to není. [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 12/2028 = P/E × upr. EPS 2029E + dividendy 2027–28):** bear **20,44 USD** (−23 %, 25 %) · base **31,62 USD** (+18 %, 55 %) · bull **40,53 USD** (+52 %, 20 %). **Vážený 30,60 USD = +14,6 % za 2 roky, ~7,0 % p. a. včetně dividend.** Bez dividend by base dal jen +5 %. [Odhad, Python]
- **Požadovaný výnos 9–11 % p. a.** Laťku splňuje cena pod **~24,8–25,8 USD**. Hranice Buy (+50 % váženě) je **~20,4 USD**. +50 % dává jen bull. Výsledek visí na násobku: o 1× vyšší násobky dají 11,2 % p. a., o 1× nižší jen 2,7 % p. a. [Odhad, Python]
- **Pozice:** Tomáš **0,8 %** (1,867551 ks za 39,86 USD, dnes −33 % v USD). Rámec **0,5–1 %**, takže v pásmu. **Držet, nepřikupovat, nevystupovat.** Je to malá defenzivní pozice (beta 0,35) s dividendou v jinak agresivním portfoliu. Bear by stál ~0,19 p. b. portfolia, bull by přidal ~0,41 p. b. Ztráta −33 % je utopený náklad. Kdyby Tomáš potřeboval hotovost na lepší nápad, PFE jde prodat jako první. **Michal** PFE nedrží a kupovat nemá: Pfizer už má v ETF, a jako jednotlivá akcie s patentovým útesem a dividendou krytou FCF jen ~1× do konzervativního portfolia nepatří. [Fakt/Názor, `tools/portfolio.py` k 24. 12., Python]
- **Co rozhodne:** **Q4 a FY 2026 (2. 2. 2027):** potvrzení výhledu 2027 a FCF vs. dividenda. Pak **MEVPRO-1 (Q1 2027)**, tempo nových produktů (cíl +20 %), **SOLIS-1 (2H 2027)** a **VESPER-4/5 (4Q 2027)**. Klíčový test je, jestli konsenzus EPS 2028 zůstane nad ~2,30 USD.

_Verze v1, předchozí verze neexistuje. Deep dive na povel Tomáše z chatu. Cena pro výpočty **26,71 USD** (close 24. 12. 2026, `state/prices.json`, [GuruFocus 24. 12.](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally)), kurz USD/CZK 22,915 (ČNB 23. 12.). „Upravené“ EPS = non-GAAP podle Pfizeru (bez odpisů nehmotných aktiv, akvizičních a restrukturalizačních nákladů). Výpočty v `companies/PFE/valuation-v1.py`._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Pharmaceuticals, diverzifikovaná big pharma. Onkologie (Seagen ADC, Ibrance, Xtandi, Padcev), kardiometabolika (Eliquis, Vyndaqel), vakcíny (Prevnar, Comirnaty), migréna (Nurtec), I&I, nově obezita (Metsera) [Fakt] | [Quartr](https://web.quartr.com/m/companies/4144), [Quartr Q3](https://web.quartr.com/m/events/723766) |
| HQ, listing, ticker | New York, USA. NYSE **PFE**, ISIN US7170811035, S&P 500 [Fakt] | `universe.yaml` |
| Cena, 52W low–high | **26,71 USD** (24. 12.), 52W **23,62–31,44 USD**. Za týden +2,7 %, za měsíc −6,2 % [Fakt] | [GuruFocus 24. 12.](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally) |
| Market cap / EV | **152,2 mld. USD** (5,70 mld. akcií). Hrubý dluh 65,3 mld., hotovost a krátkodobé investice 14,3 mld., čistý dluh **51,0 mld.**, EV **~203 mld. USD** [Fakt/Odhad, Python] | [Quartr Q3 rozvaha](https://web.quartr.com/m/documents/3954615), [StockAnalysis](https://stockanalysis.com/stocks/pfe) |
| Free float / insideři | Široce držená, bez kontrolního akcionáře. Přesný podíl institucí ani insiderů jsem nedohledal. Insideři za 12 měsíců čistě nakoupili za ~2,8 mil. USD. Bourla koupil 38 000 ks za 26,34 USD (12. 8. 2026) [Fakt] | [GuruFocus](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally), [FourWeekMBA](https://fourweekmba.com/ai-pfizer-pfe-ceo-bourla-bought-1-0m-of-stock-flat-since/) |
| Tržby | FY 2025 **62,6 mld. USD**, TTM (Q4 25–Q3 26) 63,6 mld. Guidance 2026 62–64 mld. (spíš horní část), 2027 **58–61 mld.** [Fakt] | [Quartr FY25](https://web.quartr.com/m/documents/2938502), dossier, [Quartr guidance](https://web.quartr.com/m/events/828765) |
| Marže | FY 2025 hrubá **74,3 %**, čistá (GAAP) **12,4 %**. TTM čistá jen 6,3 % kvůli odpisům 4,3 mld. za 9M 2026. Upravená hrubá marže 2027 „v polovině 70 %“, 2028 o pár p. b. níž. FCF 2025 **9,1 mld. = 14,5 % tržeb** [Fakt, výpočet] | [Quartr FY25](https://web.quartr.com/m/documents/2938502), [Quartr guidance](https://web.quartr.com/m/sources/s70057450473891761706947) |
| Net debt / EBITDA | Hrubá páka **2,6×** (Q3), v LOE „mírně výš, ale pod 3×“. Čistý dluh / upr. EBITDA ~**2,0×** (EBITDA ~25 mld. odvozená z páky) [Fakt/Odhad] | [Quartr Q3](https://web.quartr.com/m/sources/s92191731401973522886540), [Quartr guidance](https://web.quartr.com/m/sources/s79376322675214513577913) |
| Násobky | Fwd P/E **9,3×** (GuruFocus). Na střed guidance 2027 (2,80) **9,5×**, na EPS 2028 BofA 2,19 **12,2×**. EV/upr. EBITDA ~**8,1×**. GAAP P/E 38× (5letý medián 15,2×). Div. výnos **6,4 %** (1,72 USD) [Fakt/Odhad, Python] | [GuruFocus](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally), Python |
| CEO / CFO | Albert Bourla (předseda a CEO od 2019). CFO **Cecile Guegan** od 1. 11. 2026 [Fakt] | dossier, [Quartr](https://web.quartr.com/m/events/828765) |
| IR | [investors.pfizer.com](https://investors.pfizer.com/) | – |
| Konsenzus | **Hold.** MarketBeat 15. 12.: 7 Buy / 11 Hold / 2 Sell, průměrný cíl 30,39 USD (před škrty cílů 16. 12.). Po výhledu cíle GS 24, MS 24, BofA 27, Guggenheim 33, Argus 34, HSBC 35, Jefferies 37 USD [Fakt] | [MarketBeat](https://www.marketbeat.com/instant-alerts/guidance-pfizer-nyse-pfe-issues-fy-2027-earnings-guidance-2026-12-15/), dossier |
| Likvidita | 23–100 mil. ks denně (13. 11.–18. 12.), obvykle ~30–40 mil. ks ≈ **0,8–1,1 mld. USD** denně. Vůči velikosti **nadprůměrná** [Fakt/Odhad] | [StockAnalysis – historie](https://stockanalysis.com/stocks/pfe/history/) |
| RSI 14 / beta | RSI ~**40** (spočteno z closes 13. 11.–24. 12., chybí 21.–22. 12., tedy přibližně). Beta **0,35** [Odhad/Fakt] | Python, [MarketBeat](https://www.marketbeat.com/instant-alerts/guidance-pfizer-nyse-pfe-issues-fy-2027-earnings-guidance-2026-12-15/) |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** Tomášova pozice na Trading 212 (1,867551 ks za 39,86 USD). Datum nákupu v repu není. V dossieru je firma od onboardingu 20. 11. 2026. [Fakt, `config/portfolio.yaml`, dossier]
- **Proč je cena tam, kde je:** Výhled 2027 (15. 12.) vyšel pod konsenzem: EPS 2,70–2,90 vs. 2,95–2,96 a tržby 58–61 vs. 60,8 mld. USD. Akcie za dva dny spadla o 8,8 % na 25,50 USD. [Fakt, [Quartr](https://web.quartr.com/m/events/828765), [Investing.com](https://www.investing.com/news/analyst-ratings/guggenheim-reiterates-pfizer-stock-buy-rating-on-2027-guidance-release-93CH-5089657), dossier] Hlavní důvod: výpadek patentů je větší, než firma říkala loni. V 2027 ~5 mld. (dřív „3+“) a v 2028 dalších ~7,5 mld. USD (dřív „6+“). [Fakt, [Quartr](https://web.quartr.com/m/sources/s91966821764569470652828), [Quartr](https://web.quartr.com/m/sources/s84246821165741717270939)] Za 5 let akcie −9,8 %. [Fakt, [GuruFocus](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally)]
- **Trh dnes:** Big pharma bez obezity se obchoduje u historických maxim násobků (HSBC 10. 12.). Pfizer je spolu s BMS nejlevnější v sektoru, protože má nejvyšší podíl tržeb v LOE: ~30 % v 2028. [Fakt, log 2026-12 · HSBC 10. 12., HSBC 15. 12.] Celá big pharma čelí do 2030 patentovému útesu přes 200 mld. USD. [Fakt, log 2026-12 · MS 18.–20. 12., `themes.md`]
- **Výhled:** Management čeká dno tržeb i EPS v 2028 a od 2029 návrat k růstu. Od konce 2028 do konce 2033 slibuje rizikově vážený vysoký jednociferný CAGR tržeb. Konsenzus je podle analytika na callu v tomto období „broadly flat“. [Fakt, [Quartr](https://web.quartr.com/m/sources/s80379290956862298970344), [Quartr](https://web.quartr.com/m/sources/s51404209206113860903887)]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Konsenzus je Hold. Trh čeká, že útes 2027–28 sníží EPS z ~3,00 na ~2,2–2,4 USD a pipeline to do 2030 nenahradí. Tržby 2028–33 vidí zhruba ploché. [Fakt, [Quartr](https://web.quartr.com/m/sources/s51404209206113860903887), [Investing.com – BofA](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-27-by-bofa-on-weak-fy27-outlook-93CH-5089457)] Fondy jsou podvážené a PFE je v koši největších shortů (GS 19. a 20. 11.). Důvěra v růst za útesem je podle klientů HSBC „prakticky nulová“. [Fakt, log 2026-11 · GS 19. a 20. 11., log 2026-12 · HSBC 10. 12.] Býci (HSBC, Guggenheim, Jefferies, Argus) argumentují nízkým P/E a dividendou. [Fakt, dossier]

**Co si myslím já:**
1. **P/E klame.** Upravený zisk 2027 ~16 mld. USD, ale FCF jen ~9–10 mld. Konverze je ~60 %. Zbytek padá na restrukturalizace, licenční platby předem (3SBio 1,35 mld. v 2025, Innovent 0,65 mld. v 2026) a daně. FCF výnos ~6 % = dividendový výnos 6,4 %. [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s67731300413339942634303), Python]
2. **Dividenda je strop i polštář.** Dividenda stojí ~9,8 mld. USD ročně a FCF 2025 byl 9,1 mld. (krytí 0,93×), za 9M 2026 přesně 1,0×. Na buyback nic nezbývá, dluh mírně poroste. Management dividendu potvrzuje (Q1 2027 0,43 USD), ale růst nepřijde dřív než po 2028. [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s84246821165741717270939), Python]
3. **Pipeline je skutečná opce, ale binární.** Přes 20 studií fáze 3 v 2026, 13 jen pro berobenatide. Klíčová data přijdou v 2027: MEVPRO-1 (Q1), SOLIS-1 (2H), VESPER-4/5 (4Q). HSBC jim dává 41–51% pravděpodobnost úspěchu. [Fakt, [Quartr](https://web.quartr.com/m/sources/s50009142195728621705387), log 2026-12 · HSBC 15. 12.]

**Proč je trh vedle (jen částečně):** Trh má pravdu, že Pfizer není levný na FCF. Reverse DCF při nákladech kapitálu 9 % chce růst FCF ~9 % ročně v letech 2030–34, tedy zhruba plán managementu (s normalizovaným FCF stačí ~3 %). Vedle je trh podle mě v tom, že pipeline dává skoro nulu. Bull scénář s 20% pravděpodobností dává +52 %. **Edge je úzký a hlavně defenzivní:** omezený downside (bear −23 % i s dividendou) a levná opce na data 2027. Na Buy to nestačí. [Názor/Odhad, Python]

## Krok 3 – byznys model

**Co firma dělá:** Vyvíjí, vyrábí a prodává originální léky a vakcíny po celém světě. Tržby ~63 mld. USD. Největší produkty jsou Eliquis (aliance s BMS), rodina Vyndaqel, Prevnar, Ibrance, Xtandi, Padcev a Nurtec. [Fakt, dossier, [Quartr Q3](https://web.quartr.com/m/sources/s90003527295078603262258)]

**Jak vydělává:** Objem × čistá cena během patentové ochrany. Po LOE tržby produktu rychle padají s nástupem generik. Pfizer svoje odhady LOE modeluje podle analogů vlastních i cizích produktů. [Fakt, [Quartr](https://web.quartr.com/m/sources/s84246821165741717270939)] Eliquis je skoro 100% marže, protože jde o alianční tržby s BMS. Proto jeho LOE v US 2028 udeří na hrubou marži nejvíc. [Fakt, [Quartr](https://web.quartr.com/m/sources/s61878078316381182320625)]

**Reporting:** Jeden segment Biopharma. Pfizer sleduje skupiny: uvedené a akvírované produkty, covid (Comirnaty, Paxlovid), LOE produkty. [Fakt, [Quartr Q3](https://web.quartr.com/m/events/723766)]

**Most tržeb 2026 → 2027 (střed guidance):** 63,0 mld. + nové a akvírované produkty **+3,5 mld.** − LOE **−5,3 mld.** − ostatní **−1,0 mld.** (vč. konce EU kontraktu na Comirnaty) − FX **−0,7 mld.** = **59,5 mld. USD**. EPS 3,00 → 2,80: produkty a produktivita +0,55, LOE a ostatní −0,70, FX −0,05. [Fakt, [Quartr](https://web.quartr.com/m/sources/s55335242396), [Quartr](https://web.quartr.com/m/sources/s51790359148)]

**Produkty v LOE (odhad tržeb FY 2025):** Eliquis 7,96 mld., Vyndaqel 6,38 mld., Ibrance 4,12 mld. Dohromady 18,5 mld. = ~29,5 % tržeb. LOE 2027–2028. [Fakt, [Biotech Breakdowns 7/2026](https://biotechbreakdowns.substack.com/p/berobenatide-and-pfizers-patent-cliff)] K tomu Xtandi v US od 2027 a mimo US Eliquis od konce 2026. [Fakt, [Quartr](https://web.quartr.com/m/events/828765)]

**Pipeline (metrika pro farmu: fáze × pravděpodobnost × dopad):**

| Aktivum | Indikace / milník | Pravděpodobnost / dopad | Zdroj |
|---|---|---|---|
| Mevrometostat (MEVPRO-1, -2) | rakovina prostaty, Q1 2027 a Q4 2027 (MEVPRO-1 odložen) | HSBC 43 → 41 %, dopad ±4 %. Management: trh až 4× větší než Xtandi | log 2026-12 · HSBC 15. 12., [Quartr](https://web.quartr.com/m/sources/s66828471877905921504702), dossier |
| Berobenatide (měsíční GLP-1, Metsera) | obezita, 13 studií fáze 3, první schválení cíleno na 2028. VESPER-1: −14,1 p. b. proti placebu za 28 týdnů | VESPER-4/5 (4Q27) HSBC 64 → 51 %, dopad −13 / +11 %, peak ~9,9 mld. USD | [Quartr](https://web.quartr.com/m/sources/s50009142195728621705387), [Biotech Breakdowns](https://biotechbreakdowns.substack.com/p/berobenatide-and-pfizers-patent-cliff), log 2026-12 · HSBC 10. a 15. 12. |
| Amylin ± berobenatide (SOLIS-1, fáze 2b) | obezita, účinnost 2H 2027. Fáze 1/2a (bezpečnost, PK) do konce 2026 | – | [Quartr](https://web.quartr.com/m/sources/s83111558095401528579359) |
| Tilrekimig (IL-4/IL-13/TSLP) | atopická dermatitida (fáze 3 vč. head-to-head s Dupixentem), CHOPN, astma; data 2028–29. Fáze 2: EASI-75 ~50 % proti placebu | – | [Quartr](https://web.quartr.com/m/sources/s92108224398530449259413) |
| PD-1/VEGF (3SBio) | plíce, Symbiotic-Lung-01 | HSBC 51 → 49 %, −3 / +5 % | log 2026-12 · HSBC 15. 12. |
| Sigvotatug vedotin 1L | plíce | HSBC 37 → 30 %, −3 / +9 % (odpis 3,8 mld. v 2026) | log 2026-12 · HSBC 15. 12., dossier |
| Elrexfio | myelom, MagnetisMM-5 (HR 0,56) podáno na FDA, rozhodnutí 2027 | – | dossier, [Quartr](https://web.quartr.com/m/events/838863) |
| Lyme vakcína (VALOR), Litfulo vitiligo | FDA 2027, PDUFA 2H 2027 | – | log 2026-12 · HSBC 10. 12., dossier |

**Moat:** Škála a komerční síla v primární péči a onkologii, ADC platforma ze Seagenu, výroba vakcín. Slabina: vlastní R&D má historicky nízkou návratnost a nejlepší produkty přišly akvizicemi. To na Q3 callu otevřeně řekl i analytik Scala. [Názor, [Quartr](https://web.quartr.com/m/sources/s66828471877905921504702)] Dohoda s Trumpovou administrativou (30. 9. 2025): MFN ceny v Medicaidu, slevy přes TrumpRx (průměr ~50 %), nové léky za MFN ceny, investice 70 mld. USD v US, 3 roky bez nových cel. [Fakt, [Drug Discovery Trends](https://www.drugdiscoverytrends.com/pfizer-stock-jumps-14-as-trumprx-drug-pricing-deal-eases-tariff-fears/)] Krátkodobě MFN mimo US nedopadá, efekt na strategii launchů čeká Pfizer od 2028. [Fakt, [Quartr](https://web.quartr.com/m/sources/s82977650172846396731110)]

**Produkt a recenze:** Nejrychleji rostou Padcev (+55 %, legacy Seagen v US +39 %), Nurtec (+33 %) a Lorbrena (+43 %). Covid padá (Paxlovid −63 %, Comirnaty −29 %) a Prevnar ztrácí podíl u dospělých (−10 %). [Fakt, dossier, [Quartr](https://web.quartr.com/m/sources/s71548910861033926140588)] V Číně Pfizer prodává GLP-1 ecnoglutide (od dubna 2026) a učí se na něm spotřebitelský model obezity. [Fakt, [Quartr](https://web.quartr.com/m/sources/s64282344749404613259479)]

## Krok 4 – finance

| Rok | Tržby (mld. USD) | Čistý zisk GAAP | EPS zředěné | CFO | Capex | FCF |
|---|---|---|---|---|---|---|
| 2019 | 51,8 | 16,3 | 2,87 | 12,6 | 2,2 | 10,4 |
| 2020 | 41,9 | 9,6 | 1,71 | 14,4 | 2,3 | 12,2 |
| 2021 | 81,3 | 22,0 | 3,85 | 32,6 | 2,7 | 29,9 |
| 2022 | 100,3 | 31,4 | 5,47 | 29,3 | 3,2 | 26,0 |
| 2023 | 58,5 | 2,1 | 0,37 | 8,7 | 3,9 | 4,8 |
| 2024 | 63,6 | 8,0 | 1,41 | 12,7 | 2,9 | 9,8 |
| 2025 | 62,6 | 7,8 | 1,36 | 11,7 | 2,6 | 9,1 |
| 9M 2026 | 46,1 | 5,7 | 0,99 | 8,8 | 1,5 | 7,3 |

Zdroj: Quartr get_financials ([FY25](https://web.quartr.com/m/documents/2938502), [FY24](https://web.quartr.com/m/documents/1856133), [FY23](https://web.quartr.com/m/documents/325921), [FY22](https://web.quartr.com/m/documents/214872), [FY21](https://web.quartr.com/m/documents/214873), [FY20](https://web.quartr.com/m/documents/214874), [FY19](https://web.quartr.com/m/documents/214875), [Q1 26](https://web.quartr.com/m/documents/3284569), [Q2 26](https://web.quartr.com/m/documents/3669699), [Q3 26](https://web.quartr.com/m/documents/3954615)). FCF = CFO − capex. 9M 2026 = součet Q1–Q3 (14,45 + 15,03 + 16,58 mld.; Q2 ztráta −0,25 mld. kvůli odpisu 3,8 mld.). [Fakt, výpočet]

- **Covidová houpačka:** 2021–22 tržby 81–100 mld. díky Comirnaty a Paxlovidu, 2023 propad na 58,5 mld. a GAAP zisk skoro nula (odpisy covidových zásob). Od 2024 je báze ~63 mld. [Fakt]
- **Kvalita zisku:** Velký rozdíl mezi GAAP a upraveným ziskem. Upravené EPS 2026 ~3,00, GAAP TTM ~0,70 USD (P/E 38×). Rozdíl tvoří odpisy nehmotných aktiv po akvizicích, odpisy hodnoty (sigvotatug 3,8 mld., Oxbryta), restrukturalizace (940 mil. jen v Q3) a nákupy IPR&D. [Fakt, dossier, [GuruFocus](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally)] Část „jednorázových“ položek se opakuje každý rok (restrukturalizace, licence z Číny). Proto beru FCF jako tvrdší měřítko. [Názor]
- **Konverze na FCF:** FCF 2025 9,1 mld. proti upravenému zisku ~18 mld. (~50 %). Pro 2027 počítám ~9,5 mld. FCF při upraveném zisku ~16 mld. (~60 %). [Odhad, Python]
- **Q3 2026 – přechodné:** jednorázový zisk 1,87 mld. z ViiV, Innovent IPR&D 650 mil., restrukturalizace 940 mil. **Strukturální:** R&D +18 % (obezita, onkologie), nové produkty +32 %, eroze covidu a Prevnaru. Firma porazila odhady EPS 11 kvartálů po sobě. [Fakt, dossier]
- **2027:** upravené SI&A 12–13 mld. (−4 %), R&D 11–12 mld. (+2 %, z toho ~0,6 mld. platí Blackstone), daň ~15 %, capex ~2,5 mld. Úspory 2,5 mld. navíc v 2027–29, celkem 9,7 mld. do konce 2029. [Fakt, [Quartr](https://web.quartr.com/m/sources/s55272209739253265714922), [Quartr](https://web.quartr.com/m/sources/s79376322675214513577913)] Upozornění od analytika Raffata: provozní náklady (SG&A + R&D) jsou ~24–25 mld. USD stejně jako v 2022. Úspory tedy zatím hlavně financují R&D. [Fakt, [Quartr](https://web.quartr.com/m/sources/s80580292502711329919911)]

## Krok 5 – alokace kapitálu

- **Priority:** investovat do R&D a BD, držet a časem zvyšovat dividendu, silná rozvaha. Buyback až po LOE, v 2027 žádný. [Fakt, [Quartr](https://web.quartr.com/m/sources/s91683392016299657339919), [Quartr](https://web.quartr.com/m/sources/s79376322675214513577913)]
- **Dividenda:** 1,72 USD ročně, ~9,8 mld. USD. 15 let po sobě zvyšovaná a 56 let bez přerušení. Payout z upraveného EPS 2027 ~61 %, z EPS 2028 BofA ~79 %. [Fakt/Odhad, [Investing.com](https://www.investing.com/news/analyst-ratings/guggenheim-reiterates-pfizer-stock-buy-rating-on-2027-guidance-release-93CH-5089657), [Investing.com – BofA](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-27-by-bofa-on-weak-fy27-outlook-93CH-5089457), Python] Krytí FCF je ~1,0×, takže dividenda „stojí“ na tom, že se FCF nepropadne. [Odhad, Python]
- **M&A:** Akvizice za ~80 mld. USD (hlavně Seagen, Metsera, Biohaven). Metsera stála podle dossieru 8,0 mld. USD, podle Biotech Breakdowns ~10 mld. (zřejmě včetně CVR). Rozpor zdrojů jsem nerozřešil. [Fakt, dossier, [Biotech Breakdowns](https://biotechbreakdowns.substack.com/p/berobenatide-and-pfizers-patent-cliff)] Implikovaný násobek Seagenu a Metsery nepočítám: aktuální tržby legacy Seagenu v datech nemám a Metsera tržby nemá. Legacy Seagen v US roste o 39 %. [Fakt, [Quartr](https://web.quartr.com/m/sources/s71548910861033926140588)]
- **Menší dealy 2025–26:** 3SBio (PD-1/VEGF, 1,35 mld. předem), Innovent (650 mil.), Starna (in vivo CAR-T, 330 mil. předem, až 2,3 mld. v milnících), HitGen (milníky přes 250 mil. na program), Blackstone spolufinancuje berobenatide až 1,5 mld. Kapacita na BD ~6 mld. USD. [Fakt, [Quartr](https://web.quartr.com/m/sources/s67731300413339942634303), [Quartr](https://web.quartr.com/m/sources/s92191731401973522886540), dossier]
- **Hodnocení:** Licencování z Číny je levný způsob, jak plnit pipeline (MS 16. 11.). Blackstone strukturu platí milníky, ne royalty, což šetří cash. Track record velkých akvizic je ale smíšený (Oxbryta z GBT stažena, sigvotatug odepsán). [Názor, log 2026-11 · MS 16. 11., [Quartr](https://web.quartr.com/m/sources/s71056009960399131478152)]

## Krok 6 – rozvaha

- **Dluh 30. 9. 2026:** krátkodobé půjčky 2,67 mld., splatná část dlouhodobého dluhu 2,60 mld., dlouhodobý dluh 60,0 mld. Celkem **65,3 mld. USD**. Hotovost 1,8 mld. a krátkodobé investice 12,4 mld. **Čistý dluh 51,0 mld.** [Fakt, [Quartr Q3](https://web.quartr.com/m/documents/3954615)]
- **Páka:** hrubá 2,6× (cíl 2026 2,7×), během LOE mírně výš, pod 3×. Čistý dluh / upr. EBITDA ~2,0×. [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s92191731401973522886540)]
- **Vlastní kapitál** 89,0 mld., goodwill 71,5 mld. a nehmotná aktiva 46,0 mld. z aktiv 204,5 mld. USD. Hmotný vlastní kapitál je tedy záporný. Další odpisy hodnoty jsou možné, cash ale nestojí. [Fakt, výpočet, [Quartr Q3](https://web.quartr.com/m/documents/3954615)]
- **Kdo drží dluh:** veřejné dluhopisy investment grade. Kreditní trh: IG Pharma spread 62 bp, sektor patří k nejsilnějším (log 2026-12). BCA (11. 11.) ale drží US IG Pharmaceuticals v podváze. Profil splatností jsem nedohledal. [Fakt, log 2026-12, log 2026-11 · BCA 11. 11.]
- **Altman Z 2,08**, Financial Strength 5/10 podle GuruFocus. [Fakt, [GuruFocus](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally)]
- **Hodnocení:** Rozvaha unese dividendu i LOE, ale na velkou akvizici (> ~10 mld.) bez emise akcií nebo skoku páky nad 3× prostor není. [Názor]

## Krok 7 – vlastnická struktura a governance

- **Vlastníci:** bez kontrolního akcionáře, široce držená instituty. Přesné podíly (Vanguard, BlackRock apod.) jsem nedohledal. GS 13F (19. 11.): PFE nově mezi největšími podváženími fondů. GS HFTM (20. 11.): short 4,1 mld. USD, ~2 % floatu. [Fakt, log 2026-11 · GS 19. a 20. 11.]
- **Insideři:** čisté nákupy ~2,8 mil. USD za 12 měsíců. Bourla koupil 38 000 ks za 26,34 USD (12. 8. 2026, ~1,0 mil. USD), v srpnu nakupovali i členové boardu Buckley a Blaylock. Pozitivní signál, ale malý vůči velikosti firmy. [Fakt/Názor, [FourWeekMBA](https://fourweekmba.com/ai-pfizer-pfe-ceo-bourla-bought-1-0m-of-stock-flat-since/), [GuruFocus](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally)]
- **Governance:** Bourla je zároveň předseda a CEO. Nový CFO od 1. 11. 2026 (Guegan, interní). US L/S klientům HSBC změna ve vedení financí vadí. [Fakt/Názor klientů, dossier, log 2026-12 · HSBC 11. 12.] Na callu 15. 12. se management vyhnul potvrzení provozní marže 2028 a číslům po 2028. [Fakt, [Quartr](https://web.quartr.com/m/sources/s94314291784290133689590)]
- **Transakce se spřízněnými stranami a změny auditora:** nic podstatného jsem nenašel. Auditora jsem neověřoval. [Fakt]
- **Politika:** Pfizer jako první uzavřel dohodu s Bílým domem (MFN/TrumpRx). Snižuje to riziko cel, ale váže ceny nových léků na MFN. [Fakt/Názor, [Drug Discovery Trends](https://www.drugdiscoverytrends.com/pfizer-stock-jumps-14-as-trumprx-drug-pricing-deal-eases-tariff-fears/)]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** Pasivní alternativa je široký akciový index (S&P 500 / ACWI). Na 2 roky počítám s ~8–9 % p. a. (bezriziková sazba ~4 % plus prémie). [Odhad]

**Faktory specifické pro Pfizer:**
1. **Patentový útes 2027–28 (~12,5 mld. USD tržeb, nejvyšší podíl v sektoru po BMS):** zvyšuje prémii. Odhady LOE se už jednou zvětšily (z 3+/6+ na 5/7,5 mld.). [Fakt/Názor]
2. **Binární pipeline v 2027:** zvyšuje. Hodnota za útesem stojí na 3–4 datech s pravděpodobností 41–51 % (HSBC) a firma má slabší track record vlastního R&D. [Fakt/Názor]
3. **Cenová politika v US (MFN v zákoně, rozšíření vyjednávání v Medicare, PBM):** zvyšuje. GS čeká, že ceny léků budou téměř jistě součástí zdravotní dohody demokratů s Trumpem v 2027. [Názor autora, log 2026-12 · GS 9. 12.]
4. **Páka 2,6× a dividenda krytá FCF ~1×:** mírně zvyšuje. Žádný prostor na chyby, buyback až po 2028. [Odhad]
5. **Defenzivní profil, beta 0,35, vysoká likvidita, 6,4% dividenda:** snižuje. Velkou část výnosu dostane akcionář v hotovosti, nezávisle na náladě trhu. [Fakt/Názor]

**Požadovaný výnos: 9–11 % p. a.** Defenzivní profil a dividenda tlačí dolů k indexu (8–9 %). Útes, binární pipeline a politika ceny léků přidávají 1–2 p. b. Výš než 11 % nejdu, protože downside je díky dividendě a nízkému násobku omezený. [Názor]

**Horizont: 2 roky (do konce 2028).** Do té doby přijdou všechna klíčová data (MEVPRO-1/2, SOLIS-1, VESPER-4/5, schválení berobenatide) a ukáže se dno 2028. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s83111558095401528579359)]

## Krok 9 – valuace

**Peers (fwd P/E a dividendový výnos):**

| Firma | Fwd P/E | Div. výnos | Poznámka | Zdroj |
|---|---|---|---|---|
| **Pfizer** | **9,3×** (9,5× na střed 2027) | **6,4 %** | LOE ~30 % tržeb 2028 | [GuruFocus 24. 12.](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally), Python |
| Bristol Myers | ~10× | 4,67 % | LOE, milvexian selhal (−10 % za týden) | [24/7 Wall St. 21. 12.](https://247wallst.com/investing/2026/12/21/heres-what-300000-in-3-big-pharma-dividend-stocks-pays-retirees-each-month-in-2027/) |
| Merck | ~15× | 2,35 % | útes Keytrudy 2028 | [24/7 Wall St. 11. 12.](https://247wallst.com/investing/2026/12/11/pfizer-pays-big-pharmas-highest-dividend-yield-and-trades-under-10-times-earnings-heres-where-its-headed/) |
| AbbVie | ~18× | 2,31 % | po Humiře zpět k růstu (Skyrizi, Rinvoq) | [24/7 Wall St. 21. 12.](https://247wallst.com/investing/2026/12/21/heres-what-300000-in-3-big-pharma-dividend-stocks-pays-retirees-each-month-in-2027/) |
| AstraZeneca | 20× (2027) | 2,03 % | růstová farma | [MarketScreener 18. 12.](https://www.marketscreener.com/quote/stock/ASTRAZENECA-PLC-11745/valuation/) |
| J&J | ~23× | 2,09 % | diverzifikovaná, růst | [24/7 Wall St. 21. 12.](https://247wallst.com/investing/2026/12/21/heres-what-300000-in-3-big-pharma-dividend-stocks-pays-retirees-each-month-in-2027/) |

[Fakt] Pfizer je nejlevnější v sektoru a se stejným profilem (LOE) jako BMS. Prémii mají jen firmy s viditelným růstem. Re-rating PFE k 13–15× potřebuje důkaz růstu po 2028, ne jen přežití útesu. [Názor]

**Násobky na zisk:** 8,9× EPS 2026, 9,5× 2027, 11,0× na konsenzus EPS 2028 před callem (2,43), 12,2× na BofA 2028 (2,19). EV/upr. EBITDA ~8,1×. BofA cíl 27 USD = 12,5× dno EPS 2028. Klienti HSBC uvažují 13–14× dno EPS ~2,25. [Fakt/Odhad, Python, [Investing.com – BofA](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-27-by-bofa-on-weak-fy27-outlook-93CH-5089457), log 2026-12 · HSBC 11. 12.]

**DCF (FCFE, náklady vlastního kapitálu 9 %):** FCFE 2027–29 9,5 / 8,5 / 9,5 mld. USD, pak 5 let růst 4 % a terminální 1 %. Hodnota **22,52 USD** (−16 %). Při Ke 8 % 25,87, při 10 % 19,92 USD. S „normalizovaným“ FCFE o ~2 mld. vyšším (bez licencí předem a restrukturalizací) vyjde **27,29 USD** při 9 % a 31,34 při 8 %. [Odhad, Python]

**Reverse DCF:** Cena 26,71 USD při Ke 9 % implikuje růst FCFE **~9 % ročně v letech 2030–34** po dnu 2028 (Ke 8 %: ~5 %; Ke 10 %: ~13 %). S normalizovaným FCFE stačí ~3,4 % při 9 %. Při nulovém růstu navždy potřebuje trh trvalé FCFE ~13,7 mld. USD (dnes ~9–10). Trh tedy nečeká ploché zisky navždy. Počítá s návratem k růstu, zhruba podle plánu managementu. [Odhad, Python]

**Scénáře (cíl k 12/2028 = P/E × upr. EPS 2029E + dividendy 2027–28):**

| Scénář | P | EPS 2027 / 28 / 29 | P/E | Cíl vč. div. | Výnos 2 roky | p. a. | Klíčový předpoklad |
|---|---|---|---|---|---|---|---|
| Bear | 25 % | 2,70 / 2,10 / 2,00 | 8,5× | **20,44 USD** | −23 % | −12,5 % | LOE hlouběji, MEVPRO/SOLIS/VESPER zklamou, MFN/Medicare v zákoně; dno se posune za 2028, trh čeká škrt dividendy |
| Base | 55 % | 2,80 / 2,30 / 2,45 | 11,5× | **31,62 USD** | +18 % | +8,8 % | guidance splněna, dno 2028 ~2,30 (mezi BofA 2,19 a konsenzem 2,43), od 2029 mírný růst, 1–2 úspěchy pipeline, dividenda drží |
| Bull | 20 % | 2,90 / 2,50 / 2,85 | 13× | **40,53 USD** | +52 % | +23,2 % | pozitivní MEVPRO-1, obezita konkurenceschopná, berobenatide schválen 2028, Elrexfio/Padcev/Nurtec nad plán; trh uvěří vysokému jednocifernému CAGR |
| **Vážený** | | | | **30,60 USD** | **+14,6 %** | **+7,0 %** | |

[Odhad, Python] Dividendy dělají 3,44 USD z cíle, tedy ~13 p. b. výnosu za 2 roky. Bez nich je base jen +5 % na ceně. [Odhad, Python]

**Citlivosti:** násobky −1× → 2,7 % p. a., +1× → 11,2 % p. a. Pravděpodobnosti 35/50/15 → 4,3 % p. a., 15/50/35 → 11,3 % p. a. Bear se škrtem dividendy o třetinu od 2028 → bear 19,87 USD, vážený 6,8 % p. a. [Odhad, Python]

**Srovnání s požadavkem:** vážených ~7,0 % p. a. je pod požadovanými 9–11 %. **Laťku 9 / 10 / 11 % splňuje cena pod 25,76 / 25,29 / 24,84 USD.** Hranice Buy (+50 % váženě za 2 roky) je **~20,40 USD**. +50 % dosahuje jen bull. [Odhad, Python]

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 23. 12. 2026 | Hawkeye | – | PFE +1,3 %: partnerství s HitGen (induced proximity), přes 250 mil. USD na program. Pro tezi malé |
| 17. 12. 2026 | Argus | Buy, **40 → 34 USD** ⬇️ | druhý škrt po výhledu 2027 |
| 16. 12. 2026 | Goldman Sachs | Neutral, **28 → 24 USD** ⬇️ | po výhledu 2027 |
| 16. 12. 2026 | Morgan Stanley | EW, **26 → 24 USD** ⬇️ | po výhledu 2027 |
| 16. 12. 2026 | BofA | Neutral, **28 → 27 USD** ⬇️ | EPS 2028 2,19 (konsenzus před callem 2,43), cíl = 12,5× dno, dividenda ~6,5 % drží cenu dole, málo katalyzátorů do pol. 2028 |
| 16. 12. 2026 | Guggenheim | Buy, 33 USD = | EPS 2027 2,87, tržby 59,7 mld.; klíčem je MEVPRO-1 v Q1 2027 |
| 15. 12. 2026 | HSBC (Kumar) | Buy, 35 USD = | VESPER-4/5 (4Q27) 64 → 51 %, −13 / +11 %; MEVPRO-1 43 → 41 %, ±4 %; otázka, co nahradí Ibrance, Xtandi a Eliquis, dostala tvrdší odpověď |
| 11. 12. 2026 | HSBC (klienti) | – | EU LO: „kitchen-sink“ dno EPS ~2,25 ve 2H28/1H29, 13–14×, podceněný pipeline. US L/S: nevěří obratu, vadí jim změna CFO |
| 10. 12. 2026 | HSBC (Kumar) | **Hold → Buy, 30 → 35 USD** ⬆️ | recovery násobek na dno 2028e, podceněná onkologie (atirmociclib, VEGF) a tilrekimig, obezita jen opce; EPS 2028e 2,66 (+9 % nad konsenzem); LOE 30 % tržeb 2028; koš „Self Help“ |
| 30. 11. 2026 | Jefferies | **36 → 37 USD** ⬆️ | – |
| 27. 11. 2026 | MS (Quant) | EW | č. 11 v US kvantovém screenu (Low PEG, R&D/MCap), slabé revize |
| 20. 11. 2026 | GS (HFTM) | – | v koši 50 největších shortů (4,1 mld. USD, 2 % floatu) |
| 19. 11. 2026 | GS (13F) | – | nově mezi největšími podváženími fondů |
| 9. 11. 2026 | SG | – | zvýšený výhled, farma jako defenzivní zdroj upgradů |

Zdroj: log 2026-12 · Hawkeye 23. 12., HSBC 10., 11. a 15. 12.; log 2026-11 · GS 19. a 20. 11., MS 27. 11., SG 9. 11.; dossier (web: [MarketBeat – Argus](https://www.marketbeat.com/instant-alerts/analyst-argus-has-lowered-expectations-for-pfizer-nyse-pfe-stock-price-2026-12-17/), [Investing.com – BofA](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-27-by-bofa-on-weak-fy27-outlook-93CH-5089457), [Investing.com – MS](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-24-by-morgan-stanley-on-2027-guidance-93CH-5089455), [MarketScreener – GS](https://www.marketscreener.com/news/goldman-sachs-adjusts-price-target-on-pfizer-to-24-from-28-ce7850dfd08df620), [Investing.com – Guggenheim](https://www.investing.com/news/analyst-ratings/guggenheim-reiterates-pfizer-stock-buy-rating-on-2027-guidance-release-93CH-5089657), [MarketScreener – Jefferies](https://www.marketscreener.com/news/jefferies-adjusts-pfizer-price-target-to-37-from-36-ce7851ded18ef220)). [Fakt]

**2. Sektor a témata (#patent-cliff, #us-drug-pricing, #glp1):**
- **#patent-cliff:** MS (18.–20. 12.): big pharma má v 2030 útes přes 200 mld. USD a ~60 mld. mezera zůstane i po koupi všech pokrytých biotechů. Pfizer má 30 % tržeb v LOE v 2028, nejvíc z US velkých farem po BMS a Merck (HSBC 10. 12.). Neúspěch milvexianu u BMS (14. 12.) zvyšuje konkurenční tlak po LOE Eliquisu. [Fakt/Názor, log 2026-12 · MS, HSBC 10. 12., `themes.md`]
- **#us-drug-pricing:** GS (9. 12.): rozšíření vyjednávání v Medicare a/nebo uzákonění MFN je téměř jistě součástí zdravotní dohody v 2027. HSBC: největší riziko z Kongresu je reforma PBM, MFN rizika se v 2026 zmírnila. TD Washington: reformy CMS konkrétnější hrozba než velká legislativa. Senát schválil balík s omezením PBM v Medicaidu bez přímého zásahu do cen (20. 12.). [Názor autorů/Fakt, log 2026-12, `themes.md`]
- **#glp1:** HSBC je medvědí na hodnotu trhu obezity (generika mimo US v 2027, US útes semaglutidu 2032, od 2029 cenová konkurence). Pro Pfizer je obezita podle HSBC jen opce navrch. Lilly v Japonsku schválila orální Foundayo (24. 12.), konkurence sílí. [Názor autora/Fakt, log 2026-12 · HSBC 10. 12., `themes.md`]
- **Sektorový positioning:** GS (17.–19. 11.) a Alpine (3. 11.) OW Health Care jako defenziva, BCA 12M strong buy. UBP (11. 11.) Healthcare UW, MS řadí EU Pharma na konec pro odraz trhu. GS (prosinec): revize zisků Health Care se za měsíc otočily do záporu, to je hlavní riziko sektoru. [Fakt, `house-views.md`, log 2026-12]

**3. Konsenzus vs. rozpory:**
- **Shoda:** všichni berou 2028 jako dno, dividendu jako podporu ceny a 2027 jako rok, kdy rozhodnou data. [Fakt]
- **Rozpor 1, hloubka dna:** BofA EPS 2028 2,19 USD vs. HSBC 2,66 (před výhledem) vs. klienti HSBC ~2,25. Rozdíl ~20 % je větší než celý rozdíl mezi mým bear a base. [Fakt]
- **Rozpor 2, rating:** HSBC Buy 35 a Jefferies 37 vs. GS a MS 24. Cíle se rozcházejí o 50 %. HSBC jde výslovně proti positioningu (GS 13F, shorty). [Fakt]
- **Pro tezi:** Rozpory potvrzují, že výsledek visí na násobku na dně a na datech 2027, ne na blízkých číslech. Můj base (11,5× na EPS 2029 2,45) leží mezi BofA (12,5× na 2,19 = 27) a HSBC (35). Nový argument: BofA přiznává, že bez katalyzátorů do pol. 2028 je akcie hlavně „dividendový dluhopis“, což sedí na můj pohled, že výnos tvoří hlavně dividenda. [Názor]

**4. Z grafů:** HSBC (15. 12., s. 14): v týdnu 2.–9. 12. se ceny big pharmy hýbaly skoro jen valuací, odhady 2027 stály, Pfizer −0,8 %. Exhibit 8: násobky farmy bez obezity jsou na historických maximech. Pfizer je mimo, což podporuje tezi „levný, protože bez růstu“. [Fakt/Názor, log 2026-12 · HSBC 15. 12.]

## Krok 10 – base rate check

- **Precedenty útesů u big pharmy:** Pfizer sám po LOE Lipitoru (2011–12), BMS po Plavixu, Merck kolem 2012, AbbVie po Humiře (2023). Společný vzorec: akcie v útesu obchodovaly na nízkých násobcích s vysokou dividendou. Re-rating přišel až s viditelným novým růstem: AbbVie díky Skyrizi a Rinvoq dnes ~18× (tabulka v kroku 9). [Fakt/Názor; historické výnosy těchto případů jsem nedohledal, proto bez čísel]
- **Negativní precedenty:** firmy, kterým pipeline nenahradila útes, zůstaly roky „value trap“. BMS dnes ~10× a po neúspěchu milvexianu −10 % za týden (24/7 Wall St. 20. 12.). [Fakt/Názor, [24/7 Wall St.](https://247wallst.com/investing/2026/12/20/retirees-who-bought-bristol-myers-for-the-dividend-just-lost-10-in-a-week-abbvie-holders-got-a-5-raise/)]
- **Úspěšnost studií:** HSBC dává klíčovým datům Pfizeru 30–51 %. To je v pásmu běžných pravděpodobností fáze 3 v onkologii a obezitě. [Fakt/Názor, log 2026-12 · HSBC 15. 12.]
- **Závěr:** Base rate nahrává mému base scénáři: nízký násobek drží, výnos tvoří dividenda a re-rating vyžaduje 2+ úspěchy pipeline. Pravděpodobnost bull 20 % je v souladu s tím, že alespoň dvě klíčová data z 2027 musí vyjít. [Názor]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Pipeline selže v 2027** (MEVPRO-1, SOLIS-1, VESPER-4/5). Pak chybí důvod pro návrat k růstu, násobek spadne k BMS a níž. Dopad: bear −23 %. [Odhad]
2. **LOE hlouběji nebo dno později než 2028.** Odhad už jednou vzrostl. Vyndaqel a Eliquis jsou téměř čistá marže. BofA je s EPS 2,19 už teď pod mým base. [Fakt/Odhad]
3. **Cenová regulace v US v 2027** (MFN v zákoně, rozšíření vyjednávání v Medicare, PBM). Dohoda s Bílým domem chrání jen částečně. [Názor]
4. **Dividenda:** FCF krytí ~1×, payout z EPS 2028 ~75–80 %. Pokud FCF spadne pod ~8 mld. USD, bude se dividenda financovat dluhem. Škrt by srazil akcii, protože ji drží hlavně dividendoví investoři. [Odhad]
5. **Kapitálová alokace:** další drahá akvizice financovaná dluhem nebo nové velké odpisy (historie Oxbryta, sigvotatug). [Názor]
6. **Covid a vakcíny:** Comirnaty a Paxlovid můžou klesat rychleji, Prevnar ztrácí podíl. [Fakt/Názor]
7. **Kurz:** USD/CZK. GS čeká 21,0 za 12 M, což by dolarovou pozici v CZK snížilo o ~8 %. MS čeká naopak silnější USD. [Fakt/Odhad, log 2026-12 · GS, MS]

**Nejsilnější protiargument:** Pfizer není levný, jen vypadá levně. FCF výnos 6 % je celý potřeba na dividendu, buyback není, dluh mírně roste a firma musí každý rok kupovat pipeline. Pokud obezita (pozdní vstup proti Lilly a Novo, levná generika mimo US) a onkologie nevyjdou, z „dividendového dluhopisu“ se stane „value trap“ se škrtem dividendy kolem 2029. Pak akcie skončí pod 20 USD i s dividendou. [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká až střední.** Rozptyl scénářů je středně široký (−23 až +52 %) a edge z kroku 2 je úzký a hlavně defenzivní. [Názor]
- **Rámec Tomáš: 0,5–1 %.** Dnes **0,8 %**, tedy v pásmu, ani pod-, ani převážená. [Odhad, `tools/portfolio.py` k 24. 12.]
- **Doporučení: držet, nepřikupovat, nevystupovat.** Důvody pro držení: malá pozice, beta 0,35 vyvažuje obranu a fintech (Tomáš má obranu 26 % a fintech 20 %), dividenda 6,4 % a levná opce na data 2027. Důvod proti: vážený výnos 7 % p. a. je pod laťkou 9–11 %. Proto **přikoupit (k ~1–1,5 %)** ke zvážení jen pod **~25 USD** (laťka) při potvrzeném výhledu 2. 2., nebo po pozitivním MEVPRO-1 a zachovaném výhledu. **Vystoupit** ke zvážení při splnění bodů „Vyvrátí“ (krok 13). Pokud Tomáš potřebuje hotovost na lepší nápad, PFE jde prodat jako první. [Názor]
- **Michal:** nedrží. Pfizer už má v ETF (CSPX, SPYY). Jako samostatná akcie s útesem, binární pipeline a dividendou krytou FCF jen ~1× se do jeho konzervativního portfolia (62 % ETF) nehodí. Pokud by chtěl dividendovou defenzivu, lepší je široký dividendový nebo zdravotnický ETF. **Nekupovat.** [Názor, `tools/portfolio.py`]

## Krok 13 – katalyzátory a monitoring

| Kdy | Událost | 🟢 Potvrdí | 🔴 Vyvrátí |
|---|---|---|---|
| 22. 1. 2027 | ex-dividenda 0,43 USD (výplata 5. 3.) | výplata beze změny | – |
| **2. 2. 2027** | [Q4 a FY 2026](https://web.quartr.com/m/events/791903) | FY 2026 upr. EPS **≥ 3,00**, výhled 2027 potvrzen (EPS **2,70–2,90**, tržby **58–61 mld.**), CFO 2026 **≥ 12 mld.** (FCF ≥ dividenda ~9,8 mld.), páka **≤ 2,7×** | snížení výhledu 2027 nebo EPS 2027 pod 2,70, FCF 2026 **< 9 mld.**, páka **> 2,8×**, jakákoli zmínka o „přehodnocení“ dividendy |
| **Q1 2027** | MEVPRO-1 (mevrometostat, prostata) | pozitivní primární cíl | negativní nebo další odklad |
| Q1–Q2 2027 | nové a akvírované produkty, Q1 výsledky | růst **≥ 20 % op.** | růst **< 15 %** |
| 2027 | Elrexfio (MM-5) FDA, Lyme vakcína, Litfulo vitiligo (2H) | schválení | zamítnutí |
| 2027 | konsenzus EPS 2028 | stabilní **≥ 2,30 USD** | pod **2,10 USD** |
| 2027 | cenová legislativa v US | jen PBM, bez MFN v zákoně | MFN nebo rozšíření vyjednávání v Medicare v zákoně |
| **2H 2027** | SOLIS-1 (amylin ± berobenatide) | úbytek srovnatelný s týdenními GLP-1 při měsíčním dávkování | slabá účinnost nebo snášenlivost |
| **4Q 2027** | VESPER-4/5, MEVPRO-2 | úspěch (HSBC +11 %) | neúspěch (HSBC −13 %) |
| 2028 | LOE Eliquisu v US, schválení berobenatide, dno EPS | EPS 2028 **≥ 2,30**, schválení včas | EPS 2028 **< 2,10** nebo posun dna do 2029 |
| 2028–29 | tilrekimig fáze 3 (vč. head-to-head s Dupixentem) | superiorita | selhání |

Zdroj: dossier, [Quartr guidance](https://web.quartr.com/m/events/828765), [Quartr Q3](https://web.quartr.com/m/sources/s83111558095401528579359), log 2026-12 · HSBC 10. a 15. 12., [MarketBeat](https://www.marketbeat.com/instant-alerts/guidance-pfizer-nyse-pfe-issues-fy-2027-earnings-guidance-2026-12-15/) (ex-date). Laťky jsou můj návrh. [Názor]

**Shrnutí Potvrdí / Vyvrátí:**
- **Potvrdí:** výhled 2027 potvrzen 2. 2. (EPS 2,70–2,90), FCF ≥ dividenda (~9,8 mld. USD) a páka ≤ 2,7×, pozitivní MEVPRO-1, nové produkty +≥ 20 %, konsenzus EPS 2028 ≥ 2,30, úspěch SOLIS-1 nebo VESPER-4/5.
- **Vyvrátí:** snížení výhledu 2027, FCF < 9 mld. nebo páka > 2,8×, náznak změny dividendy, konsenzus EPS 2028 < 2,10 nebo posun dna do 2029, negativní MEVPRO-1 spolu se slabým SOLIS-1, MFN v zákoně.

**KPI do dossieru:**
1. Upravené EPS a tržby proti výhledu 2027.
2. Nové a akvírované produkty: růst op. (cíl ~20 %).
3. Dopad LOE: ~5 mld. v 2027, ~7,5 mld. v 2028.
4. FCF vs. dividenda (~9,8 mld. USD) a hrubá páka (< 3×).
5. Upravená hrubá marže (2027 v polovině 70 %, 2028 o pár p. b. níž).
6. Pipeline milníky: MEVPRO-1/2, SOLIS-1, VESPER-4/5, schválení berobenatide.

**Cenové hranice:** pod ~24,8–25,8 USD akcie splní laťku 9–11 % p. a. Hranice Buy je ~20,4 USD. [Odhad, Python]

## Krok 14 – zdroje

- **Quartr:** [firma](https://web.quartr.com/m/companies/4144) · [Guidance 2027 (15. 12. 2026)](https://web.quartr.com/m/events/828765) (summary + transcript) · [Investor update 15. 12. (Elrexfio)](https://web.quartr.com/m/events/838863) · [Q3 2026 call](https://web.quartr.com/m/events/723766) · [Q3 2026 report](https://web.quartr.com/m/documents/3954615) · [Q2 2026](https://web.quartr.com/m/documents/3669699) · výroční data [FY25](https://web.quartr.com/m/documents/2938502), [FY24](https://web.quartr.com/m/documents/1856133), [FY23](https://web.quartr.com/m/documents/325921), [FY22](https://web.quartr.com/m/documents/214872), [FY21](https://web.quartr.com/m/documents/214873), [FY20](https://web.quartr.com/m/documents/214874), [FY19](https://web.quartr.com/m/documents/214875) · [Q4 2026 (2. 2. 2027)](https://web.quartr.com/m/events/791903)
- **Research log:** log 2026-12 · HSBC 10. 12. (Healthcare in 2027), HSBC 11. 12. (client feedback), HSBC 15. 12., GS 9. 12. (Top of Mind), MS 18.–20. 12., Hawkeye 16., 18. a 23. 12., TD Washington; log 2026-11 · GS 17.–20. 11., MS 16. a 27. 11., SG 9. 11., UBP a BCA 11. 11., Gavekal 9. a 20. 11.; `research/house-views.md`; `research/themes.md` (#us-drug-pricing / #patent-cliff, #glp1)
- **Web:** [GuruFocus 24. 12.](https://www.gurufocus.com/news/9271072/is-pfizer-pfe-overvalued-after-10-rally) · [MarketBeat 15. 12.](https://www.marketbeat.com/instant-alerts/guidance-pfizer-nyse-pfe-issues-fy-2027-earnings-guidance-2026-12-15/) · [Investing.com – Guggenheim 16. 12.](https://www.investing.com/news/analyst-ratings/guggenheim-reiterates-pfizer-stock-buy-rating-on-2027-guidance-release-93CH-5089657) · [Investing.com – BofA 16. 12.](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-27-by-bofa-on-weak-fy27-outlook-93CH-5089457) · [Investing.com – MS](https://www.investing.com/news/analyst-ratings/pfizer-stock-price-target-cut-to-24-by-morgan-stanley-on-2027-guidance-93CH-5089455) · [MarketScreener – GS](https://www.marketscreener.com/news/goldman-sachs-adjusts-price-target-on-pfizer-to-24-from-28-ce7850dfd08df620) · [MarketBeat – Argus](https://www.marketbeat.com/instant-alerts/analyst-argus-has-lowered-expectations-for-pfizer-nyse-pfe-stock-price-2026-12-17/) · [StockAnalysis](https://stockanalysis.com/stocks/pfe) · [StockAnalysis – historie](https://stockanalysis.com/stocks/pfe/history/) · [StockAnalysis – forecast (stav 21. 10.)](https://stockanalysis.com/stocks/pfe/forecast/) · [FourWeekMBA (Bourla)](https://fourweekmba.com/ai-pfizer-pfe-ceo-bourla-bought-1-0m-of-stock-flat-since/) · [Drug Discovery Trends (dohoda MFN/TrumpRx)](https://www.drugdiscoverytrends.com/pfizer-stock-jumps-14-as-trumprx-drug-pricing-deal-eases-tariff-fears/) · [Biotech Breakdowns (berobenatide, LOE)](https://biotechbreakdowns.substack.com/p/berobenatide-and-pfizers-patent-cliff) · [24/7 Wall St. 11. 12.](https://247wallst.com/investing/2026/12/11/pfizer-pays-big-pharmas-highest-dividend-yield-and-trades-under-10-times-earnings-heres-where-its-headed/) · [24/7 Wall St. 20. 12. (BMS)](https://247wallst.com/investing/2026/12/20/retirees-who-bought-bristol-myers-for-the-dividend-just-lost-10-in-a-week-abbvie-holders-got-a-5-raise/) · [24/7 Wall St. 21. 12. (peers)](https://247wallst.com/investing/2026/12/21/heres-what-300000-in-3-big-pharma-dividend-stocks-pays-retirees-each-month-in-2027/) · [MarketScreener – AZN](https://www.marketscreener.com/quote/stock/ASTRAZENECA-PLC-11745/valuation/)
- **Repo:** `companies/PFE/dossier.md`, `companies/PFE/valuation-v1.py`, `tools/portfolio.py` (ceny k 24. 12.), `state/prices.json`
- **Nedohledáno:** aktuální konsenzus cíle po 16. 12. (jen MarketBeat 15. 12.), konsenzus EPS 2027–28 po výhledu, podíl institucí a insiderů, profil splatností dluhu, auditor, RSI z úplných dat, historické výnosy precedentů útesů, implikovaný násobek Seagenu.

## Krok 15 – uložení

- `companies/PFE/deep-dive-v1.md` (tento soubor) a `companies/PFE/valuation-v1.py`.
- Dossier aktualizován (teze, scénáře, signál, KPI, katalyzátory, Potvrdí/Vyvrátí, odkaz na v1).
- Claude Doc: https://claude.ai/artifact/BgUnS9EGBTXU3ucENT5NaG
- `deep_dive_queue`, `last_deep_dive` v `universe.yaml` a `refresh_queue` (návrh: spouštěč Q4 2. 2. 2027) zapíše hlavní běh.

[Analýza uložena: companies/PFE/deep-dive-v1.md]
