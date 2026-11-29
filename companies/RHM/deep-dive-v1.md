# Deep dive: Rheinmetall (RHM) – v1 – 29. 11. 2026

_První ve frontě deep dive (odloženo z 28. 11. kvůli alertu). Verze v1, předchozí verze neexistuje. Cena pro výpočty **791,10 EUR** (Xetra close 27. 11. 2026, +3,32 %, den CMD; víkend 28.–29. 11. bez obchodování, `state/prices.json`). Váhy `tools/portfolio.py` k 27. 11. (kurzy ČNB 27. 11.). Výpočty v `companies/RHM/valuation-v1.py`. Analýza je „po CMD, před Arminiem a před guidance 2027“._

## Verdikt

- **Signál:** 🟡 **Sledovat: držet, nepřikupovat** (beze změny od CMD). U Michala navíc ⚡ **ke zvážení redukovat k ~5 %**, a to postupně do síly nebo nejpozději po výsledcích 11. 3. 2027 (důvody v kroku 12). [Názor]
- **Teze v jedné větě:** Trh i sell-side čtou RHM po propadu o 60 % jako „levnou obranu za 16× zisku 2027“. Na reportovaném zisku odvozeném z guidance ale RHM stojí ~28× 2026E a ~22× 2027E (můj base) a reverse DCF ukazuje, že cena 791 EUR už počítá s tržbami 2030 ~31 mld. EUR při marži 19,5 %, tedy zhruba s novými cíli managementu po malé srážce. Upside proto potřebuje víc než splnění cílů: obrat cash conversion v 2027 (Arminius a záloha, vrchol capexu) a důkaz, že růst po 2030 nekončí. [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 11/2028 = forward P/E × EPS 2029E + dividendy):** bear **420 EUR** (−47 %, 25 %) · base **1 024 EUR** (+29 %, 50 %) · bull **1 406 EUR** (+78 %, 25 %). **Vážený cíl 968 EUR = +22 % za 2 roky, ~10,6 % p. a.** Vážený DCF při ke 10,5 % vychází jen ~706 EUR. [Odhad, Python]
- **Požadovaný výnos 11–13 % p. a.** Vážený výnos je těsně **pod spodní hranicí** a daleko od hranice Buy (+50 % váženě by vyžadovalo cenu ~**646 EUR**, tedy pod 52W minimem ~692 EUR). Laťku 11 / 12 / 13 % p. a. splňuje cena pod ~786 / 772 / 758 EUR. [Odhad]
- **Velikost pozice:** Tomáš: rámec **6–9 %** (conviction nízká–střední), dnes **9,9 %**, tedy mírně nad rámcem. Obrana celkem 26 % > limit 25 %, limit ale řešit primárně přes CSG (viz `companies/CSG/deep-dive-v1.md`), ne přes RHM. Michal: rámec **3–5 %**, dnes **10,3 %**, tedy převážený 2–3× a jeho největší jednotlivá akcie. [Názor]
- **Co rozhodne:** podpis Arminius (1Q27, cena po auditu OCCAR), Q4/FY 2026 a guidance 2027 (**11. 3. 2027**: obrat pracovního kapitálu, net financial debt aspoň poloviční, tedy ≤1,45 mld. EUR), přejímky munice v 1H27 a tempo německých zakázek 2027 (rozpočet obrany 139,4 mld. EUR schválen 27. 11.).

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Aerospace & Defense: obrněná vozidla (Boxer, Lynx, Puma v JV), munice a zbraně, protivzdušná obrana (Skyranger), digitální systémy a vesmír, od 2026 lodě (NVL). Civilní byznys veden jako ukončované činnosti (IFRS 5) [Fakt] | [Quartr](https://web.quartr.com/m/companies/12480), [Quartr Q3](https://web.quartr.com/m/sources/s74529609271) |
| HQ, listing, ticker | Düsseldorf, Xetra, člen DAX, RHM, ISIN DE0007030009 [Fakt] | dossier, `universe.yaml` |
| Cena, 52W | **791,10 EUR** (27. 11., +3,32 %, 5. růstový den v řadě, nejlepší v DAXu; vnitrodenně až 814). 52W max 1 966 EUR (19. 1. 2026), min **692,30 EUR** (20. 11., close-to-close podle aktiencheck 27. 11.). Jiný článek aktiencheck (26. 11.) uvádí minimum „~675 EUR“ 23. 11. → **rozpor ve zdrojích** (pravděpodobně vnitrodenní vs. close). YTD cca −50 % [Fakt] | [aktiencheck 27. 11.](https://aktiencheck.de/artikel/rheinmetall-aktie-fuenf-gewinntage-in-folge-738-millionen-aus-rumaenien-jetzt), [aktiencheck 27. 11. (52W)](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-2030-ziele-gekappt-analysten-kursziele-von-900-bis), [aktiencheck 26. 11.](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-konsens-kursziel-bei-rund-1277-euro-kurs-bei-770-was), [Der Aktionär](https://www.deraktionaer.de/artikel/aktien/bundeshaushalt-2027-beschlossen-diese-aktien-profitieren-von-den-556-milliarden-euro-20454448.html) |
| Akcie, market cap | 46,67 mil. akcií ([StockAnalysis](https://stockanalysis.com/quote/etr/RHM/statistics/), data 26. 10.); Quartr diluted FY2025 46,66 mil. ([Quartr](https://web.quartr.com/m/documents/3048447)). Convertible plně zkonvertován v 2026 ([Quartr CMD](https://web.quartr.com/m/sources/s76083267298891983191275)). **Market cap 36,9 mld. EUR** [Fakt/výpočet] | výpočet |
| EV | Net financial debt 2,90 mld. (30. 9.) + penze 0,26 + menšiny účetně 0,83 → **EV ~40,9 mld. EUR**. Menšiny berou 14,6 % zisku, tržně implikovaná hodnota menšin je ~6,3 mld., pak EV ~46,4 mld. [Fakt/Odhad] | [Quartr rozvaha Q3](https://web.quartr.com/m/sources/s56020651950), [Quartr P&L Q3](https://web.quartr.com/m/sources/s55894003110), `valuation-v1.py` |
| Tržby | FY2025 **9,94 mld. EUR** (pokračující činnosti), TTM 3Q26 **12,25 mld.**, 9M 2026 8,38 mld. (+38 %). Guidance FY2026 ~13,2 mld. [Fakt/výpočet] | [Quartr FY2025](https://web.quartr.com/m/documents/3048447), [Quartr P&L Q3](https://web.quartr.com/m/sources/s55894003110) |
| Marže | Hrubá FY2025 47,1 %. EBIT FY2025 17,0 %, provozní výsledek (adj.) FY2025 18,5 %, 9M 2026 16,0 % (EBIT 14,1 %). Čistá (pokrač. činnosti, akcionáři RHM) 9M 8,0 %. Operating FCF 9M **−1,70 mld. (−20 % tržeb)**, cash conversion −127 % [Fakt/výpočet] | [Quartr FY2025](https://web.quartr.com/m/documents/3048447), [Quartr Q3 summary](https://web.quartr.com/m/events/535888), [Quartr P&L](https://web.quartr.com/m/sources/s55894003110) |
| Násobky | EV/tržby 2026E 3,1×, EV/provozní výsledek 2026E 16,8× (účetní menšiny) / 19,0× (tržní). P/E na konsenzus (aktiencheck 26. 11.: EPS 33,35 / 47,98 / 65,79) **23,7× / 16,5× / 12,0×** (2026–28). P/E na můj reportovaný EPS 2026E 28,2 EUR (z guidance, kalibrováno na 9M) **28,1×** [Fakt/Odhad, výpočet] | [aktiencheck 26. 11.](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-konsens-kursziel-bei-rund-1277-euro-kurs-bei-770-was), `valuation-v1.py` |
| Net debt / EBITDA | **1,08×** LTM, equity ratio 28,3 % (30. 9.). Moody's Baa1, výhled pozitivní [Fakt] | [Quartr](https://web.quartr.com/m/sources/s70565067119), [Quartr CMD](https://web.quartr.com/m/sources/s73763208212500981522225) |
| Free float / insideři | **~100 % free float** (finanzen.net 99,74 %), bez kontrolního akcionáře. Největší: Vanguard 3,0 %, Fidelity 2,8 %, NBIM 2,3 %, BlackRock 2,3 % (bez data). CEO Papperger koupil 6. 11. akcie za ~804 EUR (objem neznám) [Fakt] | [finanzen.net](https://www.finanzen.net/unternehmensprofil/rheinmetall), dossier, briefs/alerts/2026-11-18.md |
| CEO / CFO | Armin Papperger (CEO od 2013) / Klaus Neumann. Předseda dozorčí rady Ulrich Grillo [Fakt] | [finanzen.net](https://www.finanzen.net/unternehmensprofil/rheinmetall), [unternehmerblatt](https://unternehmerblatt.de/rheinmetall/) |
| IR | [ir.rheinmetall.com](https://ir.rheinmetall.com/) | |
| Konsenzus | 22 analytiků: 17 Kaufen / 5 Halten / 0 Verkaufen, průměrný cíl **~1 236–1 326 EUR** podle zdroje (rozpětí 900 Berenberg – 1 650 DB). Po CMD bez škrtů: JPM 1 150, Jefferies 1 100, RBC 1 300, SRH 1 050 → 1 000 [Fakt] | [aktiencheck 27. 11.](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-2030-ziele-gekappt-analysten-kursziele-von-900-bis), [4investors 27. 11.](https://www.4investors.de/nachrichten/boerse.php?sektion=stock&ID=193658) |
| Likvidita | Průměr 20 dní ~191 tis. akcií na Xetra (StockAnalysis, 26. 10.) → při 791 EUR ~150 mil. EUR denně jen na Xetra. Vzhledem k velikosti **nadprůměrná** (DAX titul) [Fakt/Odhad] | [StockAnalysis](https://stockanalysis.com/quote/etr/RHM/statistics/) |
| RSI 14 | **Neověřeno** (denní řadu za 14+ dní nemám). Po pěti růstových dnech z 52W minima (+14 %) odhaduji ~50–60, tedy neutrální. Technicky je cena pod 50 i 200denním průměrem, odpor ~771 už prorazila, trendový obrat analytici kreslí nad ~884 EUR [Odhad/Fakt] | [aktiencheck 27. 11.](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-2030-ziele-gekappt-analysten-kursziele-von-900-bis) |
| Beta | 0,48 (5Y, StockAnalysis 26. 10.) [Fakt] | [StockAnalysis](https://stockanalysis.com/quote/etr/RHM/statistics/) |

## Krok 1 – zdroj a kontext idey

Stávající pozice u obou: Tomáš t212 (prům. nákupka 808,22 EUR, dnes −2,1 %), Michal t212 (1 064,05 EUR, dnes −25,7 %). Data nákupů v repu nejsou, dossier vznikl při onboardingu 19. 11. 2026. [Fakt, `config/portfolio.yaml`, `tools/portfolio.py`]

**Proč je cena tam, kde je (−60 % z lednového maxima):** [Fakt, zdroje u bodů]
- **Leden 2026:** maximum 1 966 EUR při ambici 50 mld. tržeb 2030 (CMD 2025) a P/E sektoru ~30× (log 2026-11 · GS 25. 11.).
- **Během roku:** dvě snížení výhledu 2026 (14,0–14,5 → 13,7–14,2 → ~13,2 mld., marže ~19 → ~18,5 %), zrušená fregata F126 (−2,1 mld. backlogu), posun Arminius do 2027, pomalé přejímky munice a výbuch v Murcii ([Quartr Q3 outlook](https://web.quartr.com/m/sources/s75447063042), [Quartr CMD](https://web.quartr.com/m/sources/s288598115175787947877)).
- **5.–6. 11.:** po Q3 −16 až −17 % za den ([euronews](https://www.euronews.com/2026/11/05/rheinmetall-shares-plunge-more-than-17-after-profit-warning-over-order-delays)). Pak série škrtů cílů (GS 2 100 → 1 350, BofA downgrade na Neutral 900, Berenberg 900) a 11. 11. read-across z CSG (RHM −6,9 %, dossier).
- **19.–20. 11.:** Bernstein zpochybnil délku muničního cyklu (drony, doplnění zásob ~3 roky), minimum 692 EUR (house-views · Bernstein 19. 11.).
- **23.–27. 11.:** pět růstových dní (+14 %): RBC a Barclays před CMD tvrdily, že reset je v ceně, a CMD 27. 11. přinesl cíl 2030 33–37 mld. při konsenzu ~35,6 mld. ([Quartr CMD](https://web.quartr.com/m/sources/s301136823620473575896), dossier). Týž den Bundestag schválil rozpočet 2027 s obranou **139,4 mld. EUR (+29 %)** ([Der Aktionär](https://www.deraktionaer.de/artikel/aktien/bundeshaushalt-2027-beschlossen-diese-aktien-profitieren-von-den-556-milliarden-euro-20454448.html)).

**Trh a výhled:** Poptávku táhne evropské přezbrojení: rozpočet obrany Německa 2027 139,4 mld. EUR, z toho 55,8 mld. na nákupy ([Der Aktionär](https://www.deraktionaer.de/artikel/aktien/bundeshaushalt-2027-beschlossen-diese-aktien-profitieren-von-den-556-milliarden-euro-20454448.html)). Německé zakázky ale v 2026 běží annualizovaně jen ~80–85 mld. EUR proti cíli ~118 mld. (log 2026-11 · MS 23. 11.). Backlog RHM je 78,0 mld. EUR (+38 % r/r, 95 % NATO a partneři) a víc než 70 % tržeb 2027–28 je zasmluvněno ([Quartr Q3](https://web.quartr.com/m/events/535888), [Quartr CMD](https://web.quartr.com/m/sources/s57718859435241130299897)). [Fakt] [Názor] Do 2028 je růst tržeb zhruba vidět. Hlavní spor je, co přijde po 2030: management mluví o dlouhém cyklu, Bernstein a SRH AlsterResearch čekají po 2030 stagnaci až pokles (SRH: vrchol 34,4 mld. v 2030, pak ~29 mld. v 2033, [4investors](https://www.4investors.de/nachrichten/boerse.php?sektion=stock&ID=193658)).

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Po resetu cílů je „špatná zpráva v ceně“ (RBC, Jefferies) a RHM je levný na ~16× konsenzu EPS 2027 proti ~20× sektoru (GS 25. 11.) a proti 18–20× US primes (finanzen.net 13. 11.). Sell-side má 17 z 22 Buy a průměrný cíl ~1 280 EUR (+60 %). Cena je tedy podle konsenzu hluboko pod hodnotou. [Fakt]

**Co si myslím já:**
1. **„16× 2027“ je opticky levné, ve skutečnosti ne.** Konsenzus EPS v agregátorech (33,35 / 47,98 / 65,79 na 2026–28) nesedí s guidance. Z 9M (provozní výsledek 1,339 mld. → EPS z pokračujících činností 14,40) vychází ~10,75 EUR EPS na každou 1 mld. provozního výsledku. Guidance 2026 (2,44 mld.) tak dává **EPS 2026E ~28 EUR** (před PPA ~30), ne 33. Menšiny berou 14,6 % zisku (JV ve vozidlech), daň ~27 %. Konsenzus 2027 (48 EUR) by potřeboval provozní výsledek ~4 mld., tedy tržby ~21 mld. (+60 %), což je mimo cestu k 33–37 mld. v 2030. Na můj base EPS 2027 (36 EUR) je P/E **~22×**. [Fakt: [Quartr P&L](https://web.quartr.com/m/sources/s55894003110); Odhad: `valuation-v1.py`]
2. **Cena už počítá s cíli po malé srážce.** Reverse DCF (equity, operating FCF podle definice RHM po úrocích a daních, ke 10,5 %, terminál 2 %) implikuje **tržby 2030 ~31 mld. EUR při marži 19,5 %**, nebo ~34 mld. při 18 %. Pokud po 2030 přijde pokles (−4 % ročně 3 roky, Bernstein/SRH), cena potřebuje **~42 mld. v 2030**, tedy nad horní hranicí cílů. Cíle managementu (35 mld. / 20 %) dávají ~904 EUR bez poklesu a ~679 EUR s poklesem po 2030. [Odhad, Python]
3. **Úzké hrdlo je cash, ne poptávka.** Konverze byla v 2025 66 %, v 2026 má být „>0 %“ a cíl je >50 % až jako tříletý průměr v 2030 ([Quartr Q3 outlook](https://web.quartr.com/m/sources/s75447063042), [Quartr CMD](https://web.quartr.com/m/sources/s52944219303)). Zásoby vzrostly o 1,5 mld. na ~7 mld. EUR a capex má v 2027 vrchol ~10 % tržeb ([Quartr CMD CFO](https://web.quartr.com/m/sources/s68523898534586556798818), [otázka Oxcap](https://web.quartr.com/m/sources/s50418729684690525867704)). Na P/E akcie levná vypadá, na FCF ne. Proto je base DCF (756 EUR) pod cenou, i když P/E metoda dává +29 %. [Fakt/Názor]

**Proč je trh (sell-side) vedle a kde ne:** Sell-side kotví na konsenzu EPS, který po dvou škrtech výhledu zřejmě ještě není přepočtený, a na sektorovém P/E z doby, kdy byl cyklus „nekonečný“. Kde má trh pravdu: viditelnost tržeb do 2028 je výjimečná (backlog 78 mld., německý rozpočet +29 %), rozvaha je investment grade a CMD poprvé po roce nesklamalo. **Variant perception je mírná a spíš opatrná** („férově oceněno, ne levné“), ne kontrariánsky býčí. Informační výhodu nemám, edge je interpretační (přepočet EPS a reverse DCF). Analýza pokračuje. [Názor]

## Krok 3 – byznys model

- **Co dělá:** systémový dodavatel pozemní obrany s přesahem do vzduchu, moře, vesmíru a softwaru („all-domain systems integrator“). Vydělává na dlouhých státních kontraktech (výroba proti zálohám a milníkům), na munici (opakovaná spotřeba, nejvyšší marže) a stále víc na servisu a náhradních dílech, které mají do 2030 víc než ztrojnásobit ([Quartr CMD](https://web.quartr.com/m/sources/s55504200965)). [Fakt]
- **Reporting:** pět segmentů, KPI jsou provozní výsledek (adj. EBIT; od 2027 přejmenování kvůli IFRS 18, dopad do ±2 %), nominace (objednávky vč. čerpání rámcových smluv), backlog („Rheinmetall Backlog“ vč. očekávaných odvolávek) a cash conversion (operating FCF / provozní výsledek) ([Quartr CMD](https://web.quartr.com/m/sources/s49926747106265959282549), [Quartr slidy](https://web.quartr.com/m/sources/s69049706440)). [Fakt] [Názor] „Backlog“ včetně rámcových smluv nadsazuje jistotu. Pevné objednávky tvoří 70 %.

**Segmenty (mld. EUR / provozní marže):** [Fakt]

| Segment | 2025 | 9M 2026 | Guidance 2026 | Cíl 2030 (CMD) |
|---|---|---|---|---|
| Vehicle Systems | 4,99 / 11,7 % | 3,90 / 12,0 % | 5,8–5,9 / ~12 % | 11–13 / 10–12 % |
| Weapon & Ammunition | 3,53 / 29,3 % | 2,71 / 23,4 % | 4,4–4,5 / 28–29 % | 10–12 / 28–30 % |
| Air Defence | 0,77 / 17,4 % | 0,73 / 18,5 % | 1,0–1,1 / ~19 % | 3,0–3,5 / 20–22 % |
| Digital Systems | 1,77 / 13,0 % | 1,33 / 8,9 % | 2,2–2,3 / ~12 % | 7–9 / 17–18 % |
| Naval Systems (NVL od 2026) | – | 0,68 (7M) / 10,5 % | 1,0–1,2 / 10–11 % | 3,5–4,0 / 12–14 % |
| **Skupina** | **9,94 / 18,5 %** | **8,38 / 16,0 %** | **~13,2 / ~18,5 %** | **33–37 / ~20 %** |

Zdroje: [Quartr Q3 outlook](https://web.quartr.com/m/sources/s75447063042), [Quartr Q3 summary](https://web.quartr.com/m/events/535888), [Quartr CMD segmenty](https://web.quartr.com/m/sources/s53746120032).

**Sektorové KPI (obrana):**

| KPI | Hodnota | Komentář | Zdroj |
|---|---|---|---|
| Backlog | 78,0 mld. EUR (30. 9.), +38 % r/r, pevné 70 % (58 % před rokem), 95 % NATO | od začátku roku +20 %, cíl 100 mld. do konce 2026 bez Arminius nereálný | [Quartr](https://web.quartr.com/m/sources/s83848219915) |
| Nominace / book-to-bill | Q3 2,89 mld. (−13 % r/r), 9M 19,13 mld. (+19,5 %) → **9M B2B ~2,3×** | kvartálně volatilní, závisí na velkých kontraktech | [Quartr](https://web.quartr.com/m/sources/s56148483215), výpočet |
| Krytí tržeb | víc než 70 % tržeb 2027–28 zasmluvněno, po podpisu Arminius ~90 % vozidel i v 2030 | podle managementu | [Quartr CFO](https://web.quartr.com/m/sources/s57718859435241130299897), [CEO](https://web.quartr.com/m/sources/s71629838824050275686606) |
| Kapacita munice | SMArt 155 / dělostřelecké náboje: plán **1,5 → 1,0–1,1 mil. ks**, ~90 % dlouhý dostřel. Prach 1 700 → ~4 200 t | méně kusů, vyšší cena (krátký dostřel 2 000–2 500 EUR, dlouhý 5 000–6 000 EUR) | [Quartr](https://web.quartr.com/m/sources/s298753388005780354029), dossier |
| Pracovní kapitál | ~2,2 mld. (Q3), zásoby 6,79 mld. (+1,5 mld. r/r), závazky ze smluv (zálohy) 6,67 mld. | Q4 má přinést obrat | [Quartr rozvaha](https://web.quartr.com/m/sources/s56020651950) |
| Replacement cost kapacity | prachárna ~800 mil. EUR (CEO), do kapacit pro Arminius ~800 mil. | bariéra vstupu i riziko utopených nákladů | [Quartr CEO](https://web.quartr.com/m/sources/s69969255156041392119214), [Quartr](https://web.quartr.com/m/sources/s328577641871436567078) |

**Moat:** [Názor]
- **Pro:** národní šampion s kapacitou munice a prachu, kterou nikdo nepostaví rychle (prachárna ~800 mil. EUR). Instalovaná báze vozidel (Boxer, Puma, Lynx, Leopard komponenty) dává desetiletí servisu. Evropské preference („buy European“) a integrace s Bundeswehrem (digitalizace TaWAN, satelity SATCOMBw).
- **Proti:** zákazník je monopsonní stát s cenovými audity (Arminius, OCCAR) a politickým tlakem na ceny (finanzen.net 16. 11.). Ve standardní 155mm munici roste konkurence a ceny klesají (CSG, Ukrajina vyrábí sama). Software a drony jsou pro RHM nové území s novými hráči (Helsing, Destinus). Moat je **silný v kapacitách a instalované bázi, slabší v cenové síle**.

**Produkt a recenze (zákazníci jako proxy):** Rumunsko čerpá rámec na 298 Lynx (66 ks za ~738 mil. EUR 27. 11.), Maďarsko Lynx, Itálie program Panther/Lynx, Německo a Nizozemsko další opce na Caracal/Jackal, Skyranger v Belgii a dalších zemích (dossier, [Quartr CMD](https://web.quartr.com/m/sources/s78590456510721210331584), [Quartr Q3](https://web.quartr.com/m/events/535888)). Bundeswehr zadal v dubnu 2026 kontrakt v řádu miliardy EUR na loitering munici FV-014 ([Quartr](https://web.quartr.com/m/sources/s49644121002)) a US Army testuje prototypy XM30 ([Quartr](https://web.quartr.com/m/events/535888)). Kritika: Bernstein (19. 11.) a Gavekal (23. 11.) tvrdí, že drony berou dělostřelectvu roli. CEO to odmítá a drony vidí jako doplněk s potenciálem 1–1,5 mld. EUR proti 4 mld. v dělostřelectvu ([Quartr](https://web.quartr.com/m/sources/s70654803818764230951996)). [Fakt/Názor]

## Krok 4 – finance

**Roky (mld. EUR, Quartr):**

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | TTM 3Q26 |
|---|---|---|---|---|---|---|---|---|
| Tržby | 6,26 | 5,88 | 5,66 | 6,41 | 7,18 | 9,75 | 9,94* | 12,25* |
| EBIT | 0,51 | 0,09 | 0,59 | 0,75 | 0,90 | 1,48 | 1,68 | – |
| EBIT marže | 8,2 % | 1,5 % | 10,5 % | 11,8 % | 12,5 % | 15,2 % | 17,0 % | – |
| Čistý zisk (akcionáři) | 0,35 | −0,03 | 0,29 | 0,47 | 0,54 | 0,72 | 0,70 | – |
| Zředěné EPS (EUR) | 7,77 | −0,62 | 6,72 | 10,82 | 12,07 | 15,96 | 15,16 | – |
| CFO | 0,60 | 0,45 | 0,69 | 0,17 | 0,74 | 1,72 | 2,00 | – |
| Capex | 0,29 | 0,24 | 0,27 | 0,35 | 0,40 | 0,73 | 0,87 | – |
| CFO − capex | 0,31 | 0,22 | 0,42 | −0,18 | 0,35 | 0,99 | 1,12 | 9M26: −1,73 |

\* 2025 a TTM jen pokračující činnosti (civil v IFRS 5). Roky do 2024 jsou původně vykázané včetně civilu, růst 2025 proti nim tedy není srovnatelný (Quartr uvádí +28,8 % na srovnatelné bázi). Čistý zisk 2025 nese −0,34 mld. z ukončovaných činností. [Fakt, Quartr: [2025](https://web.quartr.com/m/documents/3048447), [2024](https://web.quartr.com/m/documents/2215598), [2023](https://web.quartr.com/m/documents/2215605), [2022](https://web.quartr.com/m/documents/2215615), [2021](https://web.quartr.com/m/documents/2215622), [2020](https://web.quartr.com/m/documents/2215631), [2019](https://web.quartr.com/m/documents/2215640); 9M26 [cash flow](https://web.quartr.com/m/sources/s55191034166); výpočty]

**Kvartály 2026 (mil. EUR, pokračující činnosti):** Q1 tržby 1 938 / EBIT 224 · Q2 3 289 / 562 · Q3 3 149 / 515 (provozní výsledek 553, 17,5 %). 9M provozní výsledek 1 339 (16,0 %), zisk akcionářům z pokrač. činností 671, menšiny 115. [Fakt, [Quartr Q1](https://web.quartr.com/m/documents/3294581), [Q2](https://web.quartr.com/m/documents/3674190), [Q3 P&L](https://web.quartr.com/m/sources/s55894003110)]

- **Kvalita zisku:** [Fakt/Názor]
  - **Menšiny 14,6 % zisku** (9M: 115 z 786 mil.) jsou u RHM nezvykle velké, takže akcionářům připadá ~85 % konsolidovaného zisku. Vozidla (část v JV s menšinovými partnery) rostou nejrychleji, podíl menšin tedy spíš neklesne. [Fakt: Quartr; Názor]
  - **Úpravy:** rozdíl provozního výsledku a EBIT 9M 160 mil. (PPA, zvláštní položky), Q3 +55 mil. PPA a −18 mil. zvláštní položky ([Quartr](https://web.quartr.com/m/sources/s83555959805)). Dividenda se počítá ze zisku před PPA ([Quartr](https://web.quartr.com/m/sources/s56067646177)).
  - **Q4 2026 musí být rekordní:** z guidance plyne Q4 tržby ~4,82 mld. (+24 % r/r proti Q4 2025 3,88 mld.) a provozní výsledek ~1,10 mld. (marže ~22,9 % proti ~26,9 % v Q4 2025). Skupinově to vypadá splnitelně. **W&A ale potřebuje v Q4 ~1,75 mld. tržeb při marži ~36 %** (9M 2,71 mld. / 23,4 %, guidance 4,4–4,5 / 28–29 %), a to stojí na přejímkách munice. Tady hrozí třetí škrt. [Odhad, výpočet z guidance]
  - **Cash conversion:** 2025 66,2 % (operating FCF ~1,2 mld.), 9M 2026 −127 % (−1,70 mld.). Pracovní kapitál spolkl 2,0 mld. CFO čeká, že net financial debt (2,90 mld.) se do konce roku **aspoň zpoloviní** a konverze bude „výrazně nad 0 %“ ([Quartr CFO](https://web.quartr.com/m/sources/s73639168607434752931720), [CFO](https://web.quartr.com/m/sources/s55933320147079202266337)). [Fakt]
  - **Daň** 9M 27,1 %, úroky 9M 108 mil. (r/r +61 %) rostou s dluhem ([Quartr P&L](https://web.quartr.com/m/sources/s55894003110)). [Fakt/výpočet]
- **Přechodné vs. strukturální:** Přechodné jsou posun Arminius (~300 mil. tržeb a záloha do 2027), přejímky munice (zákaznická testovací kapacita) a rumunské zálohy, které přišly až v říjnu. Strukturální jsou F126 (~300 mil. ročně), nižší cílová kapacita munice, nižší marže vozidel (10–12 % v 2030 vs. 12 % dnes), ukrajinská továrna (nejspíš nebude) a odvolávky z rámcových smluv „pod úrovní před dvěma lety“ ([Quartr CMD](https://web.quartr.com/m/sources/s44354207053), [Quartr Q3](https://web.quartr.com/m/sources/s284003979904509318148), [CEO](https://web.quartr.com/m/sources/s57546644319085370050221)). [Fakt/Názor]
- **Guidance:** 2026 ~13,2 mld. / ~18,5 % / konverze >0 % / capex >1 mld. Guidance 2027 až v 1Q27. Cíle 2030 33–37 mld. / ~20 % / kladný FCF a tříletá konverze >50 % ([Quartr](https://web.quartr.com/m/sources/s52944219303), [Quartr](https://web.quartr.com/m/sources/s306872777837547077497)). [Fakt]

## Krok 5 – alokace kapitálu

- **Capex:** 9M 643 mil. (7,1 % tržeb), na 2026 cíl 8–9 % tržeb. Cash capex intensity má klesnout z ~10 % (2026e) na ~5 % v 2030 ([Quartr CMD summary](https://web.quartr.com/m/events/683576), [Quartr slidy](https://web.quartr.com/m/sources/s47817755610)). Analytik Oxcap na CMD uvedl vrchol capexu v 2027 na ~10 % tržeb (až ~2 mld. EUR), CFO to nerozporoval, ale ani nepotvrdil ([Quartr](https://web.quartr.com/m/sources/s50418729684690525867704)). → **rozpor** 8–9 % vs. ~10 % pro 2026. Investice do munice se teď škálují jen při potvrzené poptávce ([Quartr CFO](https://web.quartr.com/m/sources/s67812180078944367343880)). [Fakt] [Názor] Disciplína (méně kapacit munice) je pozitivní pro cash, negativní pro bull scénář.
- **Dividenda:** 35–40 % zisku před PPA. FY2025 DPS 11,50 EUR (vyplaceno 535 mil.), má dál růst. Buyback jen jako možnost, prioritou je investment grade ([Quartr](https://web.quartr.com/m/sources/s56067646177), [Quartr CF](https://web.quartr.com/m/sources/s55191034166)). Konsenzus DPS 13,72 / 19,75 / 26,36 EUR (2026–28, aktiencheck 26. 11.). [Fakt]
- **M&A:** Expal (Španělsko, munice, 2023, odliv na akvizice 1,06 mld. v CF 2023 podle [Quartr](https://web.quartr.com/m/documents/2215605)), NVL (lodě, 2026) a podíl v loděnici Mangalia s MSC (138 mil.). Za 9M 2026 odteklo na akvizice 1,10 mld. EUR ([Quartr CF](https://web.quartr.com/m/sources/s55191034166)). Implikovaný násobek NVL přesně spočítat nejde, protože cenu ani tržby NVL před akvizicí v podkladech nemám. Hrubě: 1,10 mld. (horní mez, odliv zahrnuje i jiné položky) proti provoznímu výsledku Naval 2026e ~0,11–0,13 mld. (guidance 1,0–1,2 mld. × 10–11 %) dává ~9–10× EBIT 2026e bez synergií a ~2,0–2,6× cílového EBIT 2030 (3,5–4,0 mld. × 12–14 %) se synergiemi a růstem. [Odhad] Další M&A podle CEO jen „za správnou cenu“, zaměření na digitalizaci ([Quartr](https://web.quartr.com/m/sources/s67292570804986820238625)). [Fakt]
- [Názor] Alokace je racionální, ale 2024–26 šla hotovost hlavně do zásob a kapacit. Hodnota pro akcionáře přijde až s poklesem capexu po 2027, proto horizont ~2 roky.

## Krok 6 – rozvaha

- **Dluh (30. 9. 2026):** krátkodobé finanční dluhy 2,38 mld. (YE25 0,13 mld.: club deal 1 mld. na NVL a čerpání linek), dlouhodobé 1,16 mld., hotovost 0,64 mld. → **net financial debt 2,90 mld.** Penze jen 0,26 mld. [Fakt, [Quartr rozvaha](https://web.quartr.com/m/sources/s56020651950), [Quartr](https://web.quartr.com/m/sources/s70565067119)]
- **Nástroje:** dluhopis 500 mil. EUR (3,375 %, 5/2031), syndikovaná linka zdvojnásobena na 1,5 mld., convertible plně zkonvertován. Moody's Baa1 s pozitivním výhledem ([Quartr](https://web.quartr.com/m/sources/s43675132633), [Quartr CFO](https://web.quartr.com/m/sources/s73763208212500981522225)). [Fakt]
- **Páka:** net debt / EBITDA 1,08× LTM, equity ratio 28,3 %. Zálohy zákazníků (závazky ze smluv) 6,67 mld. jsou fakticky bezúročné financování od států [Fakt, Quartr]. [Názor] Rozvaha je **solidní**: riziko není solventnost, ale to, že zálohy (Arminius) nepřijdou včas a růst se bude financovat dluhem, což zvedá úroky (9M +61 %) a ubírá prostor pro dividendy.
- Splatnosti: krátkodobé dluhy 2,38 mld. musí refinancovat Q4 cash flow nebo linky. Pokud Q4 zklame, tlak na rozvahu přijde rychle (dossier, riziko 2). [Odhad]

## Krok 7 – vlastnická struktura a governance

- **Akcionáři:** ~100 % free float, žádný kontrolní ani státní akcionář. Největší jsou indexoví a institucionální investoři (Vanguard 3,0 %, Fidelity 2,8 %, NBIM 2,3 %, BlackRock ~3,1 % souhrnně ze dvou entit, data bez datace) [Fakt, [finanzen.net](https://www.finanzen.net/unternehmensprofil/rheinmetall)]. Institucionální vlastnictví 39 % (StockAnalysis 26. 10.).
- **Menšiny v dceřinkách:** 828 mil. EUR vlastního kapitálu menšin a 14,6 % zisku. Spřízněné vztahy jsou hlavně JV s průmyslovými partnery (vozidla, Puma přes PSM, satelity s OHB a ICEYE, loděnice s MSC) [Fakt: [Quartr rozvaha](https://web.quartr.com/m/sources/s56020651950), [Quartr slidy](https://web.quartr.com/m/sources/s66460066070), [Quartr](https://web.quartr.com/m/sources/s209076353218886816570)]. [Názor] Je to ekonomický únik hodnoty pro akcionáře, ne governance problém.
- **Auditor:** Deloitte GmbH od FY2020 bez přerušení, výrok k 2025 bez nálezu ([Quartr](https://web.quartr.com/m/sources/s48971411160), [Quartr](https://web.quartr.com/m/sources/s65322241847)). Změnu auditora jsem nenašel. [Fakt]
- **Management:** Papperger je CEO od 2013, architekt růstu i dvou letošních škrtů výhledu. Jeho komunikace je tradičně optimistická (cíl 50 mld. před rokem, teď 33–37) [Fakt/Názor]. CFO Neumann komunikuje konzervativněji (cash, IG rating).
- **Insider trading:** CEO koupil 6. 11. za ~804 EUR (objem neznám; dossier, briefs/alerts/2026-11-18.md). Prodeje insiderů jsem v podkladech nenašel. [Fakt]
- **Ostatní:** výbuch v Murcii (Expal) se promítl do plánování ([Quartr CMD](https://web.quartr.com/m/sources/s44354207053)). 27. 11. zahynuli při útoku dronu v Kuvajtu dva italští technici, finanční dopad je neznámý ([aktiencheck](https://aktiencheck.de/artikel/rheinmetall-aktie-fuenf-gewinntage-in-folge-738-millionen-aus-rumaenien-jetzt)). [Fakt]
- [Názor] Governance je **standardní pro DAX** a lepší než u CSG (bez kontrolního akcionáře, bez overhangu lock-upu). Slabinou je důvěryhodnost střednědobých cílů.

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** 10Y Bund ~3,0–3,3 % (JPM 3,05 % ve 2Q27, MS 3,10 % 4Q27, themes.md #ecb) plus akciová prémie ~5 %, tedy pasivní evropský index za **~8–8,5 % p. a.** GS čeká u STOXX 600 celkový výnos ~9 % za 12 M (log 2026-11 · GS 13. 11.). [Odhad/Fakt]

**Rizikové faktory specifické pro RHM:**
1. **Důvěryhodnost exekuce a cílů (zvyšuje, +1,5 až +2 p. b.).** Dvě snížení výhledu 2026, ambice 2030 snížena z 50 na 45 a pak na 33–37 mld., F126 zrušena, Arminius posunut a Q4 2026 stojí na W&A marži ~36 %. Trh oprávněně diskontuje každý cíl.
2. **Cash conversion a pracovní kapitál (zvyšuje, +1 až +1,5 p. b.).** 9M operating FCF −1,7 mld., zásoby ~7 mld. a capex na vrcholu v 2026–27. Hodnota v DCF přichází pozdě (terminál ~59 % hodnoty). IG rating a páka 1,1× riziko tlumí.
3. **Délka cyklu a mix munice (zvyšuje, +1,5 až +2 p. b.).** W&A je nejziskovější segment (2025 marže 29 %). Bernstein čeká doplnění zásob jen ~3 roky, SRH vrchol tržeb v 2030, Ukrajina si krátký a střední dostřel vyrábí sama a ceny standardu padají (CSG). Příměří by udeřilo hlavně na sentiment.
4. **Monopsonní zákazník a politika (zvyšuje, +0,5 až +1 p. b.).** Cenové audity (Arminius), kritika cen zbrojařů v Bundestagu, rozpočty PL/SK pod tlakem (Gavekal 26. 11.), skluz německých zakázek proti plánu (MS 23. 11.) a financování Ukrajiny bez dohody (EU summit 26.–27. 11.).
5. **Velikost, likvidita, rozvaha a diverzifikace (snižuje, −1,5 až −2 p. b.).** DAX titul s ~100% free floatem, Baa1 pozitivní, backlog 78 mld. z 95 % NATO, pět segmentů a rozpočet obrany Německa 2027 +29 %. Akcie nepotřebuje prémii za nelikviditu ani governance.

**Závěr:** Čistá prémie +3 až +4,5 p. b. dává **požadovaný výnos 11–13 % p. a.** Spodní hranice platí, pokud Arminius podepíše v 1Q27 a Q4 potvrdí obrat cash. Horní hranice platí, dokud trvá třetí riziko škrtu (Q4 W&A) a spor o délku cyklu. Proti CSG (14–18 %) je laťka nižší díky kvalitě rozvahy a governance. V portfoliu s 26 % obrany bych pod 11 % nešel, protože riziko je korelované s CSG, TKMS a SMSH. [Názor]

**Horizont: ~2 roky (do 11/2028).** Mezikroky jsou Arminius (1Q27), FY2026 a guidance 2027 (11. 3. 2027), přejímky munice a Q1/H1 2027. Teze se potvrdí až výsledky FY2027 (~3/2028) a H1 2028: ukážou, jestli konverze roste k ~40 % a jestli tržby jdou po cestě k 30+ mld. Ocenění v cíli je na forward zisk 2029E. [Odhad]

## Krok 9 – valuace

**Peers** [Fakt, data k různým dnům. Většina peers je z konce října a od té doby EU obrana dál klesla, takže jejich násobky jsou dnes spíš nižší]

| Firma | Proč srovnávat | P/E | EV/EBITDA | Zdroj |
|---|---|---|---|---|
| **RHM** | – | konsenzus 23,7× / 16,5× / 12,0× (2026–28); na můj reportovaný EPS 28,1× 2026E, **21,8× 2027E** (base) | ~17× EV/provozní výsledek 2026E | výpočet, [aktiencheck](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-konsens-kursziel-bei-rund-1277-euro-kurs-bei-770-was) |
| Renk | pohony tanků (Leopard, Puma), německý peer | 20,7× / 15,7× (2026e/27e, 13. 11.) | 16,2× TTM (23. 10.) | [finanzen.net](https://www.finanzen.net/ratgeber/news/ruestungsaktien-warum-fallen-die-kurse-obwohl-der-staat-aufruestet-16-11-2026-01/), CSG deep dive |
| Hensoldt | senzory a elektronika (Digital/Air Defence) | 56,6× / 38,9× (13. 11.) | 28,6× (10/2026) | [finanzen.net](https://www.finanzen.net/ratgeber/news/ruestungsaktien-warum-fallen-die-kurse-obwohl-der-staat-aufruestet-16-11-2026-01/), CSG deep dive |
| Leonardo | diverzifikovaná obrana, JV s RHM v Itálii | 18,6× fwd (26. 10.) | 12,7× (26. 10.) | CSG deep dive ([StockAnalysis](https://stockanalysis.com/quote/bit/LDO/statistics/)) |
| BAE Systems | munice, vozidla UK/US | 22,4× fwd (26. 10.) | 14,8× (26. 10.) | CSG deep dive ([StockAnalysis](https://stockanalysis.com/quote/lon/BA/statistics/)) |
| Thales | elektronika, protivzdušná obrana | 20,4× fwd (29. 11.) | – | [valueinvesting.io](https://valueinvesting.io/HO.PA/metric/forward-pe) |
| Saab | protivzdušná obrana, rakety | 37,0× fwd (10/2026) | 28,0× | CSG deep dive |
| KNDS | Leopard, Boxer (partner RHM v ARTEC) | nekotovaná, IPO v 7/2026 odloženo, investoři odmítali ocenění nad 12 mld. EUR (FT) | – | [meta-defense](https://meta-defense.fr/en/2026/07/02/knds-delays-ipo-suspends-paris-frankfurt/), [TradingView/Reuters](https://www.tradingview.com/news/reuters.com,2026:newsml_L6N43210M:0-knds-struggles-to-convince-investors-to-back-ipo-at-12-billion-plus-valuation-ft-reports/) |
| **CSG** | munice 155 mm (přímý konkurent), v portfoliu | **10,1×** 2026E (JPM EPS 0,92, při 9,32 EUR) | 7,6× TTM | `companies/CSG/deep-dive-v1.md` |
| US primes | LMT / GD / NOC / RTX | 18,2× / 19,6× / 18,1× / 24,5× (2027e, 13. 11.) | – | [finanzen.net](https://www.finanzen.net/ratgeber/news/ruestungsaktien-warum-fallen-die-kurse-obwohl-der-staat-aufruestet-16-11-2026-01/) |
| Koš EU obrany (GS) | sektor | 20× 12M fwd, 18,4× 24M fwd (85. percentil), EPS +21 %, PEG ~0,85 vs. US ~1,8 | – | log 2026-11 · GS 25. 11. |

Čtení [Názor]: Na konsenzus je RHM ~20 % pod košem GS (16,5× vs. 20×) a pod US primes. Na přepočtený reportovaný zisk (~22× 2027E) je ale zhruba na úrovni sektoru. Dlouhodobý průměr P/E evropské obrany je 19,6× (HANetf podle finanzen.net). Proti CSG (10×) má RHM prémii ~2×, kterou ospravedlňuje rozvaha (1,1× vs. 2,4× páka), free float a diverzifikace. Řada peers (Hensoldt, Saab) je dražší, protože jde o elektroniku a rakety, kde se drony a cyklus munice tolik nepromítají.

**Reverse DCF** (equity DCF: operating FCF = provozní výsledek × cash conversion podle definice RHM, tedy po úrocích a daních; menšiny 14,6 %; Q4 2026 +1,45 mld. podle CFO; po 2030 růst 10/7/5/3/2 %; terminální konverze 65 %; g 2 %) [Odhad, Python]
- Cena 791 EUR implikuje **tržby 2030 ~31,1 mld. při marži 19,5 % (ke 10,5 %)**, 26,7 mld. při ke 9,5 % a 35,8 mld. při ke 11,5 %. Při marži 18 % jde o 33,8 mld. (ke 10,5 %).
- Pokud po 2030 přijde pokles −4 % ročně po 3 roky (Bernstein/SRH), cena implikuje 42,5 mld. v 2030 (ke 10,5 %), tedy nad horní hranicí cílů.
- Cíle managementu (35 mld. / 20 %): **1 043 / 904 / 794 EUR** při ke 9,5 / 10,5 / 11,5 %. S poklesem po 2030 vychází 776 / 679 / 602 EUR.
- **Trh tedy počítá s cíli po malé srážce a s pokračujícím růstem po 2030.** Žádná kapitulace v ceně není. Akcie je levná jen na P/E, které ignoruje nízkou konverzi v růstové fázi.

**DCF podle scénářů** (stejná metoda): bear 299 · base **756** · bull 1 013 EUR při ke 10,5 % (base 870 / 666 při ke 9,5 / 11,5 %). **Vážený DCF 812 / 706 / 623 EUR** při ke 9,5 / 10,5 / 11,5 %. Terminál tvoří 55–63 % hodnoty. [Odhad, Python]

**Tři scénáře** (cíl k 11/2028 = forward P/E × EPS 2029E, plus dividendy z FY2026 a FY2027. EPS = (provozní výsledek − PPA 0,15 − úroky) × (1 − 27,5 %) × (1 − 14,6 % menšiny) / 46,67 mil. akcií, kalibrováno na 9M 2026) [Odhad, Python]

| Scénář | P | Tržby 2027 / 28 / 29 / 30 (mld.) | Marže 27→30 | EPS 2027 / 2029 | P/E | Cíl | Výnos (2 r. / p. a.) | Klíčový předpoklad |
|---|---|---|---|---|---|---|---|---|
| Bear | 25 % | 15,2 / 17,5 / 19,5 / 21,0 | 17,5 → 16,0 % | 29,3 / 36,1 | 11× | **420 EUR** | −47 % / −27 % | Arminius dál posunut nebo podepsán s velkou slevou, odvolávky munice stagnují a ceny tlačí CSG i Ukrajina, příměří zchladí rozpočty CEE, německé zakázky dál zaostávají. W&A marže k ~22 %, konverze 20–40 %, de-rating k „vrcholu cyklu“ (CSG 10×, Colt 12×) |
| Base | 50 % | 16,8 / 21,3 / 26,0 / 31,0 | 18,5 → 19,5 % | 36,3 / 62,4 | 16× | **1 024 EUR** | +29 % / +14 % | Arminius v 1Q–2Q27 se zálohou, 2030 ~6 % pod spodní hranicí cílů a marže o 0,5 p. b. pod cílem (JPM skepse), konverze 35 → 50 %, násobek beze změny proti dnešnímu P/E na konsenzus |
| Bull | 25 % | 17,8 / 23,5 / 29,0 / 35,0 | 19,0 → 20,0 % | 40,5 / 72,6 | 19× | **1 406 EUR** | +78 % / +33 % | Cíle splněny (35 mld. / 20 %), XM30 nebo další velké exportní zakázky, konverze 45–55 %, re-rating na dlouhodobý průměr sektoru (19,6×) |

- **Vážená cílová cena 968 EUR → +22,4 % za 2 roky, ~10,6 % p. a.** (při H 1,5 roku 14,4 %, při 2,5 roku 8,4 %).
- **Požadovaný výnos 11–13 % p. a. → vážený výnos je těsně pod spodní hranicí.** Vážený DCF (706 EUR při ke 10,5 %) je dokonce pod cenou. Buy (+50 % váženě) vychází pod **~646 EUR**.
- Citlivost na pravděpodobnosti: 30/50/20 → 919 EUR (7,8 % p. a.), **20/50/30 → 1 018 EUR (13,4 % p. a.)**, 35/45/20 → 889 EUR (6,0 % p. a.), 15/55/30 → 1 048 EUR (15,1 % p. a.).
- Citlivost base na násobek: 14× → 899 EUR, 18× → 1 148 EUR.
- Cena, při které vážený výnos vychází 11 / 12 / 13 % p. a.: **786 / 772 / 758 EUR**. Dnešní cena tedy laťku zhruba trefuje, rezervu nemá.
- Směrodatná odchylka výnosu za horizont je ~45 %. Rozptyl je široký, ale užší než u CSG (65 %).
- Transakční srovnání: KNDS se nepodařilo uvést na trh ani za ~12 mld. EUR při backlogu ~33 mld. ([ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/ueberblick/knds-ipo-record-33bn-backlog-belies-margin-squeeze-as-governments-lock/69660762)). RHM je oceněn na ~37 mld. při backlogu 78 mld. Na backlog jde o podobný poměr (~0,4–0,5×), RHM má ale vyšší marže. Implikovaný násobek NVL je v kroku 5. [Fakt/Odhad]

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 27. 11. 2026 | JPMorgan (Perry) | Neutral, 1 150 EUR (=) | Tržby po resetu věrohodnější, marže ~20 % (hlavně W&A 28–30 %) pořád ambiciózní, cíle pod konsenzem Bloombergu. Nejde o „clearing event“ ([4investors](https://www.4investors.de/nachrichten/boerse.php?sektion=stock&ID=193658), dossier) |
| 27. 11. 2026 | Jefferies | Buy, 1 100 EUR (=) | Cíle dosažitelné a blízko očekávání, katalyzátor je exekuce a podpis Arminius (tamtéž) |
| 27. 11. 2026 | SRH AlsterResearch | Buy, 1 050 → **1 000** EUR ⬇️ | Vrchol tržeb 34,4 mld. v 2030, pak pokles na ~29 mld. v 2033. Riziko je v podílu Německa na nákupech, konkurenci v softwaru a závislosti na JV u satelitů. Při P/E 16× na 2027 je podle nich riziko v ceně (tamtéž) |
| 27. 11. 2026 | RBC (Moody) | Outperform, 1 300 EUR (=) | Cíle splnily očekávání, škrt byl v ceně (dossier, [ariva/dpa-AFX](https://www.ariva.de/news/aktie-im-fokus-2-rheinmetall-ziele-erfuellen-die-erwartungen-12222637)) |
| 26. 11. 2026 | RBC (Moody) | Outperform, 1 600 → **1 300** EUR ⬇️ | Snížení cílů 2030 (konsenzus ~35,6 mld.) víc než v ceně (dossier) |
| 24. 11. 2026 | Barclays (Osorio) | Overweight, 2 000 → **1 340** EUR ⬇️ | Čekal cíle 35–40 mld. při marži ~19 %. Dřív neověřený škrt o 660 EUR nyní potvrzují dva zdroje ([it-boltwise](https://www.it-boltwise.de/rheinmetall-festigt-erholung-analysten-senken-ziele-bleiben-aber-zuversichtlich.html), [aktiencheck](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-2030-ziele-gekappt-analysten-kursziele-von-900-bis)) |
| 19. 11. 2026 | Bernstein (Rabier) | Market-Perform, 1 000 → **950** EUR ⬇️ | Drony ~80 % ztrát, doplnění zásob NATO ~3 roky, po 2030 bez růstu munice (house-views, dossier) |
| 16. 11. 2026 | Goldman Sachs | Buy (Conviction List), 2 100 → **1 350** EUR ⬇️ | Tržby 2030 ~35 mld. (dossier, briefs/alerts/2026-11-18.md) |
| 15. 11. 2026 | MS (Year-Ahead) | OW (analytik) | Slabé momentum RHM brzdí sektor v modelu MS, výprodej obrany bere MS jako vstupní příležitost (log 2026-11 · MS 15. 11.) |
| 13. 11. 2026 | Citi | Buy, 1 374 → **1 099** EUR ⬇️ | Tržby −15 % (dossier) |
| 10. 11. 2026 | Berenberg (McWhirter) | Hold, 1 020 → **900** EUR ⬇️ | Cíl tržeb 2030 −14 %, diskont 35 % k peers (dossier) |
| 9.–10. 11. 2026 | Jefferies | Buy, 1 350 → **1 100** EUR ⬇️ | (dossier) |
| 9. 11. 2026 | BofA | Buy → **Neutral** ⬇️, 1 300 → **900** EUR | (dossier) |
| 9. 11. 2026 | SG (Earnings Pulse) | – | RHM podruhé snížil cíl tržeb, backlogy se spolehlivě nepřetavují do marží a cash (log 2026-11 · SG 9. 11.) |
| 7. 11. 2026 | MS (sales) | – | RHM −16 % po dalším snížení výhledu (log 2026-11 · MS 7. 11.) |
| 6. 11. 2026 | DB / UBS / Exane / LBBW / DZ | Buy 1 650 (=) / Buy 1 360 → **1 100** / OP 1 600 → **1 300** / Kaufen 1 500 → **1 250** / Kaufen 1 705 → **1 205** | po Q3 (dossier) |
| 6. 11. 2026 | Bernstein | Outperform → **Market-Perform** ⬇️, 1 000 | pochybuje o F127 (dossier) |
| 4.–5. 11. 2026 | JPMorgan | Neutral, 1 350 → **1 150** EUR ⬇️ | (dossier) |

Konsenzus: 22 analytiků, 17 Buy / 5 Hold, průměr ~1 236–1 326 EUR. Po CMD nikdo cíl nezvedl a SRH snížil. [Fakt, [aktiencheck](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-2030-ziele-gekappt-analysten-kursziele-von-900-bis)]

**2. Sektor a témata (#eu-defense, #nato-spending, #ukraine):**
- **GS (13., 20., 25. a 27. 11.):** EU obrana **OW**, EPS +21 % ročně, koš na 20× 12M fwd (z ~30×) a 18,4× 24M fwd, pořád ale na 85. percentilu. PEG ~0,85 vs. US ~1,8. A&D je mezi preferovanými cyklikami i po rotaci do defenziv (log 2026-11 · GS 13., 20., 25., 27. 11.).
- **MS (15.–16., 23. a 27. 11.):** nejsilnější konsenzuální růst zisků, ale bez OW kvůli momentu RHM. Sezónní rally EU obrany od poloviny 4Q do 1Q a zrychlení německých zakázek ke konci roku, i když 2026 běží jen ~80–85 mld. EUR proti cíli ~118 mld. V quant screenu (27. 11.) evropské obranné tituly v top 30 nejsou. Španělské volby 29. 11. (PP-Vox) mohou zvednout výdaje (log 2026-11 · MS 15., 23., 27. 11.).
- **SG (9., 20. a 26. 11.):** backlogy se nepřevádějí na cash (RHM, Alstom). Short US obrany (ITA) kvůli diplomacii. Asijská obrana −40 % ze stejných důvodů jako Evropa (vstupy, uznání tržeb, valuace), de-rating podle SG už v cenách. Základní scénář: zamrzlý konflikt na Ukrajině (log 2026-11 · SG 9., 20., 26. 11.).
- **BCA (18. 11.):** příměří na Ukrajině pravděpodobné, ale nespolehlivost USA spustí další vlnu evropských zbrojních výdajů (log 2026-11 · BCA 18. 11.).
- **Gavekal (23., 26. a 27. 11.):** L. Gave: válku rozhodují levné drony, proti munici a drahým platformám. Gudmundsson: rozpočty PL/SK pod tlakem. Gemehl a Gudmundsson: Ukrajině chybí na 2027 70 mld. EUR, návrh Komise 45 mld. potřebuje jednomyslnost (log 2026-11 · Gavekal 23., 26., 27. 11.). EU summit 26.–27. 11. skončil bez dohody, další 17.–18. 12. ([Latin Times](https://www.latintimes.com/kremlin-warns-eu-ukraine-funding-could-undermine-talks-601926)).
- **Rozpočty, rozpor:** ING (4. 11.) čeká, že část Evropy zpomalí, C. Gave (13. 11.) naopak prudké navýšení. Německo 27. 11. schválilo +29 % na 139,4 mld. EUR (house-views, [Der Aktionär](https://www.deraktionaer.de/artikel/aktien/bundeshaushalt-2027-beschlossen-diese-aktien-profitieren-von-den-556-milliarden-euro-20454448.html)).

**3. Konsenzus vs. rozpory a co z toho plyne:**
- **Shoda:** Evropské výdaje na obranu porostou i při příměří (GS, BCA, MS, C. Gave) a německý rozpočet to potvrdil. **Potvrzuje** objemy v base a krytí tržeb do 2028.
- **Rozpor 1 – marže:** RBC/Jefferies (cíle realistické) vs. JPM (marže ~20 % ambiciózní). **Potvrzuje** můj base s marží 19,5 % místo 20 %.
- **Rozpor 2 – délka cyklu:** Bernstein a SRH (vrchol 2030) vs. management a BCA. **Nový argument:** reverse DCF ukazuje, že cena předpokládá růst i po 2030, takže Bernsteinova cesta v ceně není (s poklesem by férovka byla ~680 EUR při cílech). Proto bear 25 %.
- **Rozpor 3 – sektor vs. firma:** GS OW sektoru vs. SG (konverze backlogu) a MS (moment RHM). **Zpochybňuje** re-rating: sektorový OW nepomůže, dokud RHM neukáže cash. Re-rating jen v bull.
- **Rozpor 4 – načasování zakázek:** MS čeká zrychlení německých zakázek ke konci roku vs. vlastní data MS o skluzu (80–85 vs. 118 mld.). Krátkodobě pozitivní sezónnost, střednědobě riziko pro tempo 2027.
- **Rozpor 5 – cílové ceny:** sell-side průměr ~1 280 EUR vs. můj vážený cíl 968 EUR a vážený DCF ~706 EUR. Rozdíl vysvětluji hlavně EPS bází (konsenzus 48 EUR na 2027 vs. můj base 36) a konverzí. Nejblíž mému pohledu jsou Bernstein (950) a Berenberg/BofA (900).

**4. Z grafů:**
- GS 25. 11. (s. 50–51): 24M fwd P/E koše EU obrany spadlo z ~29–30× na 18,4×, pořád 85. percentil. PEG Evropa ~0,85 vs. US ~1,8, nejnižší relativní PEG od 2020 → levná jen relativně k růstu (log 2026-11 · GS 25. 11.).
- MS 23. 11. (s. 63): annualizované německé obranné zakázky 2026 ~80–85 mld. EUR jsou pod 2025 a hluboko pod cíli 2026/27 (~118 / ~140 mld.). MSCI Europe Defence od 2021 ~5–7×, v 2026 vrchol a korekce (log 2026-11 · MS 23. 11.).
- SG 20. 11. (s. 19): Aero & Defence má jen mírně kladnou korelaci s US polovodiči (~+0,1), tedy diverzifikace vůči AI části Tomášova portfolia (log 2026-11 · SG 20. 11.).
- SG 26. 11.: koš SG Asia Defence −40 % od začátku íránského konfliktu, fwd P/E 15,5× (log 2026-11 · SG 26. 11.).

## Krok 10 – base rate check

- **Konec zbrojního cyklu po studené válce (1989–1995):** Po vrcholu výdajů US a evropské obranné akcie podvýkonávaly a odvětví se konsolidovalo. Výrobci s diverzifikací a instalovanou bází (servis) dopadli lépe než čistí výrobci munice. RHM je diverzifikovanější než CSG, ale W&A nese největší část zisku. [Názor, obecně známé, bez čísel ověřených v tomto běhu]
- **Opakované snížení výhledu u „růstových“ industriálů:** Po druhém škrtu v jednom roce bývá důvěra pryč 2–4 kvartály a re-rating přichází až s čistými výsledky. Bear proto nemůže být okrajový. [Názor]
- **Velké re-ratingy obrany po šoku (2022–2026):** RHM ~19× od února 2022 do ledna 2026, EU obrana +260 % (finanzen.net 16. 11.). Návrat z vrcholových násobků (~30×) na průměr (~20×) už proběhl. RHM je dnes na konsenzus pod průměrem sektoru. Historicky po takovém de-ratingu rozhoduje vývoj zisků, ne další komprese násobku. [Fakt: [finanzen.net](https://www.finanzen.net/ratgeber/news/ruestungsaktien-warum-fallen-die-kurse-obwohl-der-staat-aufruestet-16-11-2026-01/); Názor]
- **Sezónnost:** MS ukazuje sezónně silné období EU obrany od poloviny 4Q do 1Q (log 2026-11 · MS 23. 11.). Krátkodobý vítr, ne teze.
- **Velké programy a podpis:** Německé velké zakázky (Puma, F126, Arminius) mají historii posunů a cenových sporů a F126 skončila zrušením. Base rate, že se Arminius podepíše přesně v 1Q27, bych odhadl na ~60–70 %. [Názor]
- **Závěr:** Base rate pro „zisky porostou“ je vysoký, protože backlog a rozpočty to podporují. Base rate pro „management splní střednědobé cíle včas“ je u RHM v 2026 nízký. Proto 25/50/25 a ne posun k bull. [Názor]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Třetí škrt / Q4 2026:** guidance potřebuje rekordní Q4 (tržby ~4,8 mld., W&A marže ~36 %) a závisí na přejímkách munice zákazníky. Další zklamání by z 1Q27 udělalo test důvěry. [Odhad]
2. **Arminius:** posun za 1Q27, nebo podpis s vyšší než nabízenou slevou (~200 mil. na ~18 mld.), bez zálohy. Do kapacit už šlo ~800 mil. [Fakt, dossier, [Quartr](https://web.quartr.com/m/sources/s328577641871436567078)]
3. **Cash a pracovní kapitál:** pokud Q4 nesníží net financial debt aspoň na ~1,45 mld. a 2027 nepřinese zálohy, financuje se růst dluhem při vrcholu capexu. [Fakt/Odhad]
4. **Munice: délka cyklu, ceny, drony:** odvolávky z rámců pod úrovní před dvěma lety, Ukrajina vyrábí sama, CSG potvrzuje tlak na ceny standardu. RHM se brání posunem k dlouhému dostřelu, ale Bernstein čeká po 2030 pokles. [Fakt/Názor]
5. **Politika a rozpočty:** příměří (sentiment), financování Ukrajiny bez dohody, rozpočty CEE, francouzské volby 2027, kritika cen zbrojařů a cenové audity. [Fakt]
6. **Menšiny a IFRS 18:** 14,6 % zisku pro menšiny ředí EPS. Změna KPI v 2027 (±2 %) zkomplikuje srovnání. [Fakt]
7. **Korelace v portfoliu:** CSG, RHM, TKMS a SMSH reagují na stejné zprávy (11. 11.: CSG −20,6 %, RHM −6,9 %). [Fakt]

**Nejsilnější protiargument (proti mé opatrnosti, tedy pro býky):** Backlog 78 mld., více než 70 % tržeb na dva roky zasmluvněno a německý rozpočet +29 % dávají viditelnost, jakou málokterý industriál má. Kapacitní capex vrcholí v 2027, pak konverze vyskočí (CFO: stabilně ~70 % před růstovým capexem). Pokud management cíle splní, akcie stojí ~9× zisku 2030 a nabízí ~9,5% FCF yield (před menšinami). Opatrnost „DCF je pod cenou“ pak stojí jen na tom, že trh chce cash dřív, než přijde. Můj protiargument zní: viditelnost tržeb neznamená viditelnost cash a cen. Rok 2026 ukázal, že časování zakázek a přejímek je pro FCF rozhodující, a po 2030 je poptávka nejistá. [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká–střední.** Rozptyl scénářů −47 % až +78 % (směrodatná odchylka ~45 %), edge je interpretační (přepočet EPS, reverse DCF) a vážený výnos (10,6 % p. a.) leží těsně pod laťkou 11–13 %. Kvalita firmy a viditelnost tržeb jsou ale vysoké, proto ne „nízká“. [Názor]
- **Tomáš:** rámcová velikost **6–9 %**. Současná váha **9,9 %** (`tools/portfolio.py`, 27. 11.), tedy **mírně nad rámcem**.
    - Obrana celkem **26,4 %** (CSG 10,6 + RHM 9,9 + TKMS 3,7 + SMSH 2,2) > limit 25 %. Bear scénář při dnešní váze ubere ~**4,6 p. b.** z celého portfolia, bull přidá ~7,7 p. b. [Výpočet]
    - **Doporučení:** nepřikupovat, neprodávat teď před Arminiem a Q4. Limit obrany řešit nejdřív přes CSG (nižší kvalita, víc převážená, viz CSG deep dive). RHM stáhnout k ~8 % až do síly (cena ≥ ~1 000 EUR = base cíl) nebo při 🔴 spouštěčích. Přikoupit má smysl pod ~650 EUR (Buy), nebo po 🟢 (Arminius + Q4 cash), a to jen pokud obrana klesne pod 25 %. Pozice je ~na nule (−2,1 %). [Názor]
- **Michal (konzervativní, 62 % ETF):** rámcová velikost **3–5 %**. Současná váha **10,3 %**, jeho největší jednotlivá akcie, tedy **převážená 2–3×**. Obrana celkem 15,4 % (s CSG 5,1 %). Bear ubere ~**4,8 p. b.** z portfolia. → ⚡ **Ke zvážení: redukovat k ~5 %** [Názor]. Důvod: vážený výnos pod laťkou (krok 9), bear −47 % a koncentrace, která do konzervativního profilu nepatří. Postupně: polovinu rozdílu do sezónní rally (MS: polovina 4Q–1Q) nebo při ceně ≥ ~850–900 EUR, zbytek nejpozději po 11. 3. 2027. Při 🔴 spouštěčích redukovat hned. Pozice je −25,7 %. Realizovanou ztrátu lze obvykle započíst proti ziskům z cenných papírů ve stejném roce, ať si to Michal ověří s daňovým poradcem (prosinec vs. 2027). **Zvrátí to:** 🟢 Arminius v 1Q27 bez velké slevy + Q4 s net debt ≤1,45 mld. + guidance 2027 ≥16,5 mld. / ≥18,5 %. Pak posunu pravděpodobnosti na 20/50/30 (13,4 % p. a.) a u Michala stačí stáhnout na ~6–7 %.
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Potvrdí | Vyvrátí |
|---|---|---|---|
| 30. 11. 2026 | RHM na investorské konferenci ([aktiencheck](https://aktiencheck.de/artikel/rheinmetall-aktie-fuenf-gewinntage-in-folge-738-millionen-aus-rumaenien-jetzt)) | potvrzení Q4 cash a Arminius v 1Q27 | nové výhrady k Q4 nebo přejímkám |
| prosinec 2026 | Rozpočtový výbor Bundestagu (25mil. předlohy), objednávky po schválení rozpočtu 2027, sezónní rally (MS) | velké zakázky (munice, Skyranger, Puma/Boxer mimo Arminius) | žádné velké německé zakázky do konce roku |
| 17.–18. 12. 2026 | EU summit (financování Ukrajiny 2027, MFF) | dohoda o 45 mld. EUR úvěru a vojenské pomoci | blokace (HU/SK/CZ), riziko pro ukrajinské zakázky |
| **1Q 2027** | **Podpis Arminius** (Boxer, >12 mld. EUR podílu RHM) | podpis v 1Q se zálohou, sleva ≤ ~2 % (~0,2–0,3 mld. na ~18 mld.) | posun za 1Q27, sleva > ~5 %, bez zálohy |
| **11. 3. 2027** | **FY2026 + guidance 2027** ([Quartr](https://web.quartr.com/m/events/763869)) | tržby ≥13,0 mld. a marže ≥18,3 %, W&A ≥27 %, net financial debt **≤1,45 mld.**, konverze FY ≥15 %. Guidance 2027 tržby **≥16,5 mld.**, marže **≥18,5 %**, konverze ≥30 %, DPS ≥13 EUR | třetí škrt (tržby <12,8 mld.), net debt >2,0 mld., guidance 2027 tržby **<15,5 mld.** nebo marže **<18 %**, capex >10 % tržeb bez záloh |
| 5. 5. 2027 | Q1 2027 ([Quartr](https://web.quartr.com/m/events/795850)) | přejímky munice dohnány, nominace B2B ≥1,2×, W&A marže ≥25 % | další zpoždění přejímek, záporný FCF bez vysvětlení |
| ~květen 2027 [Odhad] | Valná hromada, dividenda | DPS podle 35–40 % zisku před PPA | snížení výplaty kvůli cash |
| 2027 | Rozhodnutí US Army o XM30 (~3 000 vozidel, ~45 mld. USD) | výběr RHM (bull opce) | prohra (bez dopadu na base) |
| ~srpen 2027 [Odhad] | H1 2027 | konverze H1 kladná, tržby na cestě ke guidance | NWC dál roste |
| průběžně | Ukrajina (Abú Zabí, příměří), ceny 155 mm (CSG výsledky), německé zakázky (MS data), rozpočty CEE, F127 | rozpočty rostou i při příměří (BCA), zakázky se zrychlí | příměří s rychlým propadem odvolávek, další škrty programů |
| ~březen 2028 | FY2027 (konec horizontu) | tržby ≥ ~16,5 mld., konverze ≥35 %, výhled 2028 ≥ ~21 mld. | tržby < ~15,5 mld., konverze < 20 % |

**Co by signál zvrátilo:** 🟢 / přikoupit: Arminius podepsán v 1Q27 se zálohou a slevou do ~2 %, Q4 s net financial debt ≤1,45 mld. a guidance 2027 ≥16,5 mld. / ≥18,5 % / konverze ≥30 %. Pak 20/50/30 a ~13,4 % p. a., nad laťkou. Druhá cesta je cena pod ~650–700 EUR při nezměněných fundamentech. 🔴: třetí škrt v Q4, Arminius za 1Q27 nebo s velkou slevou, net debt na konci 2026 nad 2,0 mld., guidance 2027 pod 15,5 mld. nebo marže pod 18 %, W&A marže trvale pod 25 %, příměří s propadem odvolávek. **Definitivně by tezi rozbilo,** kdyby konverze zůstala záporná i v 2027 (po Arminius záloze) a backlog začal klesat. [Názor]

**KPI pro Tracker:** tržby a provozní marže (skupina a 5 segmentů, hlavně W&A) · nominace a book-to-bill · backlog (pevné vs. rámcové, % NATO) · operating FCF, cash conversion a net financial debt · zásoby a pracovní kapitál · capex % tržeb · stav Arminius (podpis, cena, záloha) · přejímky munice · podíl menšin na zisku · DPS · německé zakázky (25mil. předlohy) · XM30.

## Krok 14 – zdroje

- **Quartr – firma a eventy:** [Rheinmetall (12480)](https://web.quartr.com/m/companies/12480) · [CMD 27. 11. 2026 + summary](https://web.quartr.com/m/events/683576) · [Q3 2026 event + summary](https://web.quartr.com/m/events/535888) · [Q4 2026 (11. 3. 2027)](https://web.quartr.com/m/events/763869) · [Q1 2027 (5. 5. 2027)](https://web.quartr.com/m/events/795850)
- **Quartr – dokumenty:** [Quarterly statement Q3 2026](https://web.quartr.com/m/documents/3674193) · [Q2 2026](https://web.quartr.com/m/documents/3674190) · [Q1 2026](https://web.quartr.com/m/documents/3294581) · roční data: [2025](https://web.quartr.com/m/documents/3048447), [2024](https://web.quartr.com/m/documents/2215598), [2023](https://web.quartr.com/m/documents/2215605), [2022](https://web.quartr.com/m/documents/2215615), [2021](https://web.quartr.com/m/documents/2215622), [2020](https://web.quartr.com/m/documents/2215631), [2019](https://web.quartr.com/m/documents/2215640) · CMD slidy (doc 4262674, summary přes [event](https://web.quartr.com/m/events/683576)) · CMD transcript (doc 4896210)
- **Quartr – klíčové pasáže:** Q3: [guidance po segmentech](https://web.quartr.com/m/sources/s75447063042), [P&L s menšinami](https://web.quartr.com/m/sources/s55894003110), [rozvaha](https://web.quartr.com/m/sources/s56020651950), [cash flow](https://web.quartr.com/m/sources/s55191034166), [net financial position](https://web.quartr.com/m/sources/s70565067119), [úpravy PPA](https://web.quartr.com/m/sources/s83555959805), [odvolávky z rámců](https://web.quartr.com/m/sources/s284003979904509318148), [IFRS 5](https://web.quartr.com/m/sources/s74529609271) · CMD: [cíle 2030](https://web.quartr.com/m/sources/s301136823620473575896), [finanční rámec](https://web.quartr.com/m/sources/s52944219303), [segmenty](https://web.quartr.com/m/sources/s53746120032), [důvody resetu](https://web.quartr.com/m/sources/s288598115175787947877), [lekce 2026](https://web.quartr.com/m/sources/s44354207053), [guidance 2027 v 1Q](https://web.quartr.com/m/sources/s306872777837547077497), [dividenda](https://web.quartr.com/m/sources/s56067646177), [capex](https://web.quartr.com/m/sources/s47817755610), [IFRS 18](https://web.quartr.com/m/sources/s49926747106265959282549), CFO: [backlog a krytí](https://web.quartr.com/m/sources/s57718859435241130299897), [net debt v Q4](https://web.quartr.com/m/sources/s73639168607434752931720), [rating](https://web.quartr.com/m/sources/s73763208212500981522225), [pracovní kapitál](https://web.quartr.com/m/sources/s68523898534586556798818), [capex munice](https://web.quartr.com/m/sources/s67812180078944367343880), [konverze 2026](https://web.quartr.com/m/sources/s55933320147079202266337), [konverze 2030](https://web.quartr.com/m/sources/s65005469408839634513773), [Lynx a krytí vozidel](https://web.quartr.com/m/sources/s78590456510721210331584), CEO: [Ukrajina](https://web.quartr.com/m/sources/s57546644319085370050221), [dělostřelectvo vs. drony](https://web.quartr.com/m/sources/s69969255156041392119214), [drony a Arminius](https://web.quartr.com/m/sources/s70654803818764230951996), [vozidla 2030](https://web.quartr.com/m/sources/s71629838824050275686606), [M&A](https://web.quartr.com/m/sources/s67292570804986820238625), Oxcap [capex 2027](https://web.quartr.com/m/sources/s50418729684690525867704) · FY2025: [auditor](https://web.quartr.com/m/sources/s48971411160), [výrok](https://web.quartr.com/m/sources/s65322241847)
- **Research log a repo:** log 2026-11 · GS 13., 20., 25. a 27. 11., MS 7., 15., 23. a 27. 11., SG 9., 20. a 26. 11., BCA 18. 11., Gavekal 23., 26. a 27. 11., JPM 9. 11., ING 4. 11. · `research/house-views.md` · `research/themes.md` (#eu-defense / #nato-spending / #ukraine) · `companies/RHM/dossier.md` · `companies/CSG/deep-dive-v1.md` · `companies/NU/deep-dive-v1.md` (formát) · `state/prices.json` · `tools/portfolio.py` (27. 11.) · briefs/alerts/2026-11-18.md
- **Sell-side a konsenzus přes web:** [aktiencheck 27. 11. – cíle, 52W](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-2030-ziele-gekappt-analysten-kursziele-von-900-bis) · [aktiencheck 27. 11. – close, Rumunsko, Arminius](https://aktiencheck.de/artikel/rheinmetall-aktie-fuenf-gewinntage-in-folge-738-millionen-aus-rumaenien-jetzt) · [aktiencheck 26. 11. – konsenzus EPS a DPS](https://aktiencheck.de/artikel/rheinmetall-aktie-prognose-konsens-kursziel-bei-rund-1277-euro-kurs-bei-770-was) · [4investors 27. 11. – JPM, Jefferies, SRH](https://www.4investors.de/nachrichten/boerse.php?sektion=stock&ID=193658) · [it-boltwise 24. 11. – Barclays, Bernstein](https://www.it-boltwise.de/rheinmetall-festigt-erholung-analysten-senken-ziele-bleiben-aber-zuversichtlich.html) · [ariva/dpa-AFX 27. 11.](https://www.ariva.de/news/aktie-im-fokus-2-rheinmetall-ziele-erfuellen-die-erwartungen-12222637) · [euronews 5. 11.](https://www.euronews.com/2026/11/05/rheinmetall-shares-plunge-more-than-17-after-profit-warning-over-order-delays)
- **Ceny, statistiky, vlastníci:** [StockAnalysis (26. 10.)](https://stockanalysis.com/quote/etr/RHM/statistics/) · [finanzen.net – profil a akcionáři](https://www.finanzen.net/unternehmensprofil/rheinmetall) · [unternehmerblatt](https://unternehmerblatt.de/rheinmetall/) · close 27. 11. `state/prices.json`
- **Peers a sektor:** [finanzen.net 16. 11. – P/E RHM, Renk, Hensoldt, US](https://www.finanzen.net/ratgeber/news/ruestungsaktien-warum-fallen-die-kurse-obwohl-der-staat-aufruestet-16-11-2026-01/) · [valueinvesting.io – Thales](https://valueinvesting.io/HO.PA/metric/forward-pe) · [investing.de 17. 11. – fair value screen](https://de.investing.com/news/stock-market-news/rheinmetall--co-diese-5-rustungsaktien-sind-jetzt-echte-schnappchen-3772791) · KNDS: [meta-defense](https://meta-defense.fr/en/2026/07/02/knds-delays-ipo-suspends-paris-frankfurt/), [TradingView/Reuters (FT)](https://www.tradingview.com/news/reuters.com,2026:newsml_L6N43210M:0-knds-struggles-to-convince-investors-to-back-ipo-at-12-billion-plus-valuation-ft-reports/), [ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/ueberblick/knds-ipo-record-33bn-backlog-belies-margin-squeeze-as-governments-lock/69660762) · Leonardo, BAE, Saab, Renk EV/EBITDA z `companies/CSG/deep-dive-v1.md` (StockAnalysis, říjen 2026)
- **Makro a politika:** [Der Aktionär 27. 11. – rozpočet 2027](https://www.deraktionaer.de/artikel/aktien/bundeshaushalt-2027-beschlossen-diese-aktien-profitieren-von-den-556-milliarden-euro-20454448.html) · [Latin Times 28. 11. – Ukrajina, EU summit](https://www.latintimes.com/kremlin-warns-eu-ukraine-funding-could-undermine-talks-601926)
- **Výpočty:** `companies/RHM/valuation-v1.py` (snapshot, kalibrace EPS, scénáře, citlivosti, DCF, reverse DCF, dopad na portfolio) · váhy `tools/portfolio.py`
- **Nedostupné v tomto běhu:** StockAnalysis stránky peers (Renk, Hensoldt, BAE, Leonardo; oprávnění nepotvrzeno), denní řada pro RSI (stooq blokován proxy). Konsenzus EPS je z agregátorů bez definice (adjusted vs. reported). Objem nákupu CEO 6. 11. nedohledán. Cena akvizice NVL v podkladech není.

## Krok 15 – uložení

- `companies/RHM/deep-dive-v1.md` (tento soubor), `companies/RHM/valuation-v1.py`
- Aktualizaci dossieru (signál, teze, scénáře, KPI, katalyzátory, odkaz na v1), `universe.yaml` (`last_deep_dive: 2026-11-29`), `state.json` (odebrat z `deep_dive_queue`, `refresh_queue` trigger 12. 3. 2027) a Claude Doc udělá hlavní běh.

[Analýza uložena: companies/RHM/deep-dive-v1.md]
