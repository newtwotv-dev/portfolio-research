# Fractyl Health (GUTS) – dossier

_Poslední aktualizace: 28. 12. 2026 · Tier: A · Skupina: Farmacie & biotech · Quartr: [16403](https://web.quartr.com/m/companies/16403) · IR: [ir.fractyl.com](https://ir.fractyl.com/)_
_Poslední deep dive: v1 (28. 12. 2026) – [deep-dive-v1.md](deep-dive-v1.md), výpočty [valuation-v1.py](valuation-v1.py), [Claude Doc](https://claude.ai/artifact/7ifUqU9s3LxYjQULYMPrvN)_

## Signál

**Aktuální:** ⚡ **Ke zvážení: vystoupit** (nízká priorita, pozice 0,04 %). Nepřikupovat. Vážený výnos z pravděpodobnostního stromu je **−8 % p. a.** (cíl 0,58 USD k 12/2028) proti požadovaným 30–40 % p. a. Bear má 51 %. Hodnotu pozitivních 12M dat z velké části spolkne nutná emise, protože hotovost klesne pod covenant 10 mil. USD odhadem v 2–3/2027, tedy před daty nebo souběžně s nimi. Variant perception chybí. Nechat pozici jako loterijní lístek do 12M dat je také v pořádku: dopad na portfolio je ±0,05 p. b. [Názor, Python] · _od 28. 12. 2026 (deep dive v1)_
**Co by ho zvrátilo:** 🟡 při financování ≥ 30 mil. USD za pre-money ≥ 15 mil. (≥ ~1,1 USD na dnešní akcii) nebo partnerovi s upfrontem a waiverem covenantu. 🟢 při pre-money ≥ 25 mil. spolu s 12M daty, kde rozdíl regainu proti shamu je ≥ 5 p. b. (vážený výnos ~+35 % p. a.). 🔴 při emisi pod 0,60 USD s plnými warranty nebo před daty, porušení covenantu bez waiveru, delistingu, nesplněném 12M endpointu nebo požadavku FDA na PMA. Definitivní konec: zesplatnění úvěru nebo Chapter 11.

| Datum | Signál | Důvod | Zdroj |
|---|---|---|---|
| 28. 12. 2026 | ⚡ Ke zvážení: vystoupit | Deep dive v1: bear 0,09 / base 0,66 / bull 1,71 USD (51/29/20 %), vážený výnos −8 % p. a. vs. požadovaných 30–40 %, hranice Buy 0,39 USD. Financování (8–11× market cap) dorazí před 12M daty nebo s nimi. Variant perception chybí, pozice 0,04 % | [deep-dive-v1.md](deep-dive-v1.md) |
| 18. 11. 2026 | 🟡 Sledovat | Založení dossieru (onboarding); binární biotech/medtech s rizikem financování a delistingu, čeká na deep dive | [Quartr Q3 2026](https://web.quartr.com/m/events/729202) |

## Pozice

| Účet | Vlastník | Počet | Prům. cena | Měna | Váha v portfoliu vlastníka |
|---|---|---|---|---|---|
| Trading 212 (t212_tomas) | Tomáš | 3,67107195 | neznámá (podle Tomáše cca −90 %) | USD | 0,04 % (tools/portfolio.py k 24. 12. 2026, 57 CZK) |
| – | Michal | – | – | – | 0 % |

Pozn.: počet kusů je po reverse splitu 1:12 (účinný 2. 10. 2026) – ověřit proti výpisu T212, pokud by broker split nepromítl.

## Snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Health Care Equipment (GICS); medtech – endoskopická procedura Revita (DMR) pro metabolické nemoci/obezitu [Fakt] | [Quartr](https://web.quartr.com/m/companies/16403) |
| Země HQ, listingy | USA; Nasdaq Global Market (GUTS), v řízení před Nasdaq Hearings Panelem [Fakt] | [Quartr](https://web.quartr.com/m/companies/16403), [10-Q 3Q26](https://www.sec.gov/Archives/edgar/data/0001572616/000119312526458318/guts-20260930.htm) |
| Market cap / EV | Market cap ~12,0 mil. USD [Fakt] ([Quartr](https://web.quartr.com/m/companies/16403)); 13,2 mil. USD při 13,26 mil. akcií [Fakt] ([Massive, 17. 11. 2026](https://massive.com/quote/guts)). EV ≈ market cap: hotovost 31,5 mil. USD vs. dluhopisy 29,2 mil. USD (fair value) [Odhad z čísel 10-Q] | [Quartr financials Q3](https://web.quartr.com/m/documents/3992204) |
| Cena, 52W low–high | 0,9654 USD (close 17. 11. 2026, −2,66 % d/d); 52W 0,80–29,34 USD (upraveno o split) [Fakt] | [Massive](https://massive.com/quote/guts) |
| Free float / insider ownership | doplnit v deep dive; nákupy insiderů za poslední rok 6 transakcí, žádné prodeje (ředitel W. Bradley ~90 tis. USD, CEO ~20 tis. USD v 12/2025) [Fakt]; 13G/A od Nantahala (13. 11. 2026) | [Massive](https://massive.com/quote/guts), [StockTitan](https://www.stocktitan.net/overview/GUTS/) |
| Tržby (TTM) | 0 – předkomerční firma [Fakt] | [Quartr Q3 2026](https://web.quartr.com/m/events/729202) |
| Gross / EBIT / FCF / net margin | n/a (bez tržeb). 3Q26 opex 18,6 mil. USD, čistá ztráta 14,2 mil. USD (vč. +25,7 mil. USD nehotovostního přecenění warrantů), adj. EBITDA −16,0 mil. USD; 9M provozní cash burn 54,1 mil. USD [Fakt] | [Quartr Q3 2026](https://web.quartr.com/m/events/729202) |
| Net debt / EBITDA | n/a (EBITDA záporná). Hotovost 31,5 mil. USD, dluhopisy 2023 Notes fair value 29,6 mil. USD (úrok max(prime+5,5 %; 13,25 %), splatnost 7. 9. 2028, první splátky jistiny posunuty na 9/2027), covenant min. likvidity 10 mil. USD; vlastní kapitál −13,2 mil. USD [Fakt] | [Quartr Q3 2026](https://web.quartr.com/m/events/729202), [Quartr financials](https://web.quartr.com/m/documents/3992204) |
| CEO | Harith Rajagopalan (CEO + od 30. 10. 2026 i President); CFO Lara Smith Weber; spoluzakladatel Jay Caplan odešel z exekutivy 30. 10. 2026 [Fakt] | [Quartr Q3 2026](https://web.quartr.com/m/events/729202) |
| Konsenzus (rating, cílová cena) | Buy (4 analytici), cíl 18 USD [Fakt, ale data agregátoru působí neaktuálně] ([Public.com, 18. 11. 2026](https://public.com/stocks/guts/forecast-price-target)); Craig-Hallum po 6M datech snížil cíl ze 48 na 5 USD [Fakt] ([MedCity News, 10/2026](https://medcitynews.com/2026/10/fractyl-healths-revita-meets-six-month-trial-goal-but-shares-fall-63/)) | viz vlevo |
| Denní likvidita | průměrný objem ~1,93 mil. ks (~1,9 mil. USD/den) [Fakt] ([Massive](https://massive.com/quote/guts)); vůči market capu nadprůměrná (obrat ~14 % mcap denně, retail/spekulace) [Odhad] | |

## Byznys v kostce

Fractyl vyvíjí Revita – jednorázový ambulantní endoskopický zákrok, který ablací obnoví sliznici dvanáctníku („reset metabolické paměti střeva“). Hlavní indikace je udržení váhy po vysazení GLP-1 léků (tirzepatid/semaglutid), kde management cílí na ~4 mil. Američanů ročně, kteří po výrazném zhubnutí GLP-1 vysadí [Fakt – tvrzení managementu, [Quartr Q3 2026](https://web.quartr.com/m/events/729202)]. Regulační cesta je De Novo (zdravotnický prostředek, Breakthrough Device), ne lék. Výnosový model po schválení: prodej jednorázových katetrů bariatrickým a endoskopickým centrům (rok 1: 30–50 center), úhrady přes CPT kód 1122T od 1. 1. 2027 a případně CMS RAPID / transitional pass-through. Program genové terapie Rejuva byl v 10/2026 interně ukončen (hledá se kupec/partner). Moat zatím jen patenty a náskok v klinických datech; komerční validace žádná. [Názor]

## Investiční teze

**Tomášova teze:** (doplnit)

**Pracovní teze (deep dive v1, 28. 12. 2026):** Druhý co-primary endpoint REMAIN-1 za 12 měsíců je podle mě nízká laťka (≥ 5 % úbytku u ≥ 50 % pacientů; Midpoint 73 %, post hoc 6M 97 %; šance ~85 %). Pro dnešního akcionáře ale rozhoduje cena první emise. Hotovost (~17 mil. 12/2026E, ~6 mil. 3/2027E) klesne pod covenant 10 mil. odhadem v 2–3/2027. Do break-even firma potřebuje ~70 mil., se splacením dluhu ~105 mil. USD (8–11× market cap). ATM je ukončen a baby shelf omezuje S-3. Zajištěný věřitel (~35 mil., zástava i na IP) stojí před akcionáři. Cena 0,69 USD implikuje P(bull) ~28 %, já mu dávám ~20 %. **Využitelnou variant perception jsem nenašel.** [Názor/Odhad, Python]

**Scénáře** (z deep dive v1, cíl k 12/2028, pravděpodobnostní strom s explicitním ředěním):

| Scénář | Pravděpodobnost | Cílová cena | Klíčový předpoklad |
|---|---|---|---|
| Bear | 51 % | 0,09 USD (−87 %) | 12M data neprojdou (15 %), financování selže → restrukturalizace (19 %), nebo FDA zdržení s dalším ředěním (17 %) |
| Base | 29 % | 0,66 USD (−4 %) | data OK, emise 30 mil. za ~0,60 USD s plnými warranty, De Novo, ale pomalý launch (tržby 2029 ~18 mil.), nebo prodej v nouzi za EV ~45 mil. |
| Bull | 20 % | 1,71 USD (+148 %) | data OK, financování, De Novo do 1H28, úhrady (RAPID) a dobrý launch (tržby 2029 ~55 mil. × 4), akcií celkem ~12,5× dnes |
| **Vážený** | | **0,58 USD (−16 % za 2 roky, −8 % p. a.)** | požadovaný výnos 30–40 % p. a.; hranice Buy 0,39 USD; laťka 30/35/40 % → 0,34/0,32/0,30 USD |

Nejcitlivější proměnná je pre-money první emise: 5 mil. → −22 % p. a., 15 mil. → +14 %, 25 mil. → +35 %. [Odhad, Python]

**Potvrdí:** financování ≥ 30 mil. za pre-money ≥ 15 mil. nebo partner s upfrontem plus waiver covenantu. 12M co-primary splněn a rozdíl regainu proti shamu ≥ 5 p. b. bez nových SAE. RAPID on-ramp pro zařízení po IDE. Bid ≥ 1 USD do 9. 3. 2027. · **Vyvrátí:** emise pod 0,60 USD s plnými warranty nebo před daty. Porušení covenantu bez waiveru, zesplatnění, Ch. 11. Delisting. 12M endpoint nesplněn nebo rozdíl < 3 p. b. FDA chce PMA nebo další studii.

## KPI ke sledování

| KPI | Poslední hodnota | Předchozí | Trend | Zdroj |
|---|---|---|---|---|
| Hotovost a runway | 31,5 mil. USD (30. 9. 2026), runway do 2Q27 | 47,1 mil. USD (30. 6. 2026) | ↓ | [Quartr financials](https://web.quartr.com/m/documents/3992204) |
| Čtvrtletní provozní cash burn | těsně pod 16 mil. USD (3Q26); cíl ~8 mil. USD do konce 2Q27 | – | ↓ (plán) | [Quartr transcript Q3](https://web.quartr.com/m/events/729202) |
| REMAIN-1 (pivotní) | 6M: regain 5,1 % vs. 8,2 % sham, p=0,0023; 12M topline 1Q27 | midpoint 1Y: 7,8 % vs. 13,0 % (deskriptivní) | čeká se | [Quartr study update](https://web.quartr.com/m/events/774177) |
| Regulace a úhrady | De Novo podání plánováno koncem 4Q26; CPT 1122T od 1. 1. 2027; CMS RAPID rozhodnutí do začátku 1Q27 | – | – | [Quartr Q3 2026](https://web.quartr.com/m/events/729202) |
| Listing na Nasdaqu | panel 1. 12. 2026: výjimka do 9. 3. 2027, podmínka bid ≥1 USD 10 dní po sobě; nové výzvy MVLS <50 mil. (30. 11.) a MVPHS <15 mil. USD (3. 12.), lhůta 1. 6. 2027 | bid pod 1 USD od 27. 10. 2026, panel bez rozhodnutí | ↓ | [10-Q 3Q26](https://www.sec.gov/Archives/edgar/data/0001572616/000119312526458318/guts-20260930.htm) |
| Počet akcií (ředění) | 13,26 mil. (2. 11. 2026, po splitu 1:12); warranty Tranche B 1,76 mil. ks @ 12,60 USD; opce 1,58 mil.; warranty 2023 s proměnlivou cenou | ~4,2 mil. (6/2025) → 3,2× za 15 měsíců | ↑ | [10-Q 3Q26](https://www.sec.gov/Archives/edgar/data/0001572616/000119312526458318/guts-20260930.htm), [Quartr](https://web.quartr.com/m/sources/s70617752588) |
| Covenant min. likvidity 10 mil. USD | hotovost 31,5 mil. (30. 9.); můj odhad ~17 mil. 12/2026, ~6 mil. 3/2027 → pod limitem odhadem 2–3/2027 | – | ↓ | [Quartr 10-Q](https://web.quartr.com/m/sources/s50527819839), valuation-v1.py |
| Podmínky financování | zatím žádné; sleduj objem, pre-money (hranice 8 / 15 / 25 mil.), warrant coverage a strike, waiver úvěru | – | – | deep-dive-v1 krok 9 |
| 12M REMAIN-1 (2. co-primary) | čeká se 1Q27 (odhad březen); laťka ≥ 50 % pacientů s ≥ 5 % úbytkem; Midpoint 1Y 73 % (mITT), rozdíl regainu 5,2 p. b. | 6M post hoc 97,2 % | – | [Quartr](https://web.quartr.com/m/sources/s273625991534379424650), [Quartr](https://web.quartr.com/m/sources/s356229530119310641686) |
| Velcí akcionáři | Nantahala 6,91 % (13G/A 13. 11.), Catalio 5,6 % (13. 10.), Mithril 4,1 %, insideři 6,6 % | Nantahala 9,99 % (3/2026) | ↓ | [blarkad](https://blarkad.com/ticker/GUTS/ownership), [proxy](https://web.quartr.com/m/sources/s64096504463) |

## Poslední výsledky

**3Q 2026 (12. 11. 2026):** opex 18,6 mil. USD (vs. 22,7 mil. USD r/r), R&D 12,5 mil. USD, SG&A 6,2 mil. USD; čistá ztráta 14,2 mil. USD (vs. 45,6 mil. USD), zlepšení hlavně díky nehotovostnímu přecenění warrantů +25,7 mil. USD; adj. EBITDA −16,0 mil. USD; EPS −1,07 USD (po splitu) [Fakt, [Quartr](https://web.quartr.com/m/events/729202)]. Přechodné: zisk z warrantů. Strukturální: firma bez tržeb pálí ~16 mil. USD za kvartál a hotovost klesla z 81,5 mil. USD (12/2025) na 31,5 mil. USD [Fakt]. 10-Q obsahuje going concern a upozornění, že bez nových peněz může být covenant min. likvidity 10 mil. USD porušen do konce 1Q27 [Fakt, [Quartr](https://web.quartr.com/m/events/729202)].

## Guidance a management

- Hotovost má pokrýt provoz do 2Q27 včetně De Novo podání a 12M dat; čtvrtletní provozní výdaje mají klesnout na ~8 mil. USD do konce 2Q27; restrukturalizace (−45 % zaměstnanců) stojí ~2 mil. USD, hlavně ve 4Q26 [Fakt, [Quartr](https://web.quartr.com/m/events/729202)].
- Časová osa: De Novo koncem 4Q26 → 12M data 1Q27 → možné schválení FDA koncem 2027 → launch začátkem 2028 [Fakt].
- Tón: CEO hodně „prodává“ příběh (dose-response podle délky ablace, LASIK pro obezitu); na otázku financování CFO jen řekla, že další kapitál bude potřeba a o strategických jednáních nekomentuje [Fakt, [transcript](https://web.quartr.com/m/sources/s56299715612716943824274)]. S FDA se před podáním nesetkali; 12M data budou důležitou součástí balíčku, takže podání koncem 4Q26 je spíš začátek (modulární) [Fakt, [transcript](https://web.quartr.com/m/sources/s80244628966336999067402)]. Analytik se ptal na 1 pacienta se SAE (GI krvácení), management to připisuje souběžnému užívání NSAID [Fakt]. Delisting na callu nezazněl [Názor].

## Katalyzátory

| Datum | Událost | Proč na tom záleží |
|---|---|---|
| ~1/2027 (odhad) | Proxy (PRE 14A) na reverse split | Bez splitu bid ≥ 1 USD do 9. 3. prakticky nejde. Split musí být účinný zhruba do ~23. 2. [Odhad] |
| 2–3/2027 (odhad) | Hotovost pod covenantem 10 mil. USD → emise / waiver | Hlavní hodnotová událost: cena emise určí, kolik z dobrých dat zůstane dnešním akcionářům (deep-dive-v1 krok 9) |
| do 9. 3. 2027 | Lhůta Nasdaq Hearings Panelu: bid ≥1 USD aspoň 10 obchodních dní (rozhodnutí 1. 12. 2026, 8-K 4. 12.) | Jinak delisting na OTC; 9. 3. je maximum diskrece panelu. Při ceně ~0,7 USD nejspíš další reverse split nebo silný katalyzátor [Odhad] |
| do 1. 6. 2027 | Lhůta k MVLS ≥50 mil. a MVPHS ≥15 mil. USD (10 dní), alternativa přechod na Nasdaq Capital Market | Druhá linie listingového rizika |
| konec 4Q 2026 | Zahájení De Novo podání u FDA | Regulační milník; plné podání závisí na 12M datech |
| 1. 1. 2027 | Účinnost CPT kódu 1122T pro Revitu | Kódování pro budoucí úhrady |
| začátek 1Q 2027 | Rozhodnutí CMS o on-rampu v RAPID | Pokud ano, výrazně lepší pozice v úhradách Medicare než base case |
| 3. 3. 2027 | Výsledky Q4 2026 | Hotovost, runway, stav financování a De Novo |
| 1Q 2027 | Topline 12M data REMAIN-1 (druhý co-primary + key secondaries) | Hlavní binární událost; pak formální testování sekundárních cílů |
| do konce 1Q 2027 | Riziko porušení covenantu min. likvidity 10 mil. USD | Tlačí na financování (emise / partner / prodej Rejuvy) |
| 2Q 2027 | Konec runway | Bez financování konec provozu |
| 30. 9. 2027 | Start splátek 2023 Notes (1,5 % měsíčně) + vypršení PDUFA/MDUFA | refinancování dluhu, riziko termínů FDA |
| konec 2027 | Plánované rozhodnutí FDA o De Novo | Class II, znění labelu |
| 7. 9. 2028 | Splatnost 2023 Notes (zůstatek + exit fee 6 % ze 45 mil. + PIK) | ~35 mil. USD nárok [Odhad] |

## Rizika

1. **Financování a ředění:** hotovost do 2Q27, going concern, covenant 10 mil. USD; emise při market capu ~13 mil. USD by byla extrémně ředicí [Fakt/Názor].
2. **Delisting z Nasdaqu:** bid pod 1 USD od 27. 10. 2026, rozhodnutí panelu chybí; přesun na OTC by zhoršil přístup ke kapitálu [Fakt/Odhad].
3. **Klinika/regulace:** 12M endpoint, FDA může chtít PMA nebo další studii; placebo-adjustovaný efekt byl pod očekáváním analytiků (akcie −62,7 % 16. 10. 2026) [Fakt, [MedCity](https://medcitynews.com/2026/10/fractyl-healths-revita-meets-six-month-trial-goal-but-shares-fall-63/)].
4. **Komerční adopce a úhrady:** nový typ zákroku, nejistá ochota center a plátců; konkurence silnějších a perorálních GLP-1 [Názor].
5. **Právní:** hromadná žaloba Lorne v. Fractyl (SDNY, podána 21. 8. 2026, období 1/2025–1/2026) kvůli tvrzením o účinnosti Revity a REMAIN-1 [Fakt, [10-Q](https://www.sec.gov/Archives/edgar/data/0001572616/000119312526458318/guts-20260930.htm)].

## Broker views a zmínky

| Datum | Instituce | Co říká | Odkaz do logu |
|---|---|---|---|
| 17. 11. 2026 | GS | US outlook 2027: diverzifikace přes Health Care, biopharma pozitivně – GUTS jen nepřímo (sektorový kontext, ne jmenovitá zmínka) | research/log/2026-11.md · GS 17. 11. |
| 10/2026 | Craig-Hallum | Po 6M datech cíl 48 → 5 USD, placebo-adjustovaný výsledek pod očekáváním | web: [MedCity News](https://medcitynews.com/2026/10/fractyl-healths-revita-meets-six-month-trial-goal-but-shares-fall-63/) |

## Deník změn

| Datum | Změna | Zdroj |
|---|---|---|
| 28. 12. 2026 | **Deep dive v1.** Signál 🟡 → ⚡ Ke zvážení: vystoupit (nízká priorita). Scénáře 0,09 / 0,66 / 1,71 USD (51/29/20 %), vážený cíl 0,58 USD = −8 % p. a. vs. požadovaných 30–40 %, hranice Buy 0,39 USD. Rámec pozice 0–0,25 %, dnes 0,04 %, Michal 0 %. Close 24. 12. **0,6892 USD** (+1,25 %, market cap 9,14 mil.). Nové poznatky: covenant odhadem v 2–3/2027 přijde dřív než 12M data, ATM ukončen 6. 4. 2026, Nantahala snížil z 9,99 na 6,91 %, nový ředitel Wartell za 40 tis. USD měsíčně, cíle HCW 24 (7. 12.) a Canaccord 40 USD (13. 11.) vs. MS 4 USD. Refresh po 12M datech nebo financování, nejpozději 4. 3. 2027 | [deep-dive-v1.md](deep-dive-v1.md), [Massive](https://massive.com/quote/guts.md) |
| 24. 12. 2026 | Close 22. 12. 0,7264 (−5,8 %), **23. 12. 0,6807 USD (−6,3 %)**, od weekly −11,9 %. Zprávu jsem nenašel, pravděpodobně tax-loss selling (MS 11. 12.) [Odhad]. Bid je dál pod 1 USD (lhůta Nasdaq 9. 3. 2027). Signál beze změny | [eoddata](https://www.eoddata.com/stockquote/NASDAQ/GUTS.htm) |
| 8. 12. 2026 | 7. 12. tříletá data z německého real-world registru Revita (nižší váha i HbA1c, bez kontrolní skupiny) – podpůrná, ne pivotní data [Fakt]. Akcie vnitrodenně ~0,71 USD (−6,6 % proti 0,7603). Signál beze změny | [StockTitan](https://www.stocktitan.net/overview/GUTS/) |
| 5. 12. 2026 | **Nasdaq (8-K 4. 12.):** Hearings Panel 1. 12. povolil další listing na Nasdaq Global Market **do 9. 3. 2027** pod podmínkou, že akcie do té doby uzavře na ≥1 USD aspoň 10 obchodních dní po sobě (plus průběžné zprávy o plánu). 9. 3. 2027 je podle panelu maximum jeho diskrece. Po splnění roční „Panel Monitor“. K tomu **dvě nové výzvy:** MVLS pod 50 mil. USD (30. 11.) a MVPHS pod 15 mil. USD (3. 12.), lhůta do 1. 6. 2027, alternativa přechod na Nasdaq Capital Market. Reverse split 8-K nezmiňuje (poslední 1:12 účinný 2. 10. 2026). Akcie kolem 0,69–0,71 USD, ke splnění chybí cca +40–45 % [Odhad]. Signál 🟡 beze změny: panel nerozhodl o delistingu (to by byl 🔴 spouštěč), ale riziko je časově ohraničené a bez katalyzátoru (12M data REMAIN-1 v 1Q27) nejspíš neprojde bez dalšího splitu [Názor] | [SEC 8-K](https://www.sec.gov/Archives/edgar/data/1572616/000119312526488409/guts-20261130.htm), [secwatch](https://secwatch.observer/filing/0001193125-26-488409) |
| 18. 11. 2026 | Založen dossier (onboarding), signál 🟡 Sledovat, quartr_id 16403 ověřen | [Quartr](https://web.quartr.com/m/companies/16403) |
| 18. 11. 2026 | Novinky 11.–18. 11.: výsledky 3Q26 + 10-Q (going concern, panel Nasdaq bez rozhodnutí, covenant), +11,27 % 13. 11. 2026 | [Quartr Q3 2026](https://web.quartr.com/m/events/729202), [Gotrade](https://www.heygotrade.com/en/us-stock/guts/) |
| 19. 11. 2026 | 18. 11. close 1,08 USD (+11,9 %), první close nad 1 USD od 27. 10.; bez zprávy či filingu. Pro obnovení compliance obvykle ≥ 10 seancí s bidem ≥ 1 USD, panel má ale vlastní diskreci [Odhad]; rozhodnutí panelu zatím nepadlo. Q4 2026 výsledky 3. 3. 2027 (Quartr). Signál beze změny | [Seeking Alpha](https://seekingalpha.com/symbol/GUTS), [StockTitan](https://www.stocktitan.net/overview/GUTS/), [Quartr](https://web.quartr.com/m/events/763805) |
| 21. 11. 2026 | 20. 11. close 0,82 USD (−14,6 % d/d; close 19. 11. byl 0,96, ne 1,08 → za dva dny −24 %), rozpětí 0,78–0,97, firemní zpráva nedohledána. Pozadí: Nasdaq panel nerozhodl, hrozí porušení covenantu min. likvidity do 1Q27, vysoké riziko emise. Pozice 0,1 % (zanedbatelná). Signál 🟡 beze změny | briefs/alerts/2026-11-21.md, [financialcontent](https://www.financialcontent.com/quote/NQ:GUTS/historical) |
| 20. 12. 2026 | Dohledány ceny: **17. 12. close 0,78 USD (+14,9 % z 0,68)** bez dohledané firemní zprávy (v předchozích bězích nezachyceno kvůli zastaralé ceně 0,6595), 18. 12. close **0,7723 (−0,9 %)**. Proti týdennímu souhrnu 14. 12. (zastaralá cena ~0,65) cca +18 %. Pozice ~0,05 % portfolia (65 Kč), bid dál pod 1 USD (lhůta Nasdaq 9. 3. 2027). Signál 🟡 beze změny, bez alertu (pohyb mimo okno běhu, baseline weekly zastaralá, zanedbatelná váha) – do týdenního souhrnu 21. 12. | [tgmcharts](https://tgmcharts.com/stocks/GUTS/price-history), [financialcontent](https://www.financialcontent.com/quote/NQ:GUTS) |

## Zdroje

- Quartr – firma: https://web.quartr.com/m/companies/16403
- Quartr – Q3 2026 (event, summary, transcript): https://web.quartr.com/m/events/729202
- Quartr – 10-Q 3Q26: https://web.quartr.com/m/documents/3992204 · earnings release: https://web.quartr.com/m/documents/3992205
- Quartr – study update REMAIN-1 6M (16. 10. 2026): https://web.quartr.com/m/events/774177
- Quartr – corporate presentation 11/2026: https://web.quartr.com/m/documents/4636646
- SEC 10-Q 3Q26: https://www.sec.gov/Archives/edgar/data/0001572616/000119312526458318/guts-20260930.htm
- Massive (cena 17. 11. 2026, 52W, insideři): https://massive.com/quote/guts
- Gotrade (close 13. 11. 2026): https://www.heygotrade.com/en/us-stock/guts/
- StockTitan (filingy 10–11/2026): https://www.stocktitan.net/overview/GUTS/
- MedCity News (reakce na 6M data): https://medcitynews.com/2026/10/fractyl-healths-revita-meets-six-month-trial-goal-but-shares-fall-63/
- Public.com (konsenzus): https://public.com/stocks/guts/forecast-price-target
- Deep dive v1 (28. 12. 2026): deep-dive-v1.md, výpočty valuation-v1.py (všechny další zdroje v kroku 14)
