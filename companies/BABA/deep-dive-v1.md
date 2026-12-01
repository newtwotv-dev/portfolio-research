# Deep dive: Alibaba Group (BABA) – v1 – 1. 12. 2026

_Druhá ve frontě deep dive (po IOVA). Verze v1, předchozí verze neexistuje. Cena pro výpočty **88,16 USD** (close 30. 11. 2026, `state/prices.json`). Váhy z `tools/portfolio.py` k 30. 11. (kurzy ČNB 30. 11.). Výpočty jsou v `companies/BABA/valuation-v1.py`. Fiskální rok Alibaby končí 31. 3.: FQ2 FY27 = červenec–září 2026, FY28 = duben 2027 – březen 2028. Analýzu dělám po FQ2 FY27, po zařazení Apexu na Entity List a před koncem příměří US–Čína (10.–11. 1. 2027)._

## Verdikt

- **Signál:** 🟡 **Sledovat: držet, přikupovat jen podmíněně** (beze změny od 20. 11.). K tomu ⚡ **ke zvážení přikoupit k ~6 %**, ale až pod **~80 USD** nebo po 🟢 spouštěčích z kroku 13 (prodloužené příměří, detailní pravidla BIS mírnější, cloud ve FQ3 ≥45 %, masová výroba V900 v 1Q27). [Názor]
- **Teze v jedné větě:** Trh za 88 USD (P/E FY28 9,7×) platí zhruba jen e-commerce, Ant, investice a hotovost. Za AI cloud, který roste o 53 % s maržemi 14,5 % a v Číně má největší podíl, platí přes reverse SOTP **~0–36 mld. USD, tedy 0–1× letošní tržby**. Tohle podcenění je skutečné. Trh ale neplatí za cloud ze slepoty: do 2H 2028 bude FCF záporný, US exportní kontroly sílí (Apex na Entity List 23. 11.) a bear scénář je hluboký. Výsledkem je atraktivní, ale velmi široké rozdělení výnosů. [Názor/Odhad, Python]
- **Scénáře (horizont ~2 roky, cíl k 12/2028 = SOTP na FY2030E, USD/CNY 6,60):** bear **45,0 USD** (−49 %, 30 %) · base **135,5 USD** (+54 %, 50 %) · bull **238,4 USD** (+170 %, 20 %). **Vážený cíl 128,9 USD = +46 % (s dividendami +49 %) za 25 měsíců, ~21 % p. a.** [Odhad, Python]
- **Požadovaný výnos 14–17 % p. a.** Vážený výnos je **nad laťkou**, hranici Buy (+50 % váženě) ale těsně nesplňuje. Ta vychází při ceně **≤ 85,9 USD**, a pro laťku 14 / 15,5 / 17 % p. a. stačí cena pod **99,8 / 97,1 / 94,5 USD**. Výsledek je hodně citlivý na pravděpodobnosti: při 40/45/15 klesne na 14,5 % p. a. [Odhad]
- **Velikost pozice:** Tomáš má rámec **4–6 %** (conviction středně nízká). Dnes **4,5 %**, tedy v rámci, ve spodní polovině. Čína je v portfoliu jen přes BABA (4 %). Bear by při dnešní váze ubral ~2,2 p. b. portfolia, bull by přidal ~7,7 p. b. Michal BABA nedrží a jako jednotlivou akcii ji do konzervativního portfolia nedoporučuji (Čínu má nepřímo v ACWI ETF). [Názor, `tools/portfolio.py`]
- **Co rozhodne:** konec příměří z Busanu (**10.–11. 1. 2027**) a detailní pravidla BIS, masová výroba T-Head Zhenwu V900 (**1Q 2027**), výsledky **FQ3 FY27 18. 3. 2027** (růst cloudu, capex, ztráty quick commerce) a formální revize cíle 20 GW a capex plánu.

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Broadline Retail (GICS). Čínský e-commerce (Taobao/Tmall, quick commerce), AI cloud a čipy (Alibaba Cloud, T-Head), AI modely a aplikace (Qwen), mezinárodní obchod (AliExpress, Trendyol, Lazada), ostatní (Amap, Alibaba Health, Cainiao) [Fakt] | [Quartr](https://web.quartr.com/m/companies/3609), [Quartr 6-K segmenty](https://web.quartr.com/m/sources/s52366771818) |
| HQ, listing, ticker | Chang-čou, holding na Kajmanech. NYSE **BABA** (1 ADS = 8 akcií), HKEX **9988** (HKD) a 89988 (RMB), ISIN US01609W1027 [Fakt] | [Quartr 6-K](https://web.quartr.com/m/sources/s84943482235), `universe.yaml` |
| Cena, 52W | **88,16 USD** (30. 11., −1,9 % d/d). 52W **80,96–181,10 USD** (StockAnalysis k 25. 11.), tedy −51 % od maxima. Za rok −45 %, od začátku roku −40 % (k 19. 11.) [Fakt]. Dossier uvádí horní hranici 192,33 (eToro), rozdíl je zřejmě daný oknem | `state/prices.json`, [StockAnalysis](https://stockanalysis.com/stocks/baba/), [24/7 Wall St](https://247wallst.com/investing/2026/11/19/with-alibaba-stock-down-45-in-the-last-year-michael-burry-reveals-the-price-hed-buy/) |
| Akcie, market cap | 19,36 mld. akcií (18,671 mld. k 30. 6. + 710 mil. z placingu − 18 mil. odkupů), zředěně ~19,6 mld. = **2,45 mld. ADS**. **Market cap ~216 mld. USD** [Fakt/výpočet] | [Quartr FQ1](https://web.quartr.com/m/documents/3688993), [Alibaba – placing](https://www.alibabagroup.com/en-US/document-2028384807859257344), `valuation-v1.py` |
| EV | Čistá hotovost 220,7 mld. CNY (32,9 mld. USD), menšiny a mezzanine 63,7 mld. CNY → **EV ~193 mld. USD**. Navíc strategické investice ~51 mld. USD účetně a podíl 33 % v Ant [Fakt/výpočet] | [Quartr 6-K rozvaha](https://web.quartr.com/m/sources/s56344613682), `valuation-v1.py` |
| Tržby | TTM (FQ3 FY26–FQ2 FY27) **1 068,7 mld. CNY** (~160 mld. USD). FY2026 1 023,7 mld. (+2,7 %). FQ2 FY27 271,5 mld. (+10 %) [Fakt] | [Quartr financials](https://web.quartr.com/m/documents/4039483), [FY26](https://web.quartr.com/m/documents/3351110) |
| Marže | TTM: hrubá **37,9 %**, GAAP EBIT **5,1 %** (54,1 mld.), čistá 10,7 % (nafouknutá přeceněním investic). Adj. EBITA H1 FY27 **11 %**, FQ2 12 %. FCF TTM **−85,2 mld. CNY (−8 % tržeb)** [Fakt/výpočet] | Quartr financials, [6-K souhrn](https://web.quartr.com/m/sources/s83374095865) |
| Násobky | P/E (non-GAAP, konsenzus) **13,3× FY27, 9,7× FY28**. EV/tržby TTM 1,21×, EV/adj. EBITDA ~7,6× (H1 anualizováno). Dividenda 1,05 USD/ADS = **1,2 %** [Odhad, výpočet] | `valuation-v1.py`, konsenzus [Yahoo 28. 11.](https://finance.yahoo.com/markets/stocks/articles/alibaba-soars-11-week-even-103500998.html), [TIKR](https://www.tikr.com/blog/alibaba-stock-is-down-38-from-its-2025-high-jpmorgan-sees-81-upside) |
| Net debt / EBITDA | Čistá hotovost (záporný net debt). Hrubý dluh 267,2 mld. CNY ≈ 1,6× anualizované adj. EBITDA. Likvidní prostředky 487,9 mld. CNY [Fakt/výpočet] | [Quartr 6-K](https://web.quartr.com/m/sources/s65090635936) |
| Free float / insideři | Insideři **1,64 %** (Joe Tsai 1,33 %), instituce 39,1 %, BlackRock 5,13 %, Vanguard 4,08 %, SoftBank 3,17 %, Norges 2,19 %. Žádné insider transakce za 12 měsíců. Free float ~95 %+ [Fakt/Odhad] | [Simply Wall St](https://simplywall.st/stocks/us/retail/nyse-baba/alibaba-group-holding/ownership) (k 30. 11.) |
| CEO / CFO | **Eddie Wu** (CEO), **Joe Tsai** (předseda), Toby Xu (CFO), Jiang Fan (CEO e-commerce) [Fakt] | [Quartr call FQ2](https://web.quartr.com/m/sources/s84969011269238999743318) |
| IR | [alibabagroup.com/ir](https://www.alibabagroup.com/en-US/ir-financial-reports-quarterly-results) | |
| Konsenzus | **Strong Buy, 40 analytiků, průměrný cíl ~157,6 USD** (low 78,02, high 205,30; S&P Global přes StockAnalysis, 25. 11.). Po výsledcích škrty: Jefferies 192 → 161, Citi 193 → 160, Susquehanna 190 → 145, Tiger 175 → 140; Barclays OW 155 [Fakt] | [StockAnalysis](https://stockanalysis.com/stocks/baba/), [Blockchain.News 25. 11.](https://blockchain.news/news/20261125-price-prediction-target-baba-alibaba-tests-key-support-after-another), [Yahoo 28. 11.](https://finance.yahoo.com/markets/stocks/articles/alibaba-soars-11-week-even-103500998.html), dossier |
| Likvidita | Průměr 3M 10,6 mil. ADS denně (~0,9 mld. USD jen v US), k tomu HK. Absolutně nadprůměrná, vůči velikosti (~0,4 % mcap denně) **průměrná** [Fakt/Odhad] | dossier ([eToro](https://www.etoro.com/markets/baba)) |
| RSI 14 | **30,1 k 25. 11.** (na hraně přeprodanosti, SMA20 93,2 / SMA50 100,3 / SMA200 112,7). Od té doby +4 % (27. 11.) a −1,9 % (30. 11.), odhaduji RSI ~40–45. Beta 0,40 [Fakt/Odhad] | [Blockchain.News 25. 11.](https://blockchain.news/news/20261125-price-prediction-target-baba-alibaba-tests-key-support-after-another), [StockAnalysis](https://stockanalysis.com/stocks/baba/) |

## Krok 1 – zdroj a kontext idey

Stávající pozice jen u Tomáše: Trading 212, 3,245 ks za průměrně 86,47 USD, dnes **+2,0 %** (`config/portfolio.yaml`, `tools/portfolio.py`). Datum nákupu v repu není. Dossier vznikl při onboardingu z Quartr watchlistu 19. 11. 2026. [Fakt]

**Proč je cena tam, kde je:** [Fakt, zdroje u bodů]
- **2025 až léto 2026:** AI capex vystřelil (FY24 32 mld. → FY26 126 mld. CNY), FCF se otočil do záporu a Alibaba třikrát až čtyřikrát po sobě minula konsenzus EPS (dossier, [Investing.com](https://www.investing.com/news/stock-market-news/alibaba-earnings-analysis-questions-answered-and-next-catalysts-93CH-5039868)). Michael Burry kvůli klesající ROIC přesunul celou pozici do JD a „koupil by v 60s“ ([24/7 Wall St](https://247wallst.com/investing/2026/11/19/with-alibaba-stock-down-45-in-the-last-year-michael-burry-reveals-the-price-hed-buy/)).
- **26. 8. 2026:** placing 710 mil. nových akcií v HK za 112,70 HKD (80 mld. HKD, +3,8 % akcií), 100 % výnosu jde do AI infrastruktury ([Alibaba](https://www.alibabagroup.com/en-US/document-2028384807859257344)).
- **8.–16. 11.:** MS OW s cílem 180 USD při 108,07 USD (log 2026-11 · MS 8. a 16. 11.). Pak 12. 11. −6,6 % na zprávy o zákazu čipů v zahraničních DC a 16. 11. pravidlo BIS proti remote accessu přes JV Asii, účinné od 19. 11. (briefs/alerts/2026-11-18.md, log 2026-11 · Gavekal 17. 11.).
- **19. 11. (FQ2):** cloud zrychlil na +53 %, ale vedení kvůli exportním pravidlům čeká příští rok jen 30–45 % a předběžně sníží cíl 20 GW. Non-GAAP EPS opět pod konsenzem. Akcie udělala nové 52W minimum ([Quartr call](https://web.quartr.com/m/sources/s76640259869469995534902), dossier).
- **23. 11.:** Commerce Department zařadil na Entity List **Apex Enterprise Solutions**, singapurskou dceru Alibaby, která pro cloud pronajímá čipy Nvidie, spolu s Megaspeedem a pěti dalšími firmami (licence s presumpcí zamítnutí). Alibaba zařazení označila za „chybné“ a chystá právní kroky ([StockAnalysis/Reuters](https://stockanalysis.com/news/us-blacklists-alibaba-unit-megaspeed/), [Yahoo 28. 11.](https://finance.yahoo.com/markets/stocks/articles/alibaba-soars-11-week-even-103500998.html)). **Tohle v dossieru zatím chybí.** 25. 11. banky podle Bloombergu zpomalily úvěry vázané na Alibabu (log 2026-11 · Hawkeye 25. 11.).
- **27.–30. 11.:** +4 % po výzvě Státní rady „národnímu týmu“ (close 89,84), MS vyřadila BABA z China/HK Focus List, pak −1,9 % na 88,16 USD (dossier, `state/prices.json`).

**Trh a výhled:** Čínská spotřeba je slabá. SG čeká HDP 2027 4,7 % (log 2026-11 · SG 16. 11.) a Gavekal vidí reálnou domácí poptávku pod 3 % (log 2026-11 · Gavekal 25. 11.). Vedení na callu přiznalo tlak na diskreční zboží ([Quartr](https://web.quartr.com/m/sources/s361824975483788171965)). E-commerce je tedy byznys bez růstu s bojem o quick commerce (Meituan, JD). Cloud je naopak omezený nabídkou: podle vedení bude compute v Číně 2027–28 nejvzácnější, což podpoří ceny a marže ([Quartr](https://web.quartr.com/m/sources/s81498714611751646665748)). MS počítá s čínským AI capexem 8,5 bil. CNY za 2026–30 (log 2026-11 · MS 8. 11.). Alibaba má v čínském cloudu podíl 38,1 % (dossier, [Quartr](https://web.quartr.com/m/sources/s83402379953)). [Fakt/Názor]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Sell-side je pořád býčí (Strong Buy, průměrný cíl ~158 USD), ale cíle se snižují a strategové od Číny utíkají: SG Čína OW → Neutral (26. 11.), HSBC Neutral (9. 11.), UBP UW (11. 11.), MS Internet UW (21. 11.) a vyřazení BABA z Focus Listu (27. 11.) (log 2026-11, house-views). Cena 88 USD (P/E FY28 9,7×, pod pětiletým průměrem ~13×) říká: AI capex ničí ROIC, US kontroly omezí cloud právě ve chvíli, kdy potřebuje compute, a e-commerce nemá růst. [Fakt/Názor]

**Co si myslím já:**
1. **Za cloud trh skoro neplatí.** Reverse SOTP (krok 9): když e-commerce ocením na 7× EBITA FY28E (~1,2 bil. CNY) a přičtu Ant, investice s haircutem, čistou hotovost a odečtu kapitalizované ztráty AI Labs a SBC, vychází implikovaná hodnota cloudu **kolem nuly** (−12 mld. USD). Se slevou 20 % na konglomerát je to **36 mld. USD (~1× tržby FY27E)**, s e-commerce za 5,5× 26 mld. USD. To je za byznys, který roste o 53 % (externí +64 %), zvedá marži (10 → 14,5 % r/r) a má největší podíl v Číně. [Odhad, Python]
2. **Omezení je zároveň cenová síla.** Nedostatek computu v Číně 2027–28 zvyšuje ceny ([Quartr](https://web.quartr.com/m/sources/s81498714611751646665748)). Alibaba má vlastní čipy (Qwen už se trénuje na T-Head, V900 má 3× výkon M890, masová výroba v 1Q27; [Quartr](https://web.quartr.com/m/sources/s93457855228703473757824)). Dokud domácí kapacita nenaběhne, poroste cloud pomaleji (30–45 %), ale s vyšší marží. Mezitím by ostatní čínští hráči měli být omezeni stejně nebo víc. [Názor]
3. **T-Head je opce, kterou cena neobsahuje.** JPM ocenila T-Head na 25–62 mld. USD (KuCoin 16. 11.) a Alibaba si podrží většinu. V mém SOTP je T-Head schovaný v násobku cloudu. [Fakt/Názor]

**Kde má trh pravdu:** FCF je hluboce záporný (H1 −79 mld. CNY) a kladný má být až ve 2H 2028. Placing v srpnu ukázal, že kapitál zadarmo není. EPS opakovaně zklamává. Entity List u Apexu ukazuje, že geopolitické riziko není teoretické. Bear scénář s P/E ~6× není fantazie, akcie stála v letech 2022–24 kolem 58–66 USD (můj odhad, bez ověřeného zdroje v tomto běhu). [Fakt/Názor]

**Variant perception:** je **mírně kontrariánská**. Valuace na 2letém horizontu dává vážený výnos ~21 % p. a., načasování a geopolitika ale hrají proti (konec příměří 10.–11. 1., detailní pravidla BIS). Informační výhodu nemám, edge je interpretační (rozklad hodnoty a reverse SOTP). Analýza pokračuje. [Názor]

## Krok 3 – byznys model

**Segmenty FQ2 FY27 (červenec–září 2026, mld. CNY)** [Fakt, [Quartr 6-K tržby](https://web.quartr.com/m/sources/s52366771818), [EBITA](https://web.quartr.com/m/sources/s83338372521), [H1](https://web.quartr.com/m/sources/s62105763306)]

| Segment | Tržby FQ2 | r/r | Adj. EBITA FQ2 | Adj. EBITA H1 FY27 | Poznámka |
|---|---|---|---|---|---|
| China E-commerce (CMR + přímý prodej) | 98,5 | −5 % | v e-commerce skupině | | CMR 75,0 (−5 %, srovnatelně +1 % bez kontra-tržeb nového programu) |
| China Quick Commerce | 58,8 | +22 % | v e-commerce skupině | | Taobao Instant Commerce + Freshippo, ztráty klesají |
| International E-commerce | 25,7 | −8 % | v e-commerce skupině | | AliExpress zasáhla celní reforma EU, roste Trendyol |
| Global Wholesale | 14,3 | +6 % | v e-commerce skupině | | „silné zisky“ |
| **E-commerce skupina celkem** | **197,2** | **+2 %** | **38,9 (+243 %)** | **78,6** | zúžení ztrát quick commerce |
| **AI Cloud & Compute** | **61,0** | **+53 %** | **8,8 (+121 %), marže 14,5 %** | **14,5** | externí 47 (+64 %), rekurentní 37 (+67 %), hardware 10, interní 14 |
| AI Labs & Applications | 4,4 | +51 % | −10,5 | −24,4 | Qwen, QwenWork, inference Qwen app |
| Ostatní | 27,7 | −5 % | −3,3 | −6,6 | Amap, Alibaba Health, Cainiao, hry |
| **Skupina** | **271,5** | **+10 %** | **32,6 (+260 %)** | **60,0** | po eliminacích |

- **Jak vydělává:** e-commerce hlavně z poplatků obchodníků (CMR: reklama a provize), dále z přímého prodeje a logistiky. Cloud z pronájmu výpočetní kapacity (IaaS), modelů přes API (MaaS), softwaru a prodeje hardwaru. AI produkty dělají 17,9 mld. CNY za kvartál, tedy 49 % externích rekurentních tržeb, 13. kvartál po sobě s trojciferným růstem (run-rate přes 10 mld. USD) ([Quartr](https://web.quartr.com/m/sources/s58652330804)). [Fakt]
- **Reporting:** od 6/2026 nová struktura (cloud + T-Head dohromady, AI Labs zvlášť). Historická srovnatelnost před FY27 je proto omezená. EBITA je po odpisech hmotného majetku, ale před SBC a amortizací nehmotných aktiv. [Fakt]
- **Kontra-tržby:** nový program pro obchodníky přesunul dotace z marketingu do snížení tržeb. CMR proto vypadá o 6 p. b. hůř a marketing (26,8 → 15,2 % tržeb) lépe ([Quartr](https://web.quartr.com/m/sources/s46312312614)). Srovnávat je tedy potřeba EBITA, ne tržby. [Fakt/Názor]

**Sektorové KPI (cloud a e-commerce)**

| KPI | Hodnota | Komentář | Zdroj |
|---|---|---|---|
| Růst cloudu / externí | +53 % / +64 % (FQ1 +45 % / +45 %) | 10. kvartál zrychlení | [Quartr](https://web.quartr.com/m/sources/s51607156695) |
| Marže adj. EBITA cloudu | 14,5 % (r/r 10,0 %), H1 13,2 % | cíl 2030 20 %+ | [Quartr](https://web.quartr.com/m/sources/s77093519377) |
| Capex / tržby cloudu | FQ2 50,5 / 61,0 = **83 %**, H1 118,2 / 109,4 = **108 %** | capex přesahuje tržby cloudu | výpočet, [Quartr capex](https://web.quartr.com/m/sources/s76638314178) |
| ROIC AI investic (MS) | vlastní GPU IaaS ~13 %, MaaS ~19 %, hosting API ~29 % (návratnost ~2,1 roku) | vedení mluví o návratnosti 2,5–3 roky | log 2026-11 · MS 16. 11., dossier |
| MaaS ARR | 20 mld. CNY v srpnu, cíl 30 mld. do konce FY27 (vydání modelů se zpozdilo) | | [Quartr](https://web.quartr.com/m/sources/s193986698930433985912) |
| 88VIP | ~66 mil. členů, dvouciferný růst | nejcennější zákazníci drží | [Quartr](https://web.quartr.com/m/sources/s58652330804) |
| Quick commerce | tržby +22 %, ztráta v prosinci dál klesne, příští rok poloviční, zisk FY2029 | | [Quartr](https://web.quartr.com/m/sources/s58504687183742164106318) |

**Moat** [Názor]
- **Pro:** největší čínský cloud (38,1 %) s plným stackem (čipy T-Head, supernody, cloud, modely Qwen, aplikace). Gartner MQ Leader 2026 jako jediný poskytovatel z APAC ([Quartr](https://web.quartr.com/m/sources/s58652330804)). 109 zón ve 32 regionech. V e-commerce síť 88VIP a ekosystém Taobao/Tmall, Xianyu (DAU +23 %), Amap (370 mil. DAU ve špičce).
- **Proti:** compute je ve světě komodita a Alibaba je závislá na amerických dodavatelích (~62 % dodavatelů z US; log 2026-11 · SG 27. 11.). V e-commerce chybí cenová síla vůči PDD, JD, Douyinu a Meituanu. Moat je **silný v měřítku a stacku cloudu, slabší v e-commerce**.

**Produkt a recenze:** Apple Intelligence s Qwen startuje v Číně v prosinci 2026 a Qwen4-Max má 2,4 bil. parametrů ([Quartr summary](https://web.quartr.com/m/events/736903)). Open-source Qwen má přes 3 mld. stažení a distribuuje se i přes Amazon Bedrock a Azure (dossier, log 2026-11 · MS 16. 11.). Kritika: vydání modelů zaostává za plánem ([Quartr](https://web.quartr.com/m/sources/s193986698930433985912)), inference Qwen app je drahá (ztráta AI Labs −10,5 mld.) a US nástroje typu Entity List nebo ICTS by mohly US cloudům zakázat čínské modely (log 2026-11 · MS 26. 11.). [Fakt/Názor]

## Krok 4 – finance

**Fiskální roky (mld. CNY, rok končí 31. 3.; Quartr)**

| | FY21 | FY22 | FY23 | FY24 | FY25 | FY26 |
|---|---|---|---|---|---|---|
| Tržby | 717,3 | 853,1 | 868,7 | 941,2 | 996,3 | 1 023,7 |
| Provozní zisk (GAAP) | 89,7 | 69,6 | 100,4 | 113,4 | 140,9 | 50,2 |
| Čistý zisk | 143,3 | 47,1 | 65,6 | 71,3 | 126,0 | 102,1 |
| CFO | 231,8 | 142,8 | 199,8 | 182,6 | 163,5 | 76,2 |
| Capex | 41,2 | 53,0 | 34,3 | 32,1 | 86,0 | 126,1 |
| FCF (Quartr) | 172,7 | 98,9 | 171,7 | 156,2 | 73,9 | **−46,6** |
| Zředěné akcie (mld.) | 21,98 | 21,79 | 21,11 | 20,36 | 19,32 | 19,24 |

[Fakt, Quartr: [FY21](https://web.quartr.com/m/documents/2195404), [FY22](https://web.quartr.com/m/documents/2195405), [FY23](https://web.quartr.com/m/documents/2195408), [FY24](https://web.quartr.com/m/documents/2195423), [FY25](https://web.quartr.com/m/documents/2195426), [FY26](https://web.quartr.com/m/documents/3351110)]

**Kvartály (mld. CNY)**

| | FQ2 FY26 (9/25) | FQ3 FY26 (12/25) | FQ4 FY26 (3/26) | FQ1 FY27 (6/26) | FQ2 FY27 (9/26) |
|---|---|---|---|---|---|
| Tržby | 247,8 | 284,8 | 243,4 | 269,0 | 271,5 |
| Hrubá marže | 39,2 % | 40,5 % | 34,5 % | 38,2 % | 37,9 % |
| Provozní zisk (GAAP) | 5,4 | 10,6 | −0,8 | 15,2 | 29,1 |
| Adj. EBITA | 9,1 | – | – | 27,3 | 32,6 |
| Čistý zisk | 21,0 | 16,4 | 23,5 | 10,4 | 64,4 |
| CFO | 10,1 | 36,0 | 9,4 | 22,9 | 15,7 |
| Capex | 31,4 | 25,4 | 26,6 | 67,7 | 50,5 |
| FCF | −21,8 | +11,3 | −17,3 | −44,7 | −34,5 |

[Fakt, Quartr: [FQ2 FY26](https://web.quartr.com/m/documents/2337637), [FQ3 FY26](https://web.quartr.com/m/documents/3112693), [FQ4 FY26](https://web.quartr.com/m/documents/3320708), [FQ1 FY27](https://web.quartr.com/m/documents/3688993), [FQ2 FY27](https://web.quartr.com/m/documents/4039483); marže výpočet. Adj. EBITA za FQ3–FQ4 FY26 v nové struktuře nemám.]

- **Kvalita zisku:** [Fakt/Názor]
  - **GAAP zisk je nafouknutý investicemi:** ve FQ2 přecenění podílů +87,1 mld. CNY (úrokové a investiční výnosy 73,3 mld.), proti tomu daň 37,1 mld. ([Quartr](https://web.quartr.com/m/sources/s47219366357), [výsledovka](https://web.quartr.com/m/sources/s85389222986)). Non-GAAP čistý zisk za H1 je −7 % r/r (40,6 mld.).
  - **Jednorázové položky:** odpis goodwillu 4,46 mld. a rezerva na pokutu EU podle DSA 550 mil. EUR (FQ1) ([Quartr](https://web.quartr.com/m/sources/s62105763306)).
  - **CFO podpořily zálohy zákazníků cloudu:** odložené tržby 77,4 → 90,8 mld. (krátkodobé) a 4,9 → 11,0 mld. (dlouhodobé) za půl roku ([Quartr rozvaha](https://web.quartr.com/m/sources/s56344613682)). Je to známka poptávky, ale i jednorázový příspěvek k cash flow.
  - **SBC** 3,4 mld. za kvartál (~1,3 % tržeb), nepeněžní 2,9 mld. V SOTP ho kapitalizuji jako náklad.
  - **Hrubá marže klesá** (39,2 → 37,9 % r/r) kvůli mixu cloudu a kontra-tržbám ([Quartr](https://web.quartr.com/m/sources/s58490963179)).
- **Přechodné vs. strukturální:** Přechodné jsou zisky z přecenění, pokuta EU, q/q pokles capexu (cyklus nákupů) a zálohy zákazníků. Strukturální je růst a marže cloudu (nedostatek computu), zúžení ztrát quick commerce a stagnace CMR. Trvalý je i tlak exportních kontrol na zahraniční compute. [Názor]
- **Guidance:** formální finanční guidance Alibaba nedává. Cloud příští rok **+30–45 %**, v CY2028 **50 %+**. Kladný celkový cash flow **ve 2H 2028**, nejagresivnější investice do domácích čipů 2027–28. Quick commerce: poloviční ztráty příští rok, zisk FY2029. Cíl 2030: 100 mld. USD externích tržeb cloudu s marží 20 %+ ([Quartr](https://web.quartr.com/m/sources/s76640259869469995534902), [cash flow](https://web.quartr.com/m/sources/s62140373642306977803226), [QC](https://web.quartr.com/m/sources/s58504687183742164106318)). [Fakt]
- **Můj base FY28:** cloud +35 % na 331 mld. CNY, EBITA e-commerce 172 mld., **non-GAAP EPS 61,5 CNY/ADS** (konsenzus 61,08). [Odhad, Python]

## Krok 5 – alokace kapitálu

- **Obrat od odkupů k emisi:** Odkupy byly FY22 61,2, FY23 74,7 a FY24 88,7 mld. CNY (Quartr CF), počet zředěných akcií klesl o 12,5 % (21,98 → 19,24 mld.). Ve FY26 už jen 1,05 mld. USD (73 mil. akcií), ve FQ1 FY27 0,16 a ve FQ2 0,22 mld. USD ([24/7 Wall St](https://247wallst.com/investing/2026/11/19/with-alibaba-stock-down-45-in-the-last-year-michael-burry-reveals-the-price-hed-buy/), [Quartr](https://web.quartr.com/m/sources/s76988014888)). V srpnu placing 710 mil. akcií za 112,70 HKD (+3,8 %). [Fakt]
- [Názor] Placing proběhl ~31 % nad dnešní cenou (88,16 USD ≈ 85,7 HKD za akcii), takže zpětně byl pro akcionáře spíš výhodný. Signál je ale jasný: priorita je AI capex, ne výnos akcionářům.
- **Dividenda:** 1,05 USD/ADS, v H1 vyplaceno 16,6 mld. CNY ([Quartr](https://web.quartr.com/m/sources/s73196560983)). [Fakt]
- **Capex:** FY24 32,1 → FY25 86,0 → FY26 126,1 mld. → H1 FY27 118,2 mld. CNY. Důvody: kapacita, dražší čipové komponenty, CPU pro agenty a cyklus nákupů ([Quartr](https://web.quartr.com/m/sources/s76638314178)). Cíl 20 GW se nejspíš sníží a capex plán s ním ([Quartr](https://web.quartr.com/m/sources/s77326588254716442804131)). [Fakt]
- **Dluhové financování:** čisté bankovní úvěry +14,8 mld. CNY v H1 ([Quartr](https://web.quartr.com/m/sources/s73196560983)). [Fakt]
- **M&A:** v posledním roce žádná velká akvizice, implikovaný násobek tedy nepočítám. Probíhá opak: listing T-Head v HK (Alibaba si podrží většinu) a monetizace podílů (čistý příjem z investic a akvizic +7,3 mld. CNY v H1). [Fakt]
- [Názor] Alokace je teď sázka na ROIC AI investic. MS vidí 13–29 % ROIC podle vrstvy, Burry tvrdí, že ROIC bude dál klesat. Kladné je, že vedení zmiňuje ROIC jako měřítko capexu a cíl kladného FCF.

## Krok 6 – rozvaha

| Položka (30. 9. 2026) | mld. CNY | Zdroj |
|---|---|---|
| Hotovost + krátkodobé investice | 192,1 + 168,0 | [Quartr rozvaha](https://web.quartr.com/m/sources/s56344613682) |
| Likvidní prostředky celkem (vč. treasury investic) | **487,9** (72,8 mld. USD) | [Quartr](https://web.quartr.com/m/sources/s73196560983) |
| Bankovní úvěry krátkodobé / dlouhodobé | 23,3 / 66,2 | [Quartr](https://web.quartr.com/m/sources/s65090635936) |
| Senior notes / konvertibilky / exchangeable | 114,6 / 54,3 / 8,8 | tamtéž |
| **Hrubý dluh / čistá hotovost** | **267,2 / 220,7** (32,9 mld. USD) | výpočet, [Quartr call](https://web.quartr.com/m/sources/s72547695879391345264377) |
| Equity securities (krátkodobé + dlouhodobé) | 67,1 + 403,2 (z toho ne-treasury ~342,6) | výpočet |
| Investice metodou ekvivalence (vč. Ant 33 %) | 192,6 | |
| Goodwill / odložené daňové závazky | 242,4 / 69,2 | |

- **Kredit:** A+/A1/A. Dluhopisy BABA 10Y+ tvořily 5 z 10 nejlepších A-rated USD papírů v listopadu (zúžení o 8–14 bp na ~91–105 bp) (log 2026-11 · MS 23. 11.). Bez dluhu se splatností nad 5 let má firma čistou hotovost ~49 mld. USD ([Quartr](https://web.quartr.com/m/sources/s72547695879391345264377)). [Fakt]
- **Riziko financování:** podle Bloombergu banky po čipových restrikcích zpomalily úvěry vázané na Alibabu (log 2026-11 · Hawkeye 25. 11.). [Fakt]
- **Net debt / EBITDA:** n/a, čistá hotovost.
- [Odhad, Python] Při base FCF (−60 mld. ve 2H FY27, −90 ve FY28, −30 v dubnu až prosinci 2028) a dividendách klesne čistá hotovost do konce 2028 na **~+5 mld. CNY**, v bear na **−75 mld.**, v bull zůstane +65 mld. Rozvaha tedy capex unese i bez další emise. Obranou jsou investice (~51 mld. USD účetně plus Ant), které jdou prodat.

## Krok 7 – vlastnická struktura a governance

- **Akcionáři:** bez kontrolního akcionáře. BlackRock 5,13 %, Vanguard 4,08 %, SoftBank 3,17 % (dřív hlavní akcionář), Norges 2,19 %, Joe Tsai 1,33 %. Instituce 39 %, top 25 drží 26,6 % ([Simply Wall St](https://simplywall.st/stocks/us/retail/nyse-baba/alibaba-group-holding/ownership)). Viking Global a Coatue otevřely pozice ve Q3 2026 ([24/7 Wall St](https://247wallst.com/investing/2026/11/19/with-alibaba-stock-down-45-in-the-last-year-michael-burry-reveals-the-price-hed-buy/)). Southbound z pevninské Číny přes HK nakupuje (+461 a +399 mil. USD ve dvou z posledních tří týdnů), National Team podpírá trh (log 2026-11 · GS 13. a 28. 11.). [Fakt]
- **Struktura:** kajmanský holding, ADS v NYSE i akcie v HK (od listopadu 2026 i RMB pult 89988). Čínské licence drží přes VIE a Alibaba Partnership má zvláštní práva při nominaci rady. To je obecně známá struktura, v tomto běhu jsem ji v dokumentech neověřoval. [Názor]
- **Spřízněné strany:** Ant Group (33 %, podíl na zisku 3,5 mld. CNY ve FQ2, [Quartr](https://web.quartr.com/m/sources/s57030586385)). Jack Ma se kontroly nad Ant vzdal v 1/2023 ([FXStreet](https://www.fxstreet.com/news/alibaba-stock-news-and-forecast-baba-jumps-more-than-4-on-jack-ma-shedding-control-of-ant-group-202301091350)). [Fakt]
- **Právo a regulace:** Entity List u Apexu (23. 11.), spor o pentagonský seznam 1260H (soud vydal 27. 10. předběžné opatření ve prospěch Alibaby), pokuta EU podle DSA 550 mil. EUR, hromadná žaloba BFA Law kvůli tvrzením o exportních kontrolách (27. 11.) (dossier, [StockAnalysis/Reuters](https://stockanalysis.com/news/us-blacklists-alibaba-unit-megaspeed/), [GlobeNewswire](https://globenewswire.com/news-release/2026/11/27/3411145/0/en/baba-legal-news-alibaba-sued-for-securities-fraud-after-export-control-allegations-spark-7-stock-drop-investors-notified-to-contact-bfa-law.html)). Gavekal tvrdí, že Megaspeed nakupoval čipy Nvidie z půjček od Alibaby. Sám to ale označuje za spekulativní tail risk (log 2026-11 · Gavekal 12. a 17. 11.). Vedení na callu řeklo, že compute získává v souladu s předpisy ([Quartr](https://web.quartr.com/m/sources/s93105657392906480406404)). [Fakt]
- **Insider trading:** žádné transakce za 12 měsíců (Simply Wall St). **Auditor:** v tomto běhu jsem ho neověřil. [Fakt]
- [Názor] Governance je pro zahraničního investora **podprůměrná** (VIE, ADR, politická závislost, riziko sankcí). Komunikace vedení je ale věcná: výhled cloudu snížilo otevřeně a čísla po segmentech jsou detailní. Opakované misse EPS považuji spíš za problém odhadů analytiků v době investic.

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní globální akcie (ACWI, Michalův hlavní ETF) za ~8–9 % p. a. (Alpine čeká vysoko jednociferný až nízko dvouciferný výnos US akcií v 2027, log 2026-11 · Alpine Macro 23. 11.). [Odhad/Fakt]

**Rizikové faktory specifické pro BABA:**
1. **Geopolitika a exportní kontroly (zvyšuje, +4 až +5 p. b.).** Apex na Entity List, pravidlo BIS pro JV Asii, konec příměří 10.–11. 1. (cla až 65 %), ~62 % dodavatelů z US, tail risk sankcí na mateřskou firmu nebo ADR. Riziko neleží v cash flow, ale v dostupnosti computu a v tom, kdo smí akcii držet.
2. **Investiční cyklus a ROIC (zvyšuje, +1 až +2 p. b.).** Capex přesahuje tržby cloudu, FCF je záporný do 2H 2028 a návratnost se teprve ukáže.
3. **Struktura a governance (zvyšuje, +1 až +2 p. b.).** VIE, kajmanský holding, změna priorit z odkupů na emisi, politická závislost na Pekingu.
4. **E-commerce a čínský spotřebitel (zvyšuje, +1 p. b.).** CMR stagnuje, quick commerce je ztrátová do FY2029, spotřeba slabá.
5. **Rozvaha, diverzifikace a likvidita (snižuje, −2 až −3 p. b.).** Čistá hotovost 33 mld. USD, A rating, investice ~51 mld. USD plus Ant, dvě burzy a ~1 mld. USD denního objemu. Firma nemá problém přežít, problém je jen v tom, kolik hodnoty se dostane k akcionáři.

**Závěr:** Čistá prémie +5 až +8 p. b. dává **požadovaný výnos 14–17 % p. a.** Pro srovnání: NU 14–18 %, IOVA 17–22 %. Dolní hranice platí při deeskalaci (prodloužené příměří, mírnější pravidla) a zlepšení FCF. Horní hranice platí do té doby a při dalším zpřísnění. [Názor]

**Horizont: ~2 roky (do 12/2028).** Mezikroky: konec příměří (1/2027), V900 (1Q27), FQ3 a FQ4 FY27 (3/2027 a 5/2027), růst cloudu ve FY28. Návrat cloudu k 50 % v CY2028 a kladný cash flow ve 2H 2028 se potvrdí na konci 2028. [Odhad]

## Krok 9 – valuace

**Násobky a vlastní historie** [Fakt, data k různým dnům]

| Srovnání | Ocenění | Zdroj |
|---|---|---|
| **BABA dnes** | P/E 13,3× FY27 a **9,7× FY28** (konsenzus), forward P/E 10,1×, EV/tržby 1,2×, EV/adj. EBITDA ~7,6× | `valuation-v1.py`, [StockAnalysis](https://stockanalysis.com/stocks/baba/) |
| BABA historie | forward P/E ~10× vs. pětiletý průměr ~13× a maximum ~25× | [Yahoo 28. 11.](https://finance.yahoo.com/markets/stocks/articles/alibaba-soars-11-week-even-103500998.html), [TIKR](https://www.tikr.com/blog/alibaba-stock-is-down-38-from-its-2025-high-jpmorgan-sees-81-upside) |
| MSCI China / CSI300 | 12M forward P/E 9,1× / 11,6× | log 2026-11 · GS 21. 11. |
| Čínský online retail (GS) | P/E 2026E 12,0×, EPS CAGR 2025–27E +25,5 % | log 2026-11 · GS 28. 11. |
| MS (vlastní odhady) | P/E 19,7× 2026 a 22,3× 2027, protože MS čeká EPS −18 % a −28 % kvůli capexu | log 2026-11 · MS 16. 11. |
| Peers T-Head (Moore Threads, MetaX) | P/S 40–70× | [KuCoin 16. 11.](https://www.kucoin.com/news/flash/alibaba-files-for-hong-kong-ipo-of-t-head-chip-unit-amid-cooling-valuations) |
| Transakce: srpnový placing | 112,70 HKD za akcii ≈ ~116 USD/ADS. Alibaba sama prodala akcie o 31 % dráž než dnes | [Alibaba](https://www.alibabagroup.com/en-US/document-2028384807859257344), výpočet |

Násobky Tencentu, PDD a JD jsem v tomto běhu neověřoval, proto je tu neuvádím. Čtení [Názor]: BABA je levná proti vlastní historii a v pásmu čínského trhu, ačkoli má cloud, který trh jinde oceňuje mnohem výš. Rozdíl mezi MS (P/E 22×) a konsenzem (9,7×) ukazuje, jak moc se odhady zisku FY28 rozcházejí.

**Metoda (SOTP k 12/2028 na FY2030E, tedy duben 2029 – březen 2030):** [Odhad, Python]
- **E-commerce skupina:** EV/adj. EBITA (bear 6× / base 7× / bull 8,5×) na EBITA FY30E 140 / 185 / 210 mld. CNY (FY27E ~164). Celou EBITA skupiny přiřazuji Číně. Mezinárodní ztráty a zisk wholesale se podle vedení zhruba vyrovnávají.
- **Mezinárodní e-commerce + wholesale:** EV/tržby 0,25 / 0,5 / 0,8× (blízko break-even).
- **AI Cloud & Compute:** tržby FY27E ~245 mld. CNY (H1 109,4 + odhad Q3 66 a Q4 70), růst FY28/29/30 podle scénáře, EBITA marže FY30 10 / 16 / 19 %, násobek 8 / 13 / 15× EBITA. T-Head je v cloudu.
- **AI Labs & Apps:** ztráta FY30 −40 / −25 mld. kapitalizovaná 5×, v bull opce +40 mld. **Ostatní** (Amap, Health, Cainiao, hry): 0,4 / 0,8 / 1,2× tržeb.
- **Korporát:** nepeněžní SBC a nealokované náklady ~15 mld. ročně × 8 = −120 mld.
- **Ant (33 %):** 12 / 20 / 28 mld. USD (Ant oceněn na 78,5 mld. USD při buybacku 2023 a ~103 mld. USD v sekundárních obchodech 2025, [Sacra](https://sacra.com/c/ant-group)). **Ostatní strategické investice** (~342,6 mld. CNY účetně): haircut 60 / 40 / 25 %.
- **Holdingová a geopolitická sleva** na hrubou hodnotu: 25 / 20 / 15 %.
- **Čistá hotovost 12/2028** po FCF a dividendách, menšiny −64 mld. Akcie +0,5 % ročně (SBC mínus odkupy). USD/CNY 6,60 (GS 4Q27).

**Tři scénáře** [Odhad, Python]

| Scénář | P | Cloud FY28 / 29 / 30 (mld. CNY) | Klíčové předpoklady | Non-GAAP EPS FY28E / FY30E (CNY/ADS) | Cíl 12/2028 | Výnos (s div., 25 m. / p. a.) |
|---|---|---|---|---|---|---|
| Bear | 30 % | 299 / 359 / 413 (+22/20/15 %) | Apex jen začátek: další kontroly a Entity List zdrží T-Head, cloud pod guidance, marže 10 %. CMR eroduje, quick commerce dál ztrátová. FCF −60/−140/−60, čistý dluh 75 mld. Sleva 25 %, investice −60 % | 41,0 / 49,5 (P/E FY30 6,0×) | **45,0 USD** | −46 % / −26 % |
| Base | 50 % | 331 / 464 / 603 (+35/40/30 %) | Střed guidance 30–45 %, pak návrat ke ~40–50 % s domácími čipy. Marže 16 %. Quick commerce zisková FY29, CMR plochá. FCF −60/−90/−30, čistá hotovost ~0. Sleva 20 % | 61,5 / 88,0 (P/E FY30 10,2×) | **135,5 USD** | +56 % / +24 % |
| Bull | 20 % | 356 / 541 / 746 (+45/52/38 %) | Horní hranice guidance, příměří prodlouženo, V900 včas, cíl 2030 (100 mld. USD externě) na dosah. Marže 19 %. Monetizace Qwen. Sleva 15 % | 77,1 / 120,1 (P/E FY30 13,1×) | **238,4 USD** | +173 % / +62 % |

**Rozklad SOTP (mld. CNY)**

| Část | Bear | Base | Bull |
|---|---|---|---|
| AI Cloud & Compute | 331 | 1 254 | 2 127 |
| E-commerce skupina | 840 | 1 295 | 1 785 |
| Mezinárodní + wholesale | 47 | 95 | 151 |
| AI Labs & Apps | −200 | −125 | +40 |
| Ostatní | 51 | 102 | 153 |
| SBC a korporát | −120 | −120 | −120 |
| Ant (33 %) | 79 | 132 | 185 |
| Ostatní investice | 137 | 206 | 257 |
| Holdingová sleva | −291 | −568 | −687 |
| Čistá hotovost 12/2028 | −75 | +5 | +65 |
| Menšiny | −64 | −64 | −64 |
| **Vlastní kapitál** | **735 (111 mld. USD)** | **2 212 (335 mld. USD)** | **3 893 (590 mld. USD)** |

- **Vážená cílová cena 128,9 USD → +46 % za 25 měsíců (s dividendami +49 %), ~21,0 % p. a.** [Odhad, Python]
- **Požadovaný výnos 14–17 % p. a. → vážený výnos je nad ním.** Hranice Buy (+50 % váženě, bez dividend) vychází při ceně **85,9 USD**, tedy ~3 % pod dneškem. Laťku 14 / 15,5 / 17 % splňuje cena pod **99,8 / 97,1 / 94,5 USD**. Při nákupu za 80 USD by vážený výnos byl ~26,8 % p. a. (+61 %), za 95 USD ~16,7 % p. a.
- **Citlivost na pravděpodobnosti:** 40/45/15 → 114,7 USD (14,5 % p. a.) · 35/50/15 → 119,3 (16,6 %) · 25/50/25 → 138,6 (25,2 %) · 20/50/30 → 148,3 USD (29,2 %). Laťku nesplní teprve pesimističtější váhy než 40/45/15.
- **Citlivost na předpoklady (base):** cloud 11× / 17× EBITA → 126,0 / 154,4 USD. E-commerce 5,5× / 9× → 121,9 / 153,6 USD. Holdingová sleva 0 % / 30 % → 170,2 / 118,1 USD. USD/CNY 6,40 / 6,90 / 7,20 → vážený cíl 132,8 / 123,6 / 118,7 USD.
- **Kontrola proti konsenzu:** můj base EPS FY28E 61,5 CNY/ADS ≈ konsenzus 61,08. Při P/E 10 / 12 / 14× na konsenzus FY28 vychází 93 / 111 / 130 USD. Base cíl 135,5 tedy odpovídá P/E ~14× FY28, resp. 10,2× FY30.
- **Směrodatná odchylka výnosu** za horizont **~76 %** (−49 % až +170 %). Rozptyl je velmi široký.
- **Base pod cílem vedení:** base cloud FY30 ~91 mld. USD celkem (vč. interních tržeb) je pod trajektorií ke 100 mld. USD externích tržeb v CY2030. Bull k ní míří.

**Reverse SOTP (dnešní cena 88,16 USD, mcap ~1 447 mld. CNY)** [Odhad, Python]
- E-commerce za 7× EBITA FY28E (172 mld.) = 1 204 mld. CNY. Ostatní části v base (Ant 20 mld. USD, investice s haircutem 40 %, čistá hotovost 220,7, AI Labs −45 mld./r × 5, ostatní, SBC, menšiny) = +324 mld. **Na cloud zbývá −81 mld. CNY (−12 mld. USD).**
- Se slevou 20 % na hrubou hodnotu: cloud **~36 mld. USD (0,98× tržby FY27E)**. S e-commerce za 5,5×: 26 mld. USD (0,72×). Kdyby trh Ant a investice ignoroval úplně: 39 mld. USD (1,05×). Při e-commerce za 9× je implikovaný cloud hluboce záporný.
- **Závěr:** cena 88 USD platí cloud v rozmezí **0–1× letošních tržeb** podle toho, jak přísně oceníte e-commerce a investice. To je jádro variant perception. Trh by měl pravdu, jen kdyby cloud nikdy nevydělal na svůj capex (Burryho teze), nebo kdyby se hodnota k akcionáři kvůli sankcím nedostala.

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 28. 11. 2026 | GS (Lau, China Weekly) | – (H-shares OW) | Southbound otočil z prodeje (−243 mil. USD) na nákup (+399 mil., č. 2). Retailing OW, P/E 12×. Proxy regulace soukromých firem je neutrální (log 2026-11 · GS 28. 11.) |
| 27. 11. 2026 | MS (L. Wang, China strategie) | **vyřazena z China/HK Focus List** ⬇️ | Nahrazena Cambriconem (domácí AI čipy). Internet a hyperscaleři UW, hlavní riziko do 1Q27 jsou čipy a zámořský compute. OW / 180 USD akciového analytika mail nezmiňuje (log 2026-11 · MS (sales) 27. 11.) |
| 27. 11. 2026 | SG (Benzimra, slidy) | – | ~62 % dodavatelů Alibaby z US (Baidu 67 %, Tencent 81 %), MATCH Act jako další eskalace (log 2026-11 · SG 27. 11.) |
| 26. 11. 2026 | SG (Asia 2027) / MS (Salvatore) | Čína OW → **Neutral** ⬇️ | SG: offshore AI tituly zranitelné vůči restrikcím, FCF AI platforem „zhroucený capexem“, preferuje onshore tech. MS: Qwen na Bedrocku/Azure ohrožují nástroje ICTS a Entity List (log 2026-11 · SG 26. 11., MS 26. 11.) |
| 25. 11. 2026 | Hawkeye (Bloomberg) | – | Banky zastavily nebo zpomalily úvěry vázané na ByteDance a Alibabu po nových čipových restrikcích (log 2026-11 · Hawkeye 25. 11.) |
| 23. 11. 2026 | Susquehanna | Positive, 190 → **145 USD** ⬇️ | ([Blockchain.News](https://blockchain.news/news/20261125-price-prediction-target-baba-alibaba-tests-key-support-after-another)) |
| 23. 11. 2026 | MS (Credit / Public Policy) | – | Dluhopisy BABA mezi nejlepšími A-rated papíry. Konec příměří z Busanu 11. 1., NDAA a omezení pronájmu computu jdou proti cloudu (log 2026-11 · MS 23. 11.) |
| ~20. 11. 2026 | Citi | 193 → **160 USD** ⬇️ | po výsledcích ([Yahoo 28. 11.](https://finance.yahoo.com/markets/stocks/articles/alibaba-soars-11-week-even-103500998.html)) |
| 21. 11. 2026 | MS (sales) | – | Cloud +30–45 % FY28 a +50 % FY29, MS ale snížila odhady tržeb a EBITA FY28–29. Internet UW (log 2026-11 · MS (sales) 21. 11.) |
| 19. 11. 2026 | Jefferies / Tiger / Barclays / Mizuho | Buy 192 → **161** ⬇️ / 175 → **140** ⬇️ / OW **155** / Mizuho zvýšila (číslo neuvedeno) | Obavy z růstu cloudu (dossier, [Investing.com](https://www.investing.com/news/stock-market-news/alibaba-earnings-analysis-questions-answered-and-next-catalysts-93CH-5039868), [Blockchain.News](https://blockchain.news/news/20261125-price-prediction-target-baba-alibaba-tests-key-support-after-another)) |
| 18. 11. 2026 | Aletheia / GS / BofA | Buy → **190** ⬆️ / Buy 177 / Buy 178 | před výsledky ([ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/corporate-news/alibaba-stock-aletheia-raises-target-to-190-us-dollars-before-results/70530716)) |
| 16. 11. 2026 | MS (BluePaper) / GS (China Strategy) | MS OW, PT 180 (upside 70,8 %) / GS H-shares MW → **OW** ⬆️ | MS: EPS 2026/27 −18 % / −28 %, P/E 22×, ROIC 13–29 % podle vrstvy. GS: Alibaba v koši AI aplikací, P/E 13× (log 2026-11 · MS 16. 11., GS 16. 11.) |
| 12.–17. 11. 2026 | Gavekal (Gave) | – | Megaspeed nakupoval čipy z půjček Alibaby, sankce na Alibabu jsou výslovně spekulativní tail risk, základní scénář je, že aféra vyšumí (log 2026-11 · Gavekal 12. a 17. 11.) |
| 8. 11. 2026 | MS | OW, **180 USD** | Při 108,07 USD, beneficient čínského AI capexu (log 2026-11 · MS 8. 11.) |
| 12. 10. 2026 | JPM (A. Yao) | OW, 210 → **200** ⬇️ | ([TIKR](https://www.tikr.com/blog/alibaba-stock-is-down-38-from-its-2025-high-jpmorgan-sees-81-upside)) |

Konsenzus (40 analytiků, průměr ~157,6 USD) obsahuje i cíle z doby před výsledky a před Entity Listem. Reálný průměr po škrtech bude nejspíš níž, kolem 145–160 USD. [Fakt/Odhad]

**2. Sektor a témata (#china, #ai-capex, #us-china):**
- **#china – rozdělení domů:** GS H-shares OW, MSCI China cíl 85 (+23–33 %), National Team nakoupil ~400 mld. CNY za listopad (GS 16. a 28. 11.). Proti tomu SG Neutral (MSCI China 69, +8 %), HSBC Neutral (9. 11.), UBP UW (11. 11.) a MS A-shares před H. Býčí jsou BCA Berezin (Čína nejlepší trh 2027, 19. 11.) a BCA Editors (offshore internet na desetiletých minimech, 23. 11.). Globální fondy mají Čínu nejníž od 2015 (5,3 % net, MS PB 27. 11.) (log 2026-11, house-views).
- **#china – spotřebitel:** SG HDP 2027 4,7 %, Gavekal reálná domácí poptávka pod 3 % a pivot až po šoku v nezaměstnanosti (25. 11.), BCA jen přírůstkový stimul (20. 11.). Pro e-commerce žádný rychlý katalyzátor (log 2026-11 · SG 16. 11., Gavekal 25. 11., BCA 20. 11.).
- **#ai-capex:** capex hyperscalerů 1,6 bil. USD v 2027 (MS). Čínský AI capex 8,5 bil. CNY za 2026–30 a zpomalení US capexu je podle MS pro čínské modely spíš pozitivní (MS 8. 11.). BCA je na AI tituly medvědí (log 2026-11).
- **#us-china:** BIS 16. 11. zavřel remote access přes JV Asii, 23. 11. Entity List pro Megaspeed a Apex. Cla na Čínu 45 % při prodloužení příměří, bez něj od 10. 1. až 65 % (Gavekal 27. 11.). GS počítá s efektivním clem 19,9 → 24,9 %. BCA Gertken čeká 3–6 měsíců zpřísnění a pak obnovu příměří (18. 11.), Gavekal Denyer tvrdí, že přísnější kontroly zůstanou (log 2026-11, themes.md).
- **FX:** USD/CNY 6,60 ve 4Q27 a 6,45 ve 4Q28 (GS), PBoC brzdí posilování (SG) (log 2026-11).

**3. Konsenzus vs. rozpory a co z toho plyne:**
- **Rozpor 1 – uvnitř MS:** akciový analytik OW / 180 USD vs. strategie (Internet UW, vyřazení z Focus Listu). Můj base 135,5 USD leží mezi nimi. **Potvrzuje** variant perception: fundamentální analytik vidí hodnotu, strateg se bojí načasování a geopolitiky. Já vidím totéž.
- **Rozpor 2 – GS vs. SG/HSBC/UBP:** toky (Southbound, National Team) vs. FCF a restrikce. SG argument o „zhrouceném FCF“ je přesně můj bear, toky GS jsou krátkodobá podpora. Pro scénáře to znamená, že bear 30 % je oprávněný.
- **Rozpor 3 – trvání kontrol:** BCA (3–6 měsíců, pak příměří) vs. Gavekal Denyer a MS Public Policy (utahování pokračuje). Tohle je klíčová proměnná mezi base a bear. **Nový argument:** Apex na Entity List posouvá pravděpodobnost směrem k Denyerovi, proto bear nedávám pod 30 %.
- **Rozpor 4 – ROIC:** Burry (ROIC padá, koupil by v 60s) vs. MS (ROIC 13–29 %). Můj bear 45 USD je pod Burryho úrovní, base potřebuje, aby ROIC cloudu držel kolem 13 %+.
- **Sell-side vs. já:** průměrný cíl ~158 USD je nad mým váženým cílem 128,9 USD. Kromě nejnižšího cíle (78 USD) nikdo nemodeluje můj bear. **Zpochybňuje** konsenzus, ne tezi.

**4. Z grafů:**
- SG 27. 11. (s. 30): podíl US dodavatelů Alibaba ~62 % vs. Baidu 67 % a Tencent 81 %. Z čínských AI platforem je Alibaba druhá nejméně závislá (log 2026-11 · SG 27. 11.).
- GS 28. 11.: proxy regulace soukromých firem připomíná antimonopolní vyšetřování Alibaby v 2021 jako vrchol utahování, dnes je neutrální (log 2026-11 · GS 28. 11.).
- MS 16. 11. (BluePaper): ROIC vrstev AI stacku Alibaby: GPU IaaS ~13 %, MaaS ~19 %, hosting API ~29 % (log 2026-11 · MS 16. 11.).

## Krok 10 – base rate check

- **Čínský internet po regulatorním šoku 2021–22:** tvrdý zásah proti platformám poslal BABA z maxim 2020 na zlomek a ocenění zůstalo nízko i po zmírnění. Re-rating přišel až s jasným politickým obratem, ne s výsledky. Obecně známé, přesná čísla jsem v tomto běhu neověřoval. [Názor] Plyne z toho, že levná valuace sama o sobě katalyzátor není. Potřeba je obrat v US–čínské politice nebo v FCF.
- **Firmy na US Entity Listu:** Huawei (2019) přišel o přístup k čipům, ale doma přežil a lokalizoval. ZTE (2018) se málem zastavil a pak se vyrovnal. SMIC (2020) těžil z lokalizace. Hikvision zůstal ziskový. Base rate „Entity List = konec“ je nízká, ale „Entity List = roky s nižším růstem a slevou“ je vysoká. Obecně známé precedenty, bez ověřených čísel. [Názor] U Alibaby jde zatím o jednu zámořskou dceru, ne o mateřskou firmu.
- **Hyperscaleři v capex cyklu:** US hyperscaleři prošli obdobími těžkého capexu se slabým FCF a trh je nakonec odměnil, když se ukázala ROIC. Čínský cloud ale historicky trpěl cenovými válkami a nízkými maržemi. Marže Alibaba Cloud 14,5 % je na čínské poměry vysoká a táhne ji nedostatek computu, ne struktura trhu. [Názor]
- **Vlastní track record vedení:** cíle v cloudu plní (zrychlení 10 kvartálů po sobě, AI run-rate přes 10 mld. USD podle plánu). EPS proti konsenzu ale minuli 3–4× po sobě a v quick commerce spálili hodně peněz, než otočili. [Fakt/Názor]
- **Závěr:** provozní base rate (cloud roste, rozvaha drží) je vysoký, geopolitický střední až nízký. Proto 30/50/20, a ne posun k bull. [Názor]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Eskalace exportních kontrol:** rozšíření Entity Listu z Apexu na Alibaba Group nebo Alibaba Cloud, MATCH Act, Chip Security Act, RASA. TSMC už zastavila čínské objednávky ≤16 nm bez licence (log 2026-11 · Hawkeye 19. 11.), což může zkomplikovat i výrobu čipů T-Head. Konec příměří 10.–11. 1. (cla až 65 %). [Fakt/Názor]
2. **Sankce na akcii (tail):** zákaz investic pro US investory, seznam 1260H, tlak na delisting ADR. Gavekal to bere jako spekulativní riziko. Pro Tomáše by to znamenalo nucený prodej v nejhorší chvíli. Akcie v HK (9988) jsou částečná pojistka. [Fakt/Názor]
3. **Capex bez návratnosti:** FCF záporný déle než do 2H 2028, další placing nebo dluh. Burryho teze klesající ROIC. [Názor]
4. **Zpoždění T-Head:** V900 a supernody v 1Q–2Q27 jsou podmínkou návratu cloudu k 50 %. [Fakt/Názor]
5. **E-commerce:** CMR srovnatelně jen +1 %, quick commerce v cenové válce s Meituanem a JD, slabý spotřebitel. [Fakt]
6. **Makro a měna:** deflace v Číně, USD/CNY. Slabší CNY (7,20) sníží vážený cíl na ~118,7 USD. [Odhad]
7. **Regulace a právo:** EU DSA, hromadné žaloby v US, spor o Apex, čínská regulace platforem (dnes neutrální). [Fakt]
8. **Governance a struktura:** VIE, kajmanský holding, politická závislost. [Názor]

**Nejsilnější protiargument (proti mé mírně býčí valuaci):** Alibaba utrácí za capex víc, než cloud vůbec utrží (108 % tržeb cloudu v H1). Kupuje čipy za přemrštěné ceny, a to na trhu, kde přístup ke computu řídí nepřátelská vláda a domácí konkurence tlačí ceny dolů. „Cloud zadarmo“ tedy může být správná cena, protože hodnota cloudu je jen kapitál, který do něj bude muset dál proudit. K tomu riziko, že se hodnota k držiteli ADR vůbec nedostane. **Moje odpověď:** souhlasím, že to je reálný bear. Proto má 30 % a −49 %. Cloud už ale vydělává po odpisech (EBITA marže 14,5 %, +4,5 p. b. r/r), MS počítá ROIC 13–29 % podle vrstvy a vedení samo capex škrtá (cíl 20 GW dolů). Asymetrie (−49 % vs. +54 % v base) je dobrá, ale ne drtivá. Proto jen podmíněné přikoupení, ne Buy hned. [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: středně nízká.** Rozptyl scénářů je −49 % až +170 % (směrodatná odchylka ~76 %), edge je jen interpretační a vážený výnos ~21 % p. a. sice překonává laťku 14–17 %, hranici Buy ale těsně nesplňuje. Výsledek závisí na binární geopolitice, kterou nikdo nepředpoví. [Názor]
- **Tomáš:** rámcová velikost **4–6 %**. Současná váha **4,5 %** (`tools/portfolio.py`, 30. 11.), tedy **v rámci, ve spodní polovině**.
    - Čína tvoří v portfoliu jen BABA (expozice Čína 4 %), nepřímo i MC přes čínskou spotřebu luxusu. Bear ubere při dnešní váze ~2,2 p. b. z celého portfolia, base přidá ~2,4 p. b., bull ~7,7 p. b. Při váze 6 % by bear ubral ~2,9 p. b. a bull přidal ~10,2 p. b. [Výpočet]
    - **Doporučení:** držet. ⚡ **Ke zvážení přikoupit k ~6 %** (zhruba o třetinu pozice, ~1 ADS), ale jen když nastane jedno z: (a) cena **≤ ~80 USD** při nezměněných fundamentech (vážený výnos pak ~27 % p. a., +61 %, tedy Buy), (b) 🟢 spouštěče: příměří prodlouženo bez nových restrikcí a FQ3 (18. 3. 2027) s cloudem ≥45 % a V900 v termínu. Nad 6 % nejít kvůli tail riziku sankcí. [Názor]
    - **Redukovat k ~2–3 %** při 🔴: Entity List rozšířen na mateřskou firmu nebo Alibaba Cloud, US zákaz investic, cloud ve FQ3 pod 40 % s marží pod 13 %, další placing. Pozice je dnes +2,0 %, daňový ohled tedy nehraje roli. [Názor]
- **Michal (konzervativní, 63 % ETF):** BABA nedrží a **nedoporučuji ji kupovat** jako jednotlivou akcii. Geopolitické binární riziko do jeho profilu nepatří a Čínu má nepřímo v SPDR MSCI ACWI (SPYY). Rámec 0 %. [Názor]
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Potvrdí | Vyvrátí |
|---|---|---|---|
| prosinec 2026 | Apple Intelligence s Qwen v Číně | spuštění v termínu | odklad nebo zákaz |
| prosinec 2026 | Rebalancing HSI (4. nebo 11. 12., >12,5 mld. USD toků; themes.md) | | |
| **10.–11. 1. 2027** | **Konec příměří z Busanu**, nový Kongres, NDAA | prodloužení, cla ~45 %, bez nových restrikcí | cla 65 %, odveta, další firmy na Entity List |
| ~2/2027 [Odhad] | Konec 90denní lhůty pro licence stávajících DC v JV Asii (pravidlo účinné od 19. 11.) | licence nebo přesun kapacity bez výpadku | zamítnutí → výpadek zámořského computu |
| **1Q 2027** | **Masová výroba T-Head Zhenwu V900**, nová supernoda | potvrzeno v termínu | odklad (foundry, licence) |
| bez data | Spor o Apex, listing T-Head v HK | zmírnění, IPO s oceněním ≥25 mld. USD | další dcery na Entity List |
| **18. 3. 2027** | **[Výsledky FQ3 FY27](https://web.quartr.com/m/events/805283)** (prosinec, 11.11) | cloud **≥45 %** r/r, marže cloudu **≥15 %**, EBITA e-commerce ≥48 mld., FCF lepší než **−35 mld.**, ztráty QC dál dolů | cloud **<40 %**, marže **<13 %**, FCF horší než **−45 mld.**, nová emise |
| 2Q 2027 | Komerční clustery V900 | v termínu | odklad |
| ~5/2027 [Odhad] | FQ4 FY27 a výhled FY28 | cloud FY28 ≥ střed 30–45 %, nižší capex plán při zachování cíle 2030 | snížení cíle 2030 (100 mld. USD) |
| 2027 | US legislativa (MATCH, Chip Security Act, RASA) | nepřijato nebo zmírněno | přijato v plném rozsahu |
| 2H 2028 | Kladný celkový cash flow (guidance) | dodrženo | posun na 2029+ |
| 12/2028 | Konec horizontu | cloud FY29 ≥ ~460 mld. CNY, FCF kladný | cloud < ~360 mld., čistý dluh |

**Co by signál zvrátilo:** 🟢 / přikoupit: prodloužené příměří bez nových restrikcí, V900 v termínu a FQ3 s cloudem ≥45 % a marží ≥15 %. Pak posunu váhy na 25/50/25 (~25 % p. a.) a pozice může jít k 6 %. Druhá cesta je cena ≤ ~80 USD. 🔴 Teze oslabena: Entity List pro mateřskou firmu nebo čínský cloud, cla 65 % s odvetou proti US firmám, cloud ve FQ3 pod 40 %, další placing, snížení cíle 2030. **Definitivně by tezi rozbily** US sankce na mateřskou firmu, které by US investory donutily prodat, nebo pád růstu cloudu pod 20 % ve FY28 při pokračujícím capexu. [Názor]

**KPI pro Tracker:** růst cloudu (celkem / externí / rekurentní) · AI tržby a jejich podíl · marže EBITA cloudu · capex, FCF, čistá hotovost · CMR srovnatelně · EBITA e-commerce a ztráty quick commerce · ztráta AI Labs, MaaS ARR · odkupy / emise · T-Head (V900, IPO) · regulace (BIS, Entity List, 1260H, příměří, MATCH) · Southbound toky · cíle analytiků.

## Krok 14 – zdroje

- **Quartr – firma a eventy:** [Alibaba (3609)](https://web.quartr.com/m/companies/3609) · [FQ2 FY27 event + summary](https://web.quartr.com/m/events/736903) · [FQ3 FY27 (18. 3. 2027)](https://web.quartr.com/m/events/805283)
- **Quartr – FQ2 FY27 6-K:** [dokument](https://web.quartr.com/m/documents/4039483) ([úvod](https://web.quartr.com/m/sources/s84943482235), [souhrn](https://web.quartr.com/m/sources/s83374095865), [segmenty tržby](https://web.quartr.com/m/sources/s52366771818), [segmenty EBITA](https://web.quartr.com/m/sources/s83338372521), [H1 EBITA](https://web.quartr.com/m/sources/s62105763306), [cloud rozpad](https://web.quartr.com/m/sources/s51607156695), [náklady](https://web.quartr.com/m/sources/s58490963179), [marketing a kontra-tržby](https://web.quartr.com/m/sources/s46312312614), [investiční výnosy](https://web.quartr.com/m/sources/s47219366357), [equity method/Ant](https://web.quartr.com/m/sources/s57030586385), [výsledovka](https://web.quartr.com/m/sources/s85389222986), [rozvaha](https://web.quartr.com/m/sources/s56344613682), [rozvaha 2](https://web.quartr.com/m/sources/s65090635936), [likvidita a financování](https://web.quartr.com/m/sources/s73196560983), [cash flow](https://web.quartr.com/m/sources/s85295063119), [odkupy](https://web.quartr.com/m/sources/s76988014888), [capex](https://web.quartr.com/m/sources/s76638314178), [88VIP, cloud](https://web.quartr.com/m/sources/s58652330804))
- **Quartr – call FQ2 FY27:** [účastníci](https://web.quartr.com/m/sources/s84969011269238999743318) · [výhled cloudu 30–45 %](https://web.quartr.com/m/sources/s76640259869469995534902) · [cíl 20 GW](https://web.quartr.com/m/sources/s77326588254716442804131) · [kladný cash flow 2H 2028](https://web.quartr.com/m/sources/s62140373642306977803226) · [ceny a marže 2027–28](https://web.quartr.com/m/sources/s81498714611751646665748) · [čistá hotovost](https://web.quartr.com/m/sources/s72547695879391345264377) · [quick commerce](https://web.quartr.com/m/sources/s58504687183742164106318) · [compliance](https://web.quartr.com/m/sources/s93105657392906480406404) · [T-Head roadmapa](https://web.quartr.com/m/sources/s93457855228703473757824) · [MaaS ARR](https://web.quartr.com/m/sources/s193986698930433985912) · [spotřeba](https://web.quartr.com/m/sources/s361824975483788171965) · [podíl na trhu (dossier)](https://web.quartr.com/m/sources/s83402379953)
- **Quartr – finance:** [FY21](https://web.quartr.com/m/documents/2195404), [FY22](https://web.quartr.com/m/documents/2195405), [FY23](https://web.quartr.com/m/documents/2195408), [FY24](https://web.quartr.com/m/documents/2195423), [FY25](https://web.quartr.com/m/documents/2195426), [FY26](https://web.quartr.com/m/documents/3351110), kvartály [FQ2 FY26](https://web.quartr.com/m/documents/2337637), [FQ3 FY26](https://web.quartr.com/m/documents/3112693), [FQ4 FY26](https://web.quartr.com/m/documents/3320708), [FQ1 FY27](https://web.quartr.com/m/documents/3688993)
- **Research log a repo:** log 2026-11 · GS 13., 16., 21. a 28. 11.; MS 8., 12., 15., 16., 21., 23., 26. a 27. 11.; SG 16., 18., 20., 26. a 27. 11.; Gavekal 12., 13., 17., 25. a 27. 11.; BCA 18., 19., 20. a 23. 11.; HSBC 27. 11.; UBP 11. 11.; Alpine 23. 11.; Hawkeye 19., 20., 23. a 25. 11. · `research/house-views.md` · `research/themes.md` (#china/#us-china, #ai-capex) · `companies/BABA/dossier.md` · `briefs/alerts/2026-11-18.md` · `companies/IOVA/deep-dive-v1.md` a `companies/RHM/deep-dive-v1.md` (formát) · `state/prices.json` · `tools/portfolio.py` (30. 11.)
- **Web – trh a analytici:** [StockAnalysis](https://stockanalysis.com/stocks/baba/) · [Blockchain.News 25. 11.](https://blockchain.news/news/20261125-price-prediction-target-baba-alibaba-tests-key-support-after-another) · [Yahoo/Barchart 28. 11.](https://finance.yahoo.com/markets/stocks/articles/alibaba-soars-11-week-even-103500998.html) · [TIKR 14. 10.](https://www.tikr.com/blog/alibaba-stock-is-down-38-from-its-2025-high-jpmorgan-sees-81-upside) · [24/7 Wall St 19. 11. (Burry)](https://247wallst.com/investing/2026/11/19/with-alibaba-stock-down-45-in-the-last-year-michael-burry-reveals-the-price-hed-buy/) · [Investing.com](https://www.investing.com/news/stock-market-news/alibaba-earnings-analysis-questions-answered-and-next-catalysts-93CH-5039868) · [ad-hoc-news 18. 11.](https://www.ad-hoc-news.de/boerse/news/corporate-news/alibaba-stock-aletheia-raises-target-to-190-us-dollars-before-results/70530716)
- **Web – firma, vlastníci, regulace:** [Alibaba – placing 80 mld. HKD](https://www.alibabagroup.com/en-US/document-2028384807859257344) · [StockAnalysis/Reuters – Entity List Apex](https://stockanalysis.com/news/us-blacklists-alibaba-unit-megaspeed/) · [Simply Wall St – vlastníci](https://simplywall.st/stocks/us/retail/nyse-baba/alibaba-group-holding/ownership) · [Sacra – Ant Group](https://sacra.com/c/ant-group) · [KuCoin – T-Head IPO](https://www.kucoin.com/news/flash/alibaba-files-for-hong-kong-ipo-of-t-head-chip-unit-amid-cooling-valuations) · [FXStreet 2023 – Jack Ma a Ant](https://www.fxstreet.com/news/alibaba-stock-news-and-forecast-baba-jumps-more-than-4-on-jack-ma-shedding-control-of-ant-group-202301091350) · [GlobeNewswire – BFA Law](https://globenewswire.com/news-release/2026/11/27/3411145/0/en/baba-legal-news-alibaba-sued-for-securities-fraud-after-export-control-allegations-spark-7-stock-drop-investors-notified-to-contact-bfa-law.html) · dossier ([eToro](https://www.etoro.com/markets/baba))
- **Výpočty:** `companies/BABA/valuation-v1.py` (snapshot, SOTP, scénáře, citlivosti, reverse SOTP, kontrola proti konsenzu, dopad na portfolio) · váhy `tools/portfolio.py`
- **Nedostupné v tomto běhu:** MarketBeat, GuruFocus, Benzinga a Bamboo Works (stránky neprošly). Neověřil jsem auditora, detaily VIE a Partnership, násobky Tencentu, PDD a JD, adj. EBITA za FQ3–FQ4 FY26 v nové struktuře, rozpad EBITA uvnitř e-commerce skupiny (Čína / quick commerce / mezinárodní), přesnou hodnotu podílů mimo Ant ani historická minima ceny 2022–24.
- **Rozpory v datech:** close 25. 11. je podle StockAnalysis a `prices.json` 86,26, podle Blockchain.News 83,04 USD (RSI 30,1 je z jejich řady). Horní hranice 52W: 181,10 (StockAnalysis) vs. 192,33 (eToro v dossieru).

## Krok 15 – uložení

- `companies/BABA/deep-dive-v1.md` (tento soubor), `companies/BABA/valuation-v1.py`
- Dossier aktualizován (signál, teze, scénáře, Potvrdí/Vyvrátí, KPI, katalyzátory, Entity List Apex, Deník změn). `universe.yaml` (`last_deep_dive`), `state.json` (odebrání z `deep_dive_queue`, `refresh_queue`) aktualizuje hlavní běh.
- Claude Doc: [Deep dive: Alibaba Group (BABA) – 1. 12. 2026](https://claude.ai/artifact/UueNZTJtJYRvNaGbgY8eZe)

[Analýza uložena: companies/BABA/deep-dive-v1.md]
