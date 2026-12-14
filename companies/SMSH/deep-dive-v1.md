# Deep dive: Smart Shooter (SMSH) – v1 – 14. 12. 2026

_Claude Doc: https://claude.ai/artifact/8i4tQQ21eNmbM2YoirSpTu_

## Verdikt

- **Signál:** 🟢 **Teze posílena: držet.** Platí od Q3. Při 17,67 ILS ale bez akčního signálu. ⚡ přikoupit ke zvážení pod ~16 ILS (hranice Buy, ~20 % p. a.), a to až po redukci TKA kvůli limitu obrany. [Názor]
- **Teze v jedné větě:** Trh čte SMSH jako nepravidelnou mikro-firmu s klesajícím backlogem a IDIQ „jen na papíře“. Q3 ale ukázala provozní páku (break-even ~36 mil. USD tržeb, Q3 čistá marže 35 %). Cena ~24× upraveného zisku FY 2026E s hotovostí 31 % market capu přitom potřebuje jen ~23 % stropu IDIQ, aby base vyšel. [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 12/2028, ILS při USD/ILS 3,32):** bear **9,51 ILS** (−46 %, 30 %) · base **22,28 ILS** (+26 %, 45 %) · bull **43,31 ILS** (+145 %, 25 %). **Vážený cíl 23,70 ILS = +34 % za 2 roky, ~15,8 % p. a.** [Odhad, Python]
- **Požadovaný výnos 15–20 % p. a.** Vážený výnos je na spodní hranici. Laťku 15 / 18 / 20 % splňuje cena pod ~17,9 / 17,0 / 16,5 ILS. Hranice Buy (+50 % váženě) je ~15,8 ILS. [Odhad, Python]
- **Velikost pozice:** Tomáš **2,2 %** (11. 12., při 16,37 ILS), po dnešním +7,9 % ~2,4 %. Rámec **1,5–3 %** kvůli velmi širokému rozptylu scénářů a likviditě. Obrana celkem 27 % > limit 25 %. Michal SMSH nedrží. [Odhad, `tools/portfolio.py`]
- **Co rozhodne:** výsledky Q4 a FY 2026 (~březen 2027): výhled 52–54 mil. USD a hlavně nové zakázky po slabém Q3. Dál první zveřejněné task ordery z IDIQ a další země NATO.

_Verze v1. Cena pro výpočty **17,67 ILS** (1 767 ag., TASE 14. 12. 2026 17:23, +7,9 % d/d, zprávu k pohybu jsem nenašel; [TheMarker](https://finance.themarker.com/stock/1237742)). Firma reportuje v USD, akcie je v ILS. Přepočet USD/ILS 3,32 z kurzů ČNB 11. 12. Výpočty v `companies/SMSH/valuation-v1.py`. Mimo Quartr, zdroje jsou MAYA a izraelský tisk. Sell-side pokrytí neexistuje._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Obrana: systémy řízení palby SMASH pro lehké zbraně a dálkové stanice HOPPER, hlavně proti malým dronům (C-UAS) [Fakt] | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/profile/1237742) |
| Země HQ, listing | Jagur, Izrael. TASE od IPO v březnu 2026 (č. 1237742). Dceřiná firma v USA. Založena 2011 bývalými lidmi z Rafaelu [Fakt] | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/profile/1237742), [Techtime](https://techtime.co.il/tag/%D7%A1%D7%9E%D7%90%D7%A8%D7%98-%D7%A9%D7%95%D7%98%D7%A8/) |
| Cena | **17,67 ILS** (14. 12., +7,9 %). Nákupka Tomáše 17,22 ILS [Fakt] | [TheMarker](https://finance.themarker.com/stock/1237742), `portfolio.yaml` |
| 52W low–high | 14,50–27,30 ILS (od IPO, Bizportal). Investing.com uvádí 13,90–28,19 (rozpor) [Fakt] | dossier |
| Market cap / EV | **920 mil. ILS ≈ 277 mil. USD**, EV ≈ **192 mil. USD** [Fakt/Odhad, Python] | [TheMarker](https://finance.themarker.com/stock/1237742) |
| Akcie | 52,07 mil. [Fakt, výpočet z market capu] | tamtéž |
| Tržby | FY 2025: 36,8 mil. USD (+50 %). 9M 2026: ~34,0 mil. (+63 %). Výhled 2026: **52–54 mil.** [Fakt] | dossier, [Sponser](https://www.sponser.co.il/Article.aspx?ArticleId=124141) |
| Marže Q3 2026 | hrubá **59 %**, upr. EBITDA ~5,8 mil. (~33 %), čistá 35 % (6,2 mil.) [Fakt/výpočet] | [Sponser](https://www.sponser.co.il/Article.aspx?ArticleId=124141), dossier (IsraelDefense) |
| Hotovost / dluh | hotovost ~57 mil. USD + vklady ~27,8 mil., **bez bankovního dluhu**. Hotovost = 31 % market capu [Fakt/Odhad] | dossier (IsraelDefense 26. 11.) |
| Násobky (FY 2026E) | EV/tržby 3,6×, EV/upr. EBIT ~17×, P/E na upravený zisk ~24× [Odhad, Python] | Python |
| CEO | Michal Mor (zakladatelka, CEO a předsedkyně), CTO Avšalom Ehrlich, CFO Bruno Keren [Fakt] | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/profile/1237742), dossier |
| IR | [smart-shooter.com/press](https://www.smart-shooter.com/press/), [MAYA](https://maya.tase.co.il) | – |
| Konsenzus | **žádné sell-side pokrytí** [Fakt] | dossier |
| Likvidita | průměr 90 dní ~3,8 mil. ILS/den (~1,2 mil. USD). **Podprůměrná** [Fakt/Odhad] | dossier (Bizportal) |
| RSI 14 | nedohledán | – |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** Tomáš koupil 28 ks na IBKR za 17,22 ILS. Firma je mimo Quartr, sleduje se ručně. Do fronty deep dive šla podle váhy. [Fakt, `config/portfolio.yaml`]
- **Proč je cena tam, kde je:** Po IPO akcie vyletěla až nad 27 ILS. V srpnu přišel propad marže Q2 (−16 % v den výsledků) a pak skepse k IDIQ. Před Q3 byla akcie za měsíc −32 %. [Fakt, dossier, [Sponser](https://www.sponser.co.il/Article.aspx?ArticleId=124141)] Q3 ji vytáhla o ~25 % na 16,33 ILS. Prosinec je volatilní bez firemních zpráv (7. 12. −9,6 %, 14. 12. +7,9 %). [Fakt, [Globes](https://www.globes.co.il/news/article.aspx?did=1001565121), dossier, [TheMarker](https://finance.themarker.com/stock/1237742)]
- **Trh:** Ochrana pěchoty proti malým dronům je jedno z nejrychleji rostoucích témat obrany. US Army v roce 2026 rozdala 10 C-UAS IDIQ za ~4,15 mld. USD. SMSH dostala nejnižší strop (150 mil.), ale jako jediný dodavatel. [Fakt, [Harush](https://mordechaiharush.substack.com/p/25)] SMASH používají ozbrojené síly USA, Izraele, Velké Británie, Německa a dalších zemí NATO. [Fakt, [ESUT](https://esut.de/2026/10/meldungen/75595/smash-israelische-feuerleitung-drohnen/)]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** SMSH je malá firma s nepravidelnými zakázkami. Backlog po Q3 klesl z 51,6 na ~41,4 mil. USD a nové zakázky v Q3 byly jen 7,7 mil. (book-to-bill ~0,4×). IDIQ za 150 mil. je jen strop, ne backlog. Firma to sama zdůrazňuje a Harush ukazuje, že SMSH dostala nejmenší strop ze všech. [Fakt, dossier, [Harush](https://mordechaiharush.substack.com/p/25), [ICE](https://www.ice.co.il/digital-140/news/article/1131711)] Proto trh dal za Q3 jen +25 % a v prosinci část vrátil. [Fakt, dossier]

**Co si myslím já:** Q3 ukázala, že model má silnou provozní páku. Při tržbách 17,7 mil. za kvartál a hrubé marži 59 % zůstává z každého dolaru nad fixními náklady (~4,6 mil. za kvartál) většina na EBIT. CFO mluví o čisté marži 25–30 % při ~20 mil. za kvartál. [Fakt/Odhad, dossier (Bizportal, IsraelDefense)] Za 192 mil. USD EV trh platí ~17× upravený EBIT FY 2026E, i když firma má 85 mil. USD hotovosti a roste přes 40 %. [Odhad, Python] SMASH se v USA posouvá z testů k výzbroji. Army objednala pokračování (10,7 mil. USD v květnu 2026 po 13,4 mil. v roce 2025) a JIATF-401 si SMSH vybral jako jediného dodavatele. [Fakt, [Army Recognition](https://armyrecognition.com/news/army-news/2026/u-s-army-expands-smash-2000le-fire-control-systems-to-give-soldiers-final-layer-defense-against-drone-threats), [Euro-SD](https://euro-sd.com/2026/09/news/land/54043/smart-shooter-2/)]

**Kde je trh vedle:** Base scénář nepotřebuje velký IDIQ. Při ~50 mil. USD ročních tržeb mimo IDIQ stačí vyčerpat ~34 mil. za 2 roky, tedy ~23 % stropu. Upside je v tom, že se z C-UAS na pušce stane standard pěchoty (bull: tržby 2028 ~105 mil.). Trh to dnes oceňuje skoro nulově. [Odhad/Názor, Python]

**Závěr:** Variant perception existuje a je měřitelná: tempo zakázek v Q4 2026 a 1H 2027. Edge je ale vyvážený vysokým rizikem (malá firma, jediný produkt, závislost na USA a na válečné poptávce). Proto conviction nízká až střední a malá pozice. [Názor]

## Krok 3 – byznys model

**Co firma dělá:** SMASH je zaměřovač a systém řízení palby na běžnou pušku. Počítačové vidění sleduje cíl a výstřel uvolní, až když zbraň míří správně. Voják tak sestřelí i malý dron. Rodina produktů: SMASH 2000L/2000LE (v USA), SMASH 3000/3000 SA (s napojením na senzory a bojový systém), dálková stanice SMASH HOPPER a ve vývoji SMASH Dragon pro drony. [Fakt, [EDR](https://www.edrmagazine.eu/?p=55958), [Shephard](https://www.shephardmedia.com/news/air-warfare/smart-shooter-releases-smash-dragon-for-uas-precis/), dossier]

**Jak vydělává:** prodej systémů, náhradní díly, výcvik a servis. Zakázky jsou vládní a nepravidelné, typicky jednotky až desítky mil. USD s dodáním do 2–4 kvartálů. [Fakt, dossier]

**Zákazníci a mix:**
- **USA:** 64 % tržeb Q3 2026. Army (Transforming in Contact), Marines, Navy, Air Force a JIATF-401. [Fakt, [Sponser](https://www.sponser.co.il/Article.aspx?ArticleId=124141), [Defence Connect](https://www.defenceconnect.com.au/land/18940-smart-shooter-secure-contract-for-smash-rifle-mounted-counter-drone-systems)]
- **Izrael:** IDF (systém „Pagion“), HOPPER za ~6,7 mil. ILS na 2H 2026. [Fakt, [EDR](https://www.edrmagazine.eu/?p=52086), dossier]
- **Evropa a další:** Nizozemsko, Velká Británie, Německo, nově další evropská země NATO (1,1 mil. USD, dodání Q2 2027, opce do konce 2028), Austrálie (LAND 156), Indie. [Fakt, [APDR](https://asiapacificdefencereporter.com/smart-shooter-wins-new-counter-drone-contract-with-nato-government-customer/), [Techtime](https://techtime.co.il/tag/%D7%A1%D7%9E%D7%90%D7%A8%D7%98-%D7%A9%D7%95%D7%98%D7%A8/), [EDR](https://www.edrmagazine.eu/smartshooter-secures-strategic-smash-3000-contract-in-australia)]

**Sektorové metriky (obrana: backlog, book-to-bill):**

| Kvartál | Tržby (mil. USD) | Nové zakázky | Backlog na konci | Hrubá marže |
|---|---|---|---|---|
| Q1 2026 | 6,6 | ~18 (dopočet H1 43 − Q2 25) | ~36 (z 25 na konci 2025) | – |
| Q2 2026 | 9,7 | 25,0 | 51,6 | 49,7 % |
| Q3 2026 | 17,7 | 7,7 | ~41,4 | 59 % |
| Q4 2026E | ~19 (z výhledu) | ? | ? | – |

Zdroj: dossier (Bizportal, Globes, Substack), [House of Finance](https://www.houseofinance.co.il/article/1787639350278), Python. Book-to-bill YTD ~1,5× (nové zakázky 50,7 mil. na tržby 34,0), v Q3 ~0,4×. IDIQ v backlogu není. [Fakt/Odhad]

**Kapacita:** ~600 SMASH 3000 měsíčně na jednu směnu, vytížení ~80 %. Pro bull scénář tedy stačí druhá směna, ne nová továrna. [Fakt/Názor, dossier (Harush)]

**Moat:** Střední. Výhodou je bojově ověřený produkt, výhradní dodavatel u JIATF-401 (vybrán z ~50 nabídek) a postavení „programového“ standardu v US Army. Proti stojí nízká bariéra technologie (počítačové vidění a optika). Do C-UAS vstupují velcí hráči (Elbit, Rafael, US primes) i startupy a dlouhodobě hrozí lasery. [Fakt/Názor, dossier (hon.co.il, Substack)]

## Krok 4 – finance

| Rok | Tržby (mil. USD) | r/r | Hrubá marže | Čistý výsledek | Poznámka |
|---|---|---|---|---|---|
| 2023 | 12,3 | – | ~20 % | −6,3 | před válečným boomem |
| 2024 | ~24,5 | ~+100 % | – | – | dopočet z růstu 2025 |
| 2025 | 36,8 | +50 % | 55 % | +6,0 | první ziskový rok |
| 9M 2026 | ~34,0 | +63 % | 55 % | ~+1,3 (vč. −5,2 jednorázově) | Q3 sám: 17,7 / 59 % / +6,2 |
| 2026E | 52–54 (výhled) | +41–47 % | ~55 % | upr. ~11–12 [Odhad] | Q4E ~19 mil. |

Zdroj: dossier ([Harush](https://mordechaiharush.substack.com/p/25), Substack, Bizportal, IsraelDefense), [Globes](https://www.globes.co.il/news/article.aspx?did=1001565121), [Sponser](https://www.sponser.co.il/Article.aspx?ArticleId=124141), Python. [Fakt/Odhad]

**Kvalita zisku:**
- Reportovaný výsledek kazí **jednorázový závazek vůči izraelskému MO** (~5,2–5,3 mil. USD, účtovaný jako platba akciemi v souvislosti s IPO) a granty k IPO. Firma proto ukazuje i „upravený“ zisk bez plateb akciemi (Q3: 6,5 vs. 6,2 mil.). [Fakt, dossier, [Bizportal](https://www.bizportal.co.il/capitalmarket/news/article/20050217)]
- Q2 upravený zisk 1,9 mil. stál hlavně na úrocích z peněz z IPO a FX, ne na provozu. Provozní zisk byl jen 0,24 mil. Q3 je první čistě provozní kvartál. [Fakt, dossier]
- Hrubá marže skáče podle mixu (inženýrské zakázky, země, HOPPER vs. zaměřovače): 49,7 % v Q2, 59 % v Q3. Za udržitelné beru ~55 %. [Fakt/Názor]
- Fixní náklady rostou rychle (R&D +58 % v Q2, G&A víc než 2×), protože firma je veřejná a staví USA. Q3 opex ~4,6 mil. za kvartál. [Fakt/Odhad, dossier]
- FCF: kvartální cash flow v dostupných zdrojích není. Hotovost od Q1 (81,75 mil.) do Q3 (~84,8 mil.) mírně vzrostla, takže provoz zhruba pokrývá investice. [Odhad, dossier]

**Přechodné vs. strukturální:** Přechodné: jednorázovky k IPO, výkyvy mixu a velké dodávky US Army ve 2H. Strukturální: provozní páka nad break-even ~36 mil. USD a vyšší podíl USA. [Názor]

## Krok 5 – alokace kapitálu

- **IPO (březen 2026):** získáno ~200 mil. ILS (~55–60 mil. USD) na růst, kapacitu a USA. [Fakt, dossier (Globes 2. 3.)]
- **Dividenda, buyback:** žádné. [Fakt]
- **Investice:** hlavně opex (R&D, obchod v USA a Evropě). Capex je malý, kapacita (~600 kusů měsíčně na směnu) stačí na růst druhou směnou. [Fakt/Názor, dossier]
- **M&A a listing:** CEO je otevřená duálnímu listingu na Nasdaqu nebo „strategické transakci“. Prodej firmy většímu hráči je reálná opce. [Fakt/Názor, dossier (Bizportal 26. 8.)]
- **Hodnocení:** Hotovost je velká a zatím nevyužitá. Bez akvizic a dividend roste a dělá ~31 % market capu. Rozumné pro firmu s nepravidelnými zakázkami, z pohledu akcionáře ale líná. [Názor]

## Krok 6 – rozvaha

| Položka (30. 9. 2026) | Hodnota | Zdroj |
|---|---|---|
| Hotovost | ~57 mil. USD | dossier (IsraelDefense 26. 11.) |
| Krátkodobé vklady | ~27,8 mil. USD | tamtéž |
| Bankovní dluh | 0 | tamtéž |
| Hotovost na akcii | ~1,63 USD ≈ 5,4 ILS (31 % ceny) | Python |
| Vlastní kapitál | ~262 mil. ILS (3/2026) | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742) |

**Čtení:** Rozvaha je nejsilnější stránka firmy. Bez dluhu, s hotovostí, která pokryje několik let ztrát i v bear scénáři. Net debt/EBITDA je hluboce záporný. Ve scénářích počítám s hotovostí 80 (bear) až 120 mil. USD (bull) na konci 2028. [Fakt/Odhad, Python]

## Krok 7 – vlastnická struktura a governance

| Akcionář | Podíl | Typ |
|---|---|---|
| „Smart Shooter Z“ (pravděpodobně vehikl zakladatelů a zaměstnanců) | 14,88 % | insideři [Odhad] |
| Harel (penzijní a investiční fondy) | 15,3 % (11,97 + 2,10 + 1,25) | instituce |
| Phoenix (fondy, nostro) | 13,7 % (6,83 + 4,22 + 2,67) | instituce |
| Michal Mor (CEO) | 7,20 % | zakladatelka |
| Migdal | 6,5 % | instituce |
| Avšalom Ehrlich (CTO) | 3,60 % | zakladatel |
| Zbytek (free float) | ~39 % | – |

Zdroj: [TheMarker 14. 12. 2026](https://finance.themarker.com/stock/1237742). Součty a free float [Odhad]. Dřívější rozpor (Bizportal vs. Substack) tím je vyřešen ve prospěch dat TheMarker. [Fakt/Odhad]

- **Kontrola:** Žádný většinový akcionář. Zakladatelé a jejich vehikl mají ~26 %, izraelské instituce ~35 %. Instituce (Harel, Phoenix, Migdal) jsou dlouhodobí držitelé, ale při odchodu by jejich balíky převážily denní obrat. [Odhad/Názor]
- **Prodeje:** Hachshara 26. 11. prodala 60 000 akcií za 16,08 ILS a v seznamu nad 5 % už není. [Fakt, dossier, [TheMarker](https://finance.themarker.com/stock/1237742)]
- **Lock-up:** Termíny konce lock-upů insiderů po IPO ve zdrojích nemám. Doplnit z prospektu na MAYA. [Fakt]
- **Odměny:** Nejlépe placený je šéf US dcery Scott Thompson (~1,37 mil. ILS), CEO Mor ~0,84 mil. ILS. Odpovídá to váze USA. [Fakt/Názor, [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/profile/1237742)]
- **Auditor:** Somekh Chaikin (KPMG Izrael). Změna nenalezena. [Fakt, [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/profile/1237742)]
- **Spřízněné strany a stát:** Závazek vůči izraelskému MO (vázaný na IPO) se účtuje jako platba akciemi. Detaily nejsou jasné. Ověřit ve výroční zprávě. [Fakt, dossier]
- **Klíčová osoba:** Michal Mor je CEO i předsedkyně. Závislost na ní je vysoká a nezávislý dohled slabší. [Názor]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní alternativa ~7–8 % ročně (stejně jako u RHM a TKMS). [Odhad]

**Faktory specifické pro SMSH:**
1. **Velikost a likvidita (↑ +3 pb):** market cap ~277 mil. USD, obrat ~1,2 mil. USD denně, žádné sell-side pokrytí, výkyvy ±8–10 % za den bez zpráv. [Fakt/Odhad]
2. **Jediný produkt a koncentrace (↑ +2 pb):** USA dělají 64 % tržeb. Rozhodnutí jednoho programu US Army hýbe celým rokem. [Fakt, [Sponser](https://www.sponser.co.il/Article.aspx?ArticleId=124141)]
3. **Nepravidelné, válkou tažené zakázky (↑ +1,5 až +2 pb):** book-to-bill kolísá 0,4–2,6×. Mír na Ukrajině nebo dohoda s Íránem snižuje naléhavost. [Fakt/Názor, dossier]
4. **Hotovost a nulový dluh (↓ −1 pb):** riziko ředění a bankrotu je minimální. [Fakt]
5. **Governance a měna (↑ +0,5 až +1 pb):** závislost na zakladatelce a ILS (GS čeká USD/ILS 3,35, ING 3,05). [Fakt/Názor, dossier]

**Implikovaný požadovaný výnos: 15–20 % p. a.** Riziko malé firmy s jedním produktem výrazně převažuje nad jistotou rozvahy. [Názor]

**Horizont: ~2 roky (do 12/2028).** Do té doby budou výsledky FY 2026 a FY 2027, IDIQ bude v polovině platnosti (do 9/2029) a ukáže se, jestli z C-UAS na pušce je standard výzbroje. [Fakt/Názor, dossier]

## Krok 9 – valuace

**Násobky proti peers:**

| Firma | Zaměření | P/E | EV/EBITDA | Datum, zdroj |
|---|---|---|---|---|
| **SMSH** | C-UAS na lehké zbraně | **~24× FY 2026E upr.**, ~21× base 2027E (bez hotovosti ~15×) | EV/upr. EBIT ~17× FY 2026E | 14. 12., Python |
| Elbit Systems | izraelský prime, nejbližší kotovaný peer | 35,8× CY27 | 24,5× CY27 | log 2026-12 · MS 4. 12. (A&D Flyby) |
| HII | US lodě | 15,2× fwd | 11,9× | 11. 12., [StockAnalysis](https://stockanalysis.com/stocks/hii/statistics/) |
| Koš EU obrany (GS) | – | ~20× fwd | – | log 2026-11 · GS 13. 11. |

**Čtení:** SMSH je při růstu přes 40 % levnější než Elbit (36×) a zhruba na úrovni koše EU obrany. Diskont odpovídá velikosti, likviditě a jedinému produktu. Na hotovost očištěné P/E ~15× base 2027E už je nízké, pokud tržby neklesnou. [Odhad/Názor, Python]

**Reverse logika (místo DCF):** DCF je u firmy s nepravidelnými zakázkami a 2letou historií zisku málo spolehlivý. Užitečnější otázka je, co cena 17,67 ILS potřebuje. Při EV/EBIT 15× na konci 2028 a hotovosti 100 mil. USD odpovídá dnešní cena EBIT 2028 ~11 mil. USD. To jsou tržby ~62 mil. při 55% marži a opexu 23 mil. Trh tedy počítá jen s mírným růstem nad rok 2026 a IDIQ skoro nevidí. [Odhad, Python]

**Scénáře (cíl k 12/2028: EV/EBIT 2028 × EBIT, v bearu EV/tržby; + hotovost; přepočet USD/ILS 3,32):**

| Scénář | P | Tržby 2027 / 2028 (mil. USD) | Hrubá marže | EBIT 2028 | Násobek | Hotovost 2028 | Cíl (ILS) | 2 roky | p. a. |
|---|---|---|---|---|---|---|---|---|---|
| Bear | 30 % | 42 / 46 | 50 % | ~0 | 1,5× tržby | 80 | **9,51** | −46 % | −27 % |
| Base | 45 % | 62 / 72 | 55 % | 16,6 | 15× EBIT | 100 | **22,28** | +26 % | +12 % |
| Bull | 25 % | 80 / 105 | 57 % | 32,8 | 17× EBIT | 120 | **43,31** | +145 % | +57 % |
| **Vážený** | | | | | | | **23,70** | **+34 %** | **+15,8 %** |

- **Bear:** válečná prémie mizí (příměří, dohoda s Íránem), IDIQ jen symbolicky, nové zakázky ~40–45 mil. ročně, marže zpět k 50 %, opex roste dál.
- **Base:** IDIQ čerpán ~15–20 mil. ročně (~23 % stropu za 2 roky), Evropa a Izrael stabilně, marže 55 %, opex +10 % ročně.
- **Bull:** C-UAS na pušce se stane standardem pěchoty v USA, IDIQ ve velkém, další země NATO a HOPPER, listing na Nasdaqu.

Zdroj: `companies/SMSH/valuation-v1.py`. Citlivost na šekel: vážený cíl 21,75 ILS při USD/ILS 3,05 (ING) a 23,89 ILS při 3,35 (GS). [Odhad, Python]

**Proti požadovanému výnosu:** vážený ~15,8 % p. a. je na spodní hranici pásma 15–20 %. Laťka 15 / 18 / 20 % je pod 17,9 / 17,0 / 16,5 ILS. Hranice Buy (+50 % váženě) je **~15,8 ILS**. Akcie tam byla ještě 11. 12. (16,37) a 7. 12. (16,20). [Odhad, Python, dossier]

## Krok 9b – co píšou analytici

**Přímé zmínky:** sell-side SMSH nepokrývá. Z nezávislých analýz: Harush (30. 9.) upozorňuje, že IDIQ není tržba a SMSH dostala nejnižší strop ze všech. Substack investresearch (23. 7.) vidí růstový příběh C-UAS, ale i kolísavou marži. [Fakt, [Harush](https://mordechaiharush.substack.com/p/25), dossier]

**Sektor a témata (#israel, #eu-defense):**
- MS (4. 12.): Elbit jako nejbližší izraelský peer na P/E CY27 ~36×, rating EW, cíl 840 USD (+14 %). Izraelská obrana je oceněná nad US primes. [Fakt/Odhad, log 2026-12 · MS 4. 12.]
- GS (11. 12.): Eisenkot premiérem. GS to čte jako deeskalaci a důvod nižší ropy. Pro SMSH spíš negativní (nižší válečná naléhavost IDF). [Fakt/Názor, log 2026-12 · GS 11. 12.]
- Alpine (4. 12.): další izraelská vláda zůstane vůči Íránu jestřábí, roste riziko střetu s Tureckem v Sýrii. [Fakt, log 2026-12 · Alpine 4. 12.]
- MS (sales): evropská obrana +7 % (4. 12.) a +2,5 % (11. 12.), HF přidávají longy v A&D. [Fakt, log 2026-12 · MS 4. 12., 11. 12.]
- Šekel: GS (4. 12.) píše, že ILS od 20. 11. posílil (USD/ILS 3,33 → 3,26). JPM (2. 12.) je medvědí na ILS. ING čeká 3,05. [Fakt, log 2026-12 · GS 4. 12., JPM 2. 12., log 2026-11 · ING 12. 11.]

**Konsenzus vs. rozpory:** Na izraelskou geopolitiku se banky dívají opačně: GS vidí deeskalaci, Alpine pokračující jestřábí linii. Pro SMSH rozhoduje US poptávka po C-UAS, ne izraelská politika. Rozpor u šekelu (GS a JPM slabší, ING silnější) mění vážený cíl o ±1 ILS. [Názor, Python]

**Z grafů:** relevantní graf přímo k SMSH v extraktech není. [Fakt]

## Krok 10 – base rate check

- **Malé IPO v obraně po válečném boomu:** typický vzorec je rychlý růst objednávek a pak propad, když válka utichne (2023: tržby 12,3 mil. a ztráta i uprostřed války na Ukrajině). [Fakt/Názor, [Harush](https://mordechaiharush.substack.com/p/25)]
- **Multi-award IDIQ:** stropy se běžně nevyčerpají celé. Harush počítá s čerpáním pod polovinu. Single-award je lepší, ale garance odběru žádná. [Fakt/Názor, dossier]
- **Firmy s jedním produktem a jedním velkým zákazníkem:** vysoký rozptyl výsledků a časté převzetí většími hráči (to podporuje bull i bear). Kvantitativní statistiku úspěšnosti jsem nedohledal. [Názor]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Propad nových zakázek:** Q3 jen 7,7 mil. a backlog −10 mil. q/q. Pokud Q4 a 1Q 2027 nepřinesou >15 mil. za kvartál, rok 2027 nedosáhne ani úrovně 2026. [Fakt/Odhad, dossier]
2. **Konec válečné prémie:** příměří na Ukrajině, dohoda s Íránem nebo deeskalace v Izraeli (GS 11. 12.). [Názor]
3. **Koncentrace na USA (64 % tržeb):** změna priorit Pentagonu, rozpočtové spory (MS: US rozpočet FY27 nižší) nebo politika vůči Izraeli. [Fakt/Názor, [Sponser](https://www.sponser.co.il/Article.aspx?ArticleId=124141), log 2026-12 · MS]
4. **Konkurence a technologie:** velcí primové, startupy, lasery. [Názor]
5. **Likvidita, governance, lock-upy:** neznámé termíny lock-upů a koncentrovaní institucionální držitelé. [Fakt/Názor]
6. **Šekel:** posílení ILS snižuje ziskovost (náklady v ILS, tržby v USD). [Fakt/Názor, dossier]

**Nejsilnější protiargument:** Q3 může být vrchol, ne nový standard. Rekordní kvartál táhly zrychlené dodávky US Army, zatímco nové zakázky spadly na třetinu a backlog klesá. Pokud IDIQ zůstane symbolický a válečná naléhavost opadne, firma se vrátí k tržbám ~40 mil. a nule na EBITu. Hodnotu pak drží jen hotovost (~5,4 ILS na akcii). [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká až střední.** Rozptyl scénářů je extrémní (9,5–43 ILS) a teze závisí na pár objednávkách. [Názor]
- **Rámec Tomáš: 1,5–3 %.** Dnes ~2,2–2,4 %, tedy v rámci. Nákupka 17,22 ILS, dnes +2,6 %. [Odhad, `tools/portfolio.py`]
- **Doporučení:** držet. Přikoupit ke zvážení až pod ~16 ILS a jen když obrana (dnes 27 %) klesne pod limit 25 %, typicky po redukci TKA. Redukovat ke zvážení, pokud Q4 přinese nové zakázky pod ~10 mil. USD. [Názor]
- **Michal:** nedrží a nedoporučuji. Na konzervativní portfolio je SMSH příliš malá a volatilní. [Názor]

## Krok 13 – katalyzátory a monitoring

| Kdy | Událost | 🟢 Potvrdí | 🔴 Vyvrátí |
|---|---|---|---|
| průběžně | Okamžitá oznámení na MAYA (zakázky nad prahem) | nové zakázky v Q4 nad ~15 mil. USD celkem | Q4 bez větší zakázky |
| průběžně | Task ordery z IDIQ JIATF-401 (strop 150 mil., do 9/2029) | zveřejněná hodnota a druhá objednávka do pol. 2027 | žádný další task order do pol. 2027 |
| ~březen 2027 | Výsledky Q4 a FY 2026 | tržby ≥ 52 mil., hrubá marže ≥ 55 %, backlog zpět nad 45 mil. | tržby pod 52 mil., marže pod 50 %, book-to-bill Q4 pod 1× |
| 2027 | Evropa: další země NATO, Polsko (Grot) | opce u nového zákazníka NATO uplatněny, druhá evropská země | – |
| neznámo | Konec lock-upů po IPO | – | velké prodeje insiderů nebo institucí |
| neznámo | Nasdaq listing nebo strategická transakce | duální listing (likvidita, US investoři) | – |
| průběžně | Ukrajina, Írán, izraelská vláda | – | příměří a rychlá deeskalace |

Zdroj: dossier, [APDR](https://asiapacificdefencereporter.com/smart-shooter-wins-new-counter-drone-contract-with-nato-government-customer/), [Euro-SD](https://euro-sd.com/2026/09/news/land/54043/smart-shooter-2/). [Fakt/Názor]

**KPI do dossieru:**
1. Nové zakázky za kvartál a book-to-bill (laťka ≥ 1× a ≥ 15 mil. USD za kvartál).
2. Backlog (30. 9.: ~41,4 mil.) a jeho podíl USA.
3. Tržby proti výhledu 52–54 mil. a hrubá marže (laťka 55 %).
4. Opex za kvartál (~4,6 mil.) a upravená EBITDA.
5. Čerpání IDIQ (počet a hodnota task orderů).
6. Hotovost (~84,8 mil.) a prodeje insiderů.

**Cenové hranice:** pod ~16 ILS je SMSH na ~20 % p. a. a na hranici Buy (přikoupit ke zvážení, pokud to dovolí limit obrany). Nad ~30 ILS (base +35 %) by už cena počítala s velkou částí bull scénáře (redukovat ke zvážení). [Odhad, Python]

## Krok 14 – zdroje

- **Cena a vlastníci:** [TheMarker 14. 12.](https://finance.themarker.com/stock/1237742) · [Bizportal – profil](https://www.bizportal.co.il/capitalmarket/quote/profile/1237742) · [Bizportal – přehled](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742)
- **Výsledky:** [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121) · [Sponser 26. 11.](https://www.sponser.co.il/Article.aspx?ArticleId=124141) · [Bizportal 26. 11.](https://www.bizportal.co.il/capitalmarket/news/article/20050217) · [House of Finance (Q2)](https://www.houseofinance.co.il/article/1787639350278) · [MAYA – Q1 2026](https://mayafiles.tase.co.il/rpdf/1744001-1745000/P1744541-00.pdf) · dossier (IsraelDefense, Bizportal 25. a 26. 8., 28. 5.)
- **Zakázky a produkt:** [APDR – NATO zákazník](https://asiapacificdefencereporter.com/smart-shooter-wins-new-counter-drone-contract-with-nato-government-customer/) · [ICE – IDIQ](https://www.ice.co.il/digital-140/news/article/1131711) · [Euro-SD – IDIQ](https://euro-sd.com/2026/09/news/land/54043/smart-shooter-2/) · [Army Recognition – US Army 10,7 mil.](https://armyrecognition.com/news/army-news/2026/u-s-army-expands-smash-2000le-fire-control-systems-to-give-soldiers-final-layer-defense-against-drone-threats) · [Defence Connect](https://www.defenceconnect.com.au/land/18940-smart-shooter-secure-contract-for-smash-rifle-mounted-counter-drone-systems) · [EDR – SMASH 3000 SA](https://www.edrmagazine.eu/?p=55958) · [EDR – HOPPER Izrael](https://www.edrmagazine.eu/?p=52086) · [EDR – Austrálie](https://www.edrmagazine.eu/smartshooter-secures-strategic-smash-3000-contract-in-australia) · [ESUT](https://esut.de/2026/10/meldungen/75595/smash-israelische-feuerleitung-drohnen/) · [Shephard – SMASH Dragon](https://www.shephardmedia.com/news/air-warfare/smart-shooter-releases-smash-dragon-for-uas-precis/) · [Techtime](https://techtime.co.il/tag/%D7%A1%D7%9E%D7%90%D7%A8%D7%98-%D7%A9%D7%95%D7%98%D7%A8/)
- **Analýzy:** [M. Harush – IDIQ](https://mordechaiharush.substack.com/p/25) · dossier (investresearch Substack 23. 7.) · [StockAnalysis – HII](https://stockanalysis.com/stocks/hii/statistics/)
- **Research log a repo:** log 2026-12 (MS 4. 12. A&D Flyby, GS 4. 12. FX, Alpine 4. 12., JPM 2. 12., GS 11. 12., MS sales 4. a 11. 12.), log 2026-11 (GS 13. 11., ING 12. 11.), `companies/SMSH/dossier.md`, `state/prices.json`, `tools/portfolio.py`
- **Nedostupné v tomto běhu:** RSI 14, cash flow výkaz Q3, provozní zisk Q3, termíny lock-upů, detaily závazku vůči MO, důvod pohybu +7,9 % 14. 12.

## Krok 15 – uložení

`[Analýza uložena: companies/SMSH/deep-dive-v1.md]` · výpočty `companies/SMSH/valuation-v1.py` · dossier, `universe.yaml` (`last_deep_dive`) a fronta v `state/state.json` aktualizovány. SMSH jde do `refresh_queue` k výsledkům FY 2026 (~březen 2027), dřív při velké zakázce nebo task orderu z IDIQ.

