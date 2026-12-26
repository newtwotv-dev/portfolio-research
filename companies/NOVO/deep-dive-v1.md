# Deep dive: Novo Nordisk (NOVO) – v1 – 26. 12. 2026

_Claude Doc: https://claude.ai/artifact/1PjU3yHKWzcMz6VwZD4kvA_

## Verdikt

- **Signál:** 🟢 → 🟡 **Sledovat: držet, nepřikupovat.** Schválení Glemway (17. 12.) byla událost, ne obrat. Model dává vážený výnos **~6,9 % p. a.** proti požadovaným 10–12 %. Na Buy to nestačí ani zdaleka. Další test je guidance 2027 (3. 2. 2027). Bez ⚡. [Názor/Odhad, Python]
- **Teze v jedné větě:** P/E ~12× vypadá levně, ale levné není. Trh za 273,95 DKK počítá s tím, že Novo přežije americký LOE semaglutidu (2031–32) skoro bez škrábnutí. Reverse DCF při WACC 8,5 % chce růst tržeb ~7 % ročně 2027–31. Edge je úzký: krátkodobě vidím větší cenový reset v 2027, než čeká konsenzus EPS (~22 DKK). Střednědobě je naopak podceněná síla Wegovy pill (73 % orálního trhu v US). [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 12/2028 = P/E × upr. EPS 2029E + dividendy 2027–28):** bear **186 DKK** (−32 %, 30 %) · base **324 DKK** (+18 %, 50 %) · bull **473 DKK** (+73 %, 20 %). **Vážený 313 DKK = +14 % za 2 roky, ~6,9 % p. a.** [Odhad, Python]
- **Požadovaný výnos 10–12 % p. a.** Laťku splňuje cena pod **~249–259 DKK**. Hranice Buy (+50 % váženě) je **~209 DKK**. Při násobcích o 1× vyšších vychází ~10,7 % p. a., o 1× nižších ~2,8 % p. a. Výsledek tedy visí hlavně na násobku. [Odhad, Python]
- **Pozice:** Tomáš **1,9 %** (3,1048 ks za 336,35 DKK, dnes −18,6 %). Rámec **1–2 %**, takže na horní hraně. Bear by portfolio stál ~0,6 p. b., bull by přidal ~1,4 p. b. Michal nedrží a nemá kupovat. [Fakt/Odhad, `tools/portfolio.py` k 24. 12., Python]
- **Co rozhodne:** **guidance 2027 (3. 2. 2027)** od nového CFO La Corteho. Pak tempo Glemway a Wegovy pill v Q1 (5. 5. 2027), nástup Foundayo a generik semaglutidu v Číně (ochrana dat do 4/2027), RENEW 1/2 (pol. 2027) a REDEFINE 3 (KV studie Glemway, 4Q27).

_Verze v1, předchozí verze neexistuje. Cena pro výpočty **273,95 DKK** (close Kodaň 23. 12. 2026, 24.–25. 12. zavřeno; `state/prices.json`, [tradedesk](https://tradedesk.dk/stock/novo-b.co)). Kurz DKK/CZK 3,273 (ČNB 23. 12.). „Upravené“ = bez nepeněžního rozpuštění rezervy 340B (26,8 mld. DKK v Q1 2026), jak to reportuje firma. Výpočty v `companies/NOVO/valuation-v1.py`._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Pharmaceuticals. Diabetes a obezita (GLP-1, inzulin) dělají ~93 % tržeb Q3, zbytek vzácná onemocnění krve a endokrinní poruchy [Fakt, výpočet] | [Quartr Q3](https://web.quartr.com/m/sources/s76693198610) |
| HQ, listingy, ticker | Bagsværd, Dánsko. Nasdaq Copenhagen **NOVO B** (ISIN DK0062498333), ADR **NVO** na NYSE [Fakt] | `universe.yaml`, [Quartr](https://web.quartr.com/m/companies/3875) |
| Cena, 52W | **273,95 DKK** (23. 12.). 52W 214,05–391,30 DKK podle tradedesk. Dossier k 19. 11. měl 224,25–409,95 (MarketScreener), zdroje se liší podle okna [Fakt] | [tradedesk](https://tradedesk.dk/stock/novo-b.co) |
| Market cap / EV | **~1 206 mld. DKK** (4,401 mld. akcií v oběhu), ~161 mld. EUR. EV **~1 285 mld. DKK** (čistý dluh 79,7 mld. bez leasingů) [Fakt/Odhad, Python] | [StockTitan 23. 12.](https://stocktitan.net/news/NVO/novo-nordisk-a-s-share-repurchase-vme9379qgwtm.html), [Quartr Q3](https://web.quartr.com/m/sources/s85329186171) |
| Free float / insideři | Novo Holdings drží **28,1 % kapitálu a 77,3 % hlasů**. Vlastní akcie 1,4 %. Free float tedy ~70 % kapitálu. Insidery mimo Holdings jsem nedohledal [Fakt/Odhad] | [Quartr AR 2025](https://web.quartr.com/m/sources/s53734289016), [StockTitan](https://stocktitan.net/news/NVO/novo-nordisk-a-s-share-repurchase-vme9379qgwtm.html) |
| Tržby | FY 2025 **309,1 mld. DKK**. TTM reportovaně 333,7 mld., bez 340B ~306,9 mld. 9M 2026 upravené 227,7 mld. (+2 % CER) [Fakt, výpočet] | [Quartr FY25](https://web.quartr.com/m/documents/2746956), [Quartr Q3](https://web.quartr.com/m/sources/s63365707973) |
| Marže | TTM reportovaně: hrubá 80,8 %, EBIT 42,4 %, čistá 33,9 % (nadsazeno o 340B). Q3 upravená hrubá 82,1 %, upravená EBIT 40,1 %. FCF 9M 83,8 mld. (~37 % upr. tržeb), guidance FY jen 60–70 mld. [Fakt, výpočet] | [Quartr Q3](https://web.quartr.com/m/sources/s58229703194), [Quartr](https://web.quartr.com/m/sources/s85329186171) |
| Net debt / EBITDA | Čistý dluh 79,7 mld. DKK (30. 9.) ≈ **0,5×** upravené EBITDA TTM ~148 mld. [Fakt/Odhad, výpočet z Quartr] | [Quartr](https://web.quartr.com/m/sources/s85329186171) |
| Násobky | P/E ~12,5× upr. EPS 2026E (~21,9 DKK), ~12,3× konsenzus 2027 (~22,2 DKK). EV/upr. EBIT 2026E ~10,2×. Div. výnos ~4,3 % [Odhad, Python] | Python, log 2026-12 · HSBC 10. 12. |
| CEO / CFO | Mike Doustdar (CEO). CFO Karsten Munk Knudsen končí 31. 12., od 1. 1. 2027 Luigi La Corte [Fakt] | [Quartr](https://web.quartr.com/m/sources/s72388224937) |
| IR | [novonordisk.com/investors](https://www.novonordisk.com/investors.html) | – |
| Konsenzus | **Hold.** 26 analytiků (5 Buy / 16 Hold / 5 Sell), průměrný cíl ~300–303 DKK (+10 %). ADR: Hold, 14 analytiků, cíl 44,57 USD (4. 12.) [Fakt] | [Investing.com](https://www.investing.com/equities/novo-nordisk) (stav 19. 10.), dossier (MarketScreener 19. 11.), [StockAnalysis](https://stockanalysis.com/stocks/nvo/) |
| Likvidita | B akcie v Kodani ~4,8 mil. ks denně (3M průměr, říjen) ≈ 1,3 mld. DKK. ADR ~8,4 mil. ks (4. 12.). **Nadprůměrná** i na svou velikost [Fakt/Odhad] | [Investing.com](https://www.investing.com/equities/novo-nordisk), [StockAnalysis](https://stockanalysis.com/stocks/nvo/) |
| RSI 14 | **46,8** (neutrální) [Fakt] | [tradedesk](https://tradedesk.dk/stock/novo-b.co) |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** Tomášova pozice na XTB (3,1048 ks za 336,35 DKK). Datum nákupu v repu není. V dossieru je firma od onboardingu 20. 11. 2026. [Fakt, `config/portfolio.yaml`, dossier]
- **Proč je cena tam, kde je:** Za rok −21 % (ADR) a od 52W maxima ~−30 %. [Fakt, [Foreign Policy Journal 23. 12.](https://www.foreignpolicyjournal.com/2026/12/23/down-21-this-year-novo-nordisk-nyse-nvo-bets-on-fda-cleared-glemway-to-reclaim-ground-in-obesity-race-against-lilly-nyse-lly/), tradedesk] HSBC to popisuje jako sérii ztráty důvěry: v únoru až březnu „trust reset“, ve 2Q spor o dno a přehodnocení CagriSema, ve 3Q slabý CMD a ve 4Q obavy z orálních léků a cen. [Fakt, log 2026-12 · HSBC 10. 12. (Exh. 14)] Glemway 17. 12. trh přijal stylem „sell the news“: 18. 12. close −2,24 %, ADR −3,95 %. [Fakt, dossier 19. 12.]
- **Trh dnes:** Obezita roste objemově (globální značkový trh +70 % MAT k srpnu 2026). [Fakt, [Quartr](https://web.quartr.com/m/sources/s82921925720)] Ceny ale padají. Lilly v Q3 2026 rostla o 39 % při realizovaných cenách −15 % a objemech +53 %. [Fakt, [Drugnews](https://drugnews.com.tw/articles/2026-11-02-lilly-q3-2026-glp1-price-cut-volume-novo-en.html)] Lilly drží ~64,6 % celého US trhu obezity, Novo vede jen v orálních přípravcích (73 %). [Fakt, [Fierce Pharma 18. 12.](https://www.fiercepharma.com/pharma/oral-glp-1-tracker-launch-trajectories-lilly-foundayo-novo-wegovy-pill)]
- **Výhled:** Cíl Novo je středně jednociferný CAGR tržeb 2026–30. [Fakt, [Quartr](https://web.quartr.com/m/sources/s323152347477713685116)] HSBC je medvědí na hodnotu celého trhu obezity: generika mimo US v 2027, US útes 2032 a od 2029 další srovnatelné léky. [Fakt/Názor autora, log 2026-12 · HSBC 10. 12.]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Konsenzus je Hold, cíl ~300 DKK. Čeká zhruba ploché EPS 2027 (~22 DKK, mírně nad 2026). BofA vidí tržby i EBIT 2027 v pásmu −3 až +5 % CER. [Fakt, log 2026-12 · HSBC 10. 12., dossier (BofA 1. 12.)] Medvědi (BofA Underperform, MS UW, DB Sell) argumentují ztrátou podílu vůči Lilly, cenami a LOE. [Fakt, dossier, [Investing.com](https://www.investing.com/equities/novo-nordisk)] Násobek ~12× je proti 5letému průměru ~28× „levný“. [Fakt, [Zacks/Yahoo 10. 12.](https://finance.yahoo.com/markets/stocks/articles/novos-2027-outlook-investors-expect-143400217.html)]

**Co si myslím já:**
1. **2027 bude horší, než ukazuje konsenzus EPS.** Od 1. 1. 2027 se sejdou tři cenové šoky v US: list price Wegovy a Ozempic klesá na 675 USD (u Wegovy ~−50 %), v Medicare startuje vyjednaná cena (Ozempic 274 USD, Wegovy 385 USD měsíčně) a Glemway startuje na samoplátcovských 149/299 USD. [Fakt, [Quartr](https://web.quartr.com/m/sources/s67683782012), [Fierce Healthcare](https://www.fiercehealthcare.com/pharma/medicare-unveils-price-reductions-15-drugs-including-novos-semaglutide), [Zacks/Yahoo](https://finance.yahoo.com/markets/stocks/articles/novos-2027-outlook-investors-expect-143400217.html), [glp1answers](https://www.glp1answers.org/learn/medications/glemway)] K tomu CEO sám řekl, že příznivý gross-to-net z 2026 se nemusí opakovat, LOE v IO se zannualizuje a v Číně přijde LOE. [Fakt, [Quartr](https://web.quartr.com/m/sources/s74519353038660050735854)] Moje base má EPS 2027 ~21 DKK, tj. ~5 % pod konsenzem. HSBC je ještě o 2 p. b. níž (20,69). [Odhad, Python]
2. **Střednědobě je podceněná orální franšíza.** Wegovy pill má rekordních ~187 tis. receptů týdně a 73 % orálního trhu proti Foundayo (~69 tis.). [Fakt, [Fierce Pharma 18. 12.](https://www.fiercepharma.com/pharma/oral-glp-1-tracker-launch-trajectories-lilly-foundayo-novo-wegovy-pill)] V Q3 udělala 5,4 mld. DKK, zatímco Foundayo 184 mil. USD. [Fakt, tamtéž] Do 1H27 má být pill ve 20+ zemích. [Fakt, [Quartr](https://web.quartr.com/m/sources/s55823574574308690857636)]
3. **Dlouhodobý problém (LOE) trh ale nepodceňuje, spíš naopak.** Reverse DCF ukazuje, že dnešní cena už předpokládá zdravý růst a měkké přistání po LOE (krok 9). „Levné P/E“ je tedy férová cena za franšízu, které za 5–6 let vyprší hlavní patent. [Odhad, Python]

**Kde je trh vedle:** Málo. Variant perception je **úzká a časová**: krátkodobé riziko kolem guidance 2027 je dolů, střednědobá opce (pill, Glemway v IO, amycretin) je nahoru. Proto signál 🟡 a žádný Buy. Pokračuju v plném rozboru, protože pozice je držená a potřebuje laťky. [Názor]

## Krok 3 – byznys model

**Co firma dělá:** Vyvíjí, vyrábí a prodává peptidové léky na diabetes a obezitu. Klíčová molekula je semaglutid (Ozempic, Rybelsus, Wegovy, Wegovy pill, nově Glemway s cagrilintidem). Léčí 47,8 mil. lidí. [Fakt, [Quartr](https://web.quartr.com/m/sources/s58734033957)]

**Segmenty Q3 2026 (upravené, CER):**

| Segment | Tržby Q3 | Růst | Poznámka |
|---|---|---|---|
| Obezita (Wegovy, pill) | 26,1 mld. DKK | +22 % | US +20 %, IO +24 % |
| Diabetes (GLP-1 + inzulin) | 47,5 mld. DKK | −5 % | US GLP-1 diabetes −10 %, inzulin −13 % |
| Vzácná onemocnění | 5,5 mld. DKK | +15 % | Frehemgo (hemofilie) launch 2027 |
| **Celkem** | **79,2 mld. DKK** | **+4 %** | US +1 %, IO +8 % |

Zdroj: [Quartr Q3](https://web.quartr.com/m/sources/s76693198610), [Quartr](https://web.quartr.com/m/sources/s65331715287), [Quartr](https://web.quartr.com/m/sources/s61286104188). [Fakt]

**Jak vydělává:** Objem × čistá cena. Čistá cena v US klesá: Ozempic o 10–15 % ročně, Wegovy o 30–35 % v Q3. [Fakt, [Quartr](https://web.quartr.com/m/sources/s69684357105098071043552), dossier ([Quartr](https://web.quartr.com/m/sources/s56144021330813418703528))] Plátci podle US šéfa hlídají hlavně objem (cena × objem). Zaměstnavatelé jako Pepsi a Starbucks omezují úhrady. [Fakt, [Quartr](https://web.quartr.com/m/sources/s49395845150500058992793)] 58 % tržeb jde z US. [Fakt, log 2026-12 · GS 17. 12.]

**Metriky pro farmu (pipeline s pravděpodobností):**

| Asset | Fáze / milník | Pravděpodobnost / dopad | Zdroj |
|---|---|---|---|
| Glemway (CagriSema) | schváleno FDA 17. 12., launch 1/2027. REDEFINE 4 vs. Zepbound: 20,2 vs. 23,6 % hmotnosti, non-inferiorita nesplněna | HSBC peak ~35 mld. DKK | [ad-hoc-news 19. 12.](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/novo-nordisk-s-pipeline-delivers-fresh-data-while-glemway-launch-draws-a-measured-reception/70690401), log 2026-12 · HSBC 10. 12. |
| REDEFINE 3 (KV studie Glemway) | 4Q27 | HSBC „vysoké riziko replikace“, dopad +3 / −14 % | log 2026-12 · HSBC 10. 12. |
| Cagrilintid samotný (RENEW 1, 2) | pol. 2027 | HSBC +1 / −5 % | [Quartr](https://web.quartr.com/m/sources/s88694446841757661239935), HSBC |
| Amycretin s.c. (AMAZE 1) / p.o. (AMAZE 9) | fáze 3, AMAZE 9 v 2028 | HSBC AMAZE 1: 68 → 44 % po kontrole dat | [Quartr](https://web.quartr.com/m/sources/s94242302795279804746676), log 2026-12 · HSBC 15. 12. |
| Triple agonisté (UBT251, GLP-1/GIP/amylin) | fáze 1/2, 1H27 | – | [Quartr](https://web.quartr.com/m/sources/s88694446841757661239935) |
| Frehemgo (denecimig), etavopivat | EU launch, US 1H27; etavopivat podán, krize −27 % | diverzifikace, malé | [Quartr](https://web.quartr.com/m/sources/s66788711009), dossier |

Letos přišly odpisy pipeline 15,0 mld. DKK (ziltivekimab, monlunabant). [Fakt, [Quartr](https://web.quartr.com/m/sources/s76414372547)]

**Moat:** Výroba peptidů ve velkém (capex ~50 mld. DKK ročně), 100 let v diabetu a značka Wegovy. Patent na semaglutid je ale konečný. V Kanadě (generika od 5/2026), Indii a Brazílii (patent do 20. 3. 2026) už padl. V Číně patent vypršel v 3/2026 a ochrana dat běží do 4/2027. V US jde o 2031 (BofA) nebo 2032 (HSBC). [Fakt, [sourceglp-1](https://sourceglp-1.com/blog/generic-semaglutide-canada-india-brazil-2026.html), log 2026-12 · HSBC 10. 12.] Moat je tedy silný ve výrobě a distribuci, ale časově omezený v produktu. [Názor]

**Produkt a recenze:** Glemway má podle William Blair častější a horší GI vedlejší účinky (srovnání napříč studiemi). Štítek neprokazuje KV benefit. TD Cowen kvůli promo ceně 299 USD čeká tlak na krátkodobé tržby. [Fakt/Názor autorů, [ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/novo-nordisk-s-pipeline-delivers-fresh-data-while-glemway-launch-draws-a-measured-reception/70690401), [TD Cowen/TipRanks](https://www.newsbreak.com/tipranks-336537182/5087102825656-novo-nordisk-hold-rating-maintained-as-glemway-approval-faces-pricing-and-coverage-uncertainty-42-price-target-unchanged)] Wegovy pill v UK drží ~90 % orálního segmentu a v Německu prodal za 6 týdnů ~100 tis. balení, hlavně novým pacientům. [Fakt, [Quartr](https://web.quartr.com/m/sources/s55823574574308690857636)]

## Krok 4 – finance

| Rok | Tržby (mld. DKK) | Růst | EBIT | EBIT marže | Čistý zisk | OCF | Capex | OCF − capex | Dividendy | Buyback |
|---|---|---|---|---|---|---|---|---|---|---|
| 2020 | 126,9 | – | 54,1 | 42,6 % | 42,1 | 52,0 | 5,8 | 46,1 | – | – |
| 2021 | 140,8 | +11 % | 58,6 | 41,6 % | 47,8 | 55,0 | 6,3 | 48,7 | – | – |
| 2022 | 177,0 | +26 % | 74,8 | 42,3 % | 55,5 | 78,9 | 12,1 | 66,7 | 25,3 | 24,1 |
| 2023 | 232,3 | +31 % | 102,6 | 44,2 % | 83,7 | 108,9 | 25,8 | 83,1 | 31,8 | 29,9 |
| 2024 | 290,4 | +25 % | 128,3 | 44,2 % | 101,0 | 121,0 | 47,2 | 73,8 | – | – |
| 2025 | 309,1 | +6 % | 127,7 | 41,3 % | 102,4 | 119,1 | 60,1 | 59,0 | 51,8 | 1,4 |
| TTM 3Q26 | 333,7 (bez 340B ~306,9) | – | 141,4 | 42,4 % | 113,2 | – | – | – | – | – |

Zdroj: [Quartr financials](https://web.quartr.com/m/documents/2746956) (roční reporty 2020–2025, [2024](https://web.quartr.com/m/documents/2205057), [2023](https://web.quartr.com/m/documents/2205106)), kvartály [Q3 26](https://web.quartr.com/m/documents/3666788), [Q2 26](https://web.quartr.com/m/documents/3666787), [Q1 26](https://web.quartr.com/m/documents/3288443), [Q4 25](https://web.quartr.com/m/documents/2738397). Dividendy a buyback 2024 Quartr uvádí nevěrohodně (44 a 20 mil.), proto chybí. Akvizice 2024 82,2 mld. DKK (výrobní závody Catalent). [Fakt/výpočet]

**Kvalita zisku:** Reportovaný zisk 2026 je zkreslený oběma směry. Nahoru ho tlačí nepeněžní rozpuštění rezervy 340B (26,8 mld.), dolů odpisy pipeline a sítě 15,0 mld. za 9M. [Fakt, [Quartr](https://web.quartr.com/m/sources/s44721498493), [Quartr](https://web.quartr.com/m/sources/s76414372547)] Upravené čísla jsou lepší vodítko. 9M upravený EBIT 98,0 mld. (+8 % CER), marže 43,0 %. [Fakt, [Quartr](https://web.quartr.com/m/sources/s63365707973)]

**Konverze na FCF:** Capex vyskočil z 6 mld. (2021) na 60 mld. (2025) kvůli výstavbě kapacit (API, fill-finish). OCF − capex proto klesá, i když EBIT drží. [Fakt, Quartr] FCF 9M 2026 byl 83,8 mld., guidance na celý rok ale jen 60–70 mld. Z toho plyne záporný FCF v Q4 (~−14 až −24 mld.). Příčinu firma v dostupných zdrojích nevysvětluje. Může jít o načasování rabatů. [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s85329186171)]

**Přechodné vs. strukturální:**
- Přechodné: nízká srovnávací základna Q3 2025 (transformační náklady 9 mld.), příznivý US gross-to-net v 2026, rozpuštění 340B. [Fakt, [Quartr](https://web.quartr.com/m/sources/s268708082558203073583)]
- Strukturální: cenová eroze v US, LOE v IO, pokles diabetu (−5 %), ztráta podílu vůči Lilly mimo orální segment, plochá US poptávka po obezitě mimo Medicare Bridge (květen–říjen). [Fakt, [Quartr](https://web.quartr.com/m/sources/s330827600601202278586)]

**Model 2027–2029 (upravené, mld. DKK):**

| Scénář | Tržby 2027 / 28 / 29 | EBIT marže | EPS 2027 / 28 / 29 (DKK) |
|---|---|---|---|
| Bear | 281 / 275 / 275 | 37 → 36 % | 18,3 / 17,6 / 17,7 |
| Base | 299 / 311 / 326 | 40 → 41 % | 21,1 / 22,4 / 24,1 |
| Bull | 314 / 342 / 373 | 42 → 43 % | 23,3 / 26,3 / 28,9 |

Výchozí bod 2026E: upravené tržby ~302 mld., upravený EBIT ~126 mld., EPS ~21,9 DKK. Daň 22 %, buyback ~1 % akcií ročně. Zdroj: `valuation-v1.py`. [Odhad, Python]

## Krok 5 – alokace kapitálu

- **Priority:** interní růst (capex), dividendy, business development v R&D a flexibilní buybacky. [Fakt, [Quartr](https://web.quartr.com/m/sources/s43439223016)]
- **Návratnost 2026:** za 9M 61,9 mld. DKK (dividendy 51,9 mld., buyback 10,0 mld.). Buyback do 15 mld.: k 22. 12. odkoupeno 49,7 mil. akcií za 13,77 mld. DKK, průměrně za 277,23 DKK. [Fakt, [Quartr](https://web.quartr.com/m/sources/s85329186171), [StockTitan](https://stocktitan.net/news/NVO/novo-nordisk-a-s-share-repurchase-vme9379qgwtm.html)]
- **Pokrytí:** Dividendy a buyback (~66 mld.) zhruba odpovídají celoročnímu FCF (60–70 mld.). Čistý dluh tedy klesat nebude, dokud capex neklesne. [Odhad]
- **M&A:** 2024 výrobní závody Catalent za 82,2 mld. DKK v hotovosti (přes Novo Holdings). Jde o kapacitu bez vlastních zisků, takže násobek EBITDA s ani bez synergií spočítat nejde. Hodnota je v rychlejším náběhu výroby. [Fakt/Názor, [Quartr 2024](https://web.quartr.com/m/documents/2205057)] BofA kritizuje nejasnou M&A strategii. [Fakt, dossier (BofA 1. 12.)]
- **Hodnocení:** Disciplína dobrá, dividenda kryta. Rizikem je capex, který může skončit jako nadbytečná kapacita, pokud ceny spadnou rychleji než porostou objemy. Odpis „rightsizing“ výrobní sítě 4,1 mld. v 2026 je první signál. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s76414372547)]

## Krok 6 – rozvaha

| Položka (30. 9. 2026) | Hodnota |
|---|---|
| Hotovost a krátkodobé investice | 46,4 mld. DKK |
| Hrubý dluh (bez leasingů, dopočet) | ~126 mld. DKK, z toho krátkodobá část 16,7 mld. |
| Čistý dluh (bez leasingů) | 79,7 mld. DKK |
| Vlastní kapitál | 217,8 mld. DKK (36,4 % aktiv) |
| Goodwill + nehmotná aktiva | 19,4 + 92,4 mld. DKK |
| Čistý dluh / upr. EBITDA TTM | ~0,5× |

Zdroj: [Quartr Q3](https://web.quartr.com/m/documents/3666788), [Quartr](https://web.quartr.com/m/sources/s85329186171). [Fakt/výpočet]

**Čtení:** Rozvaha je silná. Dluh vznikl hlavně kvůli Catalentu (2024) a dá se splatit z ~1 roku FCF. Rating a splatnosti dluhopisů jsem v tomto běhu neověřil. Riziko je spíš v nehmotných aktivech (pipeline), která už letos stála 15 mld. odpisů. [Fakt/Názor]

## Krok 7 – vlastnická struktura a governance

- **Kontrolní akcionář:** Novo Holdings A/S (100% vlastněná Novo Nordisk Foundation) má 28,1 % kapitálu a 77,3 % hlasů přes A akcie. A i B akcie dostávají stejnou dividendu. [Fakt, [Quartr AR 2025](https://web.quartr.com/m/sources/s53734289016), [Quartr](https://web.quartr.com/m/sources/s51857767002)]
- **Transakce se spřízněnou stranou:** Novo Holdings koupila Catalent a Novo Nordisk od ní převzala tři závody. Šlo o transakci uvnitř skupiny, ale za tržní ceny podle firmy. [Fakt/Názor, Quartr 2024]
- **Board:** Mimořádná valná hromada 14. 11. 2025 vyměnila board: 7 členů odešlo a 4 noví přišli. Nezávislí byli jen 2 z 5 zvolených akcionáři, cíl je aspoň 4 od AGM 2026. Nadace tak posílila přímou kontrolu. [Fakt, [Novo AR 2025](https://annualreport.novonordisk.com/2025/governance/corporate-governance.html)]
- **Management:** nový CEO (Doustdar), nová strategie a značka, výměna CFO k 1. 1. 2027. Guidance 2027 tak sestaví nový CFO, což zvyšuje šanci na konzervativní „kitchen-sink“ start. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s72388224937)]
- **Insider trading, auditor:** v tomto běhu nedohledáno. [Fakt]
- **ADR:** 488,7 mil. ADR = ~15,3 % B kapitálu. [Fakt, [Quartr](https://web.quartr.com/m/sources/s51420581387)]

**Závěr:** Nadace dává stabilitu a chrání před převzetím. Minoritní akcionáři ale nemají vliv a nezávislost boardu je nízká. Pro pozici 1–2 % to není problém, jen žádná M&A prémie. [Názor]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní alternativa (globální nebo evropské akcie) ~7–8 % ročně v DKK/EUR. [Odhad]

**Faktory specifické pro Novo:**

1. **Koncentrace na semaglutid a GLP-1 (↑ +1,5 pb):** ~93 % tržeb z diabetu a obezity, většina z jedné molekuly. [Fakt, výpočet z Quartr]
2. **US cenová a politická expozice (↑ +1 pb):** 58 % tržeb z US. V 2027 se sejde list price 675 USD, Medicare MFP a promo ceny. GS čeká změny cen léků v každé zdravotní dohodě 2027. [Fakt, log 2026-12 · GS 9. 12., GS 17. 12.]
3. **LOE 2031–32 (↑ +1 pb):** HSBC počítá s expozicí LOE ~80 % tržeb v 2032. [Fakt, log 2026-12 · HSBC 10. 12.]
4. **Konkurenční pozice vůči Lilly (↑ +0,5 pb):** Lilly 64,6 % US trhu obezity, Glemway v head-to-head prohrála. [Fakt, [Fierce Pharma](https://www.fiercepharma.com/pharma/oral-glp-1-tracker-launch-trajectories-lilly-foundayo-novo-wegovy-pill), [ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/novo-nordisk-s-pipeline-delivers-fresh-data-while-glemway-launch-draws-a-measured-reception/70690401)]
5. **Výměna managementu a boardu (↑ +0,5 pb):** nový CEO, CFO i board během 14 měsíců. [Fakt]
6. **Rozvaha, FCF, dividenda, likvidita a stabilní vlastník (↓ −1,5 až −2 pb):** 0,5× páka, 4,3% výnos, jedna z nejlikvidnějších akcií Evropy. [Fakt/Odhad]

**Implikovaný požadovaný výnos: 10–12 % p. a.** včetně dividend. Rizika produktu a cen převažují nad kvalitou rozvahy. Výsledek je přitom binárnější, než napovídá defenzivní pověst. Pro srovnání: HSBC používá WACC 11 % (beta 1,70), StockAnalysis ukazuje betu ADR jen 0,37. Rozpor beru jako argument pro střed pásma. [Názor, log 2026-12 · HSBC 10. 12., [StockAnalysis](https://stockanalysis.com/stocks/nvo/)]

**Horizont: ~2 roky (do 12/2028).** Do té doby přijdou dvě guidance (2027, 2028), první rok Glemway, KV studie REDEFINE 3 (4Q27), RENEW a AMAZE 9 (2028) a generika v Číně. Pak se pozornost přesune na US LOE. [Fakt/Názor]

## Krok 9 – valuace

**Násobky proti peers:**

| Firma | P/E | Zdroj |
|---|---|---|
| Novo (dnes) | ~12,3× konsenzus 2027, ~12,5× upr. 2026E. NTM 12,1× k 15. 12. | Python, log 2026-12 · GS 17. 12. |
| Eli Lilly | 27,5× FY2027 (k 30. 11.), tržby 2027 +17 % | [Trefis 30. 11.](https://www.trefis.com/articles/629684/what-is-the-true-hidden-price-of-eli-lilly-stock/2026-11-30) |
| Evropská farma | ~15,4× forward | log 2026-11 · SG 20. 11. |
| Sektor (BofA) | ~13× vs. Novo ~11× | dossier (BofA 1. 12.) |
| Biopharma 2030e | ~12× | log 2026-12 · HSBC 10. 12. |
| Novo 5letý průměr | ~28× | [Zacks/Yahoo](https://finance.yahoo.com/markets/stocks/articles/novos-2027-outlook-investors-expect-143400217.html) |

Diskont k evropské farmě (~20 %) odpovídá vyšší expozici LOE (~80 % v 2032 vs. ~10 % u velké farmy podle HSBC). Lilly má prémii za růst +17 % a podíl na trhu. [Fakt/Názor]

**DCF (base, WACC 8,5 %, terminální růst 1 %, terminální EBIT marže 34 %):** Tržby rostou na ~346 mld. v 2031. Pak přijde US LOE (−6 % a −4 %) a pokles marže na 34 %. Capex klesá z 45 na ~28–34 mld. FCF tak stoupá z ~73 mld. (2027) na ~105 mld. (2030–31). Hodnota vychází **~226 DKK** (−18 %). Při WACC 7,5 / 9,5 / 11 % je to 262 / 198 / 166 DKK. [Odhad, Python]

**Reverse DCF:** Aby cena 273,95 DKK dávala smysl při base maržích (~40 %) a stejném LOE profilu, musí tržby 2027–31 růst o **~6,8 % ročně** (WACC 8,5 %), resp. 9,8 % (WACC 9,5 %). Firma cílí na středně jednociferný růst. Druhý pohled: při base tržbách cena implikuje EBIT marži ~46 % a terminální ~39 %. To je nad dnešními ~40–42 %. **Trh tedy na LOE nepanikaří, spíš věří, že pipeline semaglutid nahradí.** [Odhad, Python]

**Scénáře (cíl k 12/2028 = P/E × upr. EPS 2029E + dividendy 2027–28):**

| Scénář | P | Tržby 2029E | EBIT marže | EPS 2029E | P/E | Dividendy | Cíl (DKK) | 2 roky | p. a. |
|---|---|---|---|---|---|---|---|---|---|
| Bear | 30 % | 275 mld. | 36 % | 17,7 | 9,5× | 17,9 | **186** | −32 % | −17,5 % |
| Base | 50 % | 326 mld. | 41 % | 24,1 | 12,5× | 23,4 | **324** | +18 % | +8,8 % |
| Bull | 20 % | 373 mld. | 43 % | 28,9 | 15,5× | 24,8 | **473** | +73 % | +31,5 % |
| **Vážený** | | | | | | | **313** | **+14 %** | **+6,9 %** |

- **Bear:** guidance 2027 kolem −5 až −8 % CER (list price, MFP, LOE v IO a Číně). Glemway startuje pomalu a Lilly bere podíl (Foundayo, retatrutid s podáním v 1Q27). US eroze cen přes 35 %. Násobek 9,5× tři roky před LOE. [Odhad]
- **Base:** 2027 zhruba plochý (pill, celoroční Bridge a Glemway proti cenám a LOE). 2028–29 návrat k ~5 % (cíl managementu), marže ~40 %. Násobek 12,5×, zhruba dnešní úroveň. [Odhad]
- **Bull:** Glemway a pill rychle, objemy v IO, REDEFINE 3 vyjde. Násobek se vrátí k sektoru (~15×). [Odhad]

Zdroj: `companies/NOVO/valuation-v1.py`. [Odhad, Python]

**Citlivost na násobky:** při násobcích −2× / −1× / +1× (bear/base/bull) vychází vážený výnos −1,4 / +2,8 / +10,7 % p. a. [Odhad, Python]

**Proti požadovanému výnosu:** vážený ~6,9 % p. a. je pod pásmem 10–12 %. Laťku 10 / 11 / 12 % p. a. splňuje cena pod **259 / 254 / 249 DKK**. Hranice Buy (+50 % váženě za 2 roky) je **~209 DKK**. DCF (~226 DKK) to potvrzuje z druhé strany. [Odhad, Python]

## Krok 9b – co píšou analytici

**Přímé zmínky (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká | Zdroj |
|---|---|---|---|---|
| 24. 12. 2026 | Hawkeye | – | Japonsko schválilo Foundayo od Lilly, po Austrálii další trh | log 2026-12 · Hawkeye 24. 12. |
| 22. 12. 2026 | TD Cowen (Nedelcovych) | Hold, 42 USD (=) | Glemway bez KV benefitu na štítku, promo cena 299 USD tlačí tržby, nejasné úhrady | web: [TipRanks/NewsBreak](https://www.newsbreak.com/tipranks-336537182/5087102825656-novo-nordisk-hold-rating-maintained-as-glemway-approval-faces-pricing-and-coverage-uncertainty-42-price-target-unchanged) |
| 19. 12. 2026 | Jefferies (Leuchten) | Hold, 275 DKK | – | web: [ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/novo-nordisk-s-pipeline-delivers-fresh-data-while-glemway-launch-draws-a-measured-reception/70690401) |
| 19. 12. 2026 | William Blair (Hsieh) | – | Glemway velký podíl nezíská, Zepbound zůstane vpředu | tamtéž |
| 17. 12. 2026 | GS (Jaisson) | bez ratingu | Koše Stable Growers, Quality, High Dividend, US Exposure (58 % US), NTM P/E 12,1× | log 2026-12 · GS 17. 12. |
| 15. 12. 2026 | HSBC (Kumar) | Hold, 300 DKK | FDA k CagriSema 89 % → 58 % po kontrole dat, dopad −14 / +3 % | log 2026-12 · HSBC 15. 12. |
| 11. 12. 2026 | HSBC (klienti) | Hold, 300 DKK | HK L/S: LOE = tlak na násobek ~15 % ročně, orální GLP-1 ředí marži | log 2026-12 · HSBC 11. 12. |
| 10. 12. 2026 | HSBC (Kumar) | Hold, **280 → 300 DKK** ⬆️ | EPS 2027/28e 20,69/21,66 DKK, −7/−10 % pod konsenzem. LOE 80 % tržeb 2032. WACC 11 % | log 2026-12 · HSBC 10. 12. |
| 10. 12. 2026 | BNP Paribas | Neutral, **295 → 308 DKK** ⬆️ | – | dossier (Börse Express) |
| 4. 12. 2026 | Barclays | cíl **→ 280 DKK** ⬇️ (z neuvedené úrovně) | – | web: [tradedesk](https://tradedesk.dk/stock/novo-b.co) |
| 1. 12. 2026 | BofA (Jain) | **→ Underperform**, **350 → 285 DKK** ⬇️ | Nízká viditelnost růstu, LOE 2031, CagriSema slabší než tirzepatid | dossier, [Investing.com](https://ca.investing.com/news/stock-market-news/bofa-cuts-novo-nordisk-stock-on-low-visibility-4988402) |
| 30. 11. 2026 | Scotiabank | Sector Outperform, 50 USD (nové) | – | dossier |
| 30. 11. 2026 | MS (Zavolock) | UW | Bottom 50 pro rotační býčí trh (č. 34) | log 2026-11 · MS 30. 11. |
| 15. 11. 2026 | MS | UW | Year-Ahead: zaostane při otočení rotace | log 2026-11 · MS 15. 11. |
| 19. 10. 2026 | HSBC | Hold, **320 → 280 DKK** ⬇️ | – | [Investing.com](https://www.investing.com/equities/novo-nordisk) |
| 9. 10. 2026 | Citi | Hold, **310 → 296 DKK** ⬇️ | – | tamtéž |
| 7. 10. 2026 | Deutsche Bank | Sell, **245 → 225 DKK** ⬇️ | – | tamtéž |
| 11. 9. 2026 | MS | **→ Underweight**, 250 DKK ⬇️ | – | tamtéž |

**Sektor a témata (#glp1, #us-drug-pricing):**
- HSBC (10. 12.) je medvědí na hodnotu trhu obezity: generický semaglutid v Číně, Indii, Kanadě a Brazílii testuje cenovou elasticitu, od 2029 přijde další konkurence. Lilly Reduce (value trap). [Názor autora, log 2026-12 · HSBC 10. 12.]
- HSBC (10. 12.): dopad MFN škrtů vypadne z meziročních srovnání, takže vykázaný růst objemů obezity se může zlepšit. MFN rizika se v 2026 zmírnila. [Fakt/Názor autora, tamtéž]
- GS (9. 12.): vyjednávání cen v Medicare a MFN budou skoro jistě součástí každé zdravotní dohody demokratů v 2027. [Názor autora, log 2026-12 · GS 9. 12.]
- GS (11. 12.): revize zisků Health Care se za měsíc otočily do mínusu, LLY má EPS 2027 +43 % a sbírá upgrady. [Fakt, log 2026-12 · GS 11. 12.]
- MS (18.–20. 12.): Big Pharma má v 2030 patentový útes přes 200 mld. USD. Senát schválil balík s omezením PBM v Medicaidu, bez přímého zásahu do cen. [Fakt, `research/themes.md` 21. 12.]
- Hawkeye (4. 12.): Lilly spustila orforglipron v Číně. [Fakt, log 2026-12 · Hawkeye 4. 12.]

**Konsenzus vs. rozpory:**
- **Shoda:** skoro všichni jsou na Hold nebo níž (5 Buy / 16 Hold / 5 Sell). Cíle 275–308 DKK u Hold bank sedí kolem dnešní ceny. To potvrzuje můj base a vážený výnos pod laťkou. [Fakt/Názor]
- **Rozpor 1, rating:** BofA Underperform (285), MS UW a DB Sell (225) proti Scotiabank Sector Outperform (50 USD). [Fakt]
- **Rozpor 2, datum LOE:** BofA 2031, HSBC 2032. V mém DCF dělá rok rozdílu jen ~2 % hodnoty. Víc rozhoduje, jak hluboký bude pád po LOE. [Fakt/Odhad, Python]
- **Rozpor 3, sektor:** GS (13. 11.) Europe Healthcare UW, UBP UW a MS Pharma na konci pořadí proti Alpine (OW Healthcare), BCA Berezin (HC 12M strong buy) a SG (preference evropské farmy). Pozitivní hlasy jsou sektorové, ne o Novo. [Fakt, log 2026-11, log 2026-12]
- **Rozpor 4, riziko:** HSBC WACC 11 % a beta 1,70 vs. beta ADR 0,37. [Fakt]
- **Co z toho plyne:** HSBC trefil asymetrii kolem FDA. Schválení přineslo ~+3 % intradenně a pak „sell the news“, přesně jak čekal. Nový argument proti tezi: HSBC i já jsme pod konsenzem EPS 2027. Riziko kolem 3. 2. je tedy dolů. [Názor]

**Z grafů:** HSBC Exh. 14 (s. 23): výkon Lilly vs. Novo v 2026 vysvětluje momentum zisků. HSBC s. 14: v týdnu 2.–9. 12. se farma hýbala jen valuací (Novo +0,6 %). Exh. 8: násobky velké farmy bez obezity jsou na historických maximech. Diskont Novo je tedy relativní, ne absolutní. [Fakt, log 2026-12 · HSBC 10. 12.]

## Krok 10 – base rate check

- **Farma před velkým LOE s nízkým P/E:** Precedenty se dělí. AbbVie (Humira, 2023) LOE přečkala díky nástupcům (Skyrizi, Rinvoq). Pfizer (Lipitor 2011) a BMS (Plavix 2012) prošly roky stagnace. Gilead po vrcholu HCV (2015) zlevňoval i při P/E pod 10×, protože ceny a podíl padaly rychleji, než čekal trh. Přesnou statistiku úspěšnosti jsem nedohledal. [Názor]
- **Druhý hráč v duopolu s horšími daty:** Glemway prohrála head-to-head (20,2 vs. 23,6 %). Druhý lék ve třídě s horšími daty získává podíl hlavně přes cenu a přístup. Teze o Glemway je tedy spíš cenová než klinická. [Fakt/Názor, ad-hoc-news 19. 12.]
- **Samotné Novo:** v letech 2016–17 prošla firma cenovým resetem inzulinu v US. Akcie stagnovala, dokud nepřišel nový růstový produkt (semaglutid). Teď je tím produktem pill a amycretin. [Názor]
- **Závěr:** base rate dává ~50 % šanci, že nízký násobek před LOE je past, ne příležitost. Proto bear 30 % a bull jen 20 %. [Názor]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Cenový reset v US od 1. 1. 2027** (list price 675 USD, Medicare MFP 274/385 USD, promo Glemway 299 USD) a guidance 2027 pod konsenzem. [Fakt/Odhad]
2. **Konkurence Lilly:** tirzepatid (64,6 % trhu), Foundayo (Japonsko, Čína, diabetes), retatrutid (podání 1Q27). [Fakt, Fierce Pharma, Zacks/Yahoo]
3. **LOE semaglutidu:** Kanada, Indie a Brazílie už, Čína od 4/2027, US 2031–32 s expozicí ~80 % tržeb. [Fakt, sourceglp-1, HSBC]
4. **Klinická rizika:** REDEFINE 3 (KV, 4Q27), RENEW, AMAZE. Letos 15 mld. odpisů. [Fakt]
5. **Politika:** demokratický Kongres, MFN, pokračování Medicare Bridge po 12/2027. [Fakt, GS 9. 12., [Quartr](https://web.quartr.com/m/sources/s72956557272879047853509)]
6. **Bezpečnost třídy:** NAION varování (FDA 9. 11.), odškodnění v Dánsku. [Fakt, dossier]
7. **Kapacita a capex:** nadbytečná kapacita při rychlé cenové erozi. [Názor]
8. **Měna:** tržby z velké části v USD, akcie v DKK, Tomáš v CZK. [Fakt]

**Nejsilnější protiargument (pro přikoupení):** Trh obezity roste o desítky procent objemově a Novo má jedinou fungující orální franšízu (187 tis. receptů týdně, 73 % podíl). Nižší ceny v US mohou spustit objemy jako u Lilly (+53 % objemu při −15 % ceně). Nový CFO navíc nejspíš nastaví guidance 2027 konzervativně a pak ji zvedne, stejně jako v 2026 (třikrát). Při 4,3% dividendě a buybacku pak stačí návrat k násobku 14×, aby výnos byl 12 %+ ročně. [Názor, Python citlivost]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká až střední.** Rozptyl scénářů je široký (−32 až +73 %) a edge z kroku 2 je úzký a časový. [Názor]
- **Rámec Tomáš: 1–2 %.** Dnes **1,9 %**, tedy na horní hraně a ne převážená. [Odhad, `tools/portfolio.py` k 24. 12.]
- **Doporučení:** držet, nepřikupovat. Přikoupit (k ~3 %) ke zvážení jen pod **~209 DKK** (hranice Buy). Nebo po splnění bodů „Potvrdí“ 3. 2. 2027, pokud cena zůstane pod laťkou ~250–255 DKK. Redukovat k 0–1 % ke zvážení při splnění bodů „Vyvrátí“. [Názor]
- **Michal:** nedrží. Do konzervativního portfolia (62 % ETF) se nehodí, nekupovat. [Názor, `tools/portfolio.py`]

## Krok 13 – katalyzátory a monitoring

| Kdy | Událost | 🟢 Potvrdí | 🔴 Vyvrátí |
|---|---|---|---|
| 1. 1. 2027 | list price 675 USD, Medicare MFP, nový CFO | – | – |
| leden 2027 | plný launch Glemway (NovoCare, Amazon, CVS, Costco, Hims & Hers), US launch Ozempic pill 25 mg | úhrady u velkých PBM do konce Q1 | jen samoplátci za 199–299 USD |
| **3. 2. 2027** | [FY 2026 + guidance 2027](https://web.quartr.com/m/events/728062) | upr. tržby 2027 střed **≥ 0 % CER** a upr. EBIT střed **≥ 0 %**. FCF 2027 **≥ 60 mld.**, capex **≤ 45 mld.**, buyback **≥ 15 mld.**, DPS 2026 **≥ 11,7 DKK**. Wegovy pill Q4 **≥ 6,5 mld. DKK** (Q3 5,4) | upr. tržby střed **≤ −4 % CER** nebo upr. EBIT střed **≤ −6 %**. FCF **< 50 mld.**, škrt buybacku |
| týdně (IQVIA) | recepty Wegovy pill vs. Foundayo | pill **≥ 180 tis./týden** a **≥ 65 %** orálního trhu | Foundayo **> 100 tis./týden** nebo pill **< 60 %** |
| duben 2027 | Čína: konec ochrany dat, první generika | Novo drží v Číně objem, cena klesne ≤ 30 % | rychlá ztráta podílu, cena −50 % a víc |
| **5. 5. 2027** | [Q1 2027](https://web.quartr.com/m/events/796766) | Glemway ≥ 1 mld. DKK v Q1, US eroze Wegovy **≤ 30 %** | US eroze Wegovy **> 35 %**, US obezita r/r v minusu |
| pol. 2027 | RENEW 1/2 (cagrilintid) | data na úrovni ≥ 15 % hmotnosti s lepší snášenlivostí | selhání |
| 2H 2027 | rozhodnutí o pokračování Medicare Bridge po 12/2027 | prodloužení | konec programu |
| 4Q 2027 | REDEFINE 3 (KV Glemway) | KV benefit | neúspěch (HSBC dopad −14 %) |
| 2028 | AMAZE 9 (orální amycretin) | ≥ 20 % hmotnosti | selhání |

Zdroj: dossier, [Quartr](https://web.quartr.com/m/events/728062), log 2026-12 · HSBC 10. 12., [glp1answers](https://www.glp1answers.org/learn/medications/glemway), [Fierce Pharma](https://www.fiercepharma.com/pharma/oral-glp-1-tracker-launch-trajectories-lilly-foundayo-novo-wegovy-pill). Laťky jsou můj návrh. [Názor]

**Shrnutí Potvrdí / Vyvrátí:**
- **Potvrdí:** guidance 2027 se středem upravených tržeb i EBIT ≥ 0 % CER, FCF ≥ 60 mld. DKK, Wegovy pill Q4 ≥ 6,5 mld. DKK a ≥ 65 % orálního trhu, Glemway ≥ 1 mld. DKK v Q1 2027.
- **Vyvrátí:** střed tržeb ≤ −4 % CER nebo EBIT ≤ −6 %, FCF < 50 mld., US eroze Wegovy > 35 %, Foundayo > 100 tis. receptů týdně, neúspěch REDEFINE 3 nebo RENEW.

**KPI do dossieru:**
1. Upravené tržby a EBIT (CER) proti guidance 2027.
2. Wegovy pill: tržby za kvartál a týdenní recepty vs. Foundayo.
3. Glemway: tržby, úhrady (PBM, Medicare).
4. Eroze realizovaných cen v US (Wegovy, Ozempic).
5. IO růst a dopad LOE (Kanada, Čína od 4/2027).
6. FCF, capex a návratnost akcionářům.

**Cenové hranice:** pod ~250–259 DKK akcie splní laťku 10–12 % p. a. Hranice Buy je ~209 DKK. [Odhad, Python]

## Krok 14 – zdroje

- **Quartr:** [firma](https://web.quartr.com/m/companies/3875) · [Q3 2026 event a souhrn](https://web.quartr.com/m/events/537153) · [Q3 report](https://web.quartr.com/m/documents/3666788) · [Q2](https://web.quartr.com/m/documents/3666787) · [Q1](https://web.quartr.com/m/documents/3288443) · [Q4 2025](https://web.quartr.com/m/documents/2738397) · [FY 2025](https://web.quartr.com/m/documents/2746956) · [Annual report 2025 (Novo Holdings 28,1 % / 77,3 %)](https://web.quartr.com/m/sources/s53734289016) · transcript Q3: [2027 plusy](https://web.quartr.com/m/sources/s90305166948495922808599), [2027 minusy](https://web.quartr.com/m/sources/s74519353038660050735854), [eroze Ozempic](https://web.quartr.com/m/sources/s69684357105098071043552), [plátci](https://web.quartr.com/m/sources/s49395845150500058992793), [Wegovy pill IO](https://web.quartr.com/m/sources/s55823574574308690857636), [pipeline](https://web.quartr.com/m/sources/s88694446841757661239935) · [FY 2026 (3. 2. 2027)](https://web.quartr.com/m/events/728062) · [Q1 2027 (5. 5. 2027)](https://web.quartr.com/m/events/796766)
- **Research log a repo:** log 2026-11 (MS 15. a 30. 11., GS 13. 11., SG 20. 11., Gavekal 20. 11., BCA 30. 11., UBP 11. 11.), log 2026-12 (HSBC 10., 11. a 15. 12., GS 9., 11. a 17. 12., Hawkeye 4. a 24. 12.), `research/house-views.md`, `research/themes.md` (#glp1, #us-drug-pricing / #patent-cliff), `companies/NOVO/dossier.md`, `tools/portfolio.py`, `state/prices.json`
- **Web:** [tradedesk (close 23. 12., RSI, Barclays)](https://tradedesk.dk/stock/novo-b.co) · [StockTitan (buyback 23. 12.)](https://stocktitan.net/news/NVO/novo-nordisk-a-s-share-repurchase-vme9379qgwtm.html) · [Fierce Pharma (orální tracker 18. 12.)](https://www.fiercepharma.com/pharma/oral-glp-1-tracker-launch-trajectories-lilly-foundayo-novo-wegovy-pill) · [Drugnews (Lilly Q3)](https://drugnews.com.tw/articles/2026-11-02-lilly-q3-2026-glp1-price-cut-volume-novo-en.html) · [glp1answers (Glemway)](https://www.glp1answers.org/learn/medications/glemway) · [ad-hoc-news 19. 12.](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/novo-nordisk-s-pipeline-delivers-fresh-data-while-glemway-launch-draws-a-measured-reception/70690401) · [TD Cowen/TipRanks 22. 12.](https://www.newsbreak.com/tipranks-336537182/5087102825656-novo-nordisk-hold-rating-maintained-as-glemway-approval-faces-pricing-and-coverage-uncertainty-42-price-target-unchanged) · [Zacks/Yahoo 10. 12.](https://finance.yahoo.com/markets/stocks/articles/novos-2027-outlook-investors-expect-143400217.html) · [Fierce Healthcare (Medicare MFP)](https://www.fiercehealthcare.com/pharma/medicare-unveils-price-reductions-15-drugs-including-novos-semaglutide) · [sourceglp-1 (generika)](https://sourceglp-1.com/blog/generic-semaglutide-canada-india-brazil-2026.html) · [Novo AR 2025 – governance](https://annualreport.novonordisk.com/2025/governance/corporate-governance.html) · [Investing.com](https://www.investing.com/equities/novo-nordisk) · [StockAnalysis NVO](https://stockanalysis.com/stocks/nvo/) · [Trefis (Lilly P/E)](https://www.trefis.com/articles/629684/what-is-the-true-hidden-price-of-eli-lilly-stock/2026-11-30) · [Foreign Policy Journal 23. 12.](https://www.foreignpolicyjournal.com/2026/12/23/down-21-this-year-novo-nordisk-nyse-nvo-bets-on-fda-cleared-glemway-to-reclaim-ground-in-obesity-race-against-lilly-nyse-lly/)
- **Nedostupné v tomto běhu:** MarketScreener (aktuální konsenzus, odhady 2027–28), stránka Novo Holdings, insider transakce, auditor, rating a splatnosti dluhopisů, regulérní (ne promo) cena Glemway, týdenní recepty Glemway, aktuální 3M likvidita (Investing.com stav k 19. 10.).

## Krok 15 – uložení

`[Analýza uložena: companies/NOVO/deep-dive-v1.md]` · výpočty `companies/NOVO/valuation-v1.py` · dossier aktualizován (teze, scénáře, signál 🟢 → 🟡, KPI, katalyzátory, Potvrdí/Vyvrátí). `universe.yaml` (`last_deep_dive`), fronta a `refresh_queue` v `state/state.json` doplní hlavní běh. Návrh: NOVO do `refresh_queue` k výsledkům FY 2026 a guidance 2027 (3. 2. 2027), dřív při ceně ≤ ~209 DKK.
