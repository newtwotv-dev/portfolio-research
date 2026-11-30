# Deep dive: Iovance Biotherapeutics (IOVA) – v1 – 30. 11. 2026

_První ve frontě deep dive (podle vah z 27. 11. před BABA). Verze v1, předchozí verze neexistuje. Cena pro výpočty **7,12 USD** (close 27. 11. 2026, zkrácená seance po Thanksgivingu, `state/prices.json`). Váhy `tools/portfolio.py` k 27. 11. (kurzy ČNB 27. 11.). Výpočty v `companies/IOVA/valuation-v1.py`. Analýza je „po Q3 a po plicních datech, před Q4 a před finálním cutem IOV-LUN-202“._

## Verdikt

- **Signál:** 🟡 **Sledovat: držet, nepřikupovat** (beze změny od onboardingu). U Tomáše navíc ⚡ **ke zvážení redukovat k ~3–4 %**, a to postupně do síly (≥ ~8 USD) nebo nejpozději po výsledcích 24. 2. 2027 (důvody v kroku 12). [Názor]
- **Teze v jedné větě:** Trh i můj pracovní pohled z dossieru čtou IOVA po pádu o 52 % jako „melanom za férovou cenu a plicní opci skoro zadarmo“. Reverse DCF ale ukazuje, že 7,12 USD už platí buď vrchol amerického melanomu ~1,3 mld. USD (management mluví o „víc než 1 mld.“, můj base 0,88 mld.), nebo pipeline s vyššími pravděpodobnostmi, než vidím já. K tomu guidance na Q4 implikuje zpomalení růstu a v melanomu přibyla konkurence (RP1 schválen 8/2026, amsoki-cel). Akcie tedy podle mě není levná, je férově až mírně draze oceněná na riziko, které nese. [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 11/2028 = ½ DCF FCF 2029+ + ½ EV/tržby 2029E, plus hotovost na konci 2028):** bear **3,13 USD** (−56 %, 30 %) · base **8,17 USD** (+15 %, 50 %) · bull **13,35 USD** (+88 %, 20 %). **Vážený cíl 7,69 USD = +8 % za 2 roky, ~4,0 % p. a.** Vážená rNPV dnes vychází na **5,56 USD** (5,17–6,01 při diskontu 12,5–10,5 %). [Odhad, Python]
- **Požadovaný výnos 17–22 % p. a.** Vážený výnos je **hluboko pod laťkou** a daleko od hranice Buy (+50 % váženě vychází až při ceně **~5,13 USD**). Laťku 17 / 20 / 22 % p. a. splňuje cena pod **5,62 / 5,34 / 5,17 USD**. [Odhad]
- **Velikost pozice:** Tomáš: rámec **3–4 %** (conviction nízká), dnes **5,3 %**, tedy nad rámcem. Spekulativní biotech (AQST 11,6 % + IOVA 5,3 %) dělá ~17 % portfolia. Michal: rámec **1–2 %**, dnes **2,0 %**, tedy na horní hraně. [Názor]
- **Co rozhodne:** Q4 2026 a guidance 2027 (**24. 2. 2027**), schválení v UK a Švýcarsku (1Q27), finální data IOV-LUN-202 s nezávislým hodnocením (začátek 2027, kongres v H1 2027) a hlavně to, jestli FDA přijme zrychlené schválení v plicích na jednoramenné studii, nebo bude chtít randomizaci.

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Biotechnology. Autologní buněčná terapie TIL v komerční fázi: Amtagvi (lifileucel) a Proleukin (IL-2, součást režimu) [Fakt] | [Quartr](https://web.quartr.com/m/companies/13633), [Quartr 10-Q Note 1](https://web.quartr.com/m/sources/s74105748837) |
| HQ, listing, ticker | Sídlo podle 10-Q **Philadelphia** (300 Rouse Blvd., zároveň výrobní závod), pobočka San Carlos (CA). Nasdaq Global Market, IOVA, ISIN US4622601007 [Fakt] | [Quartr 10-Q titulní strana](https://web.quartr.com/m/sources/s59880589248), `universe.yaml` |
| Cena, 52W | **7,12 USD** (27. 11.). Close před plicními daty 14,81 USD (28. 10.), od té doby **−52 %**. 52W 2,08–15,37 USD (dossier, k 17. 11.). RTTNews 29. 10. uvádí 1,76–15,37 USD, rozdíl je zřejmě daný oknem [Fakt] | `state/prices.json`, [RTTNews](https://www.rttnews.com/3705680/iovance-biotherapeutics-stock-plunges-36-after-updated-lung-cancer-trial-data.aspx), dossier |
| Akcie, market cap | 462,66 mil. akcií k 27. 10. 2026. Plně zředěně ~483 mil. (RSU 10,3 mil., opce 17,0 mil. započtené z poloviny, preferované akcie 2,0 mil. as-converted). **Market cap 3,29 mld. USD** (zředěně 3,44 mld.) [Fakt/výpočet] | [Quartr 10-Q](https://web.quartr.com/m/sources/s59880589248), [Quartr 10-Q zředění](https://web.quartr.com/m/sources/s84680955260), [Quartr](https://web.quartr.com/m/companies/13633) |
| EV | Hotovost a investice 382,3 mil. USD, žádný finanční dluh (leasingy 45,2 mil. nezapočítávám) → **EV ~2,91 mld. USD** (zředěně 3,06 mld.) [Fakt/výpočet] | [Quartr 10-Q rozvaha](https://web.quartr.com/m/sources/s52518965911), `valuation-v1.py` |
| Tržby | TTM **378,9 mil. USD** (Q4 25 86,7 + 9M 26 292,2). FY2025 263,5 mil. Guidance FY2026 **410–420 mil.** (zvýšeno 29. 9. z 350–370) [Fakt/výpočet] | [Quartr FY2025](https://web.quartr.com/m/documents/2917101), [Quartr P&L Q3](https://web.quartr.com/m/sources/s80758965170), [Quartr Q2 call](https://web.quartr.com/m/sources/s74734392940715332780875) |
| Marže | Hrubá bez D&A Q3 **60,5 %**, 9M 54 %. EBIT Q3 −24,0 mil. (**−19,7 %**), 9M −53,7 %. Čistá Q3 −18,3 %. FCF 9M (CFO −137,4 − capex 16,8) = −154,2 mil., tedy **−53 % tržeb** [Fakt/výpočet] | [Quartr P&L](https://web.quartr.com/m/sources/s80758965170), [Quartr CF](https://web.quartr.com/m/sources/s77409739166) |
| Násobky | **EV/tržby 7,0× 2026E** (střed guidance), **4,9× 2027** (konsenzus 596 mil.), 7,7× TTM. P/B 4,1×. P/E nedává smysl (ztráta) [Odhad, výpočet] | `valuation-v1.py`, konsenzus z dossieru ([MarketScreener](https://uk.marketscreener.com/quote/stock/IOVANCE-BIOTHERAPEUTICS-I-36879287/)) |
| Net debt / EBITDA | n/a. Čistá hotovost 382,3 mil. USD, runway podle managementu „well into 2029“ [Fakt] | [Quartr Q3 call](https://web.quartr.com/m/sources/s54718799339047741519634) |
| Free float / insideři | Insideři ~0,36 %, instituce ~61–63 % (data 10/2025 a 9/2026). Free float tedy ~99 % [Fakt/Odhad]. **Short interest ~14–15 % free floatu** (ORTEX 17. 10.: 15,4 %, ~61 mil. akcií; Statmuse bez data: 14,3 %, short ratio 4,2 dne) [Fakt] | [Chartmill](https://www.chartmill.com/stock/quote/IOVA/ownership), [TradingNEWS](https://www.tradingnews.com/news/iovance-iova-rips-to-13-usd-on-a-55m-usd-guidance-raise), [ORTEX](https://ortex.news/articles/191035/iova-analysts-lift-targets-as-earnings-count-down), [Statmuse](https://www.statmuse.com/money/ask/what-is-the-short-interest-in-iova) |
| CEO / CFO | **Frederick (Fred) Vogt, Interim CEO and President.** CFO Corleen Roche (~od 8/2025), CCO Dan Kirby (od 2/2025), CMO Noah Berkowitz (od 30. 9. 2026, dřív BMS: Abecma, Breyanzi) [Fakt] | [Quartr Q3 call](https://web.quartr.com/m/sources/s61088914374080198094672), [Quartr Q2 call](https://web.quartr.com/m/sources/s84181425001855412529008), [Quartr Jefferies](https://web.quartr.com/m/sources/s57658829399359126321588), [Quartr Q3 call](https://web.quartr.com/m/sources/s88032927863409146552563) |
| IR | [ir.iovance.com](https://ir.iovance.com/) | |
| Konsenzus | Buy, 9 analytiků, průměrný cíl 14,50 USD (MarketScreener 9. 11.), MarketBeat 13,80 USD (8. 11.). Průměry jsou z velké části z doby před daty. Cíle po datech: Mizuho **7**, UBS 8, Baird 9, Citizens JMP 12, Barclays 19 USD. Konsenzus tržeb 2026 ~414 / 2027 ~596 mil. USD (9. 11.), 2028 921 mil. (před daty, TIKR) [Fakt] | dossier, [Investing.com](https://www.investing.com/news/analyst-ratings/mizuho-cuts-iovance-biotherapeutics-stock-rating-on-lung-data-concerns-93CH-5044559), [TIKR](https://www.tikr.com/blog/iovance-sinks-31-as-lung-cancer-til-data-comes-in-consistent-with-previously-reported-results) |
| Likvidita | Průměr za 3 měsíce ~16,3–16,6 mil. akcií denně → při 7,12 USD **~115 mil. USD denně**. Vzhledem k velikosti **nadprůměrná** [Fakt/Odhad] | [RTTNews](https://www.rttnews.com/3705680/iovance-biotherapeutics-stock-plunges-36-after-updated-lung-cancer-trial-data.aspx), [TradingNEWS](https://www.tradingnews.com/news/iovance-iova-rips-to-13-usd-on-a-55m-usd-guidance-raise) |
| RSI 14 | **Neověřeno** (denní řadu jsem nedohledal, StockAnalysis historie neprošla oprávněním). Po propadu 29.–30. 10. pozvolný sestup 7,53 (17. 11.) → 7,33 (24. 11.) → 7,12 (27. 11.), odhaduji RSI ~35–45, tedy neutrální až slabší [Odhad] | `state/prices.json` (poznámky) |

## Krok 1 – zdroj a kontext idey

Stávající pozice u obou: Tomáš na xtb 48 ks (prům. nákupka 12,40 USD, dnes **−42,6 %**), Michal na t212 2,04 ks (8,53 USD, dnes −16,5 %). Data nákupů v repu nejsou, dossier vznikl při onboardingu z Quartr watchlistu 19. 11. 2026. [Fakt, `config/portfolio.yaml`, `tools/portfolio.py`]

**Proč je cena tam, kde je:** [Fakt, zdroje u bodů]
- **Jaro 2025, dno:** akcie kolem 1,7 USD. Vogt, Kirby a Puri tehdy nakupovali na otevřeném trhu za 1,69–1,84 USD ([Chartmill](https://www.chartmill.com/stock/quote/IOVA/ownership)). Následovala restrukturalizace: −19 % zaměstnanců a úspora přes 100 mil. USD ročně ([Substack, sekundární](https://biotechcatalystcalendar.substack.com/p/catalyst-alert-iova-lung-til-holds)), náklad 5,1 mil. USD ve Q3 2025 ([Quartr P&L](https://web.quartr.com/m/sources/s80758965170)).
- **Srpen 2026:** Q2 s tržbami 99,3 mil. (+66 % r/r) výrazně nad guidance na Amtagvi 79–81 mil. ([Quartr Q2 call](https://web.quartr.com/m/sources/s84465691706060208479016)).
- **29. 9. 2026:** zvýšení guidance FY2026 z 350–370 na **410–420 mil. USD**, akcie +24 % na 13,64 USD ([TradingNEWS](https://www.tradingnews.com/news/iovance-iova-rips-to-13-usd-on-a-55m-usd-guidance-raise)). V říjnu série navýšení cílů (HCW 9 → 20, Barclays 15 → 18, WF 14 → 18, GS Buy 15) a maximum 15,37 USD ([ORTEX](https://ortex.news/articles/191035/iova-analysts-lift-targets-as-earnings-count-down), [RTTNews](https://www.rttnews.com/3705680/iovance-biotherapeutics-stock-plunges-36-after-updated-lung-cancer-trial-data.aspx)).
- **28.–29. 10.:** firma svolala webcast k „pozitivním datům“ (po zavření +10 %), pak ukázala ORR 24,6 % v plicích, stejně jako dřív. Akcie **−35,8 %** z 14,81 na ~9,5 USD při objemu 41,7 mil. akcií (2,5× průměr) ([RTTNews](https://www.rttnews.com/3705680/iovance-biotherapeutics-stock-plunges-36-after-updated-lung-cancer-trial-data.aspx), [TIKR](https://www.tikr.com/blog/iovance-sinks-31-as-lung-cancer-til-data-comes-in-consistent-with-previously-reported-results)). 30. 10. dalších −11 % po škrtu cíle Baird na 9 USD ([TIKR](https://www.tikr.com/blog/iovance-sinks-another-11-as-baird-cuts-target-to-9-after-lung-cancer-data)).
- **5. 11.:** Q3 nad odhady (tržby 121,5 vs. ~114–116 mil.), akcie přesto v premarketu níž ([Investing.com](https://www.investing.com/news/analyst-ratings/mizuho-cuts-iovance-biotherapeutics-stock-rating-on-lung-data-concerns-93CH-5044559)).
- **23.–24. 11.:** Mizuho snížila na Neutral s cílem 7 USD (z 11) a vedle plic škrtla i melanom kvůli konkurenci amsoki-cel. Pomerantz oznámil prošetřování nároků investorů (dossier).

**Trh a výhled:** Amerika má ~8 500 pacientů ve 2. a další linii pokročilého melanomu a přes 22 000 v 1. linii ([Quartr Jefferies](https://web.quartr.com/m/sources/s75441422806875049864119)). Globálně jde o víc než 30 000 dříve léčených pacientů ročně ([Quartr Q2 call](https://web.quartr.com/m/sources/s90057204358959240714949)). Neskvamózní NSCLC je podle firmy ~7× melanom, biomarkerová podskupina ~3× a 1. + 2. linie u KRAS WT ~10×. Sarkomy UPS/DDLPS jsou zhruba stejně velké jako dnešní indikace ([Quartr Jefferies](https://web.quartr.com/m/sources/s47278841554846004266677)). [Fakt] [Názor] Do 2028 hodnotu táhne melanom (síť center, zdražení, ex-US). Ten ale přestává být monopol: RP1 + nivolumab dostal 6. 8. 2026 zrychlené schválení ve stejné linii (ORR 33,6 %, [CancerNetwork](https://www.cancernetwork.com/view/fda-approves-rp1-nivolumab-for-progression-on-anti-pd-1-therapy-in-melanoma)) a Obsidian vede registrační kohortu amsoki-cel bez IL-2 ([Pharmacy Times](https://www.pharmacytimes.com/view/engineered-til-therapy-shows-early-activity-in-checkpoint-inhibitor-resistant-melanoma)). Po 2028 rozhodují nové indikace.

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Rozdělený. Sell-side průměr (13,80–14,50 USD, většinou před daty) a býci (Barclays 19, Citizens JMP 12) berou propad jako přehnanou reakci: komerce roste o 80 % r/r, marže je rekordní a plíce se jen posunuly k biomarkerové strategii. Můj vlastní pracovní pohled v dossieru byl podobný: „trh plicní opci skoro zahodil, 7,5× tržeb je víceméně jen melanom“. Medvědi (Mizuho 7, UBS 8, Baird 9) tvrdí, že plíce jsou menší a pozdější a že melanom dostane konkurenci. [Fakt/Názor]

**Co si myslím já:**
1. **Plicní opce zahozená není.** Model po indikacích (krok 9) dává čistě melanomovému byznysu ~**4,5 USD na akcii** (base křivka s vrcholem v US 0,88 mld. + ex-US 0,11 mld., hrubá marže 70 %, R&D jen na potvrzující studii). Aby dnešní cena vyšla jen z melanomu, musel by americký melanom vrcholit na **~1,3 mld. USD**, tedy nad cílem managementu („víc než 1 mld. USD“ za Amtagvi a Proleukin, [Quartr Q2 call](https://web.quartr.com/m/sources/s64988281842330071444128)). Pokud platí můj melanom, cena implikuje **1,36× mé base pravděpodobnosti** pipeline. Trh tedy za pipeline pořád platí ~2,5 USD na akcii. [Odhad, Python]
2. **Q4 ukazuje zpomalení, ne zrychlení.** Guidance implikuje Q4 118–128 mil. USD, tedy −3 % až +5 % q/q po +22 % ve Q3. Analytik Jefferies to na callu nazval „flattish to slightly up“ a CEO nepotvrdil víc než „chceme růst“ ([Quartr Q3 Q&A](https://web.quartr.com/m/sources/s78132362305605366223163), [odpověď](https://web.quartr.com/m/sources/s60165237474763696697146)). Část Q3 tvořil Proleukin 19,9 mil. (vs. 9 mil. ve Q2) po vyrovnání zásob u distributorů ([Quartr Q3 call](https://web.quartr.com/m/sources/s64832657187851772997892)). Amtagvi samotný rostl o 12 % q/q. [Fakt/Názor]
3. **Regulatorní riziko v plicích je větší, než přiznává management.** Podání má jít na širokou populaci se 25% ORR v jednoramenné studii ([Quartr Jefferies](https://web.quartr.com/m/sources/s47575051285322062329957)). Precedenty zrychleného schválení v NSCLC jsou hlavně biomarkerové s ORR 32–49 % (např. neladalkib 17. 11. 2026). FDA navíc obecně chce, aby potvrzující studie při schválení už běžela ([CASRAI](https://casrai.org/news/fda-accelerated-approval-nelkarmi-alk-nsclc-2026)). Iovance ji teprve „připravuje“ a OPTILISM startuje v 2027 ([Quartr Q3 call](https://web.quartr.com/m/sources/s87101312114720746460180)). Nepodmíněnou pravděpodobnost schválení široké indikace beru ~60 %, ne „téměř jistě“. [Názor]

**Proč je trh vedle a kde ne:** Býci kotví na cílech z doby před daty a na „7× tržeb za firmu, která roste o 80 %“, jenže ten růst v Q4 padá k nule q/q a od 2027 ho nese hlavně zdražení +9 %. Mizuho podle mě míří správně: melanom už není monopol. Kde má trh pravdu: firma je blízko break-even, má 382 mil. USD hotovosti bez dluhu a v base nepotřebuje emisi, takže ředicí riziko je menší než historicky. Platformu TIL navíc nikdo jiný komerčně nemá. **Variant perception je opatrná**, ne kontrariánsky býčí: férově až mírně draze oceněno, ne levné. Informační výhodu nemám, edge je interpretační (rozklad hodnoty po indikacích a reverse DCF). Analýza pokračuje. [Názor]

## Krok 3 – byznys model

- **Co dělá:** Chirurg odebere pacientovi kus nádoru. V centrálním závodě ve Philadelphii se z něj izolují T-lymfocyty infiltrující nádor (TIL), namnoží se na miliardy, zmrazí a vrátí do centra. Pacient dostane lymfodepleční chemoterapii, jednorázovou infuzi a krátkou kúru vysokodávkového IL-2 (Proleukin). Většina šarží je hotová do 30 dní a zmražený produkt vydrží 12 měsíců ([Quartr Q3 call](https://web.quartr.com/m/sources/s53729826579253054017368), [Quartr Jefferies](https://web.quartr.com/m/sources/s73096637754762576907904)). [Fakt]
- **Jak vydělává:** tržby za Amtagvi se účtují při infuzi, za Proleukin při dodání distributorům. Gross-to-net je jen ~1 %, protože jde hlavně o nemocniční nákup ([Quartr 10-Q](https://web.quartr.com/m/sources/s57574230721), [Quartr Q3 call](https://web.quartr.com/m/sources/s61022041589250575327655)). Proleukin dělá ~16 % tržeb a kopíruje poptávku po Amtagvi ([Quartr Q3 Q&A](https://web.quartr.com/m/sources/s50154283028006596073704)). Na Proleukin platí firma Clinigenu 12 let dvouciferný podíl z globálních čistých tržeb ([Quartr 10-Q Note 4](https://web.quartr.com/m/sources/s48124970156)). [Fakt]
- **Reporting:** jeden segment, dvě produktové řady (Amtagvi, Proleukin), hrubá marže vykazovaná **bez D&A**. Počet pacientů firma nehlásí. Při ceníkové ceně 515 tis. USD ([Fierce Pharma](https://www.fiercepharma.com/pharma/fda-approves-iovances-amtagvi-first-cell-therapy-solid-tumor)) a pozdějším zdražení vychází Q3 na ~180–200 infuzí za kvartál. [Fakt/Odhad]

**Sektorové KPI (biotech): cash runway**

| KPI | Hodnota | Komentář | Zdroj |
|---|---|---|---|
| Hotovost | 382,3 mil. USD (30. 9.), bez dluhu | ~+80 mil. q/q (z ~302,7 mil. vč. vázané hotovosti) díky ATM 87,9 mil. | [Quartr 10-Q](https://web.quartr.com/m/sources/s63454916638) |
| Provozní burn | 9M −137,4 mil. (Q1 −72,1, Q2+Q3 dohromady −65,3) | rychle klesá | [Quartr CF](https://web.quartr.com/m/sources/s77409739166), [Quartr Q1](https://web.quartr.com/m/documents/3297492) |
| Runway (firma) | „well into 2029“ (v srpnu „do 2H 2028“) | posun díky ATM a nižšímu burnu | [Quartr Q3](https://web.quartr.com/m/sources/s54718799339047741519634), [Quartr Q2](https://web.quartr.com/m/sources/s84181425001855412529008) |
| Runway (můj model) | base: minimum hotovosti ~363 mil. v 2027, break-even EBIT v 2028, **bez emise**. Bear: minimum ~336 mil. bez emise | firma je „funded to breakeven“, pokud melanom nespadne | `valuation-v1.py` [Odhad] |
| ATM | program 350 mil. USD **vyčerpán** k 30. 9. (Q3: 8,67 mil. akcií za 10,34 USD) | nový program by vyžadoval nový prospekt | [Quartr 10-Q](https://web.quartr.com/m/sources/s43242613742) |
| Závazky | leasingy 75,0 mil. (nediskontovaně), nákup Proleukinu 48,2 mil. do 2028 | malé | [Quartr 10-Q](https://web.quartr.com/m/sources/s58181279114) |

**Pipeline s pravděpodobnostmi** (PoS = moje nepodmíněná pravděpodobnost úspěchu, vážená přes scénáře; špičkové tržby při úspěchu jsou z mého modelu)

| Program | Indikace | Fáze a data | Další milník | PoS [Názor] | Špička při úspěchu [Odhad] |
|---|---|---|---|---|---|
| **Amtagvi** | melanom 2L+ US | schváleno (zrychleně 2/2024). Reálná data ORR ≥50 % ve 2. linii, medián OS přes 36 měsíců (5 let) | ≥110 ATC do konce 2026 | komerční | US 0,88 mld. (base, vč. Proleukinu); bear 0,65, bull 1,15 |
| Amtagvi ex-US | melanom 2L+ | Kanada, Austrálie schváleno, UK a CH čekají v 1Q27, EU znovu v 2027, Brazílie 2027 | UK/CH 1Q27 | ~85 % (UK/CH) | ~0,11 mld. |
| **TILVANCE-301** | 1. linie melanomu (+ potvrzující studie pro 2L) | fáze 3, >80 center. Fáze 2: ORR 62,5 %, CR 29,2 %, medián OS po 4+ letech nedosažen | readout bez guidance | **48 %** | +0,45 mld. |
| **IOV-LUN-202 kohorty 1+2** | 2L+ neskvamózní NSCLC (široce) | registrační, jednoramenná. ORR 24,6 % (17/69; 15 potvrzených), KRAS WT 43,3 %, KRAS mut 11,4 %, DOR nezralé | finální cut na začátku 2027, sBLA 2027, rozhodnutí koncem 2027–2028 | **61 %** | 0,37 mld. (bull 0,52) |
| **POSITILITY** (kohorta 5) | 2L NSCLC KRAS WT / HER2 WT / kuřáci (~45 % neskvamózních) | start 11/2026, cíl 80 pacientů. Retrospektivně ORR 59,1 % (13/22) | data bez termínu, „následné podání“ | **45 %** | +0,42 mld. |
| **OPTILISM** | 1. linie NSCLC, biomarker | start 2027. COM-202 3A: 6/7 odpovědí (s pembrolizumabem) | start 2027 | **19 %** | 0,80 mld. (od ~2032) |
| **SARATOGA** | UPS a DDLPS (sarkomy) | registrační, 40 + 40 pacientů, FDA souhlasí s cestou ke zrychlenému schválení. IIT ORR 55,6 % (5/9) | sBLA 2028/29 | **45 %** | 0,22 mld. |
| Endometrium (serózní) | 2L | fáze 2, ORR 40 % (2/5), DCR 100 % | jednání s FDA | nemodelováno | – |
| IOV-4001 / 5001 / 3001 | NSCLC, CRC, TNBC; IL-2 analog | fáze 1 | – | nemodelováno | – |

Zdroje k tabulce: [Quartr Q3 call – LUN](https://web.quartr.com/m/sources/s83755738534311965146567), [POSITILITY](https://web.quartr.com/m/sources/s87101312114720746460180), [sarkomy](https://web.quartr.com/m/sources/s51069098689785331481059), [1L melanom](https://web.quartr.com/m/sources/s51416735202906602297938), [endometrium](https://web.quartr.com/m/sources/s74911478697577343433835), [next-gen](https://web.quartr.com/m/sources/s55756547990689663966343), [Quartr study update](https://web.quartr.com/m/events/786311) ([data](https://web.quartr.com/m/sources/s48778668759), [KRAS](https://web.quartr.com/m/sources/s72897989853), [podskupina](https://web.quartr.com/m/sources/s62415351720), [45 %](https://web.quartr.com/m/sources/s244201818401624501494), [časování sBLA](https://web.quartr.com/m/sources/s281440768054537373153)), [Quartr Jefferies – TILVANCE](https://web.quartr.com/m/sources/s72533658031277785067674), [5letá data](https://web.quartr.com/m/sources/s54899622527365425187711), [Quartr 10-Q Note 1](https://web.quartr.com/m/sources/s74105748837).

**Moat:** [Názor]
- **Pro:** jediný FDA schválený škálovaný centrální výrobní proces TIL, vlastní závod s modulární kapacitou a 2,5 roku komerční zkušenosti. Síť přes 100 center (třetina komunitních), kterou konkurent rychle nepostaví. Data o trvání odpovědi v řádu let (tohle je hlavní argument lékařů).
- **Proti:** autologní a pracná terapie s hospitalizací, toxickou lymfodeplecí a IL-2 (boxed warning). Konkurence míří přesně na tyhle slabiny: RP1 je „z regálu“ a podává se intratumorálně, amsoki-cel funguje bez IL-2. Moat je tedy **silný ve výrobě a síti center, slabší v produktu samotném**. Jedna výrobní lokalita je zároveň single point of failure.

**Produkt a recenze:** Podle průzkumu firmy je trvání odpovědi hlavním důvodem volby u ~2/3 cílových lékařů a víc než 80 % ho hodnotí vysoko ([Quartr Q3 call](https://web.quartr.com/m/sources/s72828572372522808626690), [pokrač.](https://web.quartr.com/m/sources/s76236842327617663482301)). Je to ale firemní průzkum. Nepřímé srovnání na ESMO naznačuje zhruba dvojnásobné čtyřleté přežití proti standardu u anti-PD-1 rezistentního melanomu ([Quartr Q3 call](https://web.quartr.com/m/sources/s53729826579253054017368)). Kritika: Substack i Mizuho upozorňují na zátěž léčbou (lymfodeplece, IL-2) a na retrospektivně definovanou plicní podskupinu ([Substack](https://biotechcatalystcalendar.substack.com/p/catalyst-alert-iova-lung-til-holds), [Investing.com](https://www.investing.com/news/analyst-ratings/mizuho-cuts-iovance-biotherapeutics-stock-rating-on-lung-data-concerns-93CH-5044559)). Amsoki-cel má zatím jen 15 pacientů (10 odpovědí), ve 12 měsících trvala odpověď u 5 z 15 a grade ≥3 nežádoucí účinky mělo 89 % ([Pharmacy Times](https://www.pharmacytimes.com/view/engineered-til-therapy-shows-early-activity-in-checkpoint-inhibitor-resistant-melanoma)). Hrozba je tedy zatím víc sentimentální než reálná. [Fakt/Názor]

## Krok 4 – finance

**Roky (mil. USD, Quartr):**

| | 2021 | 2022 | 2023 | 2024 | 2025 | 9M 2026 | TTM 3Q26 |
|---|---|---|---|---|---|---|---|
| Tržby | 0 | 0 | 1,2 | 164,1 | 263,5 | 292,2 | 378,9 |
| Provozní výsledek | −342,7 | −398,9 | −460,6 | −395,3 | −403,4 | −156,9 | – |
| Čistý výsledek | −342,3 | −395,9 | −444,0 | −372,2 | −391,0 | −148,6 | – |
| CFO | −227,9 | −292,8 | −361,8 | −353,0 | −302,4 | −137,4 | – |
| SBC | 69,8 | 84,0 | 62,6 | 109,6 | 61,6 | 34,8 | – |
| Akcie na konci období (mil.) | 157,0 | 187,8 | 256,1 | 305,3 | 411,9 | 462,5 | – |

[Fakt, Quartr: [2025](https://web.quartr.com/m/documents/2917101), [2024](https://web.quartr.com/m/documents/1856291), [2023](https://web.quartr.com/m/documents/357515), [2022](https://web.quartr.com/m/documents/281271), [2021](https://web.quartr.com/m/documents/281270), [9M 2026](https://web.quartr.com/m/sources/s80758965170), [CF](https://web.quartr.com/m/sources/s77409739166). Quartr u let 2021–2024 škáluje počet akcií chybně (×1000), opraveno.]

**Kvartály (mil. USD):**

| | Q4 24 | Q1 25 | Q2 25 | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|---|---|---|
| Tržby | 73,7 | 49,3 | 60,0 | 67,5 | 86,7 | 71,4 | **99,3*** | 121,5 |
| Hrubá marže bez D&A | 38 % | −1 % | 5 % | 43 % | 50 % | 41 % | 56 % | **60 %** |
| Provozní výsledek | −86,6 | −121,2 | −113,8 | −94,9 | −73,5 | −81,0 | −51,9 | **−24,0** |
| Čistý výsledek | −78,6 | −116,2 | −111,7 | −91,3 | −71,9 | −79,0 | −47,3 | −22,3 |

\* Quartr má u Q2 2026 chybně 99 tis. USD, správně 292,2 − 121,5 − 71,4 = 99,3 mil. [Fakt, Quartr: [Q4 24](https://web.quartr.com/m/documents/1855900), [Q1 25](https://web.quartr.com/m/documents/1933391), [Q2 25](https://web.quartr.com/m/documents/2065044), [Q3 25](https://web.quartr.com/m/documents/2242589), [Q4 25](https://web.quartr.com/m/documents/2916624), [Q1 26](https://web.quartr.com/m/documents/3297492), [Q2 26](https://web.quartr.com/m/documents/3675101), [Q3 26](https://web.quartr.com/m/sources/s80758965170); marže výpočet]

- **Kvalita zisku:** [Fakt/Názor]
  - **Tržby jsou čisté:** gross-to-net ~1 %, Amtagvi se účtuje až při infuzi. Riziko jsou výkyvy Proleukinu podle objednávek distributorů (Q1 11 → Q2 9 → Q3 19,9 mil.) ([Quartr Q2 call](https://web.quartr.com/m/sources/s84465691706060208479016), [Quartr Q3 call](https://web.quartr.com/m/sources/s64832657187851772997892)).
  - **Pohledávky rostou rychleji než tržby:** +24,5 mil. za 9M na 107 mil. (splatnost 45–105 dní). Pracovní kapitál bere část zlepšení ([Quartr CF](https://web.quartr.com/m/sources/s77409739166), [Quartr 10-Q](https://web.quartr.com/m/sources/s57574230721)).
  - **Marže:** skok z 41 % (Q1, údržba závodu) na 60 % táhne objem, interní výroba (od 2026 bez CMO) a efektivita. Cíl ≥70 % zůstává bez termínu ([Quartr Jefferies](https://web.quartr.com/m/events/801856)). Údržba už prý Q1 zatěžovat nebude ([Quartr Q3 Q&A](https://web.quartr.com/m/sources/s60165237474763696697146)).
  - **SBC** 34,8 mil. za 9M (~12 % tržeb) je nepeněžní, ale reálně ředí (RSU 10,3 mil., opce 17,0 mil.). V DCF ji beru jako náklad.
  - **Jednorázové položky:** ve 2026 žádná restrukturalizace (5,1 mil. byla ve Q3 2025, ne 2026, jak má chybně dossier). Rezerva na zastaralé zásoby (hlavně Proleukin) stála za 9M 2,8 mil. Odpis 1,0 mil. úvěru ([Quartr P&L](https://web.quartr.com/m/sources/s80758965170), [Quartr CF](https://web.quartr.com/m/sources/s77409739166)).
  - **R&D klesá pátý kvartál v řadě** (Q3 49,3 mil., −16 % q/q, −34 % r/r) i při třech registračních programech ([Quartr Q3 call](https://web.quartr.com/m/sources/s61022041589250575327655)). S OPTILISM a POSITILITY v 2027 to ale podle mě dál nepůjde. Model počítá s R&D ~215 mil. v 2027 (2026E ~219).
- **Přechodné vs. strukturální:** Strukturální je růst sítě ATC (komunitní centra dnes dělají 1/3 infuzí, výhledově přes 1/2), zdražení +9 % / +7 % od 1. 1. 2027, interní výroba a nižší R&D po restrukturalizaci ([Quartr Q3 Q&A](https://web.quartr.com/m/sources/s67008793216352808703781), [Quartr Jefferies](https://web.quartr.com/m/sources/s70666547089089146684044)). Přechodné jsou dorovnání zásob Proleukinu ve Q3 a možná i část Q2/Q3 objemu z doplnění poptávky po údržbě v Q1. [Fakt/Názor]
- **Guidance:** FY2026 410–420 mil. USD, Q4 implicitně 118–128 mil. (−3 % až +5 % q/q). Ziskovost bez termínu („jsme na cestě“) ([Quartr Q3 Q&A](https://web.quartr.com/m/sources/s68610302079885631289248)). Guidance 2027 přijde nejspíš 24. 2. 2027. Moje base 2027: **585 mil.** (konsenzus ~596), EBIT −46 mil., break-even EBIT v 2028. [Fakt/Odhad]

## Krok 5 – alokace kapitálu

- **Dividendy a buybacky:** žádné. Kapitál jde do launche, výroby a pipeline. [Fakt]
- **Emise akcií:** hlavní zdroj financování od roku 2017 ([Quartr 10-Q](https://web.quartr.com/m/sources/s43242613742)). Hrubé emise podle Quartr CF: 2020 567 mil., 2021 203, 2022 190, 2023 463, 2024 397 mil. USD. V 9M 2025 250,5 mil. a v 9M 2026 236,0 mil. (47,6 mil. akcií, tedy průměrně ~5,0 USD). Počet akcií vzrostl z 305,3 mil. (YE2024) na 462,5 mil. (Q3 2026), tedy **+52 % za 21 měsíců**. Akumulovaná ztráta 2,92 mld. USD ([Quartr rozvaha](https://web.quartr.com/m/sources/s52518965911), [Quartr 9M equity](https://web.quartr.com/m/sources/s69083293143)). Valná hromada 2026 navýšila autorizovaný kapitál na 650 mil. akcií ([Simply Wall St](https://simplywall.st/stocks/us/pharmaceuticals-biotech/nasdaq-iova/iovance-biotherapeutics/news/is-iovance-biotherapeutics-iova-stock-authorization-request), [Quartr 10-Q](https://web.quartr.com/m/sources/s52518965911)). Volných je tedy ~158 mil. akcií po započtení všech opcí a RSU. [Fakt/výpočet]
- **Capex:** nízký, 16,8 mil. za 9M (−7,7 mil. r/r). Kapacita ve Philadelphii jde rozšiřovat po modulech, nový závod se neplánuje ([Quartr CF](https://web.quartr.com/m/sources/s77409739166), [Quartr Jefferies](https://web.quartr.com/m/sources/s73096637754762576907904)). [Fakt]
- **M&A – Proleukin (5/2023, Clinigen):** aktivovaná „developed technology“ ve výši 322,6 mil. USD v hrubém, včetně milníku 52,6 mil. při schválení Amtagvi, plus 12 let dvouciferný podíl z tržeb Proleukinu ([Quartr Note 4](https://web.quartr.com/m/sources/s48124970156)). Cena bez milníku byla ~270 mil. (horní mez, hodnota obsahuje i navýšení o odloženou daň). Proti tržbám Proleukinu 2026E ~66 mil. (16 % z 415) to dělá **~4× tržby bez synergií**, plus royalty. Synergie: zajištění dodávek IL-2 a vyšší marže v US. Bez synergií (samostatný Proleukin mimo Amtagvi) by násobek byl výrazně vyšší, tržby mimo Amtagvi ale v podkladech rozdělené nejsou. [Odhad]
- [Názor] Alokace se zlepšila: restrukturalizace, interní výroba, ATM prodávané hlavně do síly (Q3 za 10,34 USD). Historicky ale firma ředila agresivně a při tržbách 600 mil. a hotovosti 380 mil. bude lákavé financovat OPTILISM a ex-US launch další emisí, pokud cena vystoupá.

## Krok 6 – rozvaha

- **Aktiva (30. 9. 2026):** hotovost 57,9 mil. + krátkodobé investice 318,4 mil. + vázaná hotovost 6,0 mil. = 382,3 mil. Pohledávky 107,0 mil., zásoby 55,2 mil. Nehmotná aktiva 259,2 mil. (Proleukin, odpisy 22,5 mil. ročně). Vlastní kapitál 812,7 mil. [Fakt, [Quartr rozvaha](https://web.quartr.com/m/sources/s52518965911), [Note 4](https://web.quartr.com/m/sources/s48124970156)]
- **Dluh:** žádný finanční dluh (poznámka 1,0 mil. odepsána). Závazky celkem 178,6 mil.: dodavatelé 21,6, časové rozlišení 81,7, leasingy 45,2, odložená daň 30,0. Mimo rozvahu nákupní závazky Proleukinu 48,2 mil. do 2028. Podmíněné milníky a royalty třetím stranám nejsou v tabulce závazků ([Quartr závazky](https://web.quartr.com/m/sources/s58181279114), [pozn. 3](https://web.quartr.com/m/sources/s82631968242)). [Fakt]
- **Likvidita:** auditorský test „aspoň 12 měsíců“ splněn, žádná going-concern výhrada ([Quartr 10-Q](https://web.quartr.com/m/sources/s63454916638)). Net debt / EBITDA n/a (čistá hotovost). [Fakt]
- [Názor] Rozvaha je **na biotech solidní**: bez dluhu, bez konvertibilek, s runway do 2029 a blízko break-even. Riziko není solventnost, ale **dobrovolná emise** ve chvíli, kdy cena vystoupá (precedent ATM 2025–26), nebo vynucená v bear scénáři, kdyby FDA chtěla randomizovanou studii v plicích (v modelu 100 mil. USD za 4,5 USD).

## Krok 7 – vlastnická struktura a governance

- **Akcionáři:** bez kontrolního akcionáře, free float ~99 %. Instituce ~61–63 % ([Chartmill](https://www.chartmill.com/stock/quote/IOVA/ownership), data 10/2025; [TradingNEWS](https://www.tradingnews.com/news/iovance-iova-rips-to-13-usd-on-a-55m-usd-guidance-raise), 9/2026). Seznam největších držitelů se mi spolehlivě dohledat nepodařilo (WallStreetZen má zjevně chybná data). Preferované akcie A (97 tis. as-converted) a B (1,93 mil. as-converted) jsou bez hlasovacích práv a dividend ([Quartr 10-Q](https://web.quartr.com/m/sources/s43242613742)). [Fakt]
- **Short interest ~14–15 % free floatu** (~61–62 mil. akcií, ~4 dny na pokrytí). Zvyšuje volatilitu oběma směry. MS 13F ukazuje, že hedge fondy mají small-cap biotech výrazně převážený (39 % jejich small-cap AUM vs. 21 % v Russell 2000) a příliv zchladl (log 2026-11 · MS 19. 11.). [Fakt]
- **Management:** Fred Vogt vede firmu jako **interim CEO** (tak vystupuje i na callu Q3) [Fakt, [Quartr Q3](https://web.quartr.com/m/sources/s61088914374080198094672)]. Podle všeho od odchodu předchozí CEO po regulatorním zdržení v 5/2021 ([STAT 2021](https://www.statnews.com/2021/05/19/iovance-ceo-abruptly-resigns-after-fda-setback-for-its-cancer-drug/), článek jsem nečetl, přesné datum nástupu Vogta neověřeno). Několik let „interim“ CEO je governance anomálie [Odhad/Názor]. Tým se obměnil: CCO Kirby (2/2025), CFO Roche (~8/2025), CMO Berkowitz (9/2026, předchůdce Graf Finckenstein odešel). Komerční exekuce nového týmu je od 2025 dobrá. [Fakt/Názor]
- **Komunikace:** 28. 10. firma ohlásila webcast k „pozitivním datům“ a pak ukázala ORR beze změny ([TIKR](https://www.tikr.com/blog/iovance-sinks-31-as-lung-cancer-til-data-comes-in-consistent-with-previously-reported-results)). Na to navazuje prošetřování Pomerantz (24. 11., dossier). Historie posunů: BLA z 2020 na 2022 kvůli testu potence a klinický hold v LUN-202 zrušený v 3/2024 ([Substack](https://biotechcatalystcalendar.substack.com/p/catalyst-alert-iova-lung-til-holds)). [Fakt] [Názor] Management má sklon k optimistickému rámování, a proto jeho tvrzení k FDA („productive discussions“, „approvable“) diskontuji.
- **Insider trading:** nákupy na otevřeném trhu 5–6/2025: Vogt 25 000 ks za 1,69 USD, Kirby 30 000 za 1,84 USD, Puri 5 600 za 1,74 USD ([Chartmill](https://www.chartmill.com/stock/quote/IOVA/ownership)). V 2026 jen malé prodeje (stovky až desítky tisíc akcií, 6–9/2026 za 4,23–8,70 USD), zřejmě na daně z vestingu RSU ([WallStreetZen](https://www.wallstreetzen.com/stocks/us/nasdaq/iova/ownership)). Insideři drží ~0,36 %. Po propadu nákupy insiderů nevidím (data do 9/2026). [Fakt/Odhad]
- **Auditor:** v tomto běhu jsem ho neověřil. Žádnou změnu auditora jsem v podkladech nenašel.
- [Názor] Governance je **podprůměrná**: interim CEO, historie ředění a nadsazené komunikace, minimální podíl insiderů. Plusem je obměna komerčního a finančního týmu a disciplína v nákladech od 2025.

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní US akcie (S&P 500) za ~8–9 % p. a. (Alpine 23. 11. čeká v 2027 vysoko jednociferný až nízko dvouciferný celkový výnos, log 2026-11 · Alpine Macro 23. 11.). [Odhad/Fakt]

**Rizikové faktory specifické pro IOVA:**
1. **Regulatorní binárnost v NSCLC (zvyšuje, +4 až +5 p. b.).** Hodnota pipeline stojí na tom, jestli FDA přijme zrychlené schválení na 80 pacientech s 25% ORR v široké populaci, nebo bude chtít randomizaci. Retrospektivní podskupina 59 % se musí potvrdit prospektivně.
2. **Koncentrace na jeden produkt a nová konkurence (zvyšuje, +2 až +3 p. b.).** ~100 % tržeb tvoří Amtagvi a Proleukin v jedné indikaci. RP1 (schválen 8/2026) a amsoki-cel míří na slabiny TIL. Q4 guidance implikuje stagnaci q/q.
3. **Management, komunikace a ředění (zvyšuje, +2 až +3 p. b.).** Dlouholetý interim CEO, +52 % akcií za 21 měsíců, „pozitivní data“ 28. 10. a autorizovaný kapitál navýšený na 650 mil.
4. **Sentiment a financování sektoru (zvyšuje, +1 p. b.).** Vyšší sazby tlačí na financování biotechu (MS sales 21. 11.), Gavekal nadhazuje short biotech / long pharma (20. 11.), Alpine má small caps UW (17. 11.), short interest ~15 %.
5. **Rozvaha, runway a likvidita (snižuje, −1 až −2 p. b.).** Bez dluhu, 382 mil. hotovosti, blízko break-even a likvidita ~115 mil. USD denně. Firma, na rozdíl od klinických biotechů, nemusí financovat přežití.

**Závěr:** Čistá prémie +8 až +13 p. b. dává **požadovaný výnos 17–22 % p. a.** Pro srovnání: NU 14–18 %, AQST 25–35 % (binární PDUFA bez tržeb). IOVA je mezi nimi, protože už má komerční byznys blízko break-even, hodnota nad dneškem je ale stejně binární jako u klinického biotechu. Spodní hranice platí, pokud FDA potvrdí cestu ke zrychlenému schválení a Q4 / guidance 2027 ukáže růst. Horní hranice platí do té doby a při dalším zpomalení Amtagvi. [Názor]

**Horizont: ~2 roky (do 11/2028).** Mezikroky jsou Q4 a guidance 2027 (24. 2. 2027), UK/CH (1Q27), finální data LUN-202 (H1 2027), podání sBLA (2027). Rozhodnutí FDA přijde koncem 2027 až v 2028 a do 11/2028 budou známé FY2027 a Q3 2028. [Odhad]

## Krok 9 – valuace

**Peers a vlastní historie** [Fakt, data k různým dnům]

| Firma | Proč srovnávat | Ocenění | Zdroj |
|---|---|---|---|
| **IOVA** | – | EV 2,91 mld. USD. **EV/tržby 7,0× 2026E, 4,9× 2027 konsenzus**, 7,7× TTM | výpočet |
| IOVA historie | stejný byznys v jiném sentimentu | ~1,7× forward tržeb (5/2025, dno), ~13× před daty (28. 10.), ~9× po datech (29. 10.). Při 13,64 USD (29. 9.) EV/tržby 2026 ~14,3× | [TIKR](https://www.tikr.com/blog/iovance-sinks-31-as-lung-cancer-til-data-comes-in-consistent-with-previously-reported-results), [TradingNEWS](https://www.tradingnews.com/news/iovance-iova-rips-to-13-usd-on-a-55m-usd-guidance-raise) |
| Immunocore (IMCR) | komerční imunoterapie melanomu (uveální, Kimmtrak), podobné tržby | market cap 1,51 mld., čistá hotovost ~0,51 mld. (901 hotovost − 395 konvertibilka) → **EV ~1,0 mld., EV/tržby TTM 2,3×** (tržby 429 mil., téměř bez růstu, Q3 provozní ztráta −13,6 mil.) | [Quartr](https://web.quartr.com/m/companies/14509), [Quartr Q3](https://web.quartr.com/m/documents/3966957), výpočet |
| Replimune (REPL) | RP1, přímý konkurent ve 2L melanomu, launch od 8/2026 | market cap **2,13 mld.** při minimálních tržbách | [Quartr](https://web.quartr.com/m/companies/17388) |
| Obsidian (OBX) | amsoki-cel, TIL bez IL-2, registrační kohorta | market cap **0,91 mld.**, předkomerční | [Quartr](https://web.quartr.com/m/companies/25076) |

Čtení [Názor]: Proti Immunocore (2,3×, bez růstu) je IOVA dvakrát dražší, ale roste o ~40 % v 2027 a má pipeline. Proti Replimune je komerční byznys IOVA levný: REPL má 2,1 mld. za jeden nově schválený produkt, IOVA 2,9 mld. za ~0,5 mld. run-rate tržeb, síť center a tři registrační programy. Rozumné pásmo pro 2029E je podle mě 2,5× (bear, „Immunocore bez pipeline“) až 6× (bull, růst přes 30 % a NSCLC na trhu).

**Model po indikacích** (`valuation-v1.py`): tržby po indikacích × pravděpodobnost úspěchu ve scénáři. Hrubá marže 64 → 70 % (bear 62 → 66 %, bull 66 → 72 %). R&D = jádro 60 mil. (+2 %/r) + vývojové programy (155 → 100 mil., scénářově). SG&A = 165 mil. (+2 %/r) + 20 % z tržeb pipeline a ex-US. D&A 38 mil., capex 4 % tržeb, pracovní kapitál 15 % přírůstku tržeb. Daně 0 % do vyčerpání ~1,8 mld. ztrát, pak 21 %. Pokles tržeb −8 %/r od 2037–2041 podle programu (konkurence, nová generace), terminál −3 %. SBC je náklad. Akcie plně zředěně 483 mil. + 2 %/r. [Odhad, Python]

**Reverse DCF** [Odhad, Python]
- **Jen melanom** (bez pipeline, R&D jen na TILVANCE-301 jako potvrzující studii): cena 7,12 USD implikuje **1,38× moji base křivku melanomu, tedy vrchol amerických tržeb ~1,31 mld. USD** při diskontu 11,5 % (1,26 / 1,37 mld. při 10,5 / 12,5 %). Management mluví o „víc než 1 mld.“, můj base je 0,88 mld.
- **Base melanom + pipeline:** cena implikuje **1,36× mé base pravděpodobnosti** (1,18× / 1,61× při 10,5 / 12,5 %). Base melanom sám má hodnotu **4,48 USD**, rizikově vážená pipeline po odečtení vývojového R&D **+1,51 USD**, tedy dohromady **~6,0 USD** proti ceně 7,12 USD.
- **Trh tedy plicní opci nezahodil.** Platí ~2,5 USD na akcii za pipeline nebo za melanom nad cílem managementu.

**Tři scénáře** (cíl k 11/2028 = ½ DCF FCF 2029+ při 11,5 % + ½ EV/tržby 2029E, plus hotovost na konci 2028) [Odhad, Python]

| Scénář | P | Tržby 2027 / 28 / 29 / 30 (mil.) | EBIT 2027 / 28 / 29 | Klíčové předpoklady | DCF / násobek | Cíl | Výnos (2 r. / p. a.) |
|---|---|---|---|---|---|---|---|
| Bear | 30 % | 535 / 585 / 628 / 688 | −82 / −46 / +7 | Amtagvi po Q4 bez růstu objemu (jen zdražení), konkurence RP1 a amsoki-cel. FDA chce randomizovanou studii v NSCLC (PoS 20 %, launch až 2031), POSITILITY 25 %, 1L melanom 35 %, sarkomy 35 %. Emise 100 mil. za 4,5 USD | 2,38 / 2,5× → 3,88 | **3,13 USD** | −56 % / −34 % |
| Base | 50 % | 585 / 720 / 912 / 1 174 | −46 / +47 / +176 | US melanom ~0,88 mld. vrchol (2032), ex-US 0,11 mld. Široké NSCLC zrychleně schváleno v H2 2028 s rizikem (PoS 70 %, vrchol 0,37 mld.), POSITILITY 45 %, 1L melanom 50 % (2029), sarkomy 45 % (2030), OPTILISM 20 %. Bez emise | 7,24 / 4,5× → 9,10 | **8,17 USD** | +15 % / +7,1 % |
| Bull | 20 % | 630 / 816 / 1 132 / 1 554 | −10 / +112 / +321 | US melanom >1,1 mld. (cíl managementu splněn), NSCLC schváleno s dobrou adopcí (vrchol 0,52 mld.), POSITILITY potvrzena (75 %), 1L melanom 65 %, sarkomy 60 %, OPTILISM 30 %. Bez emise | 12,09 / 6,0× → 14,61 | **13,35 USD** | +88 % / +37 % |

- Implikované EV/tržby 2029 v cíli: 1,9× / 4,0× / 5,4×. Nepodmíněné PoS: široké NSCLC 61 %, POSITILITY 45 %, 1L melanom 48 %, sarkomy 45 %, OPTILISM 19 %.
- **Vážená cílová cena 7,69 USD → +8,1 % za 2 roky, ~4,0 % p. a.** (při H 1,5 roku 5,3 %, při 2,5 roku 3,2 %).
- **Požadovaný výnos 17–22 % p. a. → vážený výnos je hluboko pod ním.** Vážená rNPV dnes je **5,56 USD** (5,17–6,01), tedy pod cenou. Buy (+50 % váženě) vychází pod **~5,13 USD**.
- Citlivost na pravděpodobnosti: 40/45/15 → 6,93 USD (−1,3 % p. a.) · 35/50/15 → 7,18 (+0,4 %) · 25/50/25 → 8,21 (+7,4 %) · **20/50/30 → 8,72 USD (+10,6 % p. a.)**. Ani optimističtější váhy laťku nesplní.
- Citlivost na diskont (10,5 / 12,5 %): bear 3,15 / 3,11, base 8,40 / 7,97, bull 13,80 / 12,95 USD. Malá, protože polovinu cíle tvoří násobek.
- Cena, při které vážený výnos vychází 17 / 20 / 22 % p. a.: **5,62 / 5,34 / 5,17 USD**.
- Směrodatná odchylka výnosu za horizont ~**50 %**. Rozptyl je široký (−56 % až +88 %).
- **Mimo model:** převzetí. Big Pharma má podle MS ~480 mld. USD kapacity na M&A/BD (log 2026-11 · MS 16. 11.) a Sanofi kupuje Insmed za 41 mld. (log 2026-11 · Hawkeye 24. 11.). Autologní platforma s interim CEO je ale spíš specifický cíl. Bez dat to nemodeluji. [Názor]
- **Transakční srovnání:** jediná relevantní transakce je Proleukin (~4× tržby + royalty, krok 5). Převzetí komerční TIL nebo CAR-T firmy s ověřitelnými čísly v podkladech nemám.

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 23. 11. 2026 | Mizuho | Outperform → **Neutral** ⬇️, 11 → **7 USD** ⬇️ | Plicní příležitost menší (biomarker ~45 % neskvamózních), otázky trvání odpovědi. Snížila i projekce Amtagvi v US kvůli amsoki-cel (ORR 67 % v malé studii), sarkomy přidala jen jako částečnou kompenzaci ([Investing.com](https://www.investing.com/news/analyst-ratings/mizuho-cuts-iovance-biotherapeutics-stock-rating-on-lung-data-concerns-93CH-5044559)). Dřív nepotvrzené, nyní dva zdroje |
| 17. 11. 2026 | GS (US Equity Outlook) | – (sektor) | Health Care jako diverzifikace, biopharma pozitivně. Nepřímo (log 2026-11 · GS 17. 11.) |
| 17. 11. 2026 | JPM (Economic Research) | – | Vyšší diskontní sazby tlačí růstové tituly (IOVA, GUTS, AQST). Nepřímo (log 2026-11 · JPM 17. 11.) |
| 17. 11. 2026 | Alpine Macro | – | Small caps UW → malé pozice citlivé na financování (IOVA) mají horší makro pozadí (log 2026-11 · Alpine Macro 17. 11.) |
| 16. 11. 2026 | Jefferies (A. Tsai, konference) | – | Q4 z guidance „flattish to slightly up“. CFO předběžné výsledky nehlásí, „expect growth“ ([Quartr](https://web.quartr.com/m/sources/s65686766030006289559396), [odpověď](https://web.quartr.com/m/sources/s54428285875996083837222)) |
| ~6. 11. 2026 | Barclays (E. Darout) | Overweight, 18 → **19 USD** ⬆️ | po Q3 (dossier, [GuruFocus](https://www.gurufocus.com/news/9181574/iova-maintained-by-barclays-price-target-raised-to-1900)) |
| ~6. 11. 2026 | Citizens JMP | Outperform, 8 → **12 USD** ⬆️ | (dossier) |
| 3. 11. 2026 | UBS | Neutral, 7 → **8 USD** ⬆️ | (dossier) |
| 30. 10. 2026 | Baird | Neutral, 11 → **9 USD** ⬇️ | po plicních datech ([TIKR](https://www.tikr.com/blog/iovance-sinks-another-11-as-baird-cuts-target-to-9-after-lung-cancer-data)) |
| do 17. 10. 2026 | HCW / Barclays / WF / GS / Baird | 9 → **20** / 15 → **18** / 14 → **18** / Buy **15** (obnoveno) / 6 → **11** USD ⬆️ | před plicními daty, průměr 14,40 USD ([ORTEX](https://ortex.news/articles/191035/iova-analysts-lift-targets-as-earnings-count-down)) |
| 17. a 24. 9. 2026 | nejmenované | 13 → 15 USD, Buy 15 USD | ([TradingNEWS](https://www.tradingnews.com/news/iovance-iova-rips-to-13-usd-on-a-55m-usd-guidance-raise)) |

Reakce HCW, WF, GS a Jefferies na plicní data jsem nedohledal. Průměry konsenzu (13,80–14,50 USD) proto považuju za zastaralé. [Fakt]

**2. Sektor a témata (#biotech-funding, #fda):**
- **MS sales (21. 11.):** vyšší sazby začínají tlačit na financování biotechu v klinické i komerční fázi, MS nabízí hedge koš MSXXBFUN. Net expozice fondů v Healthcare je na 12M maximu (log 2026-11 · MS (sales) 21. 11.).
- **MS 13F (19. 11.):** small-cap HC tvoří 39 % small-cap AUM hedge fondů vs. 21 % v Russell 2000. Přírůstky zchladly na +0,1 p. b. z +4,3 p. b. ve Q2 → přeplněné pozice (log 2026-11 · MS 19. 11.).
- **Gavekal (L. Gave, 20. 11.):** AI a Čína zlevňují vývoj, Big Pharma nemusí kupovat „design“ od biotechu. Nápad short biotech / long pharma (log 2026-11 · Gavekal 20. 11., house-views).
- **MS BluePaper (16. 11.):** farma čelí do 2035 výpadku 115 mld. USD tržeb a má ~480 mld. kapacity na M&A/BD. ~35 % schválení FDA do 2040 má být čínského původu (log 2026-11 · MS 16. 11.).
- **Hawkeye (24. 11.):** Sanofi–Insmed za 41 mld. USD, zdravotnictví +3 % (rotace z tech do defenziv) (log 2026-11 · Hawkeye 24. 11., themes.md).
- **Sektorové house views:** pozitivní BCA Berezin (HC 12M strong buy, 19. 11.), GS US (OW HC, 18. 11.), Alpine (US HC OW, 3. 11.; HC vítěz AI adopce, 23. 11.). Negativní/neutrální UBP (HC UW, 11. 11.), JPM (HC neutral, 9. 11.), GS Europe (HC UW) (house-views).

**3. Konsenzus vs. rozpory a co z toho plyne:**
- **Rozpor 1 – cíle:** Barclays 19 a Citizens JMP 12 vs. Mizuho 7, UBS 8 a Baird 9. Můj vážený cíl 7,69 USD a rNPV 5,56 USD jsou u medvědů. **Potvrzuje** opatrnou variant perception a zpochybňuje průměr konsenzu.
- **Rozpor 2 – melanom:** management „víc než 1 mld.“ vs. Mizuho (škrt kvůli amsoki-cel). Můj base 0,88 mld. leží mezi nimi a bull počítá s cílem managementu. **Nový argument:** reverse DCF ukazuje, že cena potřebuje melanom ~1,3 mld., pokud pipeline nevyjde.
- **Rozpor 3 – sektor:** GS, BCA a Alpine (HC pozitivně) vs. Gavekal (short biotech), MS (tlak na financování) a Alpine (small caps UW). Pro IOVA je to **relativní plus**: runway do 2029 a blízký break-even ji proti tlaku na financování částečně chrání. Proti ní hraje přeplněný positioning HF v small-cap biotechu (riziko výprodeje).
- **Rozpor 4 – M&A:** MS (kapacita 480 mld.) a Sanofi–Insmed vs. Gavekal (farma nemusí kupovat). Převzetí zůstává nemodelovaná bull opce.

**4. Z grafů:**
- Gavekal 20. 11. (s. 3): MSCI World Biotech v 2026 na ~150–155 vs. Health Care ~125–135 (1. 1. 2025 = 100). Rozevřené nůžky jsou argument pro návrat k průměru (log 2026-11 · Gavekal 20. 11.).
- Gavekal 20. 11. (s. 2): S&P 500 Health Care +20–25 % za 6 měsíců, nejlepší sektor (tamtéž).
- MS sales 21. 11. (titulky grafů): net expozice v Healthcare na 12M maximu. U biotechu je vidět citlivost financování a runway na sazby (log 2026-11 · MS (sales) 21. 11.).

## Krok 10 – base rate check

- **Retrospektivní podskupiny:** Podskupiny nalezené zpětně v malých souborech (13/22) mívají v prospektivním testu nižší účinek („regrese k průměru“). Proto POSITILITY 45 %, ne víc. [Názor, obecně známý jev, bez čísel ověřených v tomto běhu]
- **Zrychlené schválení v NSCLC na jednoramenné studii:** Nedávné precedenty jsou biomarkerově definované s ORR 32–49 % (neladalkib 11/2026, [CASRAI](https://casrai.org/news/fda-accelerated-approval-nelkarmi-alk-nsclc-2026)) a potvrzující studie má podle FDA guidance běžet už při schválení. Široká neskvamózní populace s ORR ~25 % jasný precedent nemá. Pro IOVA mluví vlastní precedent: CBER schválila Amtagvi v melanomu na jednoramenné studii s ORR 31,5 % a fast track v NSCLC ([Quartr Q3](https://web.quartr.com/m/sources/s75127139465841557696892)). Base rate tady odhaduji na ~50–65 %. [Fakt/Názor]
- **Launch autologních buněčných terapií:** Amtagvi má ~264 mil. USD v 2. roce a ~415 mil. ve 3. roce, je to tedy jeden z rychlejších launchů v buněčné terapii. Autologní terapie ale typicky narážejí na strop kapacity center a referencí a růst se po 2–3 letech zplošťuje. Q4 guidance tomu odpovídá. [Fakt: Quartr; Názor]
- **Malý a střední biotech po −50 % kvůli datům:** návrat na předchozí maxima obvykle potřebuje nová data, ne čas. Následující 2–3 kvartály často patří driftu a short interestu. Bez ověřených čísel. [Názor]
- **Historie IOVA:** BLA posunuta o 2 roky (test potence), klinický hold v LUN-202, opakované emise. Base rate pro „management dodá regulatorní termíny včas“ je podprůměrný. Komerční guidance 2026 ale firma zvýšila a překonala. [Fakt/Názor]
- **Závěr:** Komerční část má vysoký base rate (roste a je blízko break-even), regulatorní část v plicích střední až nízký. Proto 30/50/20, a ne posun k bull. [Názor]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **FDA a NSCLC:** požadavek na randomizovanou studii, odmítnutí podání široké populace, nebo podmínka, že potvrzující studie musí běžet dřív. To by vymazalo ~1 USD z hodnoty a odsunulo plíce za 2030. [Odhad]
2. **Zpomalení Amtagvi a konkurence:** Q4 implikuje −3 % až +5 % q/q. RP1 (schváleno 8/2026, z regálu) a amsoki-cel (bez IL-2) míří na slabiny TIL. Mizuho už škrtá. [Fakt/Názor]
3. **Smrštění retrospektivní podskupiny** v POSITILITY a nezralé DOR v LUN-202. [Názor]
4. **Ředění:** ATM vyčerpán, autorizovaný kapitál zvýšen na 650 mil. a firma historicky ředila i při dobré ceně. V bear modeluji emisi 100 mil. za 4,5 USD. [Fakt/Odhad]
5. **Governance a komunikace:** dlouholetý interim CEO, „pozitivní data“ 28. 10., prošetřování Pomerantz. [Fakt]
6. **Výroba:** jediný komerční závod (Philadelphia), od 2026 bez CMO zálohy. Výpadek nebo problém s kvalitou zastaví tržby. [Fakt/Názor]
7. **Ceny a úhrady:** zdražení +9 % v 2027 přichází v době politického tlaku na ceny léků v US. Ex-US úhrady (Kanada, Austrálie) se teprve vyjednávají. [Fakt/Názor]
8. **Sektor a positioning:** sazby, přeplněné HF pozice v small-cap biotechu, short interest ~15 %. [Fakt]

**Nejsilnější protiargument (proti mé opatrnosti, tedy pro býky):** IOVA je za ~4,9× tržeb 2027 jediná komerční TIL platforma, téměř na break-even, bez dluhu, s hotovostí 382 mil. a se čtyřmi registračními šancemi (široké NSCLC, POSITILITY, 1L melanom, sarkomy). Stačí, aby vyšla jedna, a hodnota se blíží dvojnásobku. Plíce mají fast track, CBER už jednou schválila TIL na jednoramenné studii a v 2L NSCLC je standardem docetaxel s 12,8% ORR. Bull je +88 % a k tomu převzetí. **Moje odpověď:** souhlasím, že upside existuje, cena ho ale z velké části už obsahuje (reverse DCF). Bear −56 % má podle mě 30% pravděpodobnost a vážený výnos ~4 % p. a. nedává za binární regulatorní riziko dost zaplaceno. [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká.** Rozptyl scénářů −56 % až +88 % (směrodatná odchylka ~50 %), edge je jen interpretační (reverse DCF, rozklad po indikacích) a vážený výnos (~4 % p. a.) leží hluboko pod laťkou 17–22 %. Komerční kvalita a rozvaha brání tomu, aby to byla čistě binární sázka, „střední“ to ale není. [Názor]
- **Tomáš:** rámcová velikost **3–4 %**. Současná váha **5,3 %** (`tools/portfolio.py`, 27. 11.), tedy **nad rámcem**.
    - Farmacie & biotech celkem **20 %** (AQST 11,6 + IOVA 5,3 + NOVO 2,0 + PFE 0,8). Spekulativní biotech (AQST + IOVA) **~17 %**, AQST deep dive přitom sám doporučil redukci. Bear ubere při dnešní váze ~**3,0 p. b.** z celého portfolia, bull přidá ~4,6 p. b. [Výpočet]
    - ⚡ **Ke zvážení: redukovat k ~3–4 %** (prodat zhruba třetinu pozice, ~15–20 z 48 ks) [Názor]. Důvod: vážený výnos 4 % p. a. vs. požadovaných 17–22 % (krok 9), bear −56 % a koncentrace v binárním biotechu spolu s AQST. Postup: do síly (≥ ~8 USD ≈ base cíl), nejpozději po výsledcích 24. 2. 2027. Při 🔴 spouštěčích (FDA chce RCT, Q4 pod 118 mil., guidance 2027 pod 560 mil., emise) snížit hned. Pozice je −42,6 %. Realizovanou ztrátu lze obvykle započíst proti ziskům z cenných papírů ve stejném roce, ať si Tomáš ověří s daňovým poradcem (prodej v prosinci vs. 2027). **Přikoupit** má smysl až pod ~5,1–5,6 USD při nezměněných fundamentech, nebo po 🟢 (FDA potvrdí zrychlenou cestu a IRC data drží ORR ≥25 % s DOR ≥12 měsíců) a jen tehdy, když biotech klesne pod ~15 %.
- **Michal (konzervativní, 62 % ETF):** rámcová velikost **1–2 %** (jen jako malá opce). Současná váha **2,0 %**, tedy **na horní hraně**. Bear ubere ~1,1 p. b. z portfolia. **Doporučení:** držet, nepřikupovat. Při 🔴 spouštěčích vystoupit, protože binární regulatorní riziko do konzervativního profilu nepatří. Pozice je −16,5 %. [Názor]
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Potvrdí | Vyvrátí |
|---|---|---|---|
| do 31. 12. 2026 | Síť ATC | ≥110 center (cíl firmy) | <105 center |
| 1. 1. 2027 | Zdražení Amtagvi +9 %, Proleukin +7 % | bez odporu plátců | odklady úhrad, pokles objemu |
| **1Q 2027** | **Rozhodnutí MHRA (UK) a Swissmedic** | schválení v 1Q | odklad za 2Q nebo zamítnutí |
| **24. 2. 2027** | **Q4/FY2026 + guidance 2027** ([Quartr](https://web.quartr.com/m/events/784028)) | Q4 **≥123 mil.** (střed a výš), hrubá marže ≥61 %, guidance 2027 **≥600 mil.**, hotovost ≥360 mil., bez nového ATM | Q4 **<118 mil.** nebo pokles q/q, guidance 2027 **<560 mil.**, hotovost <330 mil., nový ATM/emise |
| začátek 2027 → H1 2027 | Finální cut IOV-LUN-202 (~80 pacientů), prezentace na velkém kongresu (H1 2027; ASCO ~6/2027 je můj odhad) | ORR podle nezávislé komise **≥22–25 %**, medián DOR **≥12 měsíců** nebo nedosažen, bezpečnost OK s redukovanou lymfodeplecí | ORR podle komise **<20 %**, DOR **<9 měsíců**, nový bezpečnostní signál |
| 2027 (bez data) | Výsledek pre-sBLA jednání s FDA | FDA souhlasí se zrychlenou cestou pro širokou populaci, potvrzující studie (OPTILISM nebo jiná) **startuje před podáním** | FDA chce randomizovanou studii před schválením nebo zúžení na biomarker |
| ~5/2027 [Odhad] | Q1 2027 | Amtagvi roste q/q i bez zdražení, marže ≥63 % | pokles q/q, ztráta podílu kvůli RP1 |
| 2027 | Start OPTILISM, podání v EU a Brazílii, nábor POSITILITY | start v 1H27, nábor podle plánu | posuny |
| H2 2027 [Odhad] | Podání sBLA (NSCLC) | přijetí, prioritní posouzení | refuse-to-file |
| konec 2027–2028 | Rozhodnutí FDA o NSCLC | zrychlené schválení se širokým labelem | CRL / požadavek na RCT |
| 2028/29 | sBLA SARATOGA, readout TILVANCE-301 (bez guidance) | ORR ≥40 % v sarkomech, pozitivní 1L melanom | negativní readout |
| průběžně | RP1 launch (výsledky Replimune), data Obsidian, short interest, filingy S-3 / 424B5 (nový ATM) | pomalý launch RP1, amsoki-cel bez trvalých odpovědí | rychlý launch RP1, nový ATM bez potřeby |
| ~11/2028 | Konec horizontu (FY2027, Q3 2028) | tržby 2028 ≥ ~720 mil., EBIT kladný, NSCLC schváleno | tržby < ~600 mil., NSCLC v RCT |

**Co by signál zvrátilo:** 🟢 / přikoupit: Q4 ≥123 mil. a guidance 2027 ≥600 mil., FDA potvrdí zrychlenou cestu a IRC data drží ORR ≥25 % s DOR ≥12 měsíců. Pak posunu váhy na 20/50/30 (~10,6 % p. a.), na Buy ale pořád potřebuji cenu pod ~5,6 USD. Druhá cesta je cena pod ~5,1–5,6 USD při nezměněných fundamentech. 🔴 Teze oslabena: FDA chce randomizaci, Q4 pod 118 mil. nebo guidance 2027 pod 560 mil., IRC ORR pod 20 %, emise pod 8 USD, dva kvartály poklesu Amtagvi q/q. **Definitivně by tezi rozbilo,** kdyby Amtagvi začal klesat kvůli konkurenci a zároveň FDA odmítla širokou plicní indikaci. Pak zbývá firma za ~2,5× tržeb (Immunocore) a ~3 USD na akcii. [Názor]

**KPI pro Tracker:** tržby Amtagvi a Proleukinu (q/q, r/r) · implikovaný počet infuzí · hrubá marže bez D&A · počet ATC a podíl komunitních · hotovost, provozní burn, ATM/emise · R&D a SG&A · stav FDA k NSCLC (pre-sBLA, podání, PDUFA) · data LUN-202 (IRC ORR, DOR) · nábor POSITILITY · start OPTILISM · UK/CH/EU · RP1 tržby a amsoki-cel data · short interest · změny v managementu (permanentní CEO).

## Krok 14 – zdroje

- **Quartr – firma a eventy:** [Iovance (13633)](https://web.quartr.com/m/companies/13633) · [Q3 2026 event + summary](https://web.quartr.com/m/events/726217) · [Study update LUN-202 29. 10. 2026](https://web.quartr.com/m/events/786311) · [Jefferies Healthcare Conference 16. 11. 2026](https://web.quartr.com/m/events/801856) · [Q4 2026 (24. 2. 2027)](https://web.quartr.com/m/events/784028)
- **Quartr – dokumenty:** [10-Q Q3 2026](https://web.quartr.com/m/documents/3967251) ([titulní strana](https://web.quartr.com/m/sources/s59880589248), [rozvaha](https://web.quartr.com/m/sources/s52518965911), [P&L](https://web.quartr.com/m/sources/s80758965170), [cash flow](https://web.quartr.com/m/sources/s77409739166), [9M vlastní kapitál](https://web.quartr.com/m/sources/s69083293143), [likvidita](https://web.quartr.com/m/sources/s63454916638), [kapitalizace a ATM](https://web.quartr.com/m/sources/s43242613742), [závazky](https://web.quartr.com/m/sources/s58181279114), [milníky](https://web.quartr.com/m/sources/s82631968242), [zředění](https://web.quartr.com/m/sources/s84680955260), [nehmotná aktiva / Proleukin](https://web.quartr.com/m/sources/s48124970156), [Note 1](https://web.quartr.com/m/sources/s74105748837), [účtování tržeb](https://web.quartr.com/m/sources/s57574230721)) · [earnings release Q3](https://web.quartr.com/m/documents/3967252) · [slides LUN-202](https://web.quartr.com/m/documents/4375723) · finanční data: [FY2025](https://web.quartr.com/m/documents/2917101), [FY2024](https://web.quartr.com/m/documents/1856291), [FY2023](https://web.quartr.com/m/documents/357515), [FY2022](https://web.quartr.com/m/documents/281271), [FY2021](https://web.quartr.com/m/documents/281270), kvartály [Q4 24](https://web.quartr.com/m/documents/1855900), [Q1 25](https://web.quartr.com/m/documents/1933391), [Q2 25](https://web.quartr.com/m/documents/2065044), [Q3 25](https://web.quartr.com/m/documents/2242589), [Q4 25](https://web.quartr.com/m/documents/2916624), [Q1 26](https://web.quartr.com/m/documents/3297492), [Q2 26](https://web.quartr.com/m/documents/3675101)
- **Quartr – klíčové pasáže z callů:** Q3: [interim CEO](https://web.quartr.com/m/sources/s61088914374080198094672), [LUN-202](https://web.quartr.com/m/sources/s83755738534311965146567), [POSITILITY](https://web.quartr.com/m/sources/s87101312114720746460180), [sarkomy](https://web.quartr.com/m/sources/s51069098689785331481059), [1L melanom](https://web.quartr.com/m/sources/s51416735202906602297938), [CFO tržby a Proleukin](https://web.quartr.com/m/sources/s64832657187851772997892), [GTN a marže](https://web.quartr.com/m/sources/s61022041589250575327655), [runway](https://web.quartr.com/m/sources/s54718799339047741519634), [ATC a výroba](https://web.quartr.com/m/sources/s53729826579253054017368), [Q4 otázka Jefferies](https://web.quartr.com/m/sources/s78132362305605366223163), [odpověď CEO](https://web.quartr.com/m/sources/s60165237474763696697146), [ziskovost](https://web.quartr.com/m/sources/s68610302079885631289248), [komunitní centra](https://web.quartr.com/m/sources/s67008793216352808703781), [Proleukin 16 %](https://web.quartr.com/m/sources/s50154283028006596073704), [FDA diskuse](https://web.quartr.com/m/sources/s77746594229087395031812), [CRO k zrychlenému schválení](https://web.quartr.com/m/sources/s68905575513265684585054) · Q2: [peak >1 mld.](https://web.quartr.com/m/sources/s64988281842330071444128), [původní guidance](https://web.quartr.com/m/sources/s74734392940715332780875), [runway 2H 2028](https://web.quartr.com/m/sources/s84181425001855412529008) · Jefferies: [TAM melanom](https://web.quartr.com/m/sources/s75441422806875049864119), [TAM plíce](https://web.quartr.com/m/sources/s47278841554846004266677), [zdražení](https://web.quartr.com/m/sources/s70666547089089146684044), [kapacita](https://web.quartr.com/m/sources/s73096637754762576907904), [TILVANCE-301](https://web.quartr.com/m/sources/s72533658031277785067674), [podání široké populace](https://web.quartr.com/m/sources/s47575051285322062329957)
- **Quartr – peers:** [Immunocore](https://web.quartr.com/m/companies/14509) ([Q3 2026](https://web.quartr.com/m/documents/3966957)) · [Replimune](https://web.quartr.com/m/companies/17388) · [Obsidian](https://web.quartr.com/m/companies/25076)
- **Research log a repo:** log 2026-11 · MS (sales) 21. 11., MS 19. 11. (13F), MS 16. 11. (BluePaper), Gavekal 20. 11., GS 17. 11., JPM 17. 11., Alpine Macro 17. a 23. 11., Hawkeye 24. 11. · `research/house-views.md` (BCA 19. 11., GS 18. 11., UBP 11. 11., JPM 9. 11., Alpine 3. 11.) · `research/themes.md` (#biotech-funding / #fda) · `companies/IOVA/dossier.md` · `companies/AQST/deep-dive-v1.md` · `companies/RHM/deep-dive-v1.md` a `companies/NU/deep-dive-v1.md` (formát) · `state/prices.json` · `tools/portfolio.py` (27. 11.)
- **Sell-side a trh přes web:** [Investing.com 23. 11. – Mizuho](https://www.investing.com/news/analyst-ratings/mizuho-cuts-iovance-biotherapeutics-stock-rating-on-lung-data-concerns-93CH-5044559) · [TIKR 29. 10.](https://www.tikr.com/blog/iovance-sinks-31-as-lung-cancer-til-data-comes-in-consistent-with-previously-reported-results) · [TIKR 30. 10. – Baird](https://www.tikr.com/blog/iovance-sinks-another-11-as-baird-cuts-target-to-9-after-lung-cancer-data) · [RTTNews 29. 10.](https://www.rttnews.com/3705680/iovance-biotherapeutics-stock-plunges-36-after-updated-lung-cancer-trial-data.aspx) · [ORTEX 17. 10.](https://ortex.news/articles/191035/iova-analysts-lift-targets-as-earnings-count-down) · [TradingNEWS 29. 9.](https://www.tradingnews.com/news/iovance-iova-rips-to-13-usd-on-a-55m-usd-guidance-raise) · [GuruFocus – Barclays](https://www.gurufocus.com/news/9181574/iova-maintained-by-barclays-price-target-raised-to-1900) · konsenzus z dossieru ([MarketScreener](https://uk.marketscreener.com/quote/stock/IOVANCE-BIOTHERAPEUTICS-I-36879287/), [StockAnalysis](https://stockanalysis.com/stocks/iova/))
- **Vlastníci, short interest, insideři:** [Chartmill](https://www.chartmill.com/stock/quote/IOVA/ownership) · [WallStreetZen](https://www.wallstreetzen.com/stocks/us/nasdaq/iova/ownership) · [Statmuse](https://www.statmuse.com/money/ask/what-is-the-short-interest-in-iova) · [Simply Wall St – autorizovaný kapitál](https://simplywall.st/stocks/us/pharmaceuticals-biotech/nasdaq-iova/iovance-biotherapeutics/news/is-iovance-biotherapeutics-iova-stock-authorization-request) · [STAT 2021 – odchod CEO](https://www.statnews.com/2021/05/19/iovance-ceo-abruptly-resigns-after-fda-setback-for-its-cancer-drug/)
- **Konkurence a regulace:** [CancerNetwork – RP1 schválení 6. 8. 2026](https://www.cancernetwork.com/view/fda-approves-rp1-nivolumab-for-progression-on-anti-pd-1-therapy-in-melanoma) · [Pharmacy Times – amsoki-cel 9. 11. 2026](https://www.pharmacytimes.com/view/engineered-til-therapy-shows-early-activity-in-checkpoint-inhibitor-resistant-melanoma) · [CASRAI – neladalkib a potvrzující studie](https://casrai.org/news/fda-accelerated-approval-nelkarmi-alk-nsclc-2026) · [Fierce Pharma – cena 515 tis. USD](https://www.fiercepharma.com/pharma/fda-approves-iovances-amtagvi-first-cell-therapy-solid-tumor) · [Substack Biotech Catalyst – LUN-202, restrukturalizace](https://biotechcatalystcalendar.substack.com/p/catalyst-alert-iova-lung-til-holds)
- **Výpočty:** `companies/IOVA/valuation-v1.py` (snapshot, model po indikacích, scénáře, citlivosti, rNPV, reverse DCF, dopad na portfolio) · váhy `tools/portfolio.py`
- **Nedostupné v tomto běhu:** denní řada pro RSI (StockAnalysis historie bez oprávnění), aktuální konsenzus MarketScreener (bez oprávnění), finviz/MarketBeat (stránky neprošly). Nedohledal jsem reakce HCW, WF, GS a Jefferies po plicních datech, největší institucionální držitele, auditora, přesnou dnešní ceníkovou cenu Amtagvi (zdražení od 2024) ani přesné datum nástupu Vogta jako interim CEO.
- **Opravy proti dossieru:** restrukturalizace 5,1 mil. USD byla ve Q3 **2025**, ne 2026. „Opravná položka 15,2 mil. na zásoby“ je podle summary stav rezervy, ne náklad Q3 (náklad 9M 2,8 mil. podle CF). Sídlo podle 10-Q je Philadelphia.

## Krok 15 – uložení

- `companies/IOVA/deep-dive-v1.md` (tento soubor), `companies/IOVA/valuation-v1.py`
- Dossier aktualizován (signál, teze, scénáře, Potvrdí/Vyvrátí, katalyzátory, opravy z kroku 14), `universe.yaml` (`last_deep_dive: 2026-11-30`), `state.json` (IOVA odebrána z `deep_dive_queue`, `refresh_queue` trigger 25. 2. 2027).
- Claude Doc: [Deep dive: Iovance Biotherapeutics (IOVA) – 30. 11. 2026](https://claude.ai/artifact/5Q8Q3PcGBwqier5ZAv2JWP)

[Analýza uložena: companies/IOVA/deep-dive-v1.md]
