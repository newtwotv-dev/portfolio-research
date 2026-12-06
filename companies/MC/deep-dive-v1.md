# Deep dive: LVMH (MC) – v1 – 6. 12. 2026

_Třetí ve frontě deep dive (po IOVA a BABA). Verze v1, předchozí verze neexistuje. Cena pro výpočty **396,65 EUR** (close 4. 12. 2026, [Zonebourse](https://www.zonebourse.com/cours/action/LVMH-4669/), shodně [ideal-investisseur](https://www.ideal-investisseur.fr/en/stock-news/lvmh-shares-fall-nearly-36-over-one-year-as-louis-vuitton-changes-its-chief-executive/31064.html)). `state/prices.json` má ještě 395,45 EUR. Váha z `tools/portfolio.py` k 4. 12. (kurzy ČNB 4. 12.). Výpočty jsou v `companies/MC/valuation-v1.py`. Analýzu dělám po tržbách za Q3 2026, po oznámení výměny CEO Louis Vuitton (od 1. 1. 2027) a před výsledky FY 2026 (25. 1. 2027)._

## Verdikt

- **Signál:** 🟡 **Sledovat: držet** (beze změny od 20. 11.). K tomu ⚡ **ke zvážení přikoupit k ~5 %**, ale jen při ceně **≤ ~330 EUR** (tam vážený scénář dává +50 %, tedy Buy) nebo po 🟢 spouštěčích z kroku 13 (FY 2026 25. 1. 2027 s F&LG v Q4 ≥ −2 % a marží PRO ≥ 21 %, Q1 2027 s F&LG ≥ 0 %) při ceně do ~430 EUR. [Názor]
- **Teze v jedné větě:** Za 397 EUR (P/E 16,9× 2027e, nejníž za víc než dekádu) trh oceňuje LVMH zhruba na „pomalé zotavení“. Reverse DCF při WACC 8,5 % implikuje růst tržeb ~3,6 % ročně při marži 21 %, tedy polovinu tempa 2017–2025 (+8,3 % ročně). Myslím si, že jde z větší části o cyklus (čínská klientela, FX, Blízký východ, únava z cen) na vrcholu pesimismu, ne o ztrátu moatu. Trh ale má v něčem pravdu: Louis Vuitton tři roky klesá, čínská domácí konkurence je reálná a francouzská daňová přirážka může zůstat. Moje edge je proto jen mírná. [Názor/Odhad, Python]
- **Scénáře (horizont ~2 roky, cíl k 12/2028 = P/E × EPS 2029E):** bear **268 EUR** (−32 %, 30 %) · base **509 EUR** (+28 %, 50 %) · bull **768 EUR** (+94 %, 20 %). **Vážený cíl 489 EUR = +23 % (s dividendami +30 %) za 25 měsíců, ~13,4 % p. a.** [Odhad, Python]
- **Požadovaný výnos 9–11 % p. a.** Vážený výnos je **nad laťkou**, hranici Buy (+50 % váženě bez dividend) ale nesplňuje. Ta vychází při ceně **≤ 326 EUR**. Laťku 9 / 10 / 11 % p. a. splní cena pod **431 / 423 / 415 EUR**. Výsledek závisí na pravděpodobnostech: při 40/45/15 klesne na 9,4 % p. a., tedy na spodní hranu laťky. [Odhad, Python]
- **Velikost pozice:** Tomáš má rámec **3–5 %** (conviction střední). Dnes **3,5 %**, tedy v rámci, ve spodní polovině. Pozice je −35,6 % (nákupka 614,49 EUR). Bear by při dnešní váze ubral ~1,1 p. b. portfolia, bull přidal ~3,3 p. b. Michal LVMH nedrží a teď ji nedoporučuji přidávat (luxus má v ACWI ETF). [Názor, `tools/portfolio.py`]
- **Co rozhodne:** **FY 2026 25. 1. 2027** (marže H2 po FX, F&LG v Q4, výhled, buyback na 2027), první měsíce **Damiena Bertranda v čele LV** (od 1. 1. 2027), **francouzské prezidentské volby 18. 4. / 2. 5. 2027** a s nimi budoucnost daňové přirážky, **Q1 2027 (~13. 4.)** a čínská klientela ve 2H 2027.

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Apparel, Accessories & Luxury Goods (GICS). Konglomerát luxusu: Fashion & Leather Goods (Louis Vuitton, Dior, Celine, Loewe, Fendi, Loro Piana…), Watches & Jewelry (Tiffany, Bvlgari), Wines & Spirits (Moët, Hennessy), Perfumes & Cosmetics, Selective Retailing (Sephora, Le Bon Marché, zbytek DFS) [Fakt] | [Quartr](https://web.quartr.com/m/companies/4196), [Quartr H1](https://web.quartr.com/m/sources/s68727778235) |
| HQ, listing, ticker | Paříž. Euronext Paris **MC** (CAC 40), ISIN FR0000121014, ADR v US (OTC) [Fakt] | [Quartr](https://web.quartr.com/m/companies/4196), [Euronext](https://live.euronext.com/fr/product/equities/fr0000121014-xpar) |
| Cena, 52W | **396,65 EUR** (4. 12., −0,54 % d/d). 52W **375,65–654,30 EUR**, tedy −39 % od maxima a +6 % nad minimem. Za rok −35,8 % (s dividendami), za 3 měsíce −6,2 %. MA50 387,91, MA200 444,97 [Fakt] | [Zonebourse](https://www.zonebourse.com/cours/action/LVMH-4669/), [ideal-investisseur 4. 12.](https://www.ideal-investisseur.fr/en/stock-news/lvmh-shares-fall-nearly-36-over-one-year-as-louis-vuitton-changes-its-chief-executive/31064.html) |
| Akcie, market cap | ~494 mil. akcií (vážený počet H1 2026 494,6 mil.), **market cap ~196 mld. EUR** [Fakt/výpočet] | [Quartr H1](https://web.quartr.com/m/sources/s58102789118), Zonebourse |
| EV | Čistý finanční dluh 8,2 mld. (30. 6.), závazky na odkup menšin 6,4 mld. (hlavně put Diagea na 34 % Moët Hennessy), menšiny 1,6 mld. → **EV ~212 mld. EUR**. Leasingy navíc 16,3 mld. [Fakt/výpočet] | [Quartr H1 rozvaha](https://web.quartr.com/m/sources/s59592930589), `valuation-v1.py` |
| Tržby | FY 2025 **80,8 mld. EUR** (−5 % rep., −1 % org.). 9M 2026 57,15 mld. (+2 % org., −2 % rep.). TTM ~79,9 mld. Můj odhad FY 2026 ~79,8 mld. [Fakt/Odhad] | [Quartr FY25](https://web.quartr.com/m/sources/s77818861205), [Quartr Q3](https://web.quartr.com/m/sources/s44152302440) |
| Marže | H1 2026: hrubá **67,1 %**, PRO **22,5 %**, čistá (skupina) 14,7 %, FCF 4,1 mld. (10,6 %). FY 2025: hrubá 66,2 %, PRO **22,0 %**, čistá 13,5 %, FCF 11,3 mld. (**14,0 %**) [Fakt/výpočet] | [Quartr H1](https://web.quartr.com/m/sources/s58102789118), [Quartr FY25](https://web.quartr.com/m/sources/s77818861205) |
| Násobky | P/E **18,2× 2026e, 16,9× 2027e** (konsenzus), 18,1× EPS 2025. EV/tržby 2,6×, EV/EBITDA 2025 9,7×, EV/PRO 12,0×. FCF yield 5,8 %, dividenda 13 EUR = **3,3 %** [Fakt/výpočet] | Zonebourse, `valuation-v1.py` |
| Net debt / EBITDA | **0,38×** bez leasingů (8,2 mld. / EBITDA 2025 21,96 mld.), 1,1× s leasingy. Gearing 11,8 % [Fakt/výpočet] | [Quartr financials](https://web.quartr.com/m/documents/2675797), Quartr H1 |
| Free float / insideři | Free float **49,3 %**. Rodina Arnault (Agache po fúzi s Dior) **49,76 % kapitálu a 65,55 % hlasů** [Fakt] | Zonebourse, [Business Standard 24. 9.](https://www.business-standard.com/world-news/arnault-tightens-control-on-lvmh-with-simpler-holding-structure-126092401515_1.html) |
| CEO / CFO | **Bernard Arnault** (předseda a CEO, 77 let), CFO **Cécile Cabanis**. CEO Louis Vuitton od 1. 1. 2027 **Damien Bertrand** (místo Pietra Beccariho, který zůstává předsedou LV a šéfem LVMH Fashion Group) [Fakt] | [Quartr Q3 call](https://web.quartr.com/m/sources/s73374981659350296894181), [BigGo/Reuters 30. 11.](https://finance.biggo.com/news/31159756-fe01-47bc-aa1b-19fb69d7e1ff) |
| IR | [lvmh.com – akcionáři](https://www.lvmh.com/fr/actionnaires/lvmh-en-bourse) | |
| Konsenzus | **„Accumuler“, 27 analytiků, průměrný cíl 483,47 EUR** (+21,9 %). 19. 11. to bylo 491 EUR, tedy ⬇️. Poslední škrty: Berenberg 420 → **350** (Hold, 4. 12.), HSBC 440 → **430** (Hold, 3. 12.), JPM 500 → **455** a Jefferies 415 → **380** (27. 11.) [Fakt] | [Zonebourse](https://www.zonebourse.com/cours/action/LVMH-4669/), [Börse Global 4. 12.](https://www.boerse-global.de/lvmh-aktie-berenberg-traut-ihr-nur-noch-350-euro-zu/848454), dossier |
| Likvidita | 503 786 ks 4. 12. (~0,20 mld. EUR), 597 571 ks 19. 11. (~0,23 mld.). Asi 0,1 % market cap denně. Absolutně jedna z nejlikvidnějších akcií v Evropě, vůči velikosti a 49% free floatu **průměrná** [Fakt/Odhad] | Zonebourse, [ABC Bourse](https://abcbourse.com/cotation/MCp) |
| RSI 14 | **Neověřeno.** Cena je 2,8 % nad MA50 a 10,4 % pod MA200 po odrazu z ~382 EUR (23. 11.). Odhaduji RSI ~50, tedy neutrální [Odhad] | ideal-investisseur 4. 12., log 2026-11 · MS 23. 11. |

## Krok 1 – zdroj a kontext idey

Stávající pozice jen u Tomáše: Trading 212, 0,5149949 ks za průměrně 614,49 EUR, dnes **−35,6 %** (`config/portfolio.yaml`, `tools/portfolio.py` k 4. 12.). Datum nákupu v repu není. Podle nákupky to vypadá na nákup kolem roku 2025, kdy akcie stála výš. Dossier vznikl při onboardingu 20. 11. 2026. [Fakt/Odhad]

**Proč je cena tam, kde je:** [Fakt, zdroje u bodů]
- **2024–2025:** tržby klesly z 86,2 (2023) na 80,8 mld. EUR a provozní marže z 26,2 % na 21,2 %. EPS spadlo z 30,33 na 21,85 EUR ([Quartr financials](https://web.quartr.com/m/documents/2675797)). GS odhaduje, že ceny prémiových značek vzrostly od poloviny 2019 do poloviny 2026 zhruba o 60 % a část zákazníků přestala nakupovat ([36kr/FT 26. 10.](https://eu.36kr.com/en/p/4042601161512065)).
- **H1 2026:** zrychlení v Q2 na +3 % org. a F&LG zpět v plusu (+1 %). Pomohly první kolekce Jonathana Andersona v Dioru a nové obchody LV v Pekingu a Soulu ([Quartr H1](https://web.quartr.com/m/sources/s73047999276)). Válka s Íránem od 28. 2. zasáhla Blízký východ a turismus (log 2026-11 · Alpine 15. 11.).
- **12. 10. (Q3):** jen +1 % org., F&LG −5 %, čínská klientela klesla o „mid-teens“ a Asie bez Japonska −5 % ([Quartr Q3](https://web.quartr.com/m/events/716218)). Akcie byla 2. 10. na 378,55 EUR, −41 % YTD (dossier). Bloomberg 23. 10.: forward P/E ~16×, nejníž za víc než dekádu ([36kr](https://eu.36kr.com/en/p/4042601161512065)).
- **Říjen–listopad:** šok z Keringu (−12 % za den) a Hermès pod očekáváním. Evropský luxus ztratil za rok ~300 mld. EUR hodnoty ([Wisevoter 1. 12.](https://wisevoter.com/world/2026/12/01/european-luxury-stocks-lose-300-billion-euros)). LV se v Číně dostal do sporu s Molly Tea a nacionalistická reakce podle části pozorovatelů škodí tržbám ([BigGo 30. 11.](https://finance.biggo.com/news/31159756-fe01-47bc-aa1b-19fb69d7e1ff)).
- **23.–30. 11.:** dno 382 EUR (2. percentil za rok) a odraz na 401 (log 2026-11 · MS 23. a 30. 11.). JPM a Jefferies 27. 11. snížily cíle. 29.–30. 11. LV oznámil nového CEO a výměnu šéfa pro Čínu.
- **1.–4. 12.:** ex-dividenda 5,50 EUR (1. 12.), LVMH podle La Repubblica odstoupila od podílu v Armani (3. 12., [ABC Bourse](https://www.abcbourse.com/marches/lvmh-aurait-renonce-a-se-positionner-sur-le-dossier-armani-en-raison-d-un-manque_707087)), Berenberg snížil cíl na 350 EUR (4. 12.). Close 396,65 EUR.

**Trh a výhled:** Berenberg tvrdí, že návrat luxusu k historickému růstu 6–7 % ročně brzdí strukturální vlivy: Čína, aspirační střední třída a Gen Z. Čeká jen 3–4 % ([MarketScreener 11. 6.](https://www.marketscreener.com/news/pessimistic-on-luxury-berenberg-slashes-price-targets-for-lvmh-hermes-and-kering-ce7f5cdbd080f520)). Čínští spotřebitelé tvoří u LVMH ~22 % tržeb (log 2026-11 · MS 15. 11.) a přesouvají se k domácím značkám. Laopu Gold v H1 2026 rostl o 61 % a lokální kabelkové značky sledované Bernsteinem rostou v průměru o ~51 % ročně od 2021 ([36kr](https://eu.36kr.com/en/p/4042601161512065)). Proti tomu stojí US (+5 % v Q3) a Japonsko (+6 %), kde poptávka drží ([Quartr](https://web.quartr.com/m/sources/s56194144109)). Ve FX by měl 2027 přestat ubírat ([Quartr](https://web.quartr.com/m/sources/s239908158100091090589)). Moje očekávání: 2027 slabší první pololetí, zotavení ve 2H 2027 až 2028 (GS čeká zlepšení čínské spotřeby ve 2H 2027, dossier). [Fakt/Názor]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Sell-side je opatrně pozitivní (Accumuler, cíl 483 EUR), ale cíle se snižují a pod cenou jsou Jefferies (380) a Berenberg (350). Strategové se dělí: JPM luxus OW (9. 11.), GS Neutral (13. 11., upgrade), MS UW (15. 11.), UBP UW Consumer Discretionary (11. 11.) (log 2026-11, house-views). Cena 397 EUR (P/E 16,9× 2027e, nejníž za dekádu) říká: luxus už nebude růst jako v letech 2010–2023, Čína se strukturálně ztrácí (domácí značky, nacionalismus), cenová síla je vyčerpaná a francouzský stát si vezme víc. [Fakt/Názor]

**Co si myslím já:**
1. **Cena implikuje jen průměr, ne zotavení.** Reverse DCF (krok 9) při WACC 8,5 % a marži 21 % implikuje růst tržeb ~3,6 % ročně na 9 let, tedy přesně Berenbergův strukturální scénář. Při 0 % růstu by bylo potřeba 27 % marže. Trh tedy neoceňuje katastrofu, oceňuje „normální nudu“ na cyklickém dně zisků (EPS 2026e ~21,8 vs. 30,33 v 2023). [Odhad, Python]
2. **Zisky jsou cyklicky stlačené, ne strukturálně zlomené.** Marže PRO 22 % je po FX ztrátě (~70 bp v H1 i H2) a při F&LG v minusu. W&J roste o 8 %, Sephora o 6 % a W&S se zotavuje (+5 %) ([Quartr](https://web.quartr.com/m/sources/s73715763506)). EPS za posledních 9 let kolísalo od 9,32 (2020) po 30,33 (2023). Po propadu 2020 se do dvou let víc než zdvojnásobilo ([Quartr financials](https://web.quartr.com/m/documents/2582374)). Rozvaha (0,4× EBITDA, AA kredit) dovolí vedení investovat proticyklicky a pokračovat v odkupech (2,3 mld. za 9M). [Fakt/Názor]
3. **Self-help má konkrétní kroky.** Nový kreativní tým v Dioru (Anderson, YTD v plusu), čekací listiny na LV P9, výměna CEO a šéfa pro Čínu v LV, prodej ztrátových aktiv (DFS, Marc Jacobs) a disciplína v M&A (odstoupení od Armani) ([Quartr](https://web.quartr.com/m/sources/s249653399144456921474), [BigGo](https://finance.biggo.com/news/31159756-fe01-47bc-aa1b-19fb69d7e1ff), [ABC Bourse](https://www.abcbourse.com/marches/lvmh-aurait-renonce-a-se-positionner-sur-le-dossier-armani-en-raison-d-un-manque_707087)). [Fakt/Názor]

**Kde má trh pravdu:** Louis Vuitton klesá třetí rok po sobě (čtvrtina tržeb, přes polovinu zisku; [BigGo/Reuters](https://finance.biggo.com/news/31159756-fe01-47bc-aa1b-19fb69d7e1ff)). F&LG dělá 71 % PRO skupiny (H1 2026, výpočet z [Quartr](https://web.quartr.com/m/sources/s68727778235)). Čínská domácí konkurence je měřitelná, cenová únava taky. Daňová přirážka se prodlužuje už potřetí a Berenberg dává 50 % na to, že zůstane trvale ([Finimize 4. 12.](https://finimize.com/content/berenberg-cut-lvmh-targets-as-luxury-headwinds-pile-up)). Výměna CEO LV je přiznání problému, ne jeho řešení. [Fakt/Názor]

**Variant perception:** **mírná, interpretační.** Rozdíl mezi mnou a trhem není v tom, že by trh čekal kolaps. Já dávám vyšší pravděpodobnost zotavení marže k ~23 % a růstu k ~5 % od 2028, trh počítá spíš se stagnací. Informační výhodu nemám. Vážený výnos ~13 % p. a. je nad laťkou, ale ne o tolik, aby šlo o Buy. Analýza pokračuje. [Názor]

## Krok 3 – byznys model

**Segmenty (mil. EUR)** [Fakt, [Quartr FY25](https://web.quartr.com/m/sources/s77818861205), [Quartr H1](https://web.quartr.com/m/sources/s68727778235), [Quartr Q3](https://web.quartr.com/m/events/716218); marže výpočet]

| Segment | Tržby 2025 | Org. 2025 | PRO 2025 (marže) | Tržby H1 2026 | PRO H1 2026 (marže) | Org. Q3 2026 / 9M | Poznámka |
|---|---|---|---|---|---|---|---|
| Fashion & Leather Goods | 37 770 | −5 % | 13 209 (35,0 %) | 18 146 | 6 195 (34,1 %) | −5 % / −2 % | LV, Dior, Celine, Loewe, Fendi, Loro Piana, Rimowa. 71 % PRO skupiny |
| Selective Retailing | 18 348 | +4 % | 1 780 (9,7 %) | 8 406 | 893 (10,6 %) | +8 % / +6 % | Sephora (získává podíl), DFS většinou prodán |
| Watches & Jewelry | 10 486 | +3 % | 1 514 (14,4 %) | 5 225 | 831 (15,9 %) | +6 % / +8 % | Tiffany, Bvlgari (rekord Eclettica) |
| Perfumes & Cosmetics | 8 174 | 0 % | 727 (8,9 %) | 3 914 | 417 (10,7 %) | +1 % / 0 % | Dior, Guerlain, Givenchy |
| Wines & Spirits | 5 358 | −5 % | 1 016 (19,0 %) | 2 598 | 582 (22,4 %) | +6 % / +5 % | Moët Hennessy (Diageo 34 %), cognac v Číně a US se zotavuje |
| Ostatní a eliminace | 671 | | −491 | 356 | −228 | | |
| **Skupina** | **80 807** | **−1 %** | **17 755 (22,0 %)** | **38 644** | **8 691 (22,5 %)** | **+1 % / +2 %** | |

- **Jak vydělává:** prodej vlastních produktů s vysokou hrubou marží (66–69 %) hlavně přes vlastní obchody a e-commerce (78 % tržeb, dossier). Náklady jsou z velké části fixní (obchody, marketing 37 % tržeb, H1 2026 14,4 / 38,6 mld.; [Quartr](https://web.quartr.com/m/sources/s58102789118)), takže při růstu i poklesu působí operační páka. F&LG má marži 34–35 %, ostatní segmenty 9–22 %. Zisk skupiny proto stojí a padá s LV a Diorem. [Fakt/Názor]
- **Geografie 9M 2026:** Asie bez Japonska 27 %, US 25 %, Evropa bez Francie 18 %, ostatní 14 %, Francie 8 %, Japonsko 8 %. V Q3 org.: US +5 %, Japonsko +6 %, Evropa +4 %, Asie bez Japonska −5 % ([Quartr](https://web.quartr.com/m/sources/s67073322081), [Quartr](https://web.quartr.com/m/sources/s56194144109)). Čínští zákazníci včetně nákupů v zahraničí tvoří ~22 % (log 2026-11 · MS 15. 11.). [Fakt]
- **Reporting:** pololetní plná čísla (PRO po segmentech), čtvrtletně jen tržby. Značky (LV, Dior) samostatně nevykazuje. Visible Alpha odhaduje LV v Q3 na ~−4 % ([Börse Global](https://www.boerse-global.de/lvmh-aktie-berenberg-traut-ihr-nur-noch-350-euro-zu/848454)). [Fakt]

**Sektorové KPI (luxus)**

| KPI | Hodnota | Komentář | Zdroj |
|---|---|---|---|
| Organický růst F&LG | Q1 −2 %, Q2 +1 %, Q3 −5 % (logistika LV >1 p. b.) | jádro teze | [Quartr H1](https://web.quartr.com/m/sources/s66074134280), [Quartr Q3](https://web.quartr.com/m/sources/s60383204107) |
| Marže F&LG | 2024 37,1 % → 2025 35,0 % → H1 2026 34,1 % | pokles pomalejší než u peers (Kering zavírá obchody) | výpočet z Quartr |
| Čínská klientela | Q3 −mid-teens (onshore dvouciferně, offshore −mid-single) | září lepší než průměr kvartálu | [Quartr call](https://web.quartr.com/m/sources/s79843932062420923559446), [exit rate](https://web.quartr.com/m/sources/s65026014873116483608265) |
| Podíl vlastní distribuce | 78 % | kontrola cen, dat a zážitku | dossier ([Quartr H1](https://web.quartr.com/m/sources/s296957362737464008543)) |
| Hrubá marže | 2023 68,8 % → 2025 66,2 % → H1 2026 67,1 % | mix a FX | výpočet z Quartr |
| Zásoby | 24,2 mld. (30. 6. 2026) vs. 23,1 (30. 6. 2025) | +5 % při tržbách −3 % rep., sledovat | [Quartr rozvaha](https://web.quartr.com/m/sources/s59592930589) |

**Moat** [Názor]
- **Pro:** portfolio ikonických značek s historií (LV Monogram 130 let), vlastní distribuce a nejlepší retailové lokality (The Louis v Šanghaji, nové flagshipy v Pekingu a Soulu). Škála v médiích, nemovitostech a talentech (umí přetáhnout nejlepší designéry: Anderson, Rider, Burton). Diverzifikace přes 5 segmentů a regionů. AI riziko agentické disrupce pro luxus MS hodnotí jako nízké (2 z 5; log 2026-11 · MS 22. 11.).
- **Proti:** cenová síla narazila (GS: +60 % cen od 2019, klesá traffic). U Gen Z a čínské střední třídy slábne desirability západních značek ve prospěch domácích (Laopu Gold). Hermès ztratil pověst proticyklického titulu (Bernstein přes [36kr](https://eu.36kr.com/en/p/4042601161512065)). Moat je **silný ve značkách a distribuci, slabší v „aspiračním“ segmentu**, kde LVMH vydělávala nejvíc.

**Produkt a recenze:** Diorův Cigale bag a Andersonova ready-to-wear „very well received“, Loro Piana opět výborně ([Quartr H1](https://web.quartr.com/m/sources/s72516137149)). Na LV P9 jsou čekací listiny ([Quartr](https://web.quartr.com/m/sources/s249653399144456921474)). Kritika: LV tři roky klesá, Birkin od Hermès je na sekundárním trhu dostupnější, tedy obecná ztráta vzácnosti ([36kr](https://eu.36kr.com/en/p/4042601161512065)). Spor LV s Molly Tea v Číně poškodil image ([BigGo](https://finance.biggo.com/news/31159756-fe01-47bc-aa1b-19fb69d7e1ff)). [Fakt/Názor]

## Krok 4 – finance

**Roky (mil. EUR; Quartr)**

| | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|
| Tržby | 42 636 | 46 826 | 53 670 | 44 651 | 64 215 | 79 184 | 86 153 | 84 683 | 80 807 |
| Hrubá marže | 65,3 % | 66,6 % | 66,2 % | 64,5 % | 68,3 % | 68,4 % | 68,8 % | 67,0 % | 66,2 % |
| Provozní zisk (po ost. položkách) | 8 113 | 9 877 | 11 273 | 7 972 | 17 155 | 21 001 | 22 560 | 18 907 | 17 099 |
| Provozní marže | 19,0 % | 21,1 % | 21,0 % | 17,9 % | 26,7 % | 26,5 % | 26,2 % | 22,3 % | 21,2 % |
| PRO (z reportu) | | | | | | | | 19 571 | 17 755 (22,0 %) |
| Čistý zisk (vč. menšin) | 5 616 | 6 990 | 7 782 | 4 955 | 12 698 | 14 751 | 15 952 | 12 958 | 11 222 |
| EPS zředěný (EUR) | 10,18 | 12,61 | 14,23 | 9,32 | 23,89 | 28,03 | 30,33 | 25,12 | 21,85 |
| Efektivní daň | 29,2 % | 26,3 % | 27,4 % | 32,7 % | 26,2 % | 26,7 % | 26,2 % | 28,5 % | 32,8 % |
| CFO | 10 404 | 11 965 | 16 105 | 10 897 | 18 648 | 26 770 | 18 400 | 18 924 | 24 941 |
| Capex | 2 299 | 2 990 | 3 294 | 2 478 | 2 664 | 4 969 | 7 478 | 5 531 | 4 567 |
| FCF (Quartr) | 4 754 | 5 452 | 12 811* | 6 117 | 13 531 | 10 113 | 8 104 | 10 478 | 11 333 |

[Fakt, Quartr: [2017](https://web.quartr.com/m/documents/2583162), [2018](https://web.quartr.com/m/documents/2583141), [2019](https://web.quartr.com/m/documents/2583136), [2020](https://web.quartr.com/m/documents/2582417), [2021](https://web.quartr.com/m/documents/2582374), [2022](https://web.quartr.com/m/documents/2582369), [2023](https://web.quartr.com/m/documents/2582347), [2024](https://web.quartr.com/m/documents/2583389), [2025](https://web.quartr.com/m/documents/2675797); marže výpočet. *2019 Quartr nejspíš neodečítá splátky leasingů (první rok IFRS 16), se zbytkem řady nesrovnatelné. Od 2020 se FCF Quartru shoduje s „operating free cash flow“ LVMH.]

**Pololetí (mil. EUR)** [Fakt, [Quartr H1 2026](https://web.quartr.com/m/sources/s58102789118), [Quartr FY25](https://web.quartr.com/m/sources/s77818861205); H2 2025 dopočet]

| | H1 2025 | H2 2025 | H1 2026 |
|---|---|---|---|
| Tržby | 39 810 | 40 997 | 38 644 |
| PRO | 9 012 (22,6 %) | 8 743 (21,3 %) | 8 691 (22,5 %) |
| Čistý zisk skupiny | 5 698 | 5 180 | 5 697 |
| Operating FCF | 4 032 | 7 301 | 4 100 |
| Čistý finanční dluh (konec) | 10 176 | 6 857 | 8 245 |

- **Kvalita zisku:** [Fakt/Názor]
  - **Zisk je čistý:** ostatní provozní položky jsou malé (2025 −656 mil., hlavně odpisy značek a restrukturalizace; H1 2026 +23 mil.). Rozdíl mezi PRO a provozním ziskem je nevýznamný.
  - **Konverze na FCF:** 2025 FCF 11,3 mld. = 101 % čistého zisku vč. menšin, 2024 81 %, 2023 jen 51 % kvůli capexu 7,5 mld. (nákupy nemovitostí). FCF se v H2 sezónně zvedá (zásoby).
  - **Daň:** efektivní sazba vyskočila z 26–28 % na 32,8 % v 2025 kvůli francouzské přirážce. LVMH zaplatila 5,5 mld. EUR daně z příjmu, polovinu ve Francii ([Quartr FY25](https://web.quartr.com/m/sources/s83026458119)). Bývalý CFO odhadoval náklad přirážky na 700–800 mil. EUR ročně ([TradingSat](https://www.tradingsat.com/actualites/marches-financiers/ils-reclamaient-sa-suppression-la-surtaxe-sur-les-grands-groupes-dont-ceux-du-cac-40-sera-reduite-de-30-dans-le-budget-2027-1170981.html)), tedy ~1,5 EUR EPS.
  - **Menšiny** rostou (H1 2026 322 mil. vs. 217 mil.), hlavně Diageo v MH a zotavení W&S.
  - **FX:** −5 % na tržbách v H1 2026, v Q3 poprvé po pěti kvartálech +2 % ([Quartr](https://web.quartr.com/m/sources/s286322109892431231948)). Na marži −70 bp v H1 i H2.
- **Přechodné vs. strukturální:** Přechodné jsou FX (otáčí se), logistický výpadek LV v Q3, Blízký východ a turismus, část čínského sentimentu a přirážka (−30 % v 2027, pak má skončit). Strukturální (nebo aspoň dlouhodobé) jsou cenová únava, přesun čínské poptávky k domácím značkám a slabost LV jako značky. Pokles LV tři roky po sobě je už víc než cyklus. [Názor]
- **Guidance:** číselnou LVMH nedává. FX v H2 −70 bp na marži, 2027 polevuje (W&S se zpožděním). CFO si není jistá, že krátkodobé úspory plně vyrovnají slabší tržby. Neočekává „nic strukturálního“ v F&LG, jen delší zotavení ([Quartr](https://web.quartr.com/m/sources/s239908158100091090589), [Quartr](https://web.quartr.com/m/sources/s59064503931487244855323), [BigGo](https://finance.biggo.com/news/31159756-fe01-47bc-aa1b-19fb69d7e1ff)). [Fakt]
- **Můj odhad 2026E:** tržby ~79,8 mld. (Q4 ~22,6: org. ~0 %, FX +2 %, perimetr −2,5 %), PRO ~16,9 mld. (21,2 %; H2 ~20,0 %), **EPS ~21,7 EUR** (konsenzus ~21,8). [Odhad, Python]

## Krok 5 – alokace kapitálu

- **Dividendy:** 13 EUR na akcii za 2025 (výplaty 7,1 mld. EUR v 2025), záloha 5,50 EUR za 2026 vyplacena 3. 12. ([Quartr](https://web.quartr.com/m/sources/s323498095457478404244), [Quartr H1](https://web.quartr.com/m/sources/s333713042019381349055)). Payout ~60 %. [Fakt/výpočet]
- **Odkupy:** 1,68 mld. EUR v H1 a 2,3 mld. za 9M 2026 ([Quartr](https://web.quartr.com/m/sources/s245750126493237202350)). Zředěný počet akcií klesl z ~504 mil. (2017–2021) na 495 mil. (H1 2026). Berenberg počítá s opakovanými odkupy ~3 mld. ročně ([Finimize](https://finimize.com/content/berenberg-cut-lvmh-targets-as-luxury-headwinds-pile-up)). Při dnešní ceně stáhne 2,5 mld. ročně ~1,3 % akcií. [Fakt/výpočet]
- **Capex:** 2023 7,5 mld. (vrchol kvůli nemovitostem), 2025 4,6 mld. (5,7 % tržeb). [Fakt, Quartr]
- **M&A:** poslední velká akvizice byla Tiffany (hotovostní akvizice 13,3 mld. EUR v 2021, [Quartr 2021](https://web.quartr.com/m/documents/2582374)). V 2026 jde LVMH opačným směrem a čistí portfolio: DFS v Číně prodán China Tourism Group Duty Free, letiště LA/SF Duty Free Americas, Okinawa Avolta, Abu Dhabi Falic Group, Marc Jacobs WHP Global (k 1. 9.) ([Quartr H1](https://web.quartr.com/m/sources/s62251180737), [Quartr Q3](https://web.quartr.com/m/sources/s256274378391669040674)). Ceny transakcí zveřejněny nejsou, implikované násobky proto spočítat nejde. Od 15% podílu v Armani LVMH odstoupila kvůli nízké ziskovosti a velkoobchodnímu modelu Armani ([ABC Bourse 3. 12.](https://www.abcbourse.com/marches/lvmh-aurait-renonce-a-se-positionner-sur-le-dossier-armani-en-raison-d-un-manque_707087)). [Fakt]
- [Názor] Alokace je konzervativní a rozumná: dividenda plus buyback dávají při dnešní ceně ~4,5–4,8 % ročně (3,3 % + ~1,3 %). Disciplína u Armani a prodej DFS ukazují, že vedení nehoní růst za každou cenu. Riziko je opačné: v rodinné firmě se ve dně cyklu může objevit drahá „trofejní“ akvizice. Teď na to nic neukazuje.

## Krok 6 – rozvaha

| Položka (30. 6. 2026) | mil. EUR | Zdroj |
|---|---|---|
| Hotovost + krátkodobé finanční investice | 6 803 + 5 399 | [Quartr rozvaha](https://web.quartr.com/m/sources/s59592930589) |
| Dlouhodobé / krátkodobé úvěry | 13 041 / 7 444 | tamtéž |
| **Čistý finanční dluh** | **8 245** (31. 12. 2025: 6 857) | [Quartr H1](https://web.quartr.com/m/sources/s68727778235) |
| Leasingy (IFRS 16) | 13 509 + 2 752 | tamtéž |
| Závazky na odkup menšin | 6 416 | tamtéž |
| Vlastní kapitál (vč. menšin) | 69 694 | tamtéž |
| Goodwill + značky | 18 561 + 23 331 | tamtéž |
| Zásoby | 24 184 | tamtéž |

- **Kredit:** Aa3 (MS), 5Y CDS 35 bp, +9 bp YTD. MS řadí LVMH mezi tituly s „nejdražším CDS vůči akciím“: akcie padla mnohem víc, než naznačuje kredit (log 2026-11 · MS 23. a 30. 11.). [Fakt]
- **Net debt / EBITDA:** 0,38× bez leasingů, 1,1× s leasingy. Gearing 11,8 %. [Fakt/výpočet]
- [Názor] Rozvaha je pevnost. Čistý dluh se v H1 zvedl o 1,4 mld. kvůli dividendě a odkupům, v H2 ho stáhne sezónní FCF a prodej DFS. Riziko: put Diagea na 34 % Moët Hennessy (6,4 mld. závazek) by při uplatnění zvedl dluh na ~15 mld., pořád pod 1× EBITDA. Detaily splatností jsem v tomto běhu neověřoval.

## Krok 7 – vlastnická struktura a governance

- **Akcionáři:** rodina Arnault po fúzi Agache do Christian Dior (nově Agache SCA) **49,76 % kapitálu a 65,55 % hlasů** LVMH. Free float 49,3 % ([Business Standard 24. 9.](https://www.business-standard.com/world-news/arnault-tightens-control-on-lvmh-with-simpler-holding-structure-126092401515_1.html), Zonebourse). Představenstvo Dioru fúzi schválilo 23. 11., akcionáři Dioru hlasují 30. 12. a hotovostní nabídka minoritám Dioru (2,44 %, 95 % NAV, bez squeeze-outu) přijde v 1Q27 (dossier, [Business Standard](https://www.business-standard.com/world-news/arnault-tightens-control-on-lvmh-with-simpler-holding-structure-126092401515_1.html)). [Fakt]
- **Nástupnictví:** Bernard Arnault má 77 let. Na AGM 23. 4. 2026 odmítl dát časový plán („v příštích 7–8 letech“). Všech pět dětí pracuje ve skupině, čtyři jsou v představenstvu: Delphine (CEO Dior), Antoine (image, exekutiva), Alexandre (CEO Moët Hennessy), Frédéric (CEO Loro Piana), Jean (hodinky LV) ([La Libre 23. 4.](https://www.lalibre.be/economie/entreprises-startup/2026/04/23/succession-de-bernard-arnault-on-reparlera-de-tout-ca-dans-7-8-ans-lance-le-pdg-de-lvmh-devant-les-actionnaires-YFDMTCD4LVEZXAGX3JPYQKCJ44/)). Investoři chtějí víc jasnosti ([Yahoo](https://finance.yahoo.com/news/lvmh-investors-seek-clarity-arnault-150557057.html), titulek). Arnault podle Journal du Net může řídit holding Agache do 95 let ([JDN](https://www.journaldunet.com/business/1559173-bernard-arnault-pourra-rester-gerant-d-agache-jusqu-a-95-ans/), titulek). [Fakt]
- **Spřízněné strany:** Agache a Christian Dior SE (holdingový řetězec), Diageo jako 34% partner v Moët Hennessy. Transakce mezi LVMH a rodinou (např. Arnault Family Office, L Catterton) jsem v tomto běhu neověřoval. [Fakt/Názor]
- **Vedení:** výměna CEO Louis Vuitton (Beccari → Bertrand od 1. 1. 2027) a příprava výměny šéfa LV pro Čínu (DiCicco). Beccari od 1/2026 vede LVMH Fashion Group ([BigGo](https://finance.biggo.com/news/31159756-fe01-47bc-aa1b-19fb69d7e1ff)). [Fakt]
- **Insider trading, auditor:** neověřeno v tomto běhu. LVMH průběžně hlásí transakce s vlastními akciemi (Zonebourse 1. 12.). [Fakt]
- [Názor] Governance je **průměrná až nadprůměrná** pro rodinnou firmu. Plusem je dlouhodobý horizont, zájmy rodiny sladěné s akcionáři (rodina drží polovinu kapitálu) a 99% podpora na AGM. Minusem je, že minorita na nic nemá vliv (65,55 % hlasů po fúzi), Arnaultovi je 77 bez jmenovaného nástupce a mezi dětmi hrozí soupeření. Zjednodušení přes Agache je pro akcionáře LVMH neutrální, jen upevňuje kontrolu.

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní evropské akcie ~7–8 % p. a. MS čeká MSCI Europe 3 030 a P/E z 14,4× na 16×, JPM Euro Stoxx 50 6 800 (+12 %) do konce 2027 (log 2026-11 · MS 15. 11., log 2026-12 · JPM 2. 12.). Dlouhodobě počítám s 7–8 %. [Odhad/Fakt]

**Rizikové faktory specifické pro LVMH:**
1. **Kvalita moatu, rozvahy a diverzifikace (snižuje, −1 až −1,5 p. b.).** Desítky značek v 5 segmentech, 0,4× EBITDA, Aa3, FCF 11 mld. ročně. Firma přežije cokoli, otázka je jen tempo zisku.
2. **Cyklická a čínská citlivost F&LG (zvyšuje, +1,5 až +2 p. b.).** 71 % PRO z jednoho segmentu a z velké části ze dvou značek. Čínští zákazníci ~22 %, tržby i zisky v cyklu kolísají (provozní marže 17,9–26,7 % za 2017–2025, EPS 9–30 EUR). K tomu otázka, jestli nejde o strukturální přesun poptávky.
3. **Francie: daně a politika (zvyšuje, +0,5 až +1 p. b.).** Přirážka k dani, volby 2027 (RN favorit, LFI s vyššími daněmi firmám a bohatým), spread OAT–Bund ~132–140 bp. Polovina daní LVMH jde do Francie.
4. **Governance a nástupnictví (zvyšuje, +0,5 p. b.).** 65,55 % hlasů rodiny, 77letý CEO bez nástupce.
5. **Likvidita a velikost (snižuje, −0,5 p. b.).** ~0,2 mld. EUR denně, součást všech hlavních indexů.

**Závěr:** čistá prémie +1 až +3 p. b. dává **požadovaný výnos 9–11 % p. a.** Pro srovnání: BABA 14–17 %, IOVA 17–22 %. Dolní hranice platí, když se F&LG vrátí k růstu a přirážka skončí. Horní hranice platí, dokud LV klesá a francouzská politika zůstává nejasná. [Názor]

**Horizont: ~2 roky (do 12/2028).** Mezikroky: FY 2026 (1/2027), francouzské volby (4–5/2027), H1 2027 (7/2027), zotavení Číny ve 2H 2027 (GS) a FY 2027 (1/2028). Teze by měla být jasná po výsledcích za 2027 a H1 2028, cíl je v ceně na konci 2028 (NTM EPS 2029). [Odhad]

## Krok 9 – valuace

**Násobky a vlastní historie** [Fakt, data k různým dnům]

| Srovnání | Ocenění | Zdroj |
|---|---|---|
| **LVMH dnes** | P/E **18,2× 2026e / 16,9× 2027e**, EV/tržby 2,7× / 2,6×, dividenda 3,2–3,4 % | [Zonebourse 4. 12.](https://www.zonebourse.com/cours/action/LVMH-4669/) |
| LVMH historie | forward P/E ~16× (23. 10.) = nejníž za víc než dekádu | Bloomberg přes [36kr](https://eu.36kr.com/en/p/4042601161512065) |
| Hermès | P/E **30,0× 2026e / 27,4× 2027e**, EV/EBIT 18,5× / 17,0×, cena 1 301 EUR (4. 12.). P/E 2021–2025 průměr ~52× (výpočet z řady Zonebourse) | [Zonebourse](https://www.zonebourse.com/cours/action/HERMES-INTERNATIONAL-4657/valorisation/) |
| Richemont | P/E **24,6× FY3/2027e / 22× FY3/2028e**, čistá hotovost ~9 mld. EUR, dvouciferný růst v H1 FY27 (stránka označena jako neaktivní, data mohou být starší) | [MarketScreener](https://www.marketscreener.com/quote/stock/COMPAGNIE-FINANCIERE-RICH-9365341/valuation/) |
| Kering | P/E 42,2× 2026e / **23,9× 2027e**, EV/EBITDA 9,2× / 8,2× (k 12. 10., před propadem po výsledcích) | [MarketScreener](https://uk.marketscreener.com/quote/stock/KERING-4683/valuation/) |
| Moncler | P/E **17,1× 2026e / 15,7× 2027e**, EV/EBITDA 8,0× / 7,2×, −28 % YTD, MS UW | [MarketScreener](https://www.marketscreener.com/quote/stock/MONCLER-39435421/valuation/), log 2026-11 · MS 21. 11. |
| Sektor (Apparel & Accessories) | průměrné P/E ~26,7× (vážené 25,4×) | MarketScreener (Moncler, sektorová tabulka) |
| MSCI Europe | P/E 14,4× → 16,0× (MS cíl) | log 2026-11 · MS 15. 11. |

Násobky Prady a Burberry jsem v tomto běhu neověřil. **Čtení [Názor]:** LVMH se obchoduje s výraznou slevou k Hermès a Richemontu (tam roste šperk a nejvyšší segment) a zhruba na úrovni Moncleru. Prémie nad MSCI Europe (16,9× vs. ~14–16×) je historicky nejmenší. Trh LVMH řadí k „aspiračnímu“ luxusu (Kering, Moncler), ne k „absolutnímu“ (Hermès, Cartier). Částečně oprávněně kvůli LV, ale W&J (Tiffany, Bvlgari) a Loro Piana patří spíš do druhé skupiny.

**Metoda (cíl k 12/2028 = P/E × EPS 2029E, kontrola DCF):** [Odhad, Python]
- **Výchozí bod 2026E:** tržby 79,8 mld., PRO 21,2 %, EPS 21,7 EUR (≈ konsenzus).
- **Tržby 2027–2029:** organický růst + FX + perimetr (2027 −1 % za doznívající prodej DFS).
- **Marže PRO, daň, menšiny:** finanční a ostatní náklady 0,8 mld. ročně, menšiny 5,5 % čistého zisku, odkupy 1,5 / 2,5 / 3,0 mld. ročně.
- **Cílové P/E:** bear 14× (minima cyklů, Berenbergovo riziko návratu k násobkům před 2017), base 18× (odpovídá DCF při WACC 8,5 %), bull 23× (blízko průměru 2017–2023 v prostředí nižších sazeb, odhad bez ověřené řady).
- **Dividendy:** dvě roční dividendy do konce 2028 (25 / 26 / 28 EUR).

**Tři scénáře** [Odhad, Python]

| Scénář | P | Org. růst 2027 / 28 / 29 | Marže PRO 2027 / 28 / 29 | Daň | EPS 2027E / 28E / 29E | P/E | Cíl 12/2028 | Výnos (s div., 25 m. / p. a.) |
|---|---|---|---|---|---|---|---|---|
| Bear | 30 % | −2 / +1 / +2 % | 19,5 / 19,0 / 19,0 % | 31 % trvale | 18,8 / 18,6 / 19,1 | 14× | **268 EUR** | −26 % / −13,6 % |
| Base | 50 % | +3 / +5 / +5 % | 21,5 / 22,5 / 23,0 % | 29 → 28 % | 23,0 / 26,0 / 28,3 | 18× | **509 EUR** | +35 % / +15,6 % |
| Bull | 20 % | +5 / +8 / +7 % | 22,5 / 24,0 / 24,5 % | 28 → 27 % | 25,2 / 30,1 / 33,4 | 23× | **768 EUR** | +101 % / +40,0 % |

- **Bear:** LV se pod Bertrandem nechytí, čínská klientela dál klesá (domácí značky, nacionalismus), aspirační zákazník se nevrátí, Berenbergův scénář 3–4 % se ukáže jako optimistický. Přirážka zůstane (vítěz voleb ji potřebuje kvůli deficitu 5,4 %), marže sjede k úrovni 2017–2019 (19–21 %), P/E 14×. EPS 2029 ~19 EUR je stejné jako dnes.
- **Base:** F&LG se během 2027 vrátí k nízkému růstu (Dior, P9, nový CEO LV), Čína se stabilizuje ve 2H 2027, FX přestane ubírat. Marže se vrátí k ~23 % (pod 26 % z let 2021–2023). Přirážka se v 2027 sníží o 30 % a pak skončí. EPS 2029 28,3 EUR, pořád pod rekordem 2023 (30,33).
- **Bull:** zotavení jako po 2020: Čína a US bohatí zákazníci zpět, operační páka, marže 24,5 %, P/E 23×.

**Výsledek** [Odhad, Python]
- **Vážená cílová cena 489 EUR → +23 % za 25 měsíců (s dividendami +30 %), ~13,4 % p. a.**
- **Požadovaný výnos 9–11 % p. a. → vážený výnos je nad ním**, ale jen o 2–4 p. b. Hranice Buy (+50 % váženě bez dividend) vychází při ceně **326 EUR**, tedy ~18 % pod dneškem. Laťku 9 / 10 / 11 % splňuje cena pod **431 / 423 / 415 EUR**. Při nákupu za 350 EUR by vážený výnos byl ~20,5 % p. a. (+40 %), za 450 EUR jen ~6,7 % p. a.
- **Citlivost na pravděpodobnosti:** 40/45/15 → 452 EUR (9,4 % p. a.) · 35/50/15 → 464 (10,7 %) · 25/50/25 → 514 (16,1 %) · 20/55/25 → 526 EUR (17,3 %).
- **Citlivost base:** P/E 16 / 17 / 19 / 21× → 453 / 481 / 538 / 594 EUR. Marže −1 / +1 p. b. → 486 / 532 EUR. Bear s P/E 12× / 16× → 230 / 306 EUR.
- **Směrodatná odchylka výnosu** za horizont **~44 %** (−32 % až +94 %). Polovina rozptylu BABA.
- **Kontrola proti konsenzu:** můj base EPS 2027E 23,0 EUR ≈ konsenzus ~23,5 (P/E 16,9×). Průměrný cíl 483 EUR (12M) odpovídá zhruba mému base posunutému o rok dopředu.

**DCF (FCFF = PRO × (1 − daň) × 0,9; base trajektorie 2027–2035, g = 3 %)** [Odhad, Python]
- WACC 7,5 / 8,5 / 9,5 % → **568 / 457 / 380 EUR** na akcii dnes. Terminální hodnota tvoří 59–69 %. Posunuto ke 12/2028 (minus dividendy) 633 / 514 / 432 EUR. Base cíl 509 EUR (18×) tedy odpovídá DCF při WACC ~8,5 %.
- Bear trajektorie (marže 19 %, daň 31 %, g 2,5 %) dává při WACC 8,5 % **276 EUR**, v souladu s bear cílem.

**Reverse DCF (dnešní EV ~212 mld., WACC 8,5 %, g 3 %, daň 28 %)** [Odhad, Python]
- Při marži PRO 19 / 21 / 23 % cena implikuje růst tržeb **+5,0 / +3,6 / +2,3 % ročně** po 9 let. Při nulovém růstu by bylo potřeba marže 27,2 %, při 3 % růstu 21,9 %.
- Při WACC 7,5 % stačí růst 0,9 % (marže 21 %), při 9,5 % je potřeba 6,0 %. **Výsledek je velmi citlivý na diskontní sazbu.**
- Pro srovnání: tržby 2017–2025 rostly o 8,3 % ročně (vč. Tiffany), marže PRO byla 22 % v 2025 a provozní marže 26,2 % v 2023 (Quartr).
- **Závěr:** cena předpokládá zhruba Berenbergův svět (3–4 % růst, marže kolem dnešní úrovně). Neoceňuje kolaps, ale ani návrat k historii. Tohle je jádro (mírné) variant perception: stačí, aby se LVMH vrátila k ~5 % růstu a 23 % marži, a akcie je o ~25–35 % levná. Když zůstane u 2–3 % a 21 %, je férově oceněná.

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 4. 12. 2026 | Berenberg | Hold, 420 → **350 EUR** ⬇️ | Q4 org. −2 p. b. proti předchozímu odhadu, nižší marže. Hlavní obava jsou daně: 50% šance, že „windfall“ přirážka zůstane trvale. Buybacky ~3 mld. ročně pomáhají EPS, daně ale nevyrovnají ([Finimize](https://finimize.com/content/berenberg-cut-lvmh-targets-as-luxury-headwinds-pile-up), [Börse Global](https://www.boerse-global.de/lvmh-aktie-berenberg-traut-ihr-nur-noch-350-euro-zu/848454)) |
| 4. 12. 2026 | GS (Europe Weekly Kickstart) | Consumer P&S Neutral | Sektor LVMH YTD ~−7 %, druhý nejhorší po Autos. Reálné výdaje domácností v eurozóně na 20. percentilu (log 2026-12 · GS 4. 12.) |
| 4. 12. 2026 | Konsenzus (Zonebourse) | Accumuler, 491 → **483,47 EUR** ⬇️ | 27 analytiků ([Zonebourse](https://www.zonebourse.com/cours/action/LVMH-4669/)) |
| 4. 12. 2026 | Gavekal (L. Gave) | – | Imploze kryptobohatství může udeřit na horní nohu K-ekonomiky včetně high-end spotřeby. Spíš okrajový kanál (log 2026-12 · Gavekal 4. 12.) |
| 3. 12. 2026 | HSBC | Hold, 440 → **430 EUR** ⬇️ | HSBC snížila odhady provozního zisku luxusu na 2026–27 v průměru o 9 % kvůli křehké Číně a vysokým cenám (dossier, [Börse Global](https://www.boerse-global.de/lvmh-aktie-berenberg-traut-ihr-nur-noch-350-euro-zu/848454)) |
| 3. 12. 2026 | La Repubblica (zpráva) | – | LVMH odstoupila od 15% podílu v Armani kvůli ziskovosti a modelu ([ABC Bourse](https://www.abcbourse.com/marches/lvmh-aurait-renonce-a-se-positionner-sur-le-dossier-armani-en-raison-d-un-manque_707087)) |
| 2. 12. 2026 | RBC / ING | – | RBC upravila odhady (tlak na marže, ale FX zisky; jen titulek, Zonebourse). ING: pro-tržní kandidát Lisnard přidává do francouzských voleb nejistotu (log 2026-12 · ING 2. 12.) |
| 30. 11.–1. 12. 2026 | LVMH / Reuters | – | Damien Bertrand CEO LV od 1. 1. 2027, Beccari zůstává předsedou LV a šéfem Fashion Group. LV podle Reuters tvoří čtvrtinu tržeb a přes polovinu zisku a třetí rok klesá ([BigGo](https://finance.biggo.com/news/31159756-fe01-47bc-aa1b-19fb69d7e1ff), [EuropaWire](https://news.europawire.eu/louis-vuitton-to-welcome-damien-bertrand-as-ceo-as-pietro-beccari-retains-chairmanship/2026/12/01/13/59/06/190753/)) |
| 30. 11. 2026 | MS (Patkar, kredit; Zavolock) | – | CDS 35 bp beze změny, akcie 401 EUR po odrazu z 382 (14. percentil). Luxus v pořadí pro rotační býčí trh těsně pod indexem (log 2026-11 · MS 30. 11.) |
| 27.–29. 11. 2026 | nejmenovaný broker | Buy, 495 → **490 EUR** ⬇️ | (dossier, [ad-hoc-news](https://ad-hoc-news.de/boerse/news/unternehmensnachrichten/lvmh-draws-twin-target-cuts-as-analysts-brace-for-a-tough-year-end/70567359)) |
| 27. 11. 2026 | JPM / Jefferies | pozitivní, 500 → **455** ⬇️ / 415 → **380 EUR** ⬇️ | příprava na slabý konec roku (dossier, [Börse Express](https://www.boerse-express.com/news/articles/lvmh-aktie-jpmorgan-stutzt-das-kursziel-auf-455-euro-967419)) |
| 29. 11. 2026 | Bloomberg | – | LV mění šéfa pro pevninskou Čínu (DiCicco) kvůli propadu tržeb (dossier) |
| 23. 11. 2026 | MS (Global Credit) | – | akcie 382 EUR −41 % YTD (2. percentil) vs. CDS jen +9 bp YTD (log 2026-11 · MS 23. 11.) |
| 22. 11. 2026 | MS (BluePaper Europe AI) | – | luxus v AI „limited“, pomáhá jen efekt bohatství z AI, riziko disrupce nízké (log 2026-11 · MS 22. 11.) |
| 21. 11. 2026 | MS (Bonnet) | Moncler EW → **UW** ⬇️ (peer) | asijské klastry ~66 % tržeb, Čína ani Korea bez zlepšení (log 2026-11 · MS (sales) 21. 11.) |
| 15. 11. 2026 | MS (Year-Ahead) | **LVMH EW**, EU luxus klíčový **UW** | ~22 % tržeb LVMH od čínských spotřebitelů (log 2026-11 · MS 15. 11.) |
| 13. 11. 2026 | GS (Europe Strategy 2027) | Consumer P&S ↑ **Neutral** ⬆️ | (log 2026-11 · GS 13. 11.) |
| 9. 11. 2026 | JPM (Equity Strategy) | Luxury **OW** | luxus +10,1 % za měsíc do 9. 11. (log 2026-11 · JPM 9. 11.) |
| 4. 11. 2026 | GS / MS | – / Richemont OW | GS: revize EPS luxusu od začátku blízkovýchodního konfliktu jen −1,9 %. MS: Richemont mezi kandidáty na pozitivní překvapení (log 2026-11 · GS 4. 11., MS 4. 11.) |
| 23.–26. 10. 2026 | Bloomberg / Bernstein / GS (přes FT) | – | forward P/E LVMH ~16× (dekádové minimum), Hermès ~27×. Bernstein: zotavení LVMH závisí na návratu Číny k růstu. GS: ceny prémiových značek +60 % od 2019 ([36kr](https://eu.36kr.com/en/p/4042601161512065)) |
| 11. 6. 2026 | Berenberg | Hold, 560 → **420 EUR** ⬇️ | návrat sektoru k 6–7 % růstu je „kompromitovaný“, střednědobě jen 3–4 % ([MarketScreener](https://www.marketscreener.com/news/pessimistic-on-luxury-berenberg-slashes-price-targets-for-lvmh-hermes-and-kering-ce7f5cdbd080f520)) |

**2. Sektor a témata (#luxury-demand, #china, #us-consumer / #eu-consumer, #france-fiscal):**
- **#luxury-demand:** strategové rozdělení. JPM OW (9. 11.), GS Neutral (13. 11.), MS UW (15. 11.), UBP Consumer Discretionary UW (11. 11.), BCA Consumer Discretionary UW (log 2026-11 · BCA 2027 Key Views). JPM 2027 Year Ahead: Consumer Discretionary N v Evropě, UW v US a Číně (log 2026-12 · JPM 2. 12.). HSBC −9 % na odhadech provozního zisku sektoru 2026–27 (web 3. 12.).
- **#china:** CEWC bez velkého stimulu, cíl HDP ~4,5 % (log 2026-12 · GS 4. 12., MS 4. 12.). BCA: pivot až koncem 2027 nebo začátkem 2028, negativní efekt bohatství z bydlení (log 2026-12 · BCA 2. 12.). Gavekal Batson: riziko hlubšího poklesu investic v 2027 (log 2026-12 · Gavekal 4. 12.). Proti tomu Gavekal C. Gave: bankovní index naznačuje začátek úvěrového cyklu, pozitivní pro spotřebu (log 2026-12 · Gavekal 2. 12.) a GS Consumer Services OW (log 2026-11 · GS 16. 11.). Macao GGR v listopadu −11 % (log 2026-12 · Hawkeye 1. 12.).
- **#us-consumer:** MS: efekt bohatství přidal ~0,6 p. b. z 2,6% růstu spotřeby. Při trvalém poklesu S&P o 20 %+ hrozí recese a luxus je přímý kanál (log 2026-11 · MS 30. 11., 24. 11.). Konkrétně u US clo na EU zůstává strop 15 % (Section 301, finále do 11. 3. 2027; themes #us-politics, log 2026-11 · Gavekal 27. 11.).
- **#eu-consumer:** reálné výdaje eurozóny na 20. percentilu (GS 4. 12.). Gavekal Gemehl čeká v 2027 cyklické oživení eurozóny (log 2026-12 · Gavekal 3. 12.).
- **#france-fiscal:** volby 18. 4. / 2. 5. 2027. SG: prezident RN 66 % (log 2026-11 · SG 10. 11.), ING: Lisnard přidává nejistotu (2. 12.). BCA čeká spread OAT–Bund až 300 bp (log 2026-12 · BCA 4. 12.), GS 100 bp do konce 2027 (log 2026-12 · GS 4. 12.), MS Zavolock vidí vrchol v říjnu a francouzské tituly s 18% diskontem (log 2026-11 · MS 27. 11.). PLF 2027 snižuje přirážku o ~30 % (sazba nad 3 mld. EUR obratu ve Francii 41,2 → 31,4 % z daně) ([TradingSat](https://www.tradingsat.com/actualites/marches-financiers/ils-reclamaient-sa-suppression-la-surtaxe-sur-les-grands-groupes-dont-ceux-du-cac-40-sera-reduite-de-30-dans-le-budget-2027-1170981.html)), Národní shromáždění ale rozpočet odmítlo a čeká se 49.3 (log 2026-12 · Alpine 30. 11.).
- **FX:** MS EUR/USD 1,08 ve 4Q27, EUR jako funding měna před volbami (log 2026-11 · MS 15. 11.). Proti tomu GS 1,15 a ING 1,18 (house-views). Slabší euro by LVMH pomohlo, protože ~75 % tržeb je mimo eurozónu (odhad z geografie).

**3. Konsenzus vs. rozpory a co z toho plyne:**
- **Rozpor 1 – strategové JPM (OW) vs. MS (UW) vs. GS (N):** JPM sází na odraz cyklu, MS na asijskou slabost (Moncler UW). Můj base (zotavení od 2H 2027) stojí mezi nimi. **Potvrzuje**, že výsledek je binární podle Číny. Proto bear 30 %, ne 20 %.
- **Rozpor 2 – Berenberg (strukturálně 3–4 %) vs. single-stock konsenzus (Accumuler, 483 EUR):** Berenberg je de facto můj bear až base mínus. Reverse DCF ukazuje, že dnešní cena Berenbergův svět už obsahuje. **Nový argument:** i Berenbergovo 350 EUR je jen 12 % pod cenou. Medvědi tedy nemají v ceně o moc víc než trh.
- **Rozpor 3 – Čína:** GS a C. Gave (zlepšení v 2027) vs. BCA, SG a Batson (pivot až 2028). Klíčová proměnná mezi base a bear. Pro LVMH je navíc potřeba, aby se Číňané vrátili k **západním** značkám, což žádný z domů neřeší.
- **Rozpor 4 – francouzské daně:** Berenberg 50 % trvalá přirážka vs. PLF 2027 (−30 %) a SG (RN fiskálně zvládnutelné). Bear počítá s trvalou daní 31 %, base s 28 % od 2028. Rozdíl ~1,2 EUR EPS 2029, tedy ~22 EUR na ceně při 18×.
- **Kredit vs. akcie (MS):** kredit stres nevidí. **Potvrzuje**, že jde o poptávku a ocenění, ne o solventnost.
- **Sell-side vs. já:** průměrný cíl 483 EUR (12M) ≈ můj vážený cíl 489 EUR (25M). Jsem tedy o něco opatrnější než konsenzus, protože explicitně modeluju bear −32 %, kde je jen Berenberg (350) a Jefferies (380).

**4. Z grafů:**
- MS 30. 11. (Exh. 38): pořadí sektorů pro rotační býčí trh, luxus ~50 % vs. MSCI Europe ~52 % (těsně pod indexem) (log 2026-11 · MS 30. 11.).
- MS 22. 11. (Exh. 35): riziko agentické disrupce, luxus 2 (nízké) vs. package holidays 3 (log 2026-11 · MS 22. 11.).
- GS 4. 12. (Exh. 17): Consumer P&S YTD ~−7 %, druhý nejhorší sektor (log 2026-12 · GS 4. 12.).
- SG MAP 20. 11. (s. 19): luxus má s US polovodiči mírně kladnou korelaci (~+0,1), tedy slabou vazbu na AI cyklus (log 2026-11 · SG 20. 11.).
- MS Credit 23. a 30. 11. (s. 42–44): LVMH ve screenu „nejdražší CDS vůči akciím“ s Keringem (−41 % YTD) (log 2026-11 · MS 23. a 30. 11.).

## Krok 10 – base rate check

- **Vlastní historie LVMH:** EPS 2019 14,23 → 2020 9,32 (−35 %) → 2021 23,89 → 2023 30,33 EUR. Provozní marže 17,9 % (2020) → 26,7 % (2021). Po cyklickém dnu se zisk vrátil nad předchozí vrchol do dvou let ([Quartr financials](https://web.quartr.com/m/documents/2582374)). [Fakt] Dnešní pokles je ale pomalejší a delší (EPS −28 % za dva roky) a nemá jasný spouštěč obratu jako znovuotevření po covidu. [Názor]
- **Čínský protikorupční útlum 2013–2016:** luxus tehdy prošel několika lety slabého růstu a pak se vrátil s čínskou střední třídou v letech 2017–2019. Obecně známé, přesná čísla jsem v tomto běhu neověřoval. [Názor] Plyne z toho, že čínské útlumy luxusu trvají 2–4 roky, nikoli jeden kvartál. Proto zotavení až ve 2H 2027 v base.
- **Značky, které se nevrátily:** Gucci (Kering) prochází roky poklesu s výměnami kreativního vedení, Kering v 2026 zavírá přes 100 obchodů netto ([36kr](https://eu.36kr.com/en/p/4042601161512065)). Burberry dlouhodobě nedokázal přejít do vyššího segmentu. [Fakt/Názor] Base rate „velká značka s padajícími tržbami tři roky po sobě se do dvou let vrátí k růstu“ odhaduji pod 50 %. U LV je to hlavní riziko. U skupiny LVMH je diverzifikace (W&J, Sephora, Dior) polštář, který Kering neměl.
- **Výměna CEO u velké značky:** nový CEO obvykle potřebuje 12–24 měsíců, než se změna projeví v číslech (Dior pod Andersonem: první kolekce 2025, růst až v H1 2026). [Názor] Bertrand přichází zevnitř (Loro Piana, zástupce v LV od 6/2025), což zkracuje náběh.
- **Nákup kvalitních evropských titulů na dekádovém minimu P/E:** historicky spíš úspěšný, pokud se nezlomil moat (Nestlé, Diageo jsou protipříklady, kdy levné zůstalo levné). [Názor]
- **Závěr:** cyklický base rate (zisk se vrátí) je vysoký, strukturální (vrátí se LV a Čína k západním značkám) střední. Proto 30/50/20, ne posun k bull. [Názor]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Louis Vuitton se nechytí:** čtvrtina tržeb a přes polovinu zisku, třetí rok poklesu, nový CEO od 1. 1. 2027. Pokud LV klesá i v 2027, marže F&LG sjede pod 32 % a marže skupiny pod 20 %. [Fakt/Názor]
2. **Strukturální ztráta čínského zákazníka:** domácí značky (Laopu Gold, lokální kabelky), nacionalismus (spor s Molly Tea), slabá spotřeba bez stimulu do 2028 (BCA). Čínská klientela ~22 % tržeb. [Fakt/Názor]
3. **Francie:** trvalá daňová přirážka (Berenberg 50 %), radikální program po volbách (LFI), fiskální krize a spread OAT–Bund k 300 bp (BCA). Každý 1 p. b. efektivní daně ≈ −1,4 % EPS. [Fakt/Odhad]
4. **US bohatý spotřebitel:** hlubší AI výprodej nebo imploze krypta otočí efekt bohatství. US je 25 % tržeb a jediný region s rostoucím F&LG. [Názor]
5. **Cla a FX:** Section 301 (strop 15 % pro EU, finále do 11. 3. 2027), cla na cognac v Číně. Silnější EUR (ING 1,18) by FX tailwind zrušil. [Fakt]
6. **Cenová únava a ztráta vzácnosti:** GS +60 % cen od 2019. Pokud LV musí ceny zmrazit nebo slevit, hrubá marže klesne. [Fakt/Názor]
7. **Nástupnictví a governance:** 77letý CEO bez nástupce, 65,55 % hlasů rodiny. [Fakt]
8. **Kapitálová alokace:** riziko drahé akvizice ve dnu cyklu (zatím opak: Armani odmítnuto). [Názor]

**Nejsilnější protiargument:** LVMH 2010–2023 rostla díky jednorázovému vlnobití: zbohatnutí čínské střední třídy, levné peníze a po covidu „revenge spending“ a zdražování o 60 %. Všechny tři motory jsou pryč. Čínská střední třída si buduje vlastní značky, peníze jsou drahé a cenová síla narazila. To, čemu říkám „cyklické dno“, může být nový normál, a P/E 17× pak není levné, ale férové pro firmu s růstem 3 % a klesající vlajkovou lodí. **Moje odpověď:** souhlasím, že to je reálné. Proto bear 30 % s cílem −32 % a reverse DCF, který ukazuje, že dnešní cena tenhle svět víceméně obsahuje. Nad laťkou je vážený výnos jen díky base, kde se marže vrátí k 23 % (pořád pod 26 % z let 2021–2023) a růst k 5 %. Asymetrie je mírně příznivá (−32 % vs. +28 % base a +94 % bull), ne drtivá. Proto držet a přikupovat jen levněji nebo po potvrzení. [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: střední.** Rozptyl −32 % až +94 % (směrodatná odchylka ~44 %) je mnohem užší než u BABA, firma je kvalitní a rozvaha nepotopitelná. Edge je ale jen mírná a interpretační (reverse DCF ukazuje, že cena obsahuje pomalé zotavení), vážený výnos ~13 % p. a. převyšuje laťku 9–11 % jen o 2–4 p. b. a při pesimističtějších vahách 40/45/15 spadne na laťku. [Názor]
- **Tomáš:** rámcová velikost **3–5 %**. Současná váha **3,5 %** (`tools/portfolio.py`, 4. 12.), tedy **v rámci, ve spodní polovině**.
    - Bear ubere při dnešní váze ~1,1 p. b. z celého portfolia, base přidá ~1,0 p. b., bull ~3,3 p. b. Při 5 % by bear ubral ~1,6 p. b. a bull přidal ~4,7 p. b. [Výpočet, Python]
    - MC je v portfoliu jediná expozice na luxus a francouzské riziko, přes čínského spotřebitele se částečně kryje s BABA (4,5 %). Dva tituly citlivé na čínskou spotřebu tak tvoří dohromady ~8 % portfolia. Přikupování MC tuto koncentraci zvyšuje. [Názor]
    - **Doporučení:** držet. ⚡ **Ke zvážení přikoupit k ~5 %** (zhruba +40 % pozice), ale jen když nastane jedno z: (a) cena **≤ ~330 EUR** při nezměněných fundamentech (vážený výnos pak +48–50 %, ~22 % p. a., tedy Buy), (b) 🟢 spouštěče z kroku 13 (FY 2026 a Q1 2027 potvrdí obrat F&LG a marži ≥ 21 %) při ceně do ~430 EUR. Váhy se pak posunou na 25/50/25 a vážený výnos bude ~16 % p. a. Nad 5 % nejít kvůli koncentraci na čínskou spotřebu (s BABA). [Názor]
    - **Redukovat k ~2 %** při 🔴: F&LG záporně i v Q1 2027, marže FY 2026 pod 20,5 %, trvalá přirážka nebo nová daň po volbách, Asie bez Japonska horší než −5 % v Q4 a Q1. Pozice je −35,6 %. Ztráta může jít daňově započíst proti ziskům ve stejném roce, to je ale otázka na daňového poradce, ne důvod k prodeji. [Názor]
- **Michal (konzervativní, ~63 % ETF):** LVMH nedrží a **teď ji nedoporučuji přidávat**. Luxus má nepřímo v SPDR MSCI ACWI (SPYY). Z jednotlivých akcií by LVMH do konzervativního profilu pasovala líp než BABA (rozvaha, dividenda 3,3 %). Má smysl ji zvážit až po 🟢 spouštěčích, v rámci **0–2 %**. [Názor]
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Potvrdí | Vyvrátí |
|---|---|---|---|
| prosinec 2026 | Francouzský rozpočet 2027 (49.3), S&P výhled negativní | přijat s přirážkou −30 % | pád vlády, vyšší přirážka |
| **30. 12. 2026** | Hlasování akcionářů Dioru o fúzi Agache (nabídka minoritám v 1Q27) | schváleno bez komplikací | spor minorit (ProfitlichSchmidlin) |
| **1. 1. 2027** | **Damien Bertrand CEO Louis Vuitton**, nový šéf LV Čína | rychlé kroky (produkt, ceny, retail) | další odchody z vedení |
| 10.–11. 1. 2027 | Konec příměří US–Čína (nepřímo čínský spotřebitel) | prodloužení | eskalace, odveta |
| 14. 1. 2027 | Richemont Q3 FY27 (read-across na šperky a Čínu) | další dvouciferný růst | zpomalení v Asii |
| **25. 1. 2027** | **[Výsledky FY 2026](https://web.quartr.com/m/events/767521)** + slyšení k Section 301 | F&LG Q4 org. **≥ −2 %**, Asie bez Japonska **≥ −3 %**, marže PRO FY **≥ 21 %**, F&LG marže H2 ≥ 33 %, buyback 2027 ≥ 2 mld., FX 2027 kladně | F&LG **≤ −5 %**, Asie **< −5 %**, marže **< 20,5 %**, škrt dividendy |
| 11. 3. 2027 | Finální cla Section 301 | EU zůstává na stropu 15 % | vyšší cla, odveta EU |
| ~13. 4. 2027 [Odhad] | Tržby Q1 2027 | skupina org. **≥ +2 %**, F&LG **≥ 0 %**, čínská klientela lepší než −10 % | F&LG záporně potřetí v řadě |
| **18. 4. / 2. 5. 2027** | **Francouzské prezidentské volby** | výsledek s fiskálním pravidlem, přirážka končí, spread OAT pod 120 bp | vítězství radikálního programu (LFI), nové daně firmám a bohatým, spread nad 200 bp |
| ~23. 4. 2027 [Odhad] | AGM (nástupnictví, buyback) | jasnější plán nástupnictví | |
| ~27. 7. 2027 [Odhad] | H1 2027 | marže PRO ≥ 22 %, F&LG zpět v růstu | marže < 21 %, LV dál klesá |
| 2H 2027 | Čínská spotřeba (GS čeká zlepšení) | stabilizace čínské klientely | další propad, přesun k domácím značkám |
| ~1/2028 [Odhad] | FY 2027 | EPS ≥ 23 EUR, marže ≥ 21,5 % | EPS < 20 EUR |
| 12/2028 | Konec horizontu | EPS 2028 ≥ 25 EUR, F&LG org. +4 % a víc | EPS < 20 EUR, marže < 20 % |

**Co by signál zvrátilo:** 🟢 / přikoupit: FY 2026 a Q1 2027 potvrdí obrat F&LG (Q4 ≥ −2 %, Q1 ≥ 0 %) a marži ≥ 21 %, k tomu volby bez radikálního daňového výsledku. Pak posunu váhy na 25/50/25 (~16 % p. a.) a pozice může jít k 5 %. Druhá cesta je cena ≤ ~330 EUR. 🔴 Teze oslabena: F&LG záporně i v Q1 2027, marže FY 2026 pod 20,5 %, čínská klientela dál dvouciferně dolů, trvalá nebo vyšší daň. **Definitivně by tezi rozbilo**, kdyby LV klesal i v H1 2027 pod novým CEO a marže skupiny šla pod 19 %. Pak bear přestává být chvostem a stává se základem. [Názor]

**KPI pro Tracker:** organický růst skupiny a F&LG (kvartálně) · Louis Vuitton (odhady Visible Alpha, komentáře vedení) · čínská klientela a Asie bez Japonska · US a Japonsko · marže PRO skupiny a F&LG (pololetně) · W&J a Sephora · FX dopad · efektivní daňová sazba a přirážka · odkupy a čistý dluh · cíle analytiků a konsenzus · read-across z Hermès, Richemont, Kering, Moncler · francouzské volby a spread OAT–Bund.

## Krok 14 – zdroje

- **Quartr – firma a eventy:** [LVMH (4196)](https://web.quartr.com/m/companies/4196) · [Q3 2026 event + summary](https://web.quartr.com/m/events/716218) · [H1 2026 event](https://web.quartr.com/m/events/648785) · [FY 2025 event](https://web.quartr.com/m/events/398254) · [FY 2026 (25. 1. 2027)](https://web.quartr.com/m/events/767521)
- **Quartr – H1 2026 release:** [dokument](https://web.quartr.com/m/documents/3669418) ([titulní strana](https://web.quartr.com/m/sources/s73047999276), [highlights a segmenty](https://web.quartr.com/m/sources/s68727778235), [komentáře divizí](https://web.quartr.com/m/sources/s72516137149), [W&J, SR, výhled](https://web.quartr.com/m/sources/s62251180737), [kvartální tržby](https://web.quartr.com/m/sources/s66074134280), [výsledovka](https://web.quartr.com/m/sources/s58102789118), [rozvaha](https://web.quartr.com/m/sources/s59592930589)) · [interim report](https://web.quartr.com/m/documents/3669417)
- **Quartr – Q3 2026:** [release](https://web.quartr.com/m/documents/3898506) · [9M tržby](https://web.quartr.com/m/sources/s44152302440) · [Q3 tržby](https://web.quartr.com/m/sources/s73414030041) · [regiony](https://web.quartr.com/m/sources/s56194144109) · [geografický mix](https://web.quartr.com/m/sources/s67073322081) · [F&LG](https://web.quartr.com/m/sources/s60383204107) · [segmenty org.](https://web.quartr.com/m/sources/s73715763506) · [W&J](https://web.quartr.com/m/sources/s69509995012) · [buybacky](https://web.quartr.com/m/sources/s245750126493237202350) · [DFS](https://web.quartr.com/m/sources/s256274378391669040674) · [FX](https://web.quartr.com/m/sources/s286322109892431231948) · call: [FX 2027](https://web.quartr.com/m/sources/s239908158100091090589), [úspory a marže](https://web.quartr.com/m/sources/s59064503931487244855323), [čínská klientela](https://web.quartr.com/m/sources/s79843932062420923559446), [exit rate](https://web.quartr.com/m/sources/s65026014873116483608265), [LV produkty](https://web.quartr.com/m/sources/s249653399144456921474), [účastníci](https://web.quartr.com/m/sources/s73374981659350296894181)
- **Quartr – FY 2025 a historie:** [FY25 release](https://web.quartr.com/m/documents/2675793) ([highlights](https://web.quartr.com/m/sources/s77818861205), [daně a zaměstnanci](https://web.quartr.com/m/sources/s83026458119)) · financials [2017](https://web.quartr.com/m/documents/2583162), [2018](https://web.quartr.com/m/documents/2583141), [2019](https://web.quartr.com/m/documents/2583136), [2020](https://web.quartr.com/m/documents/2582417), [2021](https://web.quartr.com/m/documents/2582374), [2022](https://web.quartr.com/m/documents/2582369), [2023](https://web.quartr.com/m/documents/2582347), [2024](https://web.quartr.com/m/documents/2583389), [2025](https://web.quartr.com/m/documents/2675797) · dividenda a další odkazy převzaté z dossieru ([dividenda](https://web.quartr.com/m/sources/s323498095457478404244), [záloha 5,50](https://web.quartr.com/m/sources/s333713042019381349055), [vlastní distribuce](https://web.quartr.com/m/sources/s296957362737464008543))
- **Research log a repo:** log 2026-11 · JPM 9. 11.; GS 4., 13. a 16. 11.; MS 4., 15., 21., 22., 23., 24., 27. a 30. 11.; SG 10., 16. a 20. 11.; BCA 11. 11. a 2027 Key Views; UBP 11. 11.; Gavekal 10., 18., 26. a 27. 11.; Alpine 15. 11. · log 2026-12 · GS 4. 12. (Europe Weekly Kickstart, Rates); MS 4. 12. (Global Reflections, G10 FX); BCA 2. a 4. 12.; Gavekal 2., 3. a 4. 12.; ING 2. 12.; JPM 2. 12.; Alpine 30. 11.; Hawkeye 1. 12. · `research/house-views.md` · `research/themes.md` (#luxury-demand, #china, #us-consumer / #eu-consumer, #france-fiscal, #us-politics) · `companies/MC/dossier.md` · `companies/BABA/deep-dive-v1.md` (formát) · `state/calendar.md` · `state/prices.json` · `tools/portfolio.py` (4. 12.)
- **Web – cena a analytici:** [Zonebourse – LVMH](https://www.zonebourse.com/cours/action/LVMH-4669/) · [ideal-investisseur 4. 12.](https://www.ideal-investisseur.fr/en/stock-news/lvmh-shares-fall-nearly-36-over-one-year-as-louis-vuitton-changes-its-chief-executive/31064.html) · [Börse Global 4. 12. (Berenberg)](https://www.boerse-global.de/lvmh-aktie-berenberg-traut-ihr-nur-noch-350-euro-zu/848454) · [Finimize 4. 12. (Berenberg)](https://finimize.com/content/berenberg-cut-lvmh-targets-as-luxury-headwinds-pile-up) · [MarketScreener 11. 6. (Berenberg)](https://www.marketscreener.com/news/pessimistic-on-luxury-berenberg-slashes-price-targets-for-lvmh-hermes-and-kering-ce7f5cdbd080f520) · [36kr/FT 26. 10.](https://eu.36kr.com/en/p/4042601161512065) · [Wisevoter 1. 12.](https://wisevoter.com/world/2026/12/01/european-luxury-stocks-lose-300-billion-euros) · dossier ([Börse Express](https://www.boerse-express.com/news/articles/lvmh-aktie-jpmorgan-stutzt-das-kursziel-auf-455-euro-967419), [ad-hoc-news](https://ad-hoc-news.de/boerse/news/unternehmensnachrichten/lvmh-draws-twin-target-cuts-as-analysts-brace-for-a-tough-year-end/70567359), [ABC Bourse](https://abcbourse.com/cotation/MCp))
- **Web – peers:** [Zonebourse – Hermès](https://www.zonebourse.com/cours/action/HERMES-INTERNATIONAL-4657/valorisation/) · [MarketScreener – Richemont](https://www.marketscreener.com/quote/stock/COMPAGNIE-FINANCIERE-RICH-9365341/valuation/) · [MarketScreener – Kering](https://uk.marketscreener.com/quote/stock/KERING-4683/valuation/) · [MarketScreener – Moncler](https://www.marketscreener.com/quote/stock/MONCLER-39435421/valuation/) · [companiesmarketcap](https://companiesmarketcap.com/luxury-goods/largest-luxury-goods-companies-by-market-cap/)
- **Web – firma, vedení, governance, daně:** [BigGo/Reuters 30. 11. (CEO LV)](https://finance.biggo.com/news/31159756-fe01-47bc-aa1b-19fb69d7e1ff) · [EuropaWire 1. 12.](https://news.europawire.eu/louis-vuitton-to-welcome-damien-bertrand-as-ceo-as-pietro-beccari-retains-chairmanship/2026/12/01/13/59/06/190753/) · [ABC Bourse 3. 12. (Armani)](https://www.abcbourse.com/marches/lvmh-aurait-renonce-a-se-positionner-sur-le-dossier-armani-en-raison-d-un-manque_707087) · [Business Standard 24. 9. (Agache)](https://www.business-standard.com/world-news/arnault-tightens-control-on-lvmh-with-simpler-holding-structure-126092401515_1.html) · [La Libre 23. 4. (AGM, nástupnictví)](https://www.lalibre.be/economie/entreprises-startup/2026/04/23/succession-de-bernard-arnault-on-reparlera-de-tout-ca-dans-7-8-ans-lance-le-pdg-de-lvmh-devant-les-actionnaires-YFDMTCD4LVEZXAGX3JPYQKCJ44/) · [Journal du Net (Agache do 95 let, titulek)](https://www.journaldunet.com/business/1559173-bernard-arnault-pourra-rester-gerant-d-agache-jusqu-a-95-ans/) · [Yahoo (nástupnictví, titulek)](https://finance.yahoo.com/news/lvmh-investors-seek-clarity-arnault-150557057.html) · [TradingSat (přirážka PLF 2027)](https://www.tradingsat.com/actualites/marches-financiers/ils-reclamaient-sa-suppression-la-surtaxe-sur-les-grands-groupes-dont-ceux-du-cac-40-sera-reduite-de-30-dans-le-budget-2027-1170981.html) · [Euronext](https://live.euronext.com/fr/product/equities/fr0000121014-xpar)
- **Výpočty:** `companies/MC/valuation-v1.py` (snapshot, model 2026E, scénáře, citlivosti, DCF, reverse DCF, dopad na portfolio) · váhy `tools/portfolio.py`
- **Nedostupné v tomto běhu:** MarketScreener – valuace LVMH a Zonebourse – valuace Kering (žádost o přístup nebyla potvrzena), modaes.com, Morningstar a Affärsvärlden (stránky neprošly). Neověřil jsem RSI 14, průměrný denní objem, auditora, insider transakce, splatnosti dluhu, násobky Prady a Burberry, historickou řadu forward P/E LVMH (bull 23× je odhad) ani přesné datum Q1 2027 a AGM.
- **Rozpory v datech:** ideal-investisseur uvádí v textu vnitrodenní 398,85 EUR, v hlavičce close 396,65 (shodně se Zonebourse). Quartr „net income“ je před menšinami (2025 11 222 vs. 10 878 skupina). Quartr FCF 2019 (12,8 mld.) je nesrovnatelný se zbytkem řady. Kering a Richemont mají násobky z různých dnů (Kering 12. 10.).

## Krok 15 – uložení

- `companies/MC/deep-dive-v1.md` (tento soubor), `companies/MC/valuation-v1.py`
- Dossier aktualizován (signál, teze, scénáře, Potvrdí/Vyvrátí, KPI, katalyzátory, Snapshot, broker views, Deník změn). Claude Doc, `universe.yaml` (`last_deep_dive`) a `state.json` (odebrání z `deep_dive_queue`) řeší hlavní běh.

[Analýza uložena: companies/MC/deep-dive-v1.md]
