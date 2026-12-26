# Deep dive: Vistra (VST) – v1 – 26. 12. 2026

_Claude Doc: https://claude.ai/artifact/4SjeXa29grwmPQKcvX1pEu_

## Verdikt

- **Signál:** 🟢 **Teze posílena: držet** (beze změny od 4. 12., deep dive ho potvrzuje). Žádný ⚡. U Michala nepřikupovat, pozice je v horní části rámce. Ke zvážení přikoupit by bylo až **pod ~137 USD** (hranice Buy, krok 9). Nad ~210 USD (vážený cíl) ke zvážení redukovat k ~2,5 %. [Názor]
- **Teze v jedné větě:** Trh za 148,74 USD (9,4% FCFbG yield na 2027, 9,0× EV/EBITDA) oceňuje Vistru, jako by Adj. FCFbG na akcii po 2027 skoro nerostl (reverse DCF: −0 až +3 % ročně při 11–12 %). Management přitom jen z podepsaných smluv a dnešních forwardů ukazuje cestu ze 14 na ~24 USD do 2030 a od 21. 12. má navíc 20leté PPA s Amazonem na 1 872 MW. Diskont za texaskou politiku a PJM je podle mě větší, než by odpovídalo tomu, jak málo zisku na nich reálně visí. Edge je střední: přísnější DCF po růstovém capexu dává jen 148–167 USD. [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 12/2028 = Adj. FCFbG na akcii 2029E / FCF yield + dividendy):** bear **118 USD** (−21 %, 25 %) · base **207 USD** (+39 %, 50 %) · bull **293 USD** (+97 %, 25 %). **Vážený cíl 206 USD = +38,6 % za 2 roky, ~17,7 % p. a.** [Odhad, Python]
- **Požadovaný výnos 11–14 % p. a.** (krok 8). Vážený výnos je nad pásmem, hranici Buy (+50 % váženě) ale nesplňuje. Laťku 11 / 12,5 / 14 % p. a. splňuje cena pod **167 / 163 / 159 USD**, hranice Buy je **≤ ~137 USD**. S yieldy o 1 p. b. vyššími (14/10,5/8,5 %) vážený výnos klesne na ~12,2 % p. a., tedy na spodek laťky. [Odhad, Python]
- **Velikost pozice:** Michal **3,7 %**, rámec **2–4 %** (konzervativní portfolio, ~62 % ETF, beta VST 1,4, conviction střední). Pozice je v horní části rámce, držet. Bear ubere Michalovi ~0,8 p. b. portfolia, bull přidá ~3,6 p. b. **Tomáš** VST nedrží. U něj by dávala smysl pozice **2–4 %** jako jediná sázka na US elektřinu (energie dnes 2 % přes VTS), ale vstup až pod ~137 USD nebo po vyjasnění Texasu (pol. 2027). [Názor, `tools/portfolio.py` k 24. 12., Python]
- **Co rozhodne:** konec lock-upu 5 mil. akcií Q-Generation (30. 1.), forma moratoria guvernérky Hinojosy (od 19. 1.), **výsledky Q4 25. 2. 2027** (potvrzení FCFbG 2027 4,3–5,1 mld., hedge 2028), texaská legislativa (do 31. 5.), aukce PJM 2030/31 v květnu 2027 (první bez cenového stropu) a další PPA (2. část Comanche Peak, uprate).

_Verze v1, předchozí verze neexistuje. Deep dive na povel Tomáše z chatu. Cena pro výpočty **148,74 USD** (close 24. 12. 2026, `state/prices.json`). Kurz USD/CZK 22,915 (ČNB 23. 12.). Váhy z `tools/portfolio.py` k 24. 12. Výpočty v `companies/VST/valuation-v1.py`. Analýza po PPA s Amazonem (21. 12.) a aukci PJM 2029/30 (22. 12.), před nástupem Hinojosy (19. 1. 2027) a Q4 (25. 2. 2027)._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Independent Power Producers & Energy Traders. ~50 GW výroby (jádro 6,4 GW, ~25 GW moderních paroplynů, uhlí, solár, baterie) + retail (TXU Energy aj.) [Fakt] | [Quartr](https://web.quartr.com/m/companies/3840), [Quartr s. 28](https://web.quartr.com/m/sources/s83222101142) |
| HQ, listing, ticker | Irving, Texas, USA. NYSE **VST**, S&P 500, ISIN US92840M1027 [Fakt] | [Quartr](https://web.quartr.com/m/companies/3840), `universe.yaml` |
| Cena, 52W low–high | **148,74 USD** (close 24. 12.). 52W **110,89–182,56 USD**, od minima +34 %, od maxima −19 %. Změna za 52 týdnů −8,5 % [Fakt, výpočet] | `state/prices.json`, [GuruFocus](https://www.gurufocus.com/stock/VST), [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/) |
| Market cap / EV | **50,3 mld. USD** (338 mil. akcií [Odhad] × 148,74). EV **72,7 mld.** s pro forma čistým dluhem 22,4 mld. (71,4 mld. po marginových depozitech). StockAnalysis uvádí 50,15 / 69,18 mld. [Fakt/Odhad, Python] | [Quartr s. 19](https://web.quartr.com/m/sources/s63480504406), [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/) |
| Free float / insideři | Float 317,8 mil. akcií, insideři **0,77 %**, instituce **82,1 %**. Kontrolní akcionář není (Vanguard 12,6 %, BlackRock 8,4 %, QIA 5,5 %, FMR 5,1 %) [Fakt] | [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/), [Quartr proxy](https://web.quartr.com/m/sources/s44328114178) |
| Tržby | TTM **20,6 mld. USD**. Q3 2026 6,35 mld. (Q3 2025 4,97). Tržby jsou zkreslené přeceněním zajištění, klíčová je Adj. EBITDA: 9M 2026 5,64 mld. (+35 %) [Fakt] | [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/), [Quartr](https://web.quartr.com/m/sources/s72256110184), [Quartr](https://web.quartr.com/m/sources/s66436788028) |
| Marže TTM (GAAP) | hrubá **41,5 %**, provozní **23,0 %**, čistá **13,2 %**, FCF **12,7 %** (FCF po veškerém capexu 2,6 mld.) [Fakt] | [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/) |
| Net debt / EBITDA | **2,8×** pro forma (2,6× po marginových depozitech) na střed EBITDA 2027 8,1 mld. Rating S&P BBB- / Fitch BBB- / Moody's Ba1, cíl BBB / Baa2 [Fakt] | [Quartr s. 19](https://web.quartr.com/m/sources/s63480504406), [Quartr s. 11](https://web.quartr.com/m/sources/s62129145127) |
| Násobky | **9,0× EV/EBITDA 2027** (střed guidance), **9,4 % FCFbG yield 2027** (14 USD/akcii), P/FCFbG 10,6×. Forward P/E **16,1×** (StockAnalysis) / 14,9× (GuruFocus) [Fakt/Odhad, Python] | [Quartr s. 12](https://web.quartr.com/m/sources/s83683220521), [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/), [GuruFocus](https://www.gurufocus.com/stock/VST) |
| CEO / CFO | Jim Burke (President & CEO), Kris Moldovan (CFO), Stacey Doré (strategie a vývoj) [Fakt] | [Quartr Q3 call](https://web.quartr.com/m/events/727815) |
| IR | [investor.vistracorp.com](https://investor.vistracorp.com) | – |
| Konsenzus | Strong Buy. Průměrný cíl **192,75 USD** (TipRanks, 16× Buy za 3 M, k 22. 12.), **198 USD** (TIKR, 18. 12.), **197,23 USD** (StockAnalysis, 25 analytiků, rozpětí 106–270, k 7. 12.). Upside +30 až +33 % [Fakt, výpočet] | [TipRanks](https://www.tipranks.com/news/vistra-stock-gains-6-5-on-amazon-deal-as-analysts-reaffirm-buy-ratings), [TIKR](https://www.tikr.com/blog/could-vistra-actually-climb-47-or-is-bank-of-america-totally-wrong), [StockAnalysis](https://stockanalysis.com/stocks/vst/forecast/) |
| Denní likvidita | 20denní průměr **4,74 mil. ks** ≈ **0,70 mld. USD** denně (1,4 % akcií). Vůči velikosti **průměrná až nadprůměrná** [Fakt/Odhad] | [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/) |
| RSI 14 / beta / short | RSI **64,1** (24. 12.), beta 5Y **1,40**, short interest 2,7 % akcií [Fakt] | [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/), [GuruFocus](https://www.gurufocus.com/stock/VST) (RSI 64,7) |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** existující pozice v `config/portfolio.yaml`. Michal drží 0,180 ks na Trading 212 (nákupka 127,50 USD), Tomáš VST nedrží. Do repa firma přišla z Quartr watchlistu (onboarding 21. 11. 2026). Datum nákupu v repu není. [Fakt, `portfolio.yaml`, dossier]
- **Proč je cena tam, kde je:** Po midterms (3. 11.) akcie spadla ze ~140 na 112,89 USD. Trh se bál moratoria na nová datacentra v Texasu, které slíbila guvernérka Hinojosa. KeyBanc 4. 11. snížila doporučení. [Fakt, dossier, log 2026-11 · MS 6. 11.] Od té doby +32 %. Táhly to Q3 (EBITDA +50 %), JV Bryant Ranch (2. 12.), rally „AI power“ a hlavně **20leté PPA s Amazonem na 1 872 MW z Beaver Valley** (21. 12., +6,4 %). Aukce PJM 2029/30 (22. 12.) skončila na stropu. [Fakt, dossier, [Vistra 8-K](https://www.sec.gov/Archives/edgar/data/0001692819/000114036126048913/ef20088225_ex99-1.htm)] Pořád je ale −19 % pod 52W maximem 182,56 a −8,5 % za rok. [Fakt, [GuruFocus](https://www.gurufocus.com/stock/VST), [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/)]
- **Trh firmy:** ERCOT i PJM v 2026 zlomily rekordy špičky (PJM ~168 GW, ERCOT ~91 GW). Vistra čeká růst spotřeby 4–6 % ročně v ERCOT a 2–3 % v PJM do 2030. [Fakt, [Quartr](https://web.quartr.com/m/sources/s94023131120860086731511), [Quartr](https://web.quartr.com/m/sources/s49334845852595408914386)] GS čeká kapacitu US datacenter +28 GW v 2027 a +52 GW v 2028. MS vidí výpadek energie pro DC ~80 GW v letech 2026–30. [Fakt, log 2026-11 · GS 24. 11., MS 22. 11.]
- **Výhled:** Forwardy se rozcházejí. PJM roste (listopad 2027/28 +8–11 %), ERCOT slábne (−1 až −2 %). [Fakt, log 2026-12 · MS 21. 12.] PJM aukce 2029/30 je 16,3 GW pod požadavkem spolehlivosti. Cenový strop platí jen do 2029/30, aukce na 2030/31 v květnu 2027 bude bez něj, pokud ho nikdo neprodlouží. [Fakt, [mgrid](https://mgrid.org/2026/12/22/pjms-2029-2030-capacity-auction-clears-at-the-337-83-cap-and-falls-16313-mw-short-of-its-reliability-requirement/), [Latitude Media](https://www.latitudemedia.com/news/a-hotly-contested-auction-caps-off-a-messy-year-at-pjm/)]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** VST je texaská sázka na datacentra s politickým rizikem. GS (6. a 20. 11.) říká, že investoři texaské IPP do pol. 2027 nechtějí. MS (21. 12.) v IPP preferuje CEG a upside VST čeká až po vyjasnění politiky. [Fakt, log 2026-11 · GS 6. 11., 20. 11.; log 2026-12 · MS 21. 12.] Trh proto platí 9,4% FCFbG yield na 2027. Reverse DCF při nákladu kapitálu 11 % a terminálním růstu 2,5 % vychází tak, že FCFbG na akcii v letech 2028–32 neroste vůbec (−0,1 % ročně). Při 12 % je to +2,7 %. [Odhad, Python]

**Co si myslím já:**
1. **Na Texasu visí míň, než trh počítá.** Texas tvoří necelých 40 % výrobních zisků (2018: 100 %). [Fakt, [Quartr](https://web.quartr.com/m/sources/s70799410047062985447083)] Výroba 2027 je zajištěná z 98 %, Texas na 100 % a za realizovanou cenu 51,34 USD/MWh proti forwardu 38,50. [Fakt, [Quartr s. 20](https://web.quartr.com/m/sources/s59833581105)] Navrhované moratorium cílí na **nová** schválení, ne na projekty s povolením nebo ve výstavbě. AWS u Comanche Peak se už staví. [Fakt, [Washington Monthly](https://washingtonmonthly.com/2026/12/24/democratic-governors-face-a-data-center-tightrope/), [Terminal Report](https://terminalreport.com/stories/texas-data-center-moratorium), [Quartr](https://web.quartr.com/m/sources/s72947071865262994271199)] Moratorium tedy hlavně brzdí budoucí upside v ERCOT, ne dnešní cash flow. [Názor]
2. **Růst do 2030 je z velké části podepsaný.** Meta (Perry, Davis-Besse) od 2027, AWS (Comanche Peak) s náběhem do 2032, Permian Peakers od 2028, Cogentrix s rostoucí akrecí v 2029–30. Outlook nepočítá se zotavením cen v ERCOT. [Fakt, [Quartr](https://web.quartr.com/m/sources/s59417488356414046485853), [Quartr](https://web.quartr.com/m/sources/s81506557595822057666011)] Nad to přišlo PPA s Amazonem na Beaver Valley. BMO ho odhaduje na ~264 mil. USD run-rate EBITDA od 2029. [Fakt, [Investing/BMO](https://www.investing.com/news/analyst-ratings/vistra-stock-price-target-raised-to-201-by-bmo-capital-on-nuclear-deal-93CH-5100389)]
3. **Buyback z dnešní ceny je silný motor.** Firma od 2021 stáhla ~172 mil. akcií za průměr ~39 USD, počet akcií je −30 %. Do 2030 jí po závazcích zbývá ~2 mld. USD ročně navíc k 1 mld. buybacku. [Fakt, [Quartr](https://web.quartr.com/m/sources/s91946153488121936729090), [Quartr](https://web.quartr.com/m/sources/s50904722173381131165562)]

**Kde je trh vedle (a kde ne):** Trh má pravdu, že ERCOT forwardy slábnou a že 2028 je v Texasu méně zajištěný. Burke sám říká, že je v ERCOT na 2028 „much less hedged“ než 78 %. [Fakt, [Quartr](https://web.quartr.com/m/sources/s47423009664138236458592)] Vedle je podle mě v tom, že cenu stavěl na nulovém růstu, i když hlavní růstové kusy jsou smluvní a mimo Texas. Moje base počítá FCFbG na akcii 2029 ~19,5 USD, o 3 % pod lineární cestou managementu (~20,1). Base přitom nepředpokládá re-rating, jen stejný yield 9,5 %. [Názor/Odhad, Python]

**Závěr:** Variant perception existuje (nulový implikovaný růst proti smluvnímu růstu), ale je střední, ne velká. Přísnější DCF na FCF po růstovém capexu (~2 mld. ročně) dává 148–167 USD při 11–12 %. Upside tedy stojí na tom, že růstový capex vydělá svých „mid-teens“ a že trh nezvedne požadovaný yield. Analýza pokračuje. [Názor/Odhad, Python]

## Krok 3 – byznys model

**Co firma dělá:** Vistra je největší konkurenční výrobce elektřiny v US. Po Cogentrixu (30. 10. 2026, 5 530 MW plynu) má ~50 GW. Jádro: Comanche Peak (TX, 2 400 MW), Beaver Valley (PA, 1 872 MW), Perry (OH, 1 268 MW), Davis-Besse (OH, 908 MW). [Fakt, [Quartr s. 6](https://web.quartr.com/m/sources/s52487295376), [Quartr s. 28](https://web.quartr.com/m/sources/s83222101142)] Integrovaný model: výroba prodává elektřinu a kapacitu na velkoobchodních trzích a retail (TXU Energy aj.) slouží jako přirozený hedge. [Fakt, [Quartr](https://web.quartr.com/m/sources/s63668321237)]

**Segmenty Q3 2026 (Adj. EBITDA):** Texas 1,227 mld. USD (Q3 2025: 784 mil.), East 979 mil. (719), Retail 98 mil. (37), West 76 mil. [Fakt, [Quartr](https://web.quartr.com/m/sources/s76111616943)]

**Jak vydělává (tři vrstvy):**
1. **Energie (merchant + zajištění):** výrobu prodává 1–3 roky dopředu. Zajištění k 30. 10.: 2026 ~100 %, 2027 ~98 %, 2028 ~78 %. Citlivost 2027 na +2,50 USD/MWh je jen +38 mil. USD, na −2,50 −17 mil. [Fakt, [Quartr s. 20](https://web.quartr.com/m/sources/s59833581105)] Klíčový posun: v Texasu má na 2027 zajištění o 754 mil. USD nad trhem, na Východě o 1 114 mil. pod trhem. Při převalení na 2028 tedy Texas tlačí dolů a Východ nahoru. [Fakt, tamtéž; Názor]
2. **Kapacita:** PJM 2026/27 ~12,9 GW za 329,17 USD/MW-den, 2029/30 12 529 MW za 337,83 = obojí ~1,55 mld. USD ročně. Kapacitní příjem z PJM je tedy do 2029/30 plochý na stropu. [Fakt, výpočet z [Quartr s. 21](https://web.quartr.com/m/sources/s77326679276), [Stocktitan 8-K](https://www.stocktitan.net/sec-filings/VST/8-k-vistra-corp-reports-material-event-fc408d1ebb70.html), Python]
3. **Dlouhá PPA (nová vrstva):** Meta (Perry, Davis-Besse, uprate), AWS (Comanche Peak), Amazon (Beaver Valley 1 872 MW na 20 let, od 1. 1. 2027, plně od 2029), Microsoft (Pulaski solar), New Era Energy & Digital (207 MW, 20 let), JV Bryant Ranch (486 MW, 15 let). [Fakt, [Quartr](https://web.quartr.com/m/sources/s86481388277965530892041), [Quartr](https://web.quartr.com/m/sources/s57088847468), dossier] Nenasmlouvané: 2. část Comanche Peak a uprate Comanche Peak. [Fakt, [Quartr](https://web.quartr.com/m/sources/s69856565746084949363930)]

**Moat:** Stávající zasíťovaná řiditelná kapacita v době, kdy jsou turbíny vyprodané do 2031–32 a nový plyn přijde hlavně 2028–30. [Fakt, log 2026-11 · Alpine 10. 11., Hawkeye 18. 11.; log 2026-12 · GS 3. 12.] PJM aukce 2029/30 je 16,3 GW pod požadavkem, nové výroby prošlo jen 1,3 GW. [Fakt, themes.md #us-power-demand 24. 12.] K tomu škála, retail a ověřená integrace akvizic. Moat ale **není cenový**: na merchant části rozhoduje forward a politika. [Názor]

**Sektorové metriky (IPP: zajištění, realizovaná cena vs. hub, spark spread, kapacitní pozice, podíl smluvních příjmů, dostupnost):**
- Komerční dostupnost Q3 94,8 % (92,7 %), výroba 65,5 TWh (58,1). [Fakt, [Quartr](https://web.quartr.com/m/sources/s56416056140)]
- Forwardy k 30. 10.: ERCOT North 2027 38,46 / 2028 44,87 USD/MWh, PJM West 70,75 / 75,41. Spark spread Texas 2027 18,41, East 34,13 USD/MWh. [Fakt, [Quartr s. 22](https://web.quartr.com/m/sources/s65263837720)]
- Replacement cost: Cogentrix za ~729 USD/kW proti nové výstavbě, kterou trh dnes nedokáže dodat před 2028–30. [Fakt, [Quartr s. 6](https://web.quartr.com/m/sources/s52487295376); Názor]

**Produkt a vnímání:** Zákazníci stojí o jádro i plyn, hyperscaleři podepisují 15–20leté smlouvy (Amazon, Meta, Microsoft, „přední AI lab“). [Fakt, dossier] Komunita u Comanche Peak přijala DC na town hallu dobře, podle Burkeho lidi nevadí DC vedle elektrárny. [Fakt/Názor managementu, [Quartr](https://web.quartr.com/m/sources/s49246371591076614424258)] Proti tomu: 79 % Texasanů v říjnovém průzkumu chce omezit počet DC. [Fakt, [Washington Monthly](https://washingtonmonthly.com/2026/12/24/democratic-governors-face-a-data-center-tightrope/)]

## Krok 4 – finance

| Rok | Adj. EBITDA (mld. USD) | Adj. FCFbG (mld.) | Konverze | GAAP čistý zisk | OCF | Buyback |
|---|---|---|---|---|---|---|
| 2023 | 4,09 | 2,44 | 60 % | 1,49 | 5,45 | 1,25 |
| 2024 | 5,64 | 2,88 | 51 % | 2,66 | 4,56 | 1,27 |
| 2025 | 5,91 | 3,59 | 61 % | 0,94 | 4,07 | 1,03 |
| 9M 2026 | 5,64 | – | – | 2,47 | 4,33 | 0,92 |
| 2026E | 7,1–7,5 | 4,3–4,7 | ~62 % | – | – | ≥1,0 |
| 2027E | 7,7–8,5 | 4,3–5,1 | ~58 % | – | – | ≥1,0 (model ~2,4) |

Zdroj: [Quartr s. 8](https://web.quartr.com/m/sources/s63102052320), [Quartr 10-K 2025](https://web.quartr.com/m/documents/2946275), [10-K 2024](https://web.quartr.com/m/documents/1857043), [10-K 2023](https://web.quartr.com/m/documents/330887), [Quartr Q3](https://web.quartr.com/m/sources/s85307019304), [Quartr](https://web.quartr.com/m/sources/s70877619095), konverze a 9M zisk Python / součet čtvrtletí. [Fakt/Odhad]

- **Kvalita zisku:** GAAP zisk skáče s přeceněním zajištění (2025 jen 0,94 mld. při EBITDA 5,9). Proto sleduju Adj. EBITDA a FCFbG. Konverze EBITDA na FCFbG je stabilně 50–62 %. [Fakt/Názor]
- **FCFbG na akcii:** 2025 10,39 USD, 2026 ~13, 2027 ~14, 2030 potenciál ~24 (+70 % 2027→2030). Předpoklad: buyback 1,2 mld. v 2027 i 2028 a zbytek volné hotovosti do buybacku za 134,61 USD, křivky k 2. 11. [Fakt, [Quartr s. 12](https://web.quartr.com/m/sources/s83683220521)] Za dnešních 148,74 USD by buyback stáhl méně akcií, cesta je tedy o pár procent nižší. [Odhad]
- **Poslední výsledky (Q3 2026, 6. 11.):** Adj. EBITDA 2,378 mld. (+50 % r/r), tržby 6,35 mld., čistý zisk 1,14 mld., EPS 3,23 USD. [Fakt, [Quartr](https://web.quartr.com/m/sources/s66436788028), [Quartr](https://web.quartr.com/m/sources/s72256110184)] **Přechodné:** odpis 269 mil. USD baterie Moss Landing, pojistné za Martin Lake (~100 mil. v 2026, ~74 mil. v 2027), extrémně horké léto. **Strukturální:** vyšší realizované ceny (+10 % za MWh), kapacitní platby v PJM, příspěvek Lotus a Cogentrix, rostoucí podíl PPA. [Fakt, [Quartr](https://web.quartr.com/m/sources/s62456066809), [Quartr](https://web.quartr.com/m/sources/s61906810314), [Quartr](https://web.quartr.com/m/sources/s78740594612816006119830)]
- **Jaderné PTC:** 162 mil. USD uznáno v 2026. Je to podpora při nízkých cenách (polštář pro bear). [Fakt, [Quartr](https://web.quartr.com/m/sources/s66672218116)]

## Krok 5 – alokace kapitálu

- **Rámec:** buyback ≥1 mld. USD ročně, dividendy ~300 mil. ročně, zbývá ~2,5 mld. autorizace do 2028 (v říjnu +1,5 mld.). Za 9M 2026 odkoupeno 5,96 mil. akcií za 918 mil. USD. [Fakt, [Quartr s. 11](https://web.quartr.com/m/sources/s62129145127), [Quartr](https://web.quartr.com/m/sources/s70877619095)] Dividendový výnos je jen ~0,6 %, návratnost jde hlavně přes buyback. [Odhad, Python]
- **Hurdle rate:** mid-teens % a víc na levered bázi. Kontrakty na stávajících aktivech mají skoro nulový capex. [Fakt, [Quartr](https://web.quartr.com/m/sources/s92815219551760543102168), [Quartr](https://web.quartr.com/m/sources/s81120354426082407440386)]
- **Capex 2027:** celkem ~3,15 mld. USD, upravený (údržba + palivo) ~1,65 mld. Růst: Helix ~500 mil., ostatní růst ~750 mil., solár a baterie ~250 mil. [Fakt, [Quartr s. 27](https://web.quartr.com/m/sources/s48315921943)] Firma se zavázala k 1 mld. USD do fondu Helix (KKR). [Fakt, [Quartr](https://web.quartr.com/m/sources/s51977276887)]
- **M&A – implikované násobky:**
  - **Cogentrix (10/2026):** čistá cena ~4,0 mld. USD (~729 USD/kW) vč. 5 mil. akcií za 185 USD = **~6,8× EBITDA 2027** podle firmy (EBITDA ~0,59 mld.). Cena je očištěná o daňové benefity a **bez úprav o převzatý dluh**. Pokud by se připočetl splacený převzatý dluh ~1,7 mld., vyšlo by ~9,7×. Přesné EV z podkladů nevím. Bez synergií firma čeká akreci FCFbG high-single-digit, v 2029–30 low-double-digit. [Fakt/Odhad, [Quartr s. 6](https://web.quartr.com/m/sources/s52487295376), [Quartr](https://web.quartr.com/m/sources/s77908844039), Python]
  - Prodej Casco Bay, Beaver Falls a Syracuse (754 MW, 8. 10.) a plánovaný prodej Rumford: čištění portfolia. [Fakt, [Quartr](https://web.quartr.com/m/sources/s77908844039)]
- **Hodnocení:** Track record je nadprůměrný. Buyback za průměr ~39 USD, akvizice Energy Harbor, Lotus a Cogentrix pod cenou nové výstavby. [Fakt, [Quartr](https://web.quartr.com/m/sources/s91946153488121936729090)] Riziko: další M&A financované dluhem v době vyšší páky. Burke ale přiznává, že laťka pro projekty roste, když jsou vlastní akcie levné. [Fakt, [Quartr](https://web.quartr.com/m/sources/s82903323672470872216202); Názor]

## Krok 6 – rozvaha

| Položka (pro forma Q3 2026) | mld. USD |
|---|---|
| Senior unsecured notes | 17,65 |
| Junior subordinated notes | 1,50 |
| Revolvery (čerpané) | 1,19 |
| Financování pohledávek | 1,38 |
| Forward repurchase obligations | 0,62 |
| Revenue bonds (Energy Harbor) | 0,43 |
| **Hrubý dluh** | **22,82** |
| Čistý dluh před / po marginových depozitech | 22,42 / 21,11 |
| Net debt / EBITDA 2027 (8,1) | 2,8× / 2,6× |

Zdroj: [Quartr s. 19](https://web.quartr.com/m/sources/s63480504406). [Fakt]

- **Likvidita:** 8,9 mld. USD k 30. 9., pro forma po Cogentrixu ~5,4 mld. Pohledávkové a repo linky jsou plně načerpané. [Fakt, [Quartr](https://web.quartr.com/m/sources/s50776883583), [Quartr](https://web.quartr.com/m/sources/s53087477813)]
- **Kdo drží dluh:** hlavně nezajištěné dluhopisy (IG trh, 4,0 mld. USD v IG indexu, OAS 113 bp). [Fakt, log 2026-11 · MS 19. 11.] Preferované akcie řady A splaceny 15. 10. a řady B 15. 12. z junior notes za 1,5 mld. [Fakt, [Quartr](https://web.quartr.com/m/sources/s57190659509)]
- **Splatnosti:** detailní profil z podkladů nemám. Doplnit z 10-K v Q4. [Fakt: nedohledáno]
- **Rating a cíl:** BBB- / BBB- / Ba1, cíl BBB / Baa2. Páka má klesat s růstem EBITDA. Upgrade Moody's na IG by zlevnil dluh. [Fakt, [Quartr](https://web.quartr.com/m/sources/s85533700031492131956803); Názor]
- **Riziko:** marginové požadavky při extrémech počasí. Uri (2/2021) stála Vistru ~1,6 mld. USD. [Fakt, [Power Engineering](https://www.power-eng.com/operations-maintenance/vistra-winter-storm-uri-caused-1-6b-negative-cash-flow-impact/)]

## Krok 7 – vlastnická struktura a governance

- **Akcionáři:** bez kontrolního akcionáře. Vanguard 12,6 %, BlackRock 8,4 %, Qatar Investment Authority 5,5 %, FMR 5,1 %. Q-Generation (prodávající Cogentrixu) má 5 mil. akcií (~1,5 %) s lock-upem do 30. 1. 2027 a nákupkou 185 USD. [Fakt, [Quartr proxy](https://web.quartr.com/m/sources/s44328114178), dossier · SEC 424B7 9. 11.; Python]
- **Board:** 11 členů, 10 nezávislých, oddělený předseda a CEO, každoroční volba, proxy access, jedna akcie = jeden hlas. [Fakt, [Quartr](https://web.quartr.com/m/sources/s84205429748), [Quartr](https://web.quartr.com/m/sources/s56923380112)]
- **Spřízněné strany:** od 1. 1. 2025 žádné transakce. [Fakt, [Quartr](https://web.quartr.com/m/sources/s65966007865)]
- **Auditor:** Deloitte, k ratifikaci na 2026, audit 2025 za 12,03 mil. USD. Změna auditora žádná. [Fakt, [Quartr](https://web.quartr.com/m/sources/s73562105319)]
- **Odměňování:** 91 % odměny CEO je výkonnostní, metriky Adj. EBITDA a FCFbG. Say-on-pay 2024 přes 97 %. [Fakt, [Quartr](https://web.quartr.com/m/sources/s74293039291)]
- **Insider trading 2026:** prodeje za ~27,5 mil. USD (~94 % přes plány 10b5-1, CFO Moldovan 20 tis. ks za 165 USD v říjnu), nákupy jen CEO Burke ~1,2 mil. USD (2 000 a 6 665 ks za ~135 USD v srpnu). Poslední: GC Moore prodala 200 ks za 150,01 (21. 12.). Netto prodeje jsou typické pro rutinní programy, nákup CEO pod 136 je slabý pozitivní signál. [Fakt, [Massive](https://massive.com/quote/vst/insider-trading), [Webull](https://www.webull.com/news/15501025857119232); Názor]
- **Hodnocení:** governance bez varovných signálů. [Názor]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** US 10Y ~5,03 % (24. 12.) + riziková prémie trhu ~4 % = ~9 % p. a. jako výnos pasivní alternativy (S&P 500). [Fakt: `state/prices.json`; Odhad: ERP]

**Rizikové faktory VST:**
1. **Politika a regulace (Texas + PJM)** – zvyšuje. Moratorium Hinojosy, jmenování PUCT, cenový strop a alokace nákladů v PJM, žaloby spotřebitelských advokátů. Rozhoduje se v horizontu 6–18 měsíců. [Fakt, [Gibson Dunn](https://www.gibsondunn.com/texas-data-center-critical-dates-and-procedures-following-the-2026-elections/), [Latitude Media](https://www.latitudemedia.com/news/a-hotly-contested-auction-caps-off-a-messy-year-at-pjm/)]
2. **Volatilita cash flow z merchant trhu** – zvyšuje, ale méně než dřív. 2027 je z 98 % zajištěná, podíl PPA roste. Management sám říká, že smluvní kniha „lowers the discount rate“. [Fakt, [Quartr s. 20](https://web.quartr.com/m/sources/s59833581105), [Quartr](https://web.quartr.com/m/sources/s68267539015332896723971)]
3. **Páka 2,8×** a extrémní počasí (Uri) – zvyšuje. Rating IG u 2 ze 3 agentur to tlumí. [Fakt]
4. **Sentiment k AI capexu** – zvyšuje. VST se obchoduje jako AI titul, HF ho v Q3 prodávaly (GS „falling star“). [Fakt, log 2026-11 · GS 20. 11.]
5. **Kvalita managementu a alokace kapitálu** – snižuje. Buyback za ~39 USD, levné akvizice, konzervativní guidance bez zotavení ERCOT. Likvidita akcie (S&P 500, 0,7 mld. USD denně) také snižuje. [Fakt/Názor]

**Požadovaný výnos:** Proti indexu přidávám ~2–3 p. b. za politiku a merchant riziko a ~1 p. b. za páku a AI sentiment. Zpátky ubírám ~1 p. b. za smluvní krytí a management. Vychází **11–14 % p. a.** (střed 12,5 %). [Názor]

**Horizont:** ~2 roky (do 12/2028). Texas se vyjasní do pol. 2027, PJM 2030/31 v květnu 2027, Beaver Valley PPA naběhne plně 1. 1. 2029 a do té doby uvidíme dvě sady ročních výsledků. [Názor]

## Krok 9 – valuace

**Trading multiples (peers):**

| Firma | EV/EBITDA 2027E | FCF yield 2027E | Fwd P/E | Zdroj |
|---|---|---|---|---|
| CEG | ~11,3× | ~6,6 % (DCF yield) | 18,7× (11. 12.) / ~23× (TIKR 21. 12.) | [Frontier Macro 14. 11.](https://frontiermacro.substack.com/p/scarce-power-cheap-stocks-who-gets), [StockAnalysis](https://stockanalysis.com/stocks/ceg/statistics/), [TIKR](https://www.tikr.com/blog/could-vistra-actually-climb-47-or-is-bank-of-america-totally-wrong) |
| **VST** | **9,0×** (dnes, střed guidance) | **9,4 %** | 16,1× / 14,9× | Python, [StockAnalysis](https://stockanalysis.com/stocks/vst/statistics/), [GuruFocus](https://www.gurufocus.com/stock/VST) |
| TLN | ~8,3× | ~11,2 % | 13,4× (27. 11.) | [Frontier Macro](https://frontiermacro.substack.com/p/scarce-power-cheap-stocks-who-gets), [StockAnalysis](https://stockanalysis.com/stocks/tln/statistics/) |
| NRG | ~7,8× | ~15 % | 11,2× (24. 12.) | [Frontier Macro](https://frontiermacro.substack.com/p/scarce-power-cheap-stocks-who-gets), [StockAnalysis](https://stockanalysis.com/stocks/nrg/statistics/) |

Frontier Macro má referenční data různá (VST ~8,6× k září). Čísla tedy nejsou plně srovnatelná. [Fakt] **Implikovaná cena VST** (EV/EBITDA 2027 × 8,1 mld. − 22,4 mld. čistého dluhu): NRG 7,8× → 121 USD, TLN 8,3× → 133, BofA peer 8,6× → 140, GS 10,0× → 173, CEG 11,3× → 204. [Odhad, Python] VST je mezi „levnými“ (NRG, TLN) a prémiovým CEG, blíž levným. Prémie CEG je za jádro a menší Texas. [Názor]

**Reverse DCF (Adj. FCFbG/akcii 2027 = 14 USD, terminál 2,5 %):** cena 148,74 implikuje růst FCFbG na akcii 2028–32 **−3,2 %** ročně při 10 %, **−0,1 %** při 11 %, **+2,7 %** při 12 % a **+5,5 %** při 13 %. Management ukazuje +19,7 % ročně do 2030. Hodnota při cestě managementu (pak 2,5 %) je 247 USD (11 %) / 220 USD (12 %), při polovičním růstu 9 % 211 / 188 USD. [Odhad, Python]

**Kontrolní DCF po růstovém capexu (base):** FCFbG 4,70 / 5,15 / 5,80 / 6,20 mld. (2027–30), pak +3 %, minus růstový capex 2,0 → 0,8 mld., terminál 2,5 %. Hodnota **191 / 167 / 148 / 133 USD** při 10 / 11 / 12 / 13 %. Tohle je přísnější pohled: nepočítá s výnosy z růstového capexu po 2032. Ukazuje, že dnešní cena je férová při ~12 %, ne hluboko podhodnocená. [Odhad, Python]

**Transakční srovnání:** Cogentrix ~6,8× EBITDA 2027 / 729 USD/kW (firma). VST jako celek dnes za ~9,0×, tedy dráž než soukromé plynové transakce. Rozdíl je jádro a PPA. [Fakt/Odhad]

**Tři scénáře (cíl k 12/2028 = FCFbG/akcii 2029E / FCF yield + dividendy 2027–28; buyback ze zbytku FCFbG po dividendách a růstovém capexu za průměr ceny a cíle):**

| Scénář | P | FCFbG 2027/28/29 (mld.) | Růstový capex | FCFbG/akcii 2029E | Yield | Cíl 12/2028 | Výnos 2 roky / p. a. |
|---|---|---|---|---|---|---|---|
| Bear | 25 % | 4,30 / 4,30 / 4,40 | 1,8 / 1,5 / 1,2 | 15,08 | 13,0 % | **118 USD** | −21 % / −11,0 % |
| Base | 50 % | 4,70 / 5,15 / 5,80 | 2,0 / 2,0 / 1,8 | 19,46 | 9,5 % | **207 USD** | +39 % / +17,9 % |
| Bull | 25 % | 4,90 / 5,70 / 6,60 | 2,0 / 2,2 / 2,0 | 21,85 | 7,5 % | **293 USD** | +97 % / +40,4 % |
| **Vážený** | | | | | | **206 USD** | **+38,6 % / +17,7 %** |

[Odhad, Python]

- **Bear:** Hinojosa vydá moratorium širší než jen na nová schválení, AWS u Comanche Peak se zdrží, ERCOT 2028 pod 40 USD/MWh, PJM politicky stlačí kapacitní ceny, AI capex brzdí. Drží jen podepsané smlouvy (Meta, AWS, Amazon). Yield 13 % je zhruba listopadové dno (112,89 / 14 = 12,4 %). [Odhad/Názor]
- **Base:** střed guidance 2027, náběh Meta, AWS, Permian Peakers a Cogentrix, Beaver Valley PPA +0,2 mld. FCF od 2029 (BMO ~264 mil. EBITDA). Texas jen „vyšší laťka“, forwardy beze změny, **bez re-ratingu** (yield 9,5 % ≈ dnešních 9,4 %). [Odhad]
- **Bull:** další PPA (2. část Comanche Peak, uprate, plyn v ERCOT), zotavení ERCOT, aukce PJM 2030/31 bez stropu výš, re-rating k 7,5 % (GS staví cíl 200 na 7% yield). [Odhad]

**Srovnání s požadovaným výnosem:** vážených **~17,7 % p. a.** vs. požadovaných **11–14 %**. Nad laťkou, pod hranicí Buy (+50 % za 2 roky = cena ≤ 137 USD). Cena pro laťku 11 / 12,5 / 14 %: **167 / 163 / 159 USD**. [Odhad, Python]

**Citlivost:** yieldy +1 p. b. → 187 USD, 12,2 % p. a.; +2 p. b. → 172 USD, 7,4 % p. a. Pravděpodobnosti 35/45/20 → 193 USD, 13,9 % p. a. Výsledek je citlivější na násobek než na zisky. Kontrolní DCF (148–167 USD) je pod scénáři, protože nepočítá s re-ratingem ani výnosy z růstového capexu. [Odhad, Python]

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 22. 12. 2026 | BofA (Singh) | Buy, **206 → 215 USD** ⬆️ | Peer EV/EBITDA zvýšen 8,1 → 8,6×, EBITDA zvýšena o Beaver Valley. TipRanks a TIKR uvádějí 201 → 206 (zřejmě krok 18.–21. 12.) [Fakt; web: [Investing](https://www.investing.com/news/analyst-ratings/bofa-raises-vistra-energy-stock-price-target-to-215-on-beaver-valley-deal-93CH-5099925), [TipRanks](https://www.tipranks.com/news/vistra-stock-gains-6-5-on-amazon-deal-as-analysts-reaffirm-buy-ratings)] |
| 22. 12. 2026 | BMO (Thalacker) | Outperform, **190 → 201 USD** ⬆️ | PPA Amazon ~264 mil. USD run-rate EBITDA do 2029. Vyvrací medvědí argument o „additionality“, IPP umí přesmluvnit stávající aktiva na delší dobu a za vyšší ceny [Fakt/Názor autora; web: [Investing](https://www.investing.com/news/analyst-ratings/vistra-stock-price-target-raised-to-201-by-bmo-capital-on-nuclear-deal-93CH-5100389)] |
| 22. 12. 2026 | Siebert Williams Shank (Sorbara) | Buy, 202 USD | PPA přidá přes 260 mil. USD ročně EBITDA při plném objemu [Fakt; web: [TipRanks](https://www.tipranks.com/news/vistra-stock-gains-6-5-on-amazon-deal-as-analysts-reaffirm-buy-ratings)] |
| 22. 12. 2026 | Scotiabank | 169 USD (rating zdroj neuvádí) | Texaská politika a titulky [Fakt; web: [Investing](https://www.investing.com/news/analyst-ratings/bofa-raises-vistra-energy-stock-price-target-to-215-on-beaver-valley-deal-93CH-5099925)] |
| 21. 12. 2026 | MS (Arcaro) | bez změny (OW, PT 211) | V IPP CEG nejlepší blízký setup, upside VST a TLN až po vyjasnění politiky v pol. 2027; JV Diamondback = silná exekuce [Názor autora; log 2026-12 · MS 21. 12.] |
| 15. 12. 2026 | Jefferies | Buy, **166 → 163 USD** ⬇️ | Na projekce FY2029 (Investing 22. 12. píše o zvýšení na 166, rozpor zdrojů) [Fakt; web: [TIKR](https://www.tikr.com/blog/could-vistra-actually-climb-47-or-is-bank-of-america-totally-wrong)] |
| 10. 12. 2026 | TD Cowen (Tucker) | Buy, **Best Idea 2027**, PT 218 (7. 12.) | AI poptávka předbíhá dodávky, těží stávající a plynová výroba [Názor autora; log 2026-12 · TD Cowen 10. 12., [StockAnalysis](https://stockanalysis.com/stocks/vst/forecast/)] |
| 7. 12. 2026 | Seaport (Storozynski) | Buy, 203 → 202 ⬇️ | – [Fakt; web: [StockAnalysis](https://stockanalysis.com/stocks/vst/forecast/)] |
| 4. 12. 2026 | GS (Mehta) | Buy (PT 200 z 6. 11.) | JV s Helix a Diamondback = první katalyzátor, EBITDA zatím nevýznamná; TLN dál nejpreferovanější IPP [log 2026-12 · GS 4. 12.] |
| 3. 12. 2026 | BofA / BMO / Bernstein | Buy 194 → 201 ⬆️ / 196 → 190 ⬇️ / Outperform 182 | – [web: [StockAnalysis](https://stockanalysis.com/stocks/vst/forecast/), dossier] |
| 22. 11. 2026 | MS (Powering AI) | OW, **224 → 211** ⬇️ | Ve výběru „What to Own“, výpadek energie pro DC ~80 GW [log 2026-11 · MS 22. 11.] |
| 20. 11. 2026 | GS (EUM Pulse, HFTM) | – | Bez blízkého katalyzátoru, HF rotují z IPP do regulovaných utilit [log 2026-11 · GS 20. 11.] |
| 8. 11. 2026 | MS (Thematics) | OW, PT 224 | „Buy the Drop“, hodnota stávajících aktiv ~180 USD [log 2026-11 · MS 8. 11.] |
| 6. 11. 2026 | GS (Mehta) | Buy, PT 200 | 10× EV/EBITDA, 7% FCF yield; investoři texaské IPP do pol. 2027 nekoupí [log 2026-11 · GS 6. 11.] |
| 4. 11. 2026 | KeyBanc | OW → Sector Weight ⬇️ | Akcie ten den −13,8 % [web: TIKR 12. 11., dossier] |

**2. Sektor a témata (`themes`: us-power-demand, ai-capex, us-permitting, natgas):**
- **Poptávka:** GS čeká kapacitu US DC +28 GW v 2027 a +52 GW v 2028, PJM/ERCOT/MISO 68 % přírůstku (log 2026-11 · GS 24. 11.). MS vidí výpadek ~80 GW 2026–30 (log 2026-11 · MS 22. 11.). GS Davenport: plynový baseload 2026–27 chybí, nový plyn až 2028–30 (log 2026-12 · GS 3. 12.). [Fakt]
- **Texas:** GS (3. 12.): Texas dá 20 % čistých přírůstků DC v 2027 a 27 % v 2028, moratorium by zasáhlo nové projekty. GS (9.–10. 12.): moratorium skončí přijetím zákona do května. JPM (2. 12.): DC se z Texasu přesunou do Louisiany a Severní Dakoty. TD (11. 12.): Batch Zero vyřadil jen 7,6 GW = pozitivní (themes.md #us-power-demand). [Fakt/Názor autorů]
- **PJM:** aukce 2029/30 na stropu 337,83, 16,3 GW pod požadavkem; forwardy PJM 2027/28 +8–11 % v listopadu (log 2026-12 · MS 21. 12., themes 24. 12.). [Fakt]
- **AI capex:** JPM 1,7 bil. USD capexu hyperscalerů v 2027, od 2028 zpomalení; Barclays riziko dražšího financování DC ve 2H27 (house-views, log 2026-12 · Hawkeye 3. 12.). [Fakt/Názor autorů]
- **Povolování a plyn:** BAAJA uzákoněna, implementace potrvá (log 2026-12 · GS 4. 12., Hawkeye 3. 12.). HH futures 2027 2,94 USD (log 2026-12 · GS 4. 12.). VST je na 2027 net short plyn −102 Bcf, nižší plyn mu mírně pomáhá (+0,25 USD/MMBtu = −25 mil. USD) [Fakt, [Quartr s. 20](https://web.quartr.com/m/sources/s59833581105)].

**3. Konsenzus vs. rozpory:**
- **Shoda:** všichni jmenovaní kromě KeyBanc jsou na Buy/OW. Cíle 163–218 USD (MS 211), průměr ~193–198. Shoda je i na tom, že PPA s Amazonem je důkaz přesmluvnění stávajících aktiv. [Fakt]
- **Rozpor v načasování:** MS Arcaro (21. 12.) a GS (6. a 20. 11.) říkají „počkat do pol. 2027“, TD Cowen (10. 12.) dává VST jako Best Idea 2027 hned. Uvnitř MS: Powering AI (22. 11.) VST ve „What to Own“, utility tým radí počkat. [Fakt]
- **Rozpor v preferenci IPP:** GS preferuje TLN, MS CEG, TD Cowen a MS Thematics VST. [Fakt]
- **Rozpor v cílech:** Jefferies 163 a Scotiabank 169 (texaská politika) proti BofA 215 a TD Cowen 218. Rozpětí 106–270. [Fakt]
- **Co z toho plyne:** konsenzus ~195 USD je blízko mé base (207) a pod váženým cílem (206) jen o kousek. Moje scénáře tak nejsou proti trhu analytiků, jsou proti trhu akcií (nulový implikovaný růst). Časování „po pol. 2027“ od MS a GS potvrzuje, že re-rating v base nepředpokládat. [Názor]

**4. Z grafů:** IEA: spotřeba DC cca 950 TWh v 2030 (log 2026-11 · graf 12). MS Asia (log 2026-12): power supply je jediný segment AI řetězce s P/E nad 10letým průměrem (cca +11 %), teze platí, ale ocenění je napjatější. [Fakt]

## Krok 10 – base rate check

- **Přesmluvnění jádra s hyperscalerem:** CEG má smluvně zajištěných 45 % jaderné a geotermální flotily (mj. Meta Clinton 1,1 GW od 6/2027) a nese prémii ~11,3× EV/EBITDA 2027 proti ~8–9× u VST a TLN. [Fakt: log 2026-12 · MS 21. 12., themes.md 22. 12., [Frontier Macro](https://frontiermacro.substack.com/p/scarce-power-cheap-stocks-who-gets)] Trh tedy smluvní krytí odměňuje vyšším násobkem. [Názor] Pro VST je Beaver Valley třetí velký jaderný kontrakt (po AWS u Comanche Peak a Metě u Perry a Davis-Besse). Precedent mluví pro postupné snižování diskontu, ne skok. [Názor]
- **Merchant IPP s pákou v propadu cen:** předchůdce Vistry Energy Future Holdings (TXU) zkrachoval v 2014 po LBO, když spadly ceny plynu a elektřiny v Texasu. Vistra z něj vzešla v 2016. [Fakt, [Fortune 2014](https://fortune.com/2014/02/21/the-death-of-private-equitys-largest-deal/)] Uri (2021) stála ~1,6 mld. USD. [Fakt, [Power Engineering](https://www.power-eng.com/operations-maintenance/vistra-winter-storm-uri-caused-1-6b-negative-cash-flow-impact/)] Dnes je páka 2,8× a zajištění 98 %, ne LBO. Riziko je reálné, ale menšího řádu. [Názor]
- **Politické zásahy do trhu s elektřinou:** PJM běží s cenovým stropem (schválen jen do 2029/30), FERC odmítl alokaci nákladů na DC i plán omezování velkých odběrů. Aukce 2029/30 přesto znovu skončila na stropu (podle titulku q08 počtvrté po sobě). Zásahy zatím stlačily upside, ne stávající smlouvy. [Fakt, [Latitude Media](https://www.latitudemedia.com/news/a-hotly-contested-auction-caps-off-a-messy-year-at-pjm/), [q08](https://q08.org/p/2026-10-26-pjm-s-december-capacity-auction-will-clear-at-its-price-cap-for-a-fourth-straigh-5fyj18); Názor]
- **Úspěšnost:** z precedentů (CEG s vysokým smluvním krytím vs. EFH s pákou a merchant expozicí) vychází, že IPP s rostoucím podílem dlouhých smluv a nižší pákou dopadly výrazně líp. VST je dnes v té lepší skupině, ale ne tak daleko jako CEG. [Názor]

## Krok 11 – rizika a nejsilnější protiargument

1. **Texaská politika (nejvyšší):** Hinojosa od 19. 1. může vydat moratorium s nejasným rozsahem a jmenovat regulátory PUCT. Burke přiznal, že moratorium by bylo „problematic“ i pro Comanche Peak. [Fakt, [Gibson Dunn](https://www.gibsondunn.com/texas-data-center-critical-dates-and-procedures-following-the-2026-elections/), [Quartr](https://web.quartr.com/m/sources/s72947071865262994271199)]
2. **ERCOT forwardy a 2028:** Texas 2027 je zajištěn za 51 USD/MWh proti forwardu 38,50. Při převalení na 2028 (forward 44,87 k 30. 10., v listopadu −2 %) hrozí pokles texaské marže, pokud se nezačne připojovat zátěž. [Fakt, [Quartr s. 20](https://web.quartr.com/m/sources/s59833581105), [Quartr s. 22](https://web.quartr.com/m/sources/s65263837720), log 2026-12 · MS 21. 12.]
3. **PJM regulace:** strop do 2029/30, aukce 2030/31 v květnu 2027 bez stropu, pokud ho neprodlouží. Spotřebitelští advokáti žalují PJM, guvernéři chtějí víc moci. Může to jít oběma směry. [Fakt, [Latitude Media](https://www.latitudemedia.com/news/a-hotly-contested-auction-caps-off-a-messy-year-at-pjm/)]
4. **AI capex a sentiment:** JPM čeká zpomalení capexu od 2028, AI power tituly padají s AI výprodeji (GEV −13 % za týden v prosinci). [Fakt, house-views, log 2026-12 · GS 11. 12.]
5. **Převis nabídky:** lock-up 5 mil. akcií (1,5 %, ~1,1 dne objemu) 30. 1. 2027, nákupka prodávajícího 185 USD. Malé, ale v citlivém týdnu po nástupu Hinojosy. [Fakt/Odhad, Python]
6. **Páka a M&A:** 2,8×, Moody's Ba1. Další dluhová akvizice by zvedla riziko. [Fakt]
7. **Provoz a počasí:** Uri-typ událost, výpadky (Martin Lake), Moss Landing (sanace ~175 mil.). [Fakt, [Quartr](https://web.quartr.com/m/sources/s62456066809)]
8. **Sazby a měna:** 10Y ~5 % tlačí na utility. Michal nese USD/CZK riziko. [Fakt]

**Nejsilnější protiargument:** Dnešní cena už není levná na přísnější metriku. FCFbG je **před** růstovým capexem ~2 mld. ročně. Na FCF po něm vychází férová hodnota 148–167 USD při 11–12 %, tedy kolem dnešní ceny. Velká část cesty „14 → 24 USD“ je buyback a ten při vyšší ceně akcií dává méně. Pokud se k tomu Texas nevyjasní do pol. 2027 a ERCOT 2028 zůstane pod 45 USD, trh bude dál platit ~10–12% yield a akcie může stát na místě dva roky, zatímco ETF vydělá ~9 % ročně. [Názor/Odhad, Python]

## Krok 12 – conviction a velikost pozice

- **Conviction: střední.** Rozptyl scénářů −21 % až +97 % je široký. Edge (nulový implikovaný růst vs. smluvní růst) je reálný, ale přísnější DCF ho zužuje. [Názor]
- **Michal (konzervativní portfolio, ~62 % ETF):** rámec **2–4 %**. Dnes **3,7 %** (`tools/portfolio.py`, 24. 12.), P&L +16,7 % v USD. Pozice je v horní části rámce, **ne převážená**. Držet, nepřikupovat. Nad ~210 USD (vážený cíl) nebo nad 4,5 % váhy ke zvážení redukovat k ~2,5 %. Dopad na Michalovo portfolio: bear −0,8 p. b., base +1,4 p. b., bull +3,6 p. b. [Názor, Python]
- **Tomáš (VST nedrží):** jeho portfolio je koncentrované na obranu, fintech a farmacii, energie jen 2 % (VTS). VST by diverzifikovala na téma US elektřiny. Rámec by byl **2–4 %**. Vstup ale až pod hranicí Buy **~137 USD** nebo po vyjasnění Texasu (květen 2027) při ceně do ~160. Dnes za 148,74 splňuje laťku, ne Buy. [Názor]

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Na co se dívat |
|---|---|---|
| leden 2027 | ERCOT/PUCT po auditech DC, Batch Zero | rozsah schválené zátěže, nový termín PGRR 145 (9. 4. se nestihne) |
| 12. 1. 2027 | začátek 90. texaského zákonodárného sboru (do 31. 5.) | návrhy zákonů k DC (HB 928, SB 296, SB 35/36), podávání do 12. 3. |
| 19. 1. 2027 | nástup guvernérky Hinojosy | forma moratoria (jen nová schválení vs. širší), jmenování PUCT |
| 30. 1. 2027 | konec lock-upu 5 mil. akcií Q-Generation | blokový prodej, reakce ceny |
| **25. 2. 2027** | [Výsledky Q4 2026](https://web.quartr.com/m/events/795456) | potvrzení FCFbG 2027, hedge 2028, aktualizace cesty k 2030, nová PPA |
| březen 2027 | PJM záložní nákup (RBP) a návrh FERC | podmínky, alokace nákladů |
| květen 2027 | aukce PJM 2030/31 | strop prodloužen? cena vs. 337,83 |
| 2027 | další PPA (2. část Comanche Peak, uprate CP, plyn ERCOT), Bryant Ranch FID | MW a ekonomika |
| 1. 1. 2029 | plný objem Beaver Valley PPA | příspěvek ~264 mil. EBITDA (BMO) |

**Potvrdí:**
- Q4 (25. 2.): FCFbG 2027 potvrzena v 4,3–5,1 mld. (střed ≥ 4,7) a cesta k ~24 USD/akcii 2030 nesnížena.
- Hedge 2028 ≥ 85 % (z 78 %) za ceny nad forwardem, nebo ERCOT North 2028 forward ≥ 45 USD/MWh.
- Moratorium Hinojosy jen na nová schválení, s výjimkou co-located / rozestavěných projektů (Comanche Peak AWS).
- Další PPA ≥ 1 GW do konce 2027 (2. část Comanche Peak, uprate, plyn v ERCOT).
- Aukce PJM 2030/31 ≥ 300 USD/MW-den bez politického škrtu.
- Buyback ≥ 1 mld. USD v 2027, páka pod 2,8×, upgrade Moody's na Baa3.

**Vyvrátí:**
- Moratorium nebo zákon, který zasáhne projekty s povolením / ve výstavbě, nebo zpoždění AWS u Comanche Peak.
- Snížení guidance FCFbG 2027 pod 4,3 mld. nebo cesta k 2030 pod ~20 USD/akcii.
- ERCOT North 2028 forward pod 40 USD/MWh při hedgi 2028 pod 85 %.
- Prodloužení stropu PJM na nižší úrovni (pod ~250 USD/MW-den) nebo přenesení nákladů DC na výrobce.
- Dluhová akvizice nad ~10× EBITDA nebo páka nad 3,2×.
- Definitivní rozbití teze: kombinace moratoria se zpětným dopadem a FCFbG/akcii 2028 pod 15 USD.

## Krok 14 – zdroje

- **Quartr:** [firma](https://web.quartr.com/m/companies/3840) · [Q3 2026 event](https://web.quartr.com/m/events/727815) · [Q3 2026 slides](https://web.quartr.com/m/documents/4247613) · [Q3 10-Q](https://web.quartr.com/m/documents/3978592) · [10-K 2025](https://web.quartr.com/m/documents/2946275) · [10-K 2024](https://web.quartr.com/m/documents/1857043) · [10-K 2023](https://web.quartr.com/m/documents/330887) · [Proxy 2026](https://web.quartr.com/m/events/609278) · [Q4 2026 (25. 2. 2027)](https://web.quartr.com/m/events/795456); citace z Q3 callu a slajdů s odkazy výše.
- **Research log:** log 2026-11 (GS 6., 20. a 24. 11., MS 4., 6., 8., 19. a 22. 11., Alpine, Hawkeye, KeyBanc přes TIKR) · log 2026-12 (GS 3., 4., 9.–11. 12., MS 21. 12., TD Cowen 10. 12., TD 11. 12., JPM 2. 12., Hawkeye 2.–24. 12., Barclays přes Hawkeye 3. 12.) · `research/house-views.md` · `research/themes.md` (#us-power-demand, #us-permitting, #natgas, #ai-capex) · dossier VST.
- **Web:** [StockAnalysis VST](https://stockanalysis.com/stocks/vst/statistics/) · [StockAnalysis forecast](https://stockanalysis.com/stocks/vst/forecast/) · [GuruFocus](https://www.gurufocus.com/stock/VST) · [TIKR 21. 12.](https://www.tikr.com/blog/could-vistra-actually-climb-47-or-is-bank-of-america-totally-wrong) · [Investing – BofA](https://www.investing.com/news/analyst-ratings/bofa-raises-vistra-energy-stock-price-target-to-215-on-beaver-valley-deal-93CH-5099925) · [Investing – BMO](https://www.investing.com/news/analyst-ratings/vistra-stock-price-target-raised-to-201-by-bmo-capital-on-nuclear-deal-93CH-5100389) · [TipRanks](https://www.tipranks.com/news/vistra-stock-gains-6-5-on-amazon-deal-as-analysts-reaffirm-buy-ratings) · [Frontier Macro 14. 11.](https://frontiermacro.substack.com/p/scarce-power-cheap-stocks-who-gets) · [StockAnalysis CEG](https://stockanalysis.com/stocks/ceg/statistics/) · [TLN](https://stockanalysis.com/stocks/tln/statistics/) · [NRG](https://stockanalysis.com/stocks/nrg/statistics/) · [Gibson Dunn](https://www.gibsondunn.com/texas-data-center-critical-dates-and-procedures-following-the-2026-elections/) · [DCD](https://www.datacenterdynamics.com/en/news/texas-governor-elect-gina-hinojosa-promises-continued-data-center-moratorium-further-legislation/) · [Washington Monthly 24. 12.](https://washingtonmonthly.com/2026/12/24/democratic-governors-face-a-data-center-tightrope/) · [Terminal Report](https://terminalreport.com/stories/texas-data-center-moratorium) · [Latitude Media 16. 12.](https://www.latitudemedia.com/news/a-hotly-contested-auction-caps-off-a-messy-year-at-pjm/) · [mgrid 22. 12.](https://mgrid.org/2026/12/22/pjms-2029-2030-capacity-auction-clears-at-the-337-83-cap-and-falls-16313-mw-short-of-its-reliability-requirement/) · [Stocktitan 8-K PJM](https://www.stocktitan.net/sec-filings/VST/8-k-vistra-corp-reports-material-event-fc408d1ebb70.html) · [Vistra 8-K Amazon](https://www.sec.gov/Archives/edgar/data/0001692819/000114036126048913/ef20088225_ex99-1.htm) · [Massive – insider](https://massive.com/quote/vst/insider-trading) · [Webull – nákup CEO](https://www.webull.com/news/15501025857119232) · [Power Engineering – Uri](https://www.power-eng.com/operations-maintenance/vistra-winter-storm-uri-caused-1-6b-negative-cash-flow-impact/) · [Fortune 2014 – EFH](https://fortune.com/2014/02/21/the-death-of-private-equitys-largest-deal/) · [Pexapark](https://pexapark.com/blog/ercot-demand-outlook-stabilizes-after-sharp-data-center-driven-cuts/)
- **Výpočty:** `companies/VST/valuation-v1.py`, `tools/portfolio.py` (24. 12.).
- **Nedohledáno:** aktuální forwardy ERCOT/PJM k prosinci (jen 30. 10. z Quartru a listopadové změny MS), splatnosti dluhu, cena PPA s Amazonem, aktuální EV/EBITDA 2027E peers (jen 14. 11.).

## Krok 15 – uložení

- `companies/VST/deep-dive-v1.md`, `companies/VST/valuation-v1.py`.
- Dossier aktualizován (teze, scénáře, signál, KPI, katalyzátory, Potvrdí/Vyvrátí, Deník změn).
- Claude Doc: https://claude.ai/artifact/4SjeXa29grwmPQKcvX1pEu
- `deep_dive_queue` a `last_deep_dive` v `universe.yaml` zapíše hlavní běh.

[Analýza uložena: companies/VST/deep-dive-v1.md]
