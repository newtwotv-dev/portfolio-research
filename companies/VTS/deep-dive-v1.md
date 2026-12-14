# Deep dive: Vitesse Energy (VTS) – v1 – 14. 12. 2026

_Claude Doc: https://claude.ai/artifact/9BuFddieGTfVpvEYRcSDBw_

## Verdikt

- **Signál:** 🔴 **Teze oslabena** + ⚡ **ke zvážení vystoupit nebo výrazně redukovat.** Dividenda 1,75 USD není krytá volným cash flow ani při dnešní ropě a dluh roste. Model ukazuje očekávaný výnos \~1–2 % ročně včetně dividend proti požadovaným 12–14 %. \[Názor/Odhad, Python\]
- **Teze v jedné větě:** Trh vidí 13,8% dividendový výnos zajištěný hedgem do 2030. Hedge ale zamyká ropu za \~68–72 USD, tedy pod úrovní, kterou dividenda potřebuje. FCF po capexu pokryl dividendu v 2025 jen z \~54 % a v 9M 2026 z \~68 %. Model dává break-even WTI pro plné krytí dividendy \~89 USD v 2027 a \~81 USD v 2028. Dividenda se tak dnes platí z revolveru a škrt nebo ředění je spíš otázka času. \[Fakt/Odhad, Quartr, Python\]
- **Scénáře (horizont 2 roky, cíl k 12/2028 = EV/EBITDA × EBITDA 2029 − čistý dluh + vyplacené dividendy):** bear **7,20 USD** (−43 %, 30 %) · base **14,04 USD** (+11 %, 50 %) · bull **19,39 USD** (+53 %, 20 %). **Vážený 13,06 USD = +3 % za 2 roky, \~1,4 % p. a.** \[Odhad, Python\]
- **Požadovaný výnos 12–14 % p. a.** Laťku splňuje cena pod \~10,0–10,4 USD. Hranice Buy (+50 %) je \~8,7 USD. \[Odhad, Python\]
- **Pozice:** Tomáš **\~2,0 %** (9,43 ks, nákupka 21,56 USD, dnes −41 % bez dividend). Michal nedrží. Pozice je malá, takže chyba v tezi portfolio nepoloží. Kapitál ale může jinde pracovat lépe. \[Odhad, `tools/portfolio.py`\]
- **Co by mě přesvědčilo zůstat:** guidance 2027 (1. 3. 2027) s FCF krytím dividendy při stripu, prodej nebo spojení firmy (VTS je malý a levný na EBITDA) nebo WTI trvale nad \~85 USD.

*Verze v1. Cena pro výpočty **12,70 USD** (close 11. 12. 2026, −7,2 % s ropou, nové 52W minimum; [IR Vitesse](https://ir.vitesse-vts.com/stock-data/quote)). `state/prices.json` měl zastaralých 13,69 USD, opraveno. Ex-dividend 15. 12. (0,4375 USD, výplata 31. 12.). Výpočty v `companies/VTS/valuation-v1.py`.*

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
| --- | --- | --- |
| Sektor | Oil & Gas E&P, převážně non-operated podíly (Bakken/Williston, Powder River, DJ Basin) \[Fakt\] | [Quartr](https://web.quartr.com/m/companies/14225) |
| HQ, listing | Greenwood Village (Colorado), NYSE od spin-offu z Jefferies (leden 2023) \[Fakt\] | [SEC 10-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000009/vitesse-20251231.htm) |
| Cena, 52W | **12,70 USD**, 52W 12,67–22,91 USD, za rok −41 % \[Fakt\] | [6ix](https://6ix.com/stock/nyse-vts/vitesse-energy-inc), [IR](https://ir.vitesse-vts.com/stock-data/quote) |
| Market cap / EV | **544 mil. USD** (42,80 mil. akcií), EV **\~734 mil. USD** \[Fakt/Odhad, Python\] | [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm) |
| Tržby | FY 2025: 274,0 mil. USD. 9M 2026: 241,4 mil. \[Fakt\] | [Quartr](https://web.quartr.com/m/documents/2976720), dossier |
| Marže Q3 2026 | upr. EBITDA 47 % (39,3/83,0), EBIT \~20 %, FCF 11 % (9,4). GAAP ztráta −36,4 mil. z nerealizovaných derivátů \[Fakt/výpočet\] | [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm) |
| Net debt / EBITDA | **1,3×** (čistý dluh 189,9 mil., upr. EBITDA TTM 149,6 mil.), cíl ≤ 1,0× \[Fakt\] | tamtéž |
| EV/EBITDA, výnos | EV/upr. EBITDA TTM **4,9×**, dividendový výnos **13,8 %** \[Odhad, Python\] | Python, [IR](https://ir.vitesse-vts.com/stock-data/quote) |
| Insideři | \~12 %. Za 12 měsíců 5 insiderů prodalo za 9,4 mil. USD, 3 koupili za 2,0 mil. \[Fakt\] | dossier, [Massive](https://massive.com/quote/vts) |
| CEO / CFO | Jamie Benard / James Henderson \[Fakt\] | [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm) |
| Konsenzus | 3× Strong Buy, 1× Hold (EODHD, 10. 12.). Cíl \~21,5 USD (Yahoo, 11/2026) \[Fakt\] | [6ix](https://6ix.com/stock/nyse-vts/vitesse-energy-inc), dossier |
| Likvidita | medián \~0,49 mil. ks denně ≈ 8,6 mil. USD. **Průměrná** \[Fakt/Odhad\] | [6ix](https://6ix.com/stock/nyse-vts/vitesse-energy-inc) |
| RSI 14 | nedohledán (akcie na 52W minimu, pravděpodobně přeprodaná) | – |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** Tomášova pozice na T212 (9,43 ks za 21,56 USD), dividendová sázka na ropu. \[Fakt, `config/portfolio.yaml`\]
- **Proč je cena tam, kde je:** Od začátku roku −25 % (k 2. 12.), 11. 12. dalších −7,2 % na nové minimum, když WTI spadla o 6 % na \~77 USD. \[Fakt, [Seeking Alpha](https://seekingalpha.com/article/4974648-vitesse-energy-stock-12-percent-yield-hedged-into-2030-i-am-buyer), [IR](https://ir.vitesse-vts.com/stock-data/quote), log 2026-12 · Hawkeye 11. 12.\] Dividenda byla v 2026 jednou snížena (2,50 → 1,75 USD), produkce r/r klesá (Q3 −7 %, ropa −14 %) a FCF v Q3 nepokryl dividendu. \[Fakt, dossier\]
- **Trh:** Bakken je zralá pánev s plateau produkce. Banky čekají normalizaci ropy v 2027 (GS WTI 70 USD koncem 2027, MS Brent UW, Gavekal pochybuje o přežití OPEC). Krátkodobě drží cenu geopolitika (Írán, Hormuz). \[Fakt, log 2026-11 · GS 15. 11., MS 15. 11., log 2026-12 · Gavekal 11. 12.\]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Optimisté (konsenzus 3× Strong Buy, cíl \~21,5 USD; autor na Seeking Alpha 3. 12.) vidí \~12–14% výnos „zajištěný do 2030“, levné EV/EBITDA \~5× a akretivní akvizice pod 3× EBITDA. \[Fakt, [6ix](https://6ix.com/stock/nyse-vts/vitesse-energy-inc), [Seeking Alpha](https://seekingalpha.com/article/4974648-vitesse-energy-stock-12-percent-yield-hedged-into-2030-i-am-buyer), dossier\] Cena (−41 % za rok, výnos 13,8 %) už ale ukazuje, že trh čeká škrt dividendy. \[Odhad\]

**Co si myslím já:** Hedge chrání EBITDA, ne dividendu. Swapy na 2027 (1,77 mil. bbl za 68,42 USD) a 2028 (1,74 mil. bbl za 71,63) zamykají \~57 % a \~47 % ropy na cenách, při kterých FCF po capexu dividendu nepokryje. \[Fakt/Odhad, [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm), Python\] Historie to potvrzuje. V 2025 bylo FCF 49,3 mil. USD a dividendy 92,1 mil. V 9M 2026 FCF \~37,7 mil. a dividendy \~56 mil. \[Fakt, [Quartr](https://web.quartr.com/m/documents/2976720), dossier\] Rozdíl kryje revolver, proto páka vzrostla na 1,3× (cíl ≤ 1×). Model ukazuje, že při WTI 70–76 zůstane krytí \~75–78 % a čistý dluh vzroste k \~1,4× EBITDA do konce 2028. \[Odhad, Python\]

**Kde je trh vedle:** Býci čtou hedge jako ochranu dividendy, ve skutečnosti ale omezuje upside z vyšší ropy (v bull scénáři hedge stojí 42 mil. USD v 2027). Dividendu zachrání jen WTI trvale nad \~85–89 USD, nebo ji firma sníží či začne platit akvizice akciemi (Powder River v březnu 2026 za 35 mil. USD v akciích). \[Fakt/Odhad, [SEC 8-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000008/a4q2025earningspressreleas.htm), Python\]

**Závěr:** Variant perception existuje, ale je **negativní**: hlavní riziko není ropa samotná, ale dividendová politika, kterou firma bez dluhu neufinancuje. Edge pro držení není. \[Názor\]

## Krok 3 – byznys model

**Co firma dělá:** Kupuje menšinové pracovní podíly (průměr \~3,5 % WI) ve vrtech, které vrtají a provozují jiní. Má podíly v 8 700+ vrtech u 30+ operátorů, hlavně ve Willistonu (Bakken), dál v Powder River a DJ Basin. Akvizicí Luceru získala i vlastní operatorství (\~18 % produkce). Firma má jen \~33 zaměstnanců. \[Fakt, dossier ([Quartr](https://web.quartr.com/m/sources/s231708245284150966790)), [SEC 10-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000009/vitesse-20251231.htm)\]

**Jak vydělává:** prodej ropy a plynu ze svého podílu. Produkce je ze 60 % ropa, ale ropa dělá \~90 % tržeb, takže firma je sázka na WTI. \[Fakt, dossier\]

**Jednotková ekonomika (Q3 2026):**

| Položka | Hodnota |
| --- | --- |
| Produkce | 16 824 Boe/d (60 % ropa), r/r −7 % |
| Realizace ropy bez / s hedgem | 82,56 / 68,33 USD/bbl (hedge −14,23) |
| Realizace plynu bez / s hedgem | 1,73 / 2,06 USD/Mcf |
| LOE | 12,42 USD/Boe (+12 %, poruchy na operovaných vrtech) |
| Produkční daně | 4,84 USD/Boe |
| G&A | 3,19 USD/Boe |
| D&C capex 2026 (guidance) | 80–90 mil. USD (dřív 65–80) |

Zdroj: [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm). \[Fakt\]

**Rezervy:** Proven rezervy k 31. 12. 2025 činily 47,8 mil. Boe (64 % ropa, 71 % developed). PV-10 byla 472,7 mil. USD při SEC ceně WTI 66,01 USD. EV \~734 mil. USD je \~1,55× PV-10. Trh tedy platí za neprokázané lokality a akvizice 2026 nebo počítá s ropou nad 66 USD. \[Fakt/Odhad, [SEC 10-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000009/vitesse-20251231.htm), Python\]

**Zajištění (otevřené k 30. 9. 2026):**

| Rok | WTI swapy | Collary WTI | Podíl ropy (odhad) |
| --- | --- | --- | --- |
| 2027 | 1,77 mil. bbl za 68,42 USD | 0,35 mil. bbl, 56,30–66,15 | \~57 % |
| 2028 | 1,74 mil. bbl za 71,63 USD | – | \~47 % |
| 2029 | 1,04 mil. bbl za 67,68 USD | – | \~28 % |
| 2030 | 0,04 mil. bbl za 64,74 USD | – | \~1 % |

Zdroj: [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm), podíl Python (při 17 000 Boe/d, 60 % ropa). \[Fakt/Odhad\]

**Moat:** Žádný klasický. Výhodou jsou nízké režie, diverzifikace přes operátory a data z tisíců vrtů pro výběr projektů. Nevýhodou je, že tempo vrtání a náklady řídí jiní: tři operátoři dělají 46 % tržeb. Jde o price takera v zralé pánvi. \[Fakt/Názor, dossier ([Quartr](https://web.quartr.com/m/sources/s67015826359))\]

## Krok 4 – finance

| Rok | Tržby (mil. USD) | EBITDA (Quartr) | Čistý zisk | OCF | Capex | FCF | Dividendy | Krytí |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2022 | 300,1 | 186,8 | 118,9 | 147,0 | 84,1 | 63,0 | – (spin-off) | – |
| 2023 | 233,9 | 116,6 | −19,7 | 141,9 | 120,7 | 21,3 | 65,6 (58,0 dle 10-K) | \~32 % |
| 2024 | 242,0 | 141,3 | 21,1 | 155,0 | – | – | 63,6 | – |
| 2025 | 274,0 | 146,5 (upr. 179,3) | 25,3 | 170,3 | 121,0 | **49,3** | **92,1** | **\~54 %** |
| 9M 2026 | 241,4 | upr. Q3 39,3 | Q3 −36,4 | Q3 39,4 | – | **\~37,7** | **\~56** | **\~68 %** |

Zdroj: [Quartr financials](https://web.quartr.com/m/documents/2976720), [SEC 10-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000009/vitesse-20251231.htm), [SEC 8-K FY25](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000008/a4q2025earningspressreleas.htm), dossier (Q1–Q3 FCF 12,0 / 16,3 / 9,4). Quartr standardizovaná EBITDA se liší od upravené EBITDA firmy (deriváty, akciové odměny). \[Fakt/výpočet\]

**Kvalita zisku:** GAAP výsledek je šum z přeceňování derivátů (Q3 −46,6 mil. nerealizovaně). Smysluplná metrika je FCF po capexu proti dividendě. Ta je od spin-offu **trvale pod 100 %**. Rozdíl se financuje dluhem a od 2026 i akciemi (Powder River za 35 mil. USD v akciích). \[Fakt/Názor, [SEC 8-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000008/a4q2025earningspressreleas.htm)\]

**Přechodné vs. strukturální:** Přechodné: poruchy a workovery v Q3 (LOE +12 %), jen měsíc DJ akvizice v Q3. Strukturální: pokles produkce ropy (Q3 r/r −14 %), vyšší capex na udržení produkce (80–90 mil.) a hedge pod tržní cenou. \[Fakt/Názor, dossier\]

**Model 2027–2028** (17 000 Boe/d, LOE 11,5 USD/Boe, capex 85 mil. ročně, dividenda 1,75 USD):

| WTI 2027 / 2028 | EBITDA 2027 | FCF 2027 | Krytí dividendy 2027 | Čistý dluh konec 2028 |
| --- | --- | --- | --- | --- |
| 60 / 58 (bear, dividenda od 2028 1,00) | 134 | 36 | 47 % | 237 (1,7×) |
| 76 / 70 (base) | 156 | 58 | 78 % | 226 (1,4×) |
| 88 / 82 (bull) | 172 | 73 | 98 % | 189 (1,1×) |

Break-even WTI pro FCF ≥ dividenda: **\~89 USD (2027), \~81 USD (2028)**. Zdroj: `valuation-v1.py`. \[Odhad, Python\]

## Krok 5 – alokace kapitálu

- **Priority managementu:** 1. dividenda, 2. organický capex, 3. akvizice (development, pak PDP), 4. splácení dluhu. Buyback 60 mil. USD schválen, nevyužívá se. \[Fakt, dossier ([Quartr](https://web.quartr.com/m/sources/s73899154983))\]
- **Dividenda:** 2,50 USD → 1,75 USD v 2026, 17. kvartální výplata v řadě 31. 12. Hedging řídí podle ceny, při které „distribuovatelný cash flow“ pokryje dividendu. \[Fakt, dossier, [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm)\]
- **Akvizice 2026:** Powder River za 35 mil. USD v akciích (březen), DJ Basin za 25,9 mil. hotově z revolveru (září). Management je označuje za akretivní (pod 3× EBITDA). \[Fakt, [SEC 8-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000008/a4q2025earningspressreleas.htm), [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm), dossier\]
- **Hodnocení:** Pořadí priorit (dividenda před dluhem) je při trvale nekryté dividendě chyba. Emise akcií pod cenou NAV na akvizice by ředila. Akcie pod 13 USD při 13,8% výnosu dělá platbu akciemi drahou. \[Názor\]

## Krok 6 – rozvaha

| Položka (30. 9. 2026) | Hodnota |
| --- | --- |
| Revolver (čerpáno) | 190,5 mil. USD |
| Hotovost | 0,65 mil. USD |
| Likvidita | 85,2 mil. USD |
| Borrowing base / commitments | 290 mil. USD (z 275 v říjnu 2026) |
| Čistý dluh / upr. EBITDA TTM | 1,3× (cíl ≤ 1,0×) |

Zdroj: [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm). Revolver (Wells Fargo) je zajištěný téměř všemi aktivy ([SEC 10-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000009/vitesse-20251231.htm)). \[Fakt\]

**Čtení:** Páka je zatím zvladatelná, ale celý dluh je revolver s borrowing base, kterou banky přehodnocují podle cen ropy (obvykle na jaře a na podzim). Při WTI kolem 60 USD by base mohla klesnout právě ve chvíli, kdy firma potřebuje revolver na dividendu. Likvidita 85 mil. USD je zhruba jedna roční dividenda. \[Fakt/Názor\]

## Krok 7 – vlastnická struktura a governance

- **Vlastnictví:** žádný kontrolní akcionář, insideři drží \~12 %. Zbytek jsou instituce a retail (dividendový titul). Podrobný seznam velkých držitelů jsem v tomto běhu nedohledal. \[Fakt, dossier ([Quartr](https://web.quartr.com/m/sources/s331801172513821447695))\]
- **Insider transakce:** za 12 měsíců do 4. 12. 2026 prodalo 5 insiderů akcie za 9,4 mil. USD na volném trhu a 3 nakoupili za 2,0 mil. Čisté prodeje jsou při „levné“ akcii varovný signál. \[Fakt/Názor, [Massive](https://massive.com/quote/vts)\]
- **Vazby na Jefferies:** Ze spin-offu (13. 1. 2023) zůstávají Separation and Distribution Agreement, Tax Matters Agreement a povinnost odškodnit Jefferies. Nejde o provozní vazbu, ale o podmíněné závazky. \[Fakt, [SEC 10-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000009/vitesse-20251231.htm)\]
- **Management:** CEO Jamie Benard, CFO James Henderson. Malý tým (\~33 lidí) s nízkými režiemi (G&A 3,19 USD/Boe). Na Q3 callu se otázce krytí dividendy z FCF přímo nevěnovali, CFO vysvětloval jen páku. \[Fakt/Názor, dossier, [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm)\]
- **Auditor:** ve zdrojích tohoto běhu není. Doplnit z 10-K. \[Fakt\]

**Závěr:** Governance bez výrazných problémů. Slabinou je kapitálová politika, která dává dividendu před rozvahu, a čisté prodeje insiderů. \[Názor\]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní alternativa v USD \~7–8 % ročně. \[Odhad\]

**Faktory specifické pro VTS:**

1. **Price taker na ropě (↑ +2 pb):** \~90 % tržeb z ropy, banky čekají v 2027 normalizaci. \[Fakt, dossier, research log\]
2. **Páka přes revolver s borrowing base (↑ +1 pb):** 1,3× a roste, base se přehodnocuje podle cen ropy. \[Fakt/Názor\]
3. **Nekrytá dividenda a kapitálová politika (↑ +1 pb):** riziko škrtu nebo ředění. \[Odhad, Python\]
4. **Velikost a závislost na operátorech (↑ +0,5 až +1 pb):** market cap \~544 mil. USD, tempo vrtání řídí jiní, tři operátoři 46 % tržeb. \[Fakt, dossier\]
5. **Hedge a diverzifikace vrtů (↓ −0,5 až −1 pb):** \~57 % ropy 2027 zajištěno, 8 700+ vrtů. \[Fakt/Odhad\]

**Implikovaný požadovaný výnos: 12–14 % p. a.** (včetně dividend). Komoditní riziko a páka převažují nad stabilitou ze zajištění. \[Názor\]

**Horizont: \~2 roky (do 12/2028).** Do té doby budou dvě guidance (2027 a 2028) a přehodnocení borrowing base a doběhne většina hedge na 2027–28. Banky čekají normalizaci ropy do konce 2027. \[Fakt/Názor, dossier ([Quartr](https://web.quartr.com/m/events/772987))\]

## Krok 9 – valuace

**Násobky a NAV:**

- EV/upr. EBITDA TTM **4,9×**, EV/PV-10 **\~1,55×** (PV-10 472,7 mil. USD při WTI 66, bez akvizic 2026). \[Odhad, Python, [SEC 10-K](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000009/vitesse-20251231.htm)\]
- FCF yield base 2027 \~10,7 % (58/544 mil.) je **nižší než dividendový výnos 13,8 %**. GS (6. 11.) vidí americké E&P levné i při mid-cycle 73/68 USD Brent/WTI s FCF yield \~14 %, tedy VTS není levnější než sektor. \[Odhad, Python, log 2026-11 · GS 6. 11.\]
- Non-op peers (Northern Oil & Gas, Granite Ridge): aktuální násobky jsem v tomto běhu neověřil. \[Fakt\]

**Reverse pohled:** Cena 12,70 USD při base cash flow odpovídá \~4,5× EBITDA 2029 po započtení vyplacených dividend. Trh tedy už počítá s WTI kolem 70 a se zachovanou produkcí. Upside nabízí jen vyšší ropa, a tu hedge z poloviny odkrajuje. \[Odhad, Python\]

**Scénáře (cíl k 12/2028 = násobek × EBITDA 2029 − čistý dluh + vyplacené dividendy):**

| Scénář | P | WTI 2027 / 2028 | Dividenda | Čistý dluh 2028 | EV/EBITDA | Cíl (USD) | 2 roky | p. a. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bear | 30 % | 60 / 58 | 1,75 → 1,00 od 2028 | 237 | 3,5× | **7,20** | −43 % | −25 % |
| Base | 50 % | 76 / 70 | 1,75 | 226 | 4,5× | **14,04** | +11 % | +5 % |
| Bull | 20 % | 88 / 82 | 1,75 | 189 | 5,0× | **19,39** | +53 % | +24 % |
| **Vážený** |  |  |  |  |  | **13,06** | **+3 %** | **+1,4 %** |

- **Bear:** normalizace ropy (Gavekal: OPEC se rozpadá, MS Brent UW), škrt dividendy, páka 1,7× a nižší borrowing base.
- **Base:** GS cesta ropy (průměr 2027 \~78, konec 2027 70), produkce plochá, dividenda držená na dluh.
- **Bull:** geopolitická prémie (Írán, Hormuz) drží ropu vysoko, dividenda téměř krytá a firma se oddlužuje.

Zdroj: `companies/VTS/valuation-v1.py`. \[Odhad\]

**Proti požadovanému výnosu:** vážený \~1,4 % p. a. je hluboko pod 12–14 %. Laťku splňuje cena pod \~10,0–10,4 USD, Buy pod \~8,7 USD. Ani po −41 % tedy akcie levná není, protože pokles kopíruje zhoršení cash flow. \[Odhad, Python\]

## Krok 9b – co píšou analytici

**Přímé zmínky:** V research logu VTS jmenovitě není. Agregátor: 3× Strong Buy, 1× Hold (EODHD, 10. 12.), cíl \~21,5 USD (Yahoo, 11/2026). Northland v březnu 2026 Market Perform, cíl 20 → 19 USD. Autor na Seeking Alpha (3. 12.) je kupec kvůli výnosu a hedgi do 2030. \[Fakt, [6ix](https://6ix.com/stock/nyse-vts/vitesse-energy-inc), dossier, [Seeking Alpha](https://seekingalpha.com/article/4974648-vitesse-energy-stock-12-percent-yield-hedged-into-2030-i-am-buyer)\]

**Sektor a témata (#oil, #natgas):**

- GS (15. 11.): WTI průměr 2027 78 USD, konec 2027 70, producentům doporučuje zajištění. GS (11. 12.): frachty drží širší spread Brent–WTI, tedy horší relativní realizaci WTI. \[Fakt, log 2026-11 · GS 15. 11., log 2026-12 · GS 11. 12.\]
- MS: Brent UW, 75 USD ve 4Q27 (15. 11.), US E&P → In-Line (11. 12.). SG: Brent 4Q27 80 USD a geopolitickou prémii drží déle. \[Fakt, log 2026-11 · MS 15. 11., SG 13. 11., log 2026-12 · MS 11. 12.\]
- Gavekal (11. 12.): OPEC nemusí 2027 přežít jako významná síla, což znamená víc nabídky. BCA (2. 11.): tail risk Brent ≥ 150 USD s pravděpodobností 30 %. UBP: energie OW. \[Fakt, log 2026-12 · Gavekal 11. 12., log 2026-11 · BCA 2. 11., UBP 11. 11.\]

**Konsenzus vs. rozpory:** Agregátory s cílem \~21,5 USD jsou zastaralé a v rozporu s cenou i s bankovním konsenzem ropy. Banky se štěpí: medvědí MS a Gavekal, uprostřed GS, býčí UBP a BCA (tail). Pro VTS je klíčové, že i střední cesta GS (WTI 70) nestačí na krytí dividendy. \[Názor, Python\]

**Z grafů:** relevantní graf k VTS v extraktech není. \[Fakt\]

## Krok 10 – base rate check

- **Vysokovýnosové malé E&P s nekrytou dividendou:** v poklesech ropy (2015–16, 2020) sektor dividendy většinou snižoval. VTS už jednou snížil v 2026. Přesnou statistiku jsem nedohledal. \[Názor, dossier\]
- **Non-op konsolidace:** malé non-op firmy s nízkým EV/EBITDA bývají cílem akvizic větších hráčů. To je hlavní ne-ropný upside. \[Názor\]
- **Závěr:** base rate je proti držení dividendy na současné úrovni. \[Názor\]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Škrt dividendy** (pravděpodobný při WTI pod \~80 USD do 2028) a reakce ceny. \[Odhad, Python\]
2. **Cena ropy a konsenzus normalizace 2027** (hedge kryje jen \~57 % / \~47 %). \[Fakt/Odhad\]
3. **Borrowing base a likvidita** (85 mil. USD ≈ roční dividenda). \[Fakt/Názor\]
4. **Pokles produkce a vyšší capex** (ropa r/r −14 %). \[Fakt, dossier\]
5. **Ředění** při akvizicích placených akciemi. \[Fakt/Názor\]
6. **Regulace a infrastruktura** (Dakota Access, demokratický Kongres od 1/2027), **USD/CZK**. \[Fakt, dossier\]

**Nejsilnější protiargument (pro držení):** Akcie je na 52W minimu po −41 % a většina špatných zpráv už může být v ceně. Při 13,8% výnosu stačí, aby ropa zůstala kolem 80 USD (geopolitika, BCA tail) nebo aby VTS koupil větší konsolidátor za 6–7× EBITDA, a celkový výnos je +30–50 %. Prodej na minimu je klasická chyba. \[Názor\]

## Krok 12 – conviction a velikost pozice

- **Conviction v negativní tezi: střední.** Matematika krytí dividendy je jasná, načasování škrtu a cesta ropy ne. \[Názor\]
- **Rámec Tomáš: 0–1 %.** Dnes \~2,0 %, tedy nad rámcem. \[Odhad, `tools/portfolio.py`\]
- **Doporučení:** ⚡ **ke zvážení vystoupit, případně redukovat na polovinu.** Uvolněný kapitál má v portfoliu lepší použití (např. NU s váženým \~20 % p. a. podle deep dive v2). Pokud chceš zůstat kvůli opci na ropu nebo převzetí, pak max. 1 % a vystoupit při oznámení škrtu dividendy nebo při páce nad 1,5×. Ex-dividend je 15. 12. Z pohledu valuace je jedno, jestli prodáš před ním, nebo po něm (cena o dividendu klesne). \[Názor\]
- **Michal:** nedrží. \[Fakt\]

## Krok 13 – katalyzátory a monitoring

| Kdy | Událost | 🟢 Potvrdí (zůstat) | 🔴 Vyvrátí (odejít) |
| --- | --- | --- | --- |
| 15. 12. 2026 | ex-dividend / record date 0,4375 USD (výplata 31. 12.) | – | – |
| Q1 2027 | rozhodnutí o vlastním vrtání (Lucero) | návratnost nad capexem bez růstu dluhu | vyšší capex financovaný revolverem |
| jaro 2027 | přehodnocení borrowing base | base drží 290 mil. | snížení base |
| **1. 3. 2027** | [výsledky Q4 2026 a guidance 2027](https://web.quartr.com/m/events/772987) | FCF po capexu ≥ dividenda při stripu, páka ≤ 1,1×, produkce ≥ 17 MBoe/d | FCF pod dividendou, páka ≥ 1,4×, další akvizice v akciích |
| průběžně | WTI, Írán/Hormuz, OPEC | WTI trvale > 85 USD | WTI trvale < 70 USD |
| průběžně | M&A v non-op sektoru | nabídka na VTS | – |

Zdroj: dossier, [SEC Q3](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm), Python. \[Fakt/Názor\]

**KPI do dossieru:**

1. FCF po capexu / dividenda (laťka ≥ 100 %, dnes \~68 % v 9M 2026).
2. Čistý dluh / upr. EBITDA (laťka ≤ 1,1×, ostrá hranice 1,5×) a likvidita (dnes 85 mil.).
3. Produkce a podíl ropy (laťka ≥ 17 MBoe/d, 60 %).
4. LOE/Boe (zpět pod \~11,5 USD).
5. Hedge book: objem a cena swapů na 2028–2029.
6. Insider transakce.

**Cenové hranice:** pod \~10 USD by akcie splnila laťku 12–14 % p. a. (ke zvážení znovu). Hranice Buy je \~8,7 USD. \[Odhad, Python\]

## Krok 14 – zdroje

- **SEC a Quartr:** [8-K Q3 2026](https://www.sec.gov/Archives/edgar/data/0001944558/000194455826000055/a3q2026earningspressreleas.htm) · [8-K FY 2025](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000008/a4q2025earningspressreleas.htm) · [10-K FY 2025](https://www.sec.gov/Archives/edgar/data/1944558/000194455826000009/vitesse-20251231.htm) · [Quartr – firma](https://web.quartr.com/m/companies/14225) · [Quartr – FY 2025](https://web.quartr.com/m/documents/2976720) · [Quartr – Q4 2026 (1. 3. 2027)](https://web.quartr.com/m/events/772987)
- **Cena a trh:** [IR Vitesse 11. 12.](https://ir.vitesse-vts.com/stock-data/quote) · [6ix](https://6ix.com/stock/nyse-vts/vitesse-energy-inc) · [Massive (insideři)](https://massive.com/quote/vts) · [Seeking Alpha 3. 12.](https://seekingalpha.com/article/4974648-vitesse-energy-stock-12-percent-yield-hedged-into-2030-i-am-buyer)
- **Research log a repo:** log 2026-11 (BCA 2. 11., GS 6. 11., UBP 11. 11., SG 13. 11., GS a MS 15. 11.), log 2026-12 (GS 11. 12., MS 11. 12., Gavekal 11. 12., Hawkeye 11. 12.), `companies/VTS/dossier.md`, `tools/portfolio.py`
- **Nedostupné v tomto běhu:** násobky non-op peers (NOG, GRNT), seznam velkých akcionářů, auditor, RSI 14, cena 14. 12.

## Krok 15 – uložení

`[Analýza uložena: companies/VTS/deep-dive-v1.md]` · výpočty `companies/VTS/valuation-v1.py` · dossier, `universe.yaml` (`last_deep_dive`), `state/prices.json` (VTS 12,70 USD) a fronta v `state/state.json` aktualizovány. VTS jde do `refresh_queue` k výsledkům Q4 2026 a guidance 2027 (1. 3. 2027), dřív při změně dividendy.
