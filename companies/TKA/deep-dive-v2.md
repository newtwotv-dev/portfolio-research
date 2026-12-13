# Deep dive: thyssenkrupp (TKA) – v2, 13. 12. 2026

_Verze v2 (aktualizace v1 z 18. 11. 2026). Cena pro výpočty **10,31 EUR** (XETRA close 11. 12. 2026, `state/prices.json`, střední jistota). Váhy z `tools/portfolio.py` (ceny 11. 12., kurzy ČNB 11. 12.). SOTP a scénáře přepočítány v Pythonu (scratchpad běhu, `tka_v2.py`). Horizont ~1,5 roku (do 6/2028)._

## Co se změnilo od v1

**Spouštěč:** výsledky FY 2025/26 a výhled 2026/27 z 8. 12. 2026 ([Quartr – event](https://web.quartr.com/m/events/722119), [výhled](https://web.quartr.com/m/sources/s47897550446)). Výhled zasáhl body z v1: **FCF před M&A 26/27 −0,7 až −0,4 mld.** (střed −0,55 je pod hranicí Vyvrátí −0,5), **adj. EBITDA oceli 0,5–0,7 mld.** (střed přesně na laťce Potvrdí 0,6) a oddělení oceli bez termínu. Akcie 8. 12. −10,9 % na 9,95 EUR (briefs/alerts/2026-12-09.md), 11. 12. close 10,31 EUR. Zařazeno v `state.json → refresh_queue` (trigger 8. 12.).

**Tabulka změn**

| Co | v1 (18. 11.) | v2 (13. 12.) | Změna | Proč |
|---|---|---|---|---|
| Signál | ⚡ Ke zvážení: redukovat (teze 🟡) | 🔴 Teze oslabena + ⚡ Ke zvážení: redukovat k ~8 % | ⬇️ | FCF 26/27 pod hranicí Vyvrátí, holdingová hotovost a náklady horší než v1 předpokládal, ocel ve Q4 na nule |
| Pravděpodobnosti bear/base/bull | 25/50/25 | 30/50/20 | ⬇️ | ocel v 1H 26/27 dál pod tlakem (Rýn, energie, odstávky), holding pálí hotovost; bull potřebuje víc času |
| Cíle bear/base/bull (EUR) | 5,10 / 12,00 / 20,40 | 5,45 / 11,82 / 19,35 | ⬇️ (base, bull) / ⬆️ (bear) | nižší ocel a holdingová hotovost, vyšší náklady holdingu; proti tomu nižší penze, dražší TKMS a KONE |
| Vážená cena | 12,37 EUR | 11,41 EUR | ⬇️ | viz výše |
| Vážený výnos p. a. vs. požadovaný | ~4 % vs. 12–15 % (při 11,62) | **~7 % vs. 12–15 %** (při 10,31) | ⬆️ | jen díky nižší ceně akcie (−11 %), fundamenty se zhoršily |
| Cena, při které vážený výnos splní laťku | 10,0–10,4 EUR | **9,3–9,6 EUR** | ⬇️ | nižší vážená cena |
| Implikovaná EBITDA oceli v ceně | 0,62–0,90 mld. | **0,41–0,66 mld.** | ⬆️ | cena už zhruba odpovídá guidance 26/27, ambici 1,2 mld.+ neplatí |
| Ocel – base EBITDA FY27/28 × násobek − cash-outy | 0,85 × 4,5 − 1,5 | 0,80 × 4,5 − 1,6 | ⬇️ | guidance 0,5–0,7, Q4 12 mil., vyšší vlastní příspěvky na DRI v příštích 3 letech |
| Penze připadající na holding (SOTP) | ~4,7 mld. × 0,8 = 3,76 | ~3,85 mld. × 0,8 = 3,08 | ⬆️ | konsolidované penze 5,30 → 4,70 mld. (vyšší diskontní sazba), TKMS 0,34 a tk accelis ~0,5 mld. mají vlastní |
| Holdingová net cash k 30. 9. | odhad 2,7–2,9 mld. | **~1,96 mld.** | ⬇️ | Q4 cash skončil hlavně v TKMS (net cash ~1,69 mld.) a v tk accelis |
| Holdingové náklady | 0,15 mld./rok × 6 | 0,16 mld./rok × 6 (cost base ~0,22 mld.) | ⬇️ | management poprvé uvedl cost base ~220 mil.; cíl 40–50 FTE nejpozději do 2030 |
| Struktura oddělení oceli | bez plánu | 🆕 spin-off, TKA si nechá **menšinový podíl**, projekt zahájen, termín žádný | ⬆️ | CEO na callu i na tiskovce; alokace penzí oceli (~2,1 mld.) dál neznámá |
| TKE → KONE (po srážce 13 %) | 2,90 mld. | 3,03 mld. | ⬆️ | KONE ~61,1 EUR (z 57,82) |
| TKMS 51 % (tržně) | 2,44 mld. | 2,79 mld. | ⬆️ | TKMS 86,00 EUR (z 75,30) |
| Doporučená velikost pozice | 5–8 % (redukovat k 7–8 %) | 5–8 % (redukovat k **~8 %**) | = | nižší cena zúžila mezeru k laťce, ale vážený výnos je pořád pod ní |
| Současná váha u Tomáše | 13,4 % (rodina 17,7 %) | 12,3 % (rodina 17,1 %) | = | pokles ceny, beze změny počtu kusů |

**Teze**

- v1: TKA je dnes zhruba férově oceněný holding. Listované podíly, výnos z KONE a hotovost pokrývají ~130 % market capu, ale penze (~6 EUR na akcii) a holdingové náklady to vracejí zpátky. Výnos nad laťku vyžaduje, aby ocel došla k ~1,2 mld. EBITDA **a** odešla i se svými penzemi, a to se rozhodne až v letech 2027–28.
- v2: TKA je dnes **mírně podhodnocený, ale pořád ne levný** holding. Listované podíly, výnos z KONE a hotovost pokrývají **~140 %** market capu, ale penze (**~5 EUR** na akcii) a holdingové náklady to vracejí zpátky. **Cena už zhruba odpovídá guidance oceli 0,5–0,7 mld.; výnos** nad laťku vyžaduje, aby ocel došla k ~1,2 mld. EBITDA a odešla **spin-offem** i se svými penzemi **(~2,1 mld.), přičemž holding mezitím pálí hotovost (FCF 26/27 −0,4 až −0,7 mld.)**. Rozhodne se v letech 2027–28.
- Proč: pokles ceny o 11 % odstranil většinu optimismu ohledně oceli, ale výhled cash flow a nižší holdingová hotovost ubraly na hodnotě i na čase do realizace. [Názor]

**Body z v1 „Potvrdí / Vyvrátí“** (u Vyvrátí: ✅ = hranice nepřekročena, ❌ = hranice překročena)

| Bod v1 | Stav | Čísla |
|---|---|---|
| Potvrdí: FCF před M&A 26/27 ≥ ~0 | ❌ | guidance −0,7 až −0,4 mld. včetně až 0,4 mld. restrukturalizace (po 0,2 mld. ocel a automotive, [tiskovka](https://web.quartr.com/m/sources/s84741127854342183490636)) [Fakt] |
| Potvrdí: adj. EBITDA oceli 26/27 ≥ 0,6 mld. | ⏳ | guidance 0,5–0,7 mld., střed 0,6 přesně na laťce; Q4 25/26 jen 12 mil.; výsledek vážený do 2H, plný efekt cen až v Q3 ([call](https://web.quartr.com/m/sources/s71413329676002312789764), [Q3 ceny](https://web.quartr.com/m/sources/s93857564315347140839730)) [Fakt] |
| Potvrdí: plán oddělení oceli s jejími penzemi (~2,3 mld.) | ⏳ (částečně) | 🆕 spin-off s menšinovým podílem TKA, projekt zahájen ([call](https://web.quartr.com/m/sources/s63255395791508684133739), [slide](https://web.quartr.com/m/sources/s71927237733)); penze oceli ~45 % ze 4,7 mld. = ~2,1 mld. ([call](https://web.quartr.com/m/sources/s59308679675208962556700)); jejich alokace ani termín nezveřejněny [Fakt] |
| Potvrdí: holdingová net cash ≥ 2,5 mld. k 30. 9. | ❌ | ~1,96 mld. [Odhad: konsolidovaná 4,16 − TKMS 1,69 − nucera ~0,60 + čistý dluh tk accelis 0,09] |
| Potvrdí: KONE closing bez podstatných ústupků | ⏳ | closing 12–18 měsíců od podpisu (4/2026), využití výnosu nerozhodnuto ([call](https://web.quartr.com/m/sources/s54562827060485598704767)); DOJ hloubková prověrka, EU k 28. 10. v prenotifikaci ([MLex](https://www.mlex.com/mlex/articles/2543307)) [Fakt] |
| Potvrdí: holdingové náklady < 0,15 mld. | ❌ | cost base FY25/26 ~0,22 mld., HQ adj. EBIT −0,183 mld.; 470 FTE → cíl 40–50 ([slide](https://web.quartr.com/m/sources/s70583061464)) [Fakt] |
| Vyvrátí: ocel < 0,43 mld. EBITDA nebo nové provize | ✅ (zatím) | dolní hrana guidance 0,5 mld. > 0,43; FY25/26 ~0,4 mld. ([IR slide](https://web.quartr.com/m/sources/s68360156639)) [Fakt] |
| Vyvrátí: přečerpání nebo odklad DRI | ✅ (zatím) | CFO: rozpočet a capex beze změny, vlastní čisté příspěvky porostou 3 roky ([call](https://web.quartr.com/m/sources/s51729204140417466586090), [call](https://web.quartr.com/m/sources/s79112579315005173861202)); CEO popírá posun termínu ([call](https://web.quartr.com/m/sources/s94323546206406007387370)) [Fakt] |
| Vyvrátí: FCF 26/27 < −0,5 mld. | ❌ | střed guidance −0,55 mld., dolní hrana −0,7 mld. [Fakt] |
| Vyvrátí: konsolidovaná net cash < ~1,5 mld. | ✅ | 4,16 mld. k 30. 9. 2026 ([slide](https://web.quartr.com/m/sources/s67064078797)) [Fakt] |
| Vyvrátí: zablokování nebo výrazná změna dealu KONE | ⏳ | žádná zpráva o zablokování; regulace běží [Fakt] |
| Vyvrátí: penze zůstanou v holdingu / dotace oceli z holdingu | ⏳ | nerozhodnuto, struktura spin-offu se teprve připravuje ([tiskovka](https://web.quartr.com/m/sources/s70782215740629178868594)) [Fakt] |

**Co zůstává stejné**

- Požadovaný výnos 12–15 % p. a. a definice Buy: dnes to Buy není (+50 % vychází až při ~7,6 EUR).
- Edge je interpretační (SOTP a penze) a míří proti sell-side, ne proti ceně. Michal TKA nedrží.
- TKA je zčásti obranná sázka: TKMS dnes tvoří ~43 % market capu TKA (v1 34 %).

## Verdikt v2

**Signál: 🔴 Teze oslabena + ⚡ Ke zvážení: redukovat k ~8 % portfolia (postupně, při odrazu nad ~10,8–11 EUR; ne do výprodeje).** [Názor]

- **Důvod:** Vážený výnos **~7 % p. a.** (vážená cena 11,41 EUR, +10,7 % za 1,5 roku) je pod požadovanými 12–15 %. Scénáře **5,45 / 11,82 / 19,35 EUR** (30/50/20), směrodatná odchylka výnosu 47 %. U Tomáše je TKA **12,3 %**, rodina thyssenkrupp **17,1 %**, rámec pro TKA je 5–8 %. [Odhad/Názor, výpočet v Pythonu]
- **Proč ne silnější prodej:** cena už nese jen ~0,4–0,7 mld. EBITDA oceli, tedy zhruba guidance, ne ambici 1,2 mld.+. Do laťky chybí ~7–10 % ceny (9,3–9,6 EUR). Pod ~9,5 EUR při stejných fundamentech bych redukci pozastavil. [Názor]
- **Co by signál zvrátilo:**
    - 🟡 / bez redukce: cena pod ~9,5 EUR při nezměněných fundamentech; nebo Q1–Q2 26/27 s ocelí na cestě k horní polovině guidance (≥0,6 mld.) a zveřejněná struktura spin-offu oceli, ve které odejdou i její penze (~2,1 mld.) bez hotovostního věna z holdingu. Pak by pravděpodobnosti šly na 20/50/30 a vážený výnos na ~15 % p. a.
    - Definitivně rozbité (→ ⚡ redukovat výrazněji, k ~4–5 %): snížení guidance oceli pod 0,5 mld. nebo FCF horší než −0,7 mld., spin-off oceli bez penzí nebo s dotací z holdingu > ~0,5 mld., zablokování dealu KONE.

## Snapshot a kontext (kroky 0–1)

### Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor | Finanční holding v transformaci: ocel (Steel Europe), TKMS 51 %, tk accelis 51 %, Automotive Technology, Decarbon (nucera >50 %), 16,2 % v TK Elevator + půjčka. Management to nově nazývá „asset manager“ s 6,9 mld. EUR „gross managed assets“ | [Quartr slide](https://web.quartr.com/m/sources/s70583061464) |
| HQ, listing | Essen · XETRA · ISIN DE0007500001 (beze změny od v1) | |
| Cena | **10,31 EUR** (close 11. 12.); 8. 12. −10,9 % na 9,95; 9. 12. +5,6 % na 10,51; 10. 12. 10,42 [Fakt] | `state/prices.json`, briefs/alerts/2026-12-09.md, [aktiencheck 9. 12.](https://aktiencheck.de/artikel/thyssenkrupp-aktie-mdax-gewinner-des-tages-2026-12-09), [aktiencheck 11. 12.](https://aktiencheck.de/artikel/thyssenkrupp-aktie-mdax-verlierer-am-mittag-2026-12-11) |
| 52W low–high | 6,41–14,21 EUR (z v1, neaktualizováno); listopadové minimum 9,89 EUR (24. 11.) [Fakt] | v1, [aktiencheck 8. 12.](https://aktiencheck.de/artikel/thyssenkrupp-aktie-prognose-ausblick-unter-konsens-kursziele-von-10-bis-18-euro) |
| Market cap | **6,42 mld. EUR** (622,5 mil. akcií × 10,31) [Výpočet] | v1 |
| EV (konsolidovaně) | ~10,8 mld.: mcap + minority za tržní ceny ~3,9 + penze 4,70 − net cash 4,16. U holdingu je relevantnější SOTP [Odhad] | výpočet, [Quartr](https://web.quartr.com/m/sources/s67064078797) |
| Tržby FY25/26 | 32,78 mld. EUR (0 % r/r) [Fakt] | [Quartr](https://web.quartr.com/m/sources/s80581261203) |
| Marže FY25/26 | hrubá 14,5 % · adj. EBIT 2,5 % (reported 1,8 %) · čistá 0,1 % · FCF před M&A −1,2 % (−398 mil.) [Fakt] | [Quartr](https://web.quartr.com/m/sources/s78868335846) |
| Net debt / EBITDA | net cash 4,16 mld., likvidita 6,8 mld., hrubý dluh 0,82 mld. (z toho leasing 0,67). Rating S&P BB / Moody's Ba3, oba stabilní [Fakt] | [Quartr](https://web.quartr.com/m/sources/s64632591995) |
| Free float / insideři | AKBH (Krupp-Stiftung) ~21 % → free float ~79 %; mezinárodní fondy ~60 %, drobní ~19 % [Fakt] | [Quartr slide](https://web.quartr.com/m/sources/s52888305884) |
| CEO / CFO | Miguel López (mandát do 5/2031) / Axel Hamann (do 4/2028) [Fakt] | [Quartr](https://web.quartr.com/m/sources/s44317393674) |
| IR | [thyssenkrupp.com/en/investors](https://www.thyssenkrupp.com/en/investors/calendar) | |
| Konsenzus | Před výsledky (2. 12.): 8 analytiků, 5× Buy / 3× Hold, průměrný cíl ~15,0 EUR, rozpětí 10–18. Po výsledcích: JPM OW 18 (=), DB Buy 17 (=), DZ Buy 15 → 13,50 [Fakt] | [aktiencheck 8. 12.](https://aktiencheck.de/artikel/thyssenkrupp-aktie-prognose-ausblick-unter-konsens-kursziele-von-10-bis-18-euro), krok 9b |
| Dividenda | 0,15 EUR (návrh na AGM 5. 2. 2027) → výnos ~1,5 % [Fakt/Výpočet] | [Quartr](https://web.quartr.com/m/sources/s58810613256) |
| Likvidita | beze změny od v1 (~1,8 mil. akcií denně, průměrná) | v1 |
| RSI 14 | neověřeno (denní řadu nemám) | |

### Krok 1 – zdroj a kontext idey

- **Zdroj:** stávající pozice, beze změny od v1 (Tomáš 68,29 ks na t212, nákupka 7,65 EUR; TKMS a TKCC ze spin-offů).
- **Proč je cena tam, kde je (od v1):** 18.–24. 11. pokles k ~9,9–10,3 EUR se Salzgitterem a po varováních Vallourecu a Aurubisu; 3. 12. upgrade JPM na OW 18 EUR; 8. 12. výsledky: rok nad konsenzem (adj. EBIT 804 mil. vs. ~766), ale výhled adj. EBIT 0,6–1,0 mld. vs. konsenzus ~1,1–1,15 mld. a záporný FCF → **−10,9 %**. Část poklesu je optická: reverz impairmentu oceli (~1,3 mld.) zvedá odpisy o ~0,16 mld. ročně bez dopadu na EBITDA a cash, což CFO na callu uznal ([Quartr](https://web.quartr.com/m/sources/s83780957106618152965088)). [Fakt]
- **Trh a výhled:** EU safeguards platí od 7/2026 a od konce září platí minimální cena dovozu elektrooceli (zatím dočasná). Firma chce řešení zajistit natrvalo ([call](https://web.quartr.com/m/sources/s86972762702863009961646), [tiskovka](https://web.quartr.com/m/sources/s64891466695467744684579)). Proti tomu: elektřina v Německu ~148 EUR/MWh (SG 30. 11.) a čínské nadkapacity (Alpine, BCA). Detail v kroku 9b. [Fakt/Názor]

## Teze a variant perception (krok 2)

**Teze v jedné větě (v2):** viz „Co se změnilo od v1“. [Názor]

- **Co si myslí trh:** Po poklesu cena implikuje hodnotu oceli (po cash-outech, před penzemi) **0,25 / 0,96 / 1,38 mld.** při holdingovém diskontu 0 / 10 / 15 %. To odpovídá udržitelné EBITDA **0,41 / 0,57 / 0,66 mld.** při 4,5×, tedy zhruba guidance 26/27. Sell-side je výrazně optimističtější (JPM 18, DB 17; JPM argumentuje, že EBITDA výhled je jen ~2 % pod jeho dřívějším očekáváním, [trading-treff 9. 12.](https://trading-treff.de/trading/thyssenkrupp-aktie-jpmorgan-rueckt-nicht-von-18-euro-ab)). [Odhad/Fakt]
- **Co si myslím já:** Self-help v oceli běží (FTE −4 tis., HKM pryč, safeguards, polovina automotive kontraktů se přeceňuje od Q2/Q3). Spin-off oceli je poprvé konkrétní (menšinový podíl TKA, projekt zahájen). EBITDA ale pořád není FCF: ve FY26/27 jde 0,4 mld. na restrukturalizaci, roste vlastní podíl na DRI a holding má po odečtení dceřinek jen ~2 mld. hotovosti. [Názor]
- **Proč je sell-side podle mě vedle:**
    1. Penze: holdingu i po korekci zůstává ~3,85 mld. (z toho ocel ~2,1). Bez jejich odchodu s ocelí se diskont nezavře. [Odhad]
    2. Holding: cost base ~0,22 mld. a cíl 40–50 FTE „nejpozději 2030“ ([call](https://web.quartr.com/m/sources/s67616838474286041061164)) znamenají, že úspory přijdou pomalu.
    3. Holdingová hotovost: Q4 cash flow skončil hlavně v TKMS a tk accelis, které trh oceňuje i s jejich hotovostí. Pro akcionáře TKA tedy zbývá ~2 mld., ne 4,2. [Odhad]
- **Edge:** Pořád interpretační a proti sell-side. Proti ceně je slabší než v1, protože cena už optimismus z větší části vypustila. [Názor]

## Byznys model, segmenty a KPI (krok 3)

### Segmenty: FY25/26 a výhled 26/27

| Segment / aktivum | Podíl TKA | Tržby FY25/26 | Adj. EBIT FY25/26 (FY24/25) | Výhled 26/27 | Zdroj |
|---|---|---|---|---|---|
| TKMS (Marine Systems) | 51 %, kotováno | 2,69 mld. (+23 %) | 176 mil. (127) | tržby +2–5 %, EBIT 180–220 mil.; backlog ~25 mld. | [Quartr](https://web.quartr.com/m/sources/s47887025512), [backlog](https://web.quartr.com/m/sources/s46322643515) |
| tk accelis (Materials Services) | 51 %, kotováno | 12,32 mld. (+8 %) | 230 mil. (132) | EBIT 180–280 mil.; vlastní guidance adj. EBITDA 330–430 mil., dividenda 30–50 % od FY26/27 | [Quartr](https://web.quartr.com/m/sources/s47897550446), [tk accelis](https://web.quartr.com/m/sources/s54489155691) |
| Steel Europe | 100 % (cíl: menšina po spin-offu) | 9,41 mld. (−4 %) | 363 mil. (337), **Q4 −10 mil.** | EBIT 250–400 mil., **EBITDA 0,5–0,7 mld.** | [Quartr](https://web.quartr.com/m/sources/s49292203755) |
| Automotive Technology | 100 % (cíl: většina) | 6,80 mld. (−3 %) | 265 mil. (187) | tržby −7 až −10 %, EBIT 125–225 mil. | tamtéž |
| Decarbon Technologies | 100 %, nucera >50 % (cíl: většina) | 2,75 mld. (−21 %) | −28 mil. (71) | EBIT 25–125 mil. | tamtéž |
| Corporate HQ | – | – | −183 mil. (−197) | cost base ~220 mil., cíl výrazně dolů | [Quartr](https://web.quartr.com/m/sources/s70583061464) |
| TK Elevator | 16,2 % + půjčka | – | – | closing s KONE 12–18 M od 4/2026 | [call](https://web.quartr.com/m/sources/s54562827060485598704767) |

**Rozpor v číslech oceli (z v1) trvá jen zčásti:** IR slide uvádí FY25/26 adj. EBITDA oceli ~0,4 mld. ([Quartr](https://web.quartr.com/m/sources/s68360156639)), analytik na callu dopočítal z guidance meziroční nárůst středu EBITDA o 173 mil. ([Quartr](https://web.quartr.com/m/sources/s54894677778573155840267)). CMD báze (~0,43 mld.) tedy platí. Segmentový EBIT 363 mil. obsahoval HKM do 6/2026 a jednorázové položky. Pro valuaci dál beru EBITDA bázi. [Fakt/Názor]

### Moat

Beze změny od v1. Doplněk: TKMS backlog 18 → ~25 mld. EUR (rekord, [Quartr](https://web.quartr.com/m/sources/s46322643515)); ocel je dál jediný výrobce GOES v EU a minimální cena elektrooceli ji chrání ([tiskovka](https://web.quartr.com/m/sources/s66028984910032322794393)). [Fakt]

### Sektorové KPI (ocel / obrana)

| KPI | Hodnota | Zdroj |
|---|---|---|
| Ocel – výroba / dodávky FY25/26 | surová ocel 9,59 Mt (Q4 2,01), dodávky 8,59 Mt (Q4 2,11) | [Quartr](https://web.quartr.com/m/sources/s77066961080) |
| Ocel – FTE | ~23,6 tis. zaměstnanců, ~4 tis. míst už sníženo z plánovaných ~11 tis. | [Quartr](https://web.quartr.com/m/sources/s68360156639) |
| Ocel – Q4 25/26 | adj. EBITDA 12 mil. (Q3 88): Rýn a energie po „středních dvouciferných mil.“, slabší elektroocel a obaly; tyto vlivy potrvají i v Q1–Q2 | [call](https://web.quartr.com/m/sources/s80573742150894767571621), [call](https://web.quartr.com/m/sources/s91706383380458612448076) |
| Ocel – ceny | ~polovina automotive objemů se přeceňuje, efekt od Q2, spíš Q3; plný efekt cen v Q3 26/27 | [call](https://web.quartr.com/m/sources/s89205831682744345209752), [call](https://web.quartr.com/m/sources/s93857564315347140839730) |
| Ocel – účetní hodnota | 3,9 mld. po reverzu ~1,3 mld.; další reverzy se nečekají | [tiskovka](https://web.quartr.com/m/sources/s84741127854342183490636) |
| Ocel – self-help | blok ~0,8 mld. se rozbíhá, střednědobě >1,2 mld. EBITDA | [call](https://web.quartr.com/m/sources/s52835342703295217798853) |
| TKMS | backlog ~25 mld. (30. 9. 2026), Kanada preferovaný dodavatel, jednání běží | [Quartr](https://web.quartr.com/m/sources/s45209589027) |

## Finance, alokace kapitálu, rozvaha a governance (kroky 4–7)

### Krok 4 – finance

| FY (do 30. 9.) | Tržby | Adj. EBITDA | Adj. EBIT | Čistý zisk | FCF před M&A | Zdroj |
|---|---|---|---|---|---|---|
| 2022/23 | 37,5 mld. | – | 0,70 mld. | −1,99 mld. | +0,36 mld. | [Quartr](https://web.quartr.com/m/sources/s75592589189) |
| 2023/24 | 35,0 mld. | – | 0,57 mld. | −1,45 mld. | +0,11 mld. | tamtéž |
| 2024/25 | 32,8 mld. | 1,30 mld. | 0,64 mld. | 0,53 mld. | +0,36 mld. | [Quartr](https://web.quartr.com/m/sources/s67064078797) |
| **2025/26** | **32,8 mld.** | **1,50 mld.** | **0,80 mld.** | **0,03 mld.** (EPS −0,04) | **−0,40 mld.** (Q4 +1,54) | tamtéž |
| Výhled 2026/27 | +1 až +4 % | – | 0,6–1,0 mld. | 0–0,4 mld. | −0,7 až −0,4 mld. | [Quartr](https://web.quartr.com/m/sources/s47897550446) |

- **Q4 kontrola z v1 ✅:** v1 počítal, že Q4 musí přinést FCF +1,3 až +1,6 mld. Přinesl +1,54 mld. [Fakt]
- **Kvalita zisku:** stále nízká. Čistý zisk 28 mil. stojí na reverzu impairmentu oceli (+1,3 mld.) proti restrukturalizaci a ztrátě z prodeje HKM (~0,4 mld.); daně 394 mil. při EBT 422 mil. ([Quartr](https://web.quartr.com/m/sources/s43484521669), [tiskovka](https://web.quartr.com/m/sources/s61704323790104074031344)). Zhruba polovina working capital vlivů připadá na ocel ([Quartr](https://web.quartr.com/m/sources/s66360564681)). [Fakt]
- **Optika EBIT 26/27:** vyšší odpisy z reverzu (~0,16 mld./rok podle analytika, CFO nevyvrátil) stlačují EBIT bez vlivu na cash. Po očištění guidance „obepíná“ konsenzus ~1,15 mld. ([Quartr](https://web.quartr.com/m/sources/s85856574417024685793708)). Pro tezi je důležitější FCF, ten je horší. [Fakt/Názor]
- **Přechodné vs. strukturální:**
    - Přechodné: Rýn, energie a odstávky v oceli (Q4–Q2), restrukturalizační výdaje ~0,25 mld. (FY25/26) a až 0,4 mld. (FY26/27), loňské velké zálohy TKMS.
    - Strukturální: úspory v oceli (HKM −0,3 mld. fixních nákladů ročně, [tiskovka](https://web.quartr.com/m/sources/s70677070822825394845342)), růst tk accelis a TKMS. Negativní strukturální je pokles Automotive (tržby −7 až −10 %) a Decarbon. [Fakt/Názor]

### Krok 5 – alokace kapitálu

- **Portfolio:** pořadí transakcí: ocel (spin-off, TKA si nechá menšinu), pak Automotive a Decarbon (TKA si nechá většinu). CEO naznačil, že model bude spíš spin-off než prodej ([tiskovka](https://web.quartr.com/m/sources/s70782215740629178868594)). Jindal je mimo hru, CEO tvrdí, že restrukturalizace změnila základ výpočtu ([tiskovka](https://web.quartr.com/m/sources/s61655235035336185139425)). [Fakt]
- **TK Elevator → KONE:** beze změny struktury od v1 (0,81 mld. cash + ~43,7 mil. akcií KONE). Při KONE ~61,1 EUR (Stockopedia, 12.–13. 12., nízká jistota, [odkaz](https://www.stockopedia.com/share-prices/kone-oyj-HEL:KNEBV/)) **~3,48 mld. hrubě**. O využití výnosu zatím nerozhodnuto. [Fakt/Výpočet]
- **Capex:** FY25/26 1,22 mld. (ocel 0,57, TKMS 0,22), výhled 1,4–1,6 mld. (Wismar u TKMS, vyšší čistý příspěvek na DRI) ([Quartr](https://web.quartr.com/m/sources/s59488132289)). [Fakt]
- **Dividenda:** 0,15 EUR (~93 mil.) beze změny. TKMS platí 0,70 EUR → ~23 mil. do TKA [Odhad]; tk accelis začne platit 30–50 % zisku za FY26/27 (výplata 2028). Buyback žádný. [Fakt]
- **Hodnocení:** realizace spin-offů je dobrá (TKMS, tk accelis, HKM). Slabší je komunikace výhledu (EBIT místo EBITDA) a nulová konkrétnost u výnosu z KONE. [Názor]

### Krok 6 – rozvaha

- **Konsolidovaně (30. 9. 2026):** hotovost 4,98 mld., hrubý dluh 0,82 mld., **net cash 4,16 mld.**, likvidita vč. linek 6,8 mld., žádné velké splatnosti; RCF 1,7 mld. nečerpán ([Quartr](https://web.quartr.com/m/sources/s64632591995), [výroční zpráva](https://web.quartr.com/m/sources/s65521036680)). [Fakt]
- **Holdingová net cash:** 4,16 − TKMS ~1,69 (likvidita 1,73 − dluh 0,04, [TKMS](https://web.quartr.com/m/sources/s53239947999)) − nucera ~0,60 (odhad z 30. 6.) + čistý dluh tk accelis 0,09 ([tk accelis](https://web.quartr.com/m/sources/s51719324292)) = **~1,96 mld.** v1 odhadoval 2,7–2,9 mld.; rozdíl dělá hlavně silný Q4 cash flow v TKMS. [Odhad]
- **Penze:** konsolidovaně **4,70 mld.** (z 5,30; německá diskontní sazba 3,8 → 4,8 %), >98 % v Německu, >60 % patří současným důchodcům (průměrný věk ~79 let). Výplaty ~0,4–0,5 mld. ročně se nemění ([Quartr](https://web.quartr.com/m/sources/s61995154205)). TKMS má 0,34 mld., tk accelis ~0,5 mld. → **holding ~3,85 mld.**, z toho ocel ~2,1 mld. [Fakt/Odhad]
- **Net debt / EBITDA s penzemi:** (4,70 − 4,16) / 1,50 = ~0,4× konsolidovaně; na holdingové bázi (3,85 − 1,96) proti EBITDA mimo kotované dceřinky výrazně vyšší. [Výpočet/Odhad]
- **Rating:** BB (S&P) / Ba3 (Moody's), stabilní výhled. [Fakt]

### Krok 7 – vlastnictví a governance

- **Beze změny od v1:** AKBH ~21 % s blokačním vlivem, podporuje samostatnost oceli; IG Metall a spolurozhodování jsou tvrdé omezení (restrukturalizační dohoda schválena 76 % zaměstnanců, [tiskovka](https://web.quartr.com/m/sources/s55002615959887415713773)).
- **Nové:** Goldman Sachs nad 5 % (5,005 %, hlasovací práva banky, 5. 12., dossier), BlackRock 5,74 % (19. 11., dossier). LTI představenstva: 30 % relativní TSR, 40 % ROCE, 30 % ESG ([Quartr](https://web.quartr.com/m/sources/s78241705404)). Nové insider nákupy ani prodeje jsem nenašel (neověřováno do hloubky). [Fakt]

## Požadovaný výnos a valuace (kroky 8–9)

### Krok 8 – rizikový profil a požadovaný výnos

**Baseline beze změny:** ~8–8,5 % p. a. (Bund 10Y ~3,3–3,4 %, SG 7. 12. čeká 3,38 % v 1Q27; prémie 4,5–5 %). [Odhad]

**Rizikové faktory TKA (aktualizace):**

1. **Penze a struktura spin-offu oceli (zvyšuje, +1,5 p. b.; v1 +1,5 až +2).** Účetně nižší (4,70 mld.) a model spin-offu je známý, alokace penzí ale ne. Hotovostní výplaty 0,4–0,5 mld. ročně se nezměnily.
2. **Cykličnost a politika oceli (zvyšuje, +1,5 až +2 p. b., beze změny).** Q4 ukázal, jak rychle ocel spadne na nulu (Rýn, energie).
3. **Spalování hotovosti v holdingu (zvyšuje, +1 až +1,5 p. b.; nový faktor místo „DRI“).** FCF 26/27 −0,4 až −0,7 mld. při holdingové hotovosti ~2 mld.; DRI je jeho součástí.
4. **Složitost holdingu (zvyšuje, +1 p. b., beze změny).**
5. **Kotva v listovaných podílech a KONE (snižuje, −1,5 p. b.).** TKMS, tk accelis a nucera za ~4,0 mld. + KONE ~3,5 mld. hrubě = ~117 % market capu.

**Závěr:** čistá prémie +4 až +6 p. b. → **požadovaný výnos 12–15 % p. a., beze změny.** [Názor]

**Horizont ~1,5 roku (do 6/2028):** Q1–Q2 26/27 (2–5/2027), closing KONE (2Q–3Q 2027), struktura spin-offu oceli (2027?), FY26/27 (12/2027). Start DRI (2029) a plný efekt HKM exitu (FY28/29) jsou za horizontem. [Odhad]

### Krok 9 – valuace

**SOTP při dnešních cenách (base vstupy)** [Fakt u tržních cen, jinak Odhad, výpočet v Pythonu]

| Blok | mld. EUR | EUR/akcie | Jak | Zdroj |
|---|---|---|---|---|
| TKMS 51 % | 2,79 | 4,48 | 32,4 mil. ks × 86,00 (close 11. 12.) | `state/prices.json` |
| tk accelis 51 % | 0,79 | 1,26 | 32,4 mil. ks × 24,24 (11. 12., nízká jistota) | `state/prices.json` |
| nucera ~50,2 % | 0,44 | 0,71 | 63,3 mil. ks × 7,00 (Xetra 11. 12.) | [onvista](https://www.onvista.de/aktien/DE000NCA0001) |
| TKE → KONE | 3,03 | 4,87 | hrubě 3,48 mld., srážka 13 % (čas, riziko, struktura) | krok 5 |
| Steel Europe (po cash-outech, před penzemi) | 2,00 | 3,21 | 0,80 mld. EBITDA × 4,5 − 1,6 mld. (DRI ~0,8, HKM ~0,3, restrukturalizace ~0,5) | [Quartr výhled](https://web.quartr.com/m/sources/s49292203755), v1 |
| Automotive Technology | 0,95 | 1,53 | ~6,5× normalizovaný EBIT ~0,175 mld. (střed guidance) − restrukturalizace 0,2 mld. | [Quartr](https://web.quartr.com/m/sources/s47897550446) |
| Decarbon bez nucera | 0,30 | 0,48 | opční hodnota (beze změny) | v1 |
| Holdingové náklady | −1,00 | −1,61 | ~0,16 mld. ročně × 6 | [Quartr](https://web.quartr.com/m/sources/s70583061464) |
| Penze (holding) | −3,08 | −4,95 | ~3,85 mld. × 0,8 | krok 6 |
| Holdingová net cash | +1,96 | +3,15 | krok 6 | |
| **NAV** | **8,17** | **13,13** | | |
| Diskont 10 % → **base** | **7,36** | **11,82** | proti 10,31 → **+14,6 %** | |

- **Kontrola:** listované podíly samy dělají 63 % market capu, s TKE (po srážce) a hotovostí **~140 %** (v1 129 %). [Výpočet]
- **Reverse SOTP:** dnešní cena implikuje ocel za **0,25 / 0,96 / 1,38 mld.** (diskont 0 / 10 / 15 %), tedy EBITDA **0,41 / 0,57 / 0,66 mld.** při 4,5×. V1 to bylo 0,62–0,90 mld. Trh tedy přestal platit za cestu k 1,2 mld. [Odhad, výpočet]
- **Citlivost na penze:** kdyby se diskontní sazba vrátila na úroveň z 9/2025 (penze holdingu ~4,45 mld.), base cíl klesne o ~0,6 EUR na ~11,2 EUR. [Výpočet]

**Multiples vs. peers:** beze změny od v1 (data z 9–10/2026, neaktualizováno). Čtení platí: diskont TKA nevzniká v ocelářském násobku, ale v penzích a holdingu. [Názor]

**Tři scénáře** (horizont 1,5 roku do 6/2028, cíl = NAV × (1 − diskont)) [Odhad, výpočet v Pythonu]

| Scénář | p | Ocel (EBITDA × násobek − cash-outy) | Listované podíly | TKE | AT / DT | Holding | Penze / net cash | Diskont | Cíl | Výnos (1,5 r. / p. a.) |
|---|---|---|---|---|---|---|---|---|---|---|
| Bear | 30 % | 0,50 × 4,0 − 1,7 = 0,3 | −20 % (3,21) | 2,6 | 0,70 / 0,15 | −1,1 | −3,47 / 1,6 | 15 % | **5,45 EUR** | −47 % / −35 % |
| Base | 50 % | 0,80 × 4,5 − 1,6 = 2,0 | dnes (4,01) | 3,03 | 0,95 / 0,30 | −1,0 | −3,08 / 1,96 | 10 % | **11,82 EUR** | +15 % / +9,5 % |
| Bull | 20 % | 1,15 × 5,0 − 1,4 = 4,35 | +20 % (4,82) | 3,4 | 1,20 / 0,40 | −0,7 | −2,89 / 2,1 | 5 % | **19,35 EUR** | +88 % / +52 % |

- **Bear:** ocel zůstane na spodní hraně guidance (0,5 mld.) kvůli energii, Rýnu a čínskému tlaku, spin-off se odloží za 2028, KONE přinese méně (pokles KONE nebo ústupky), obrana se přecení dolů. Holding spálí víc hotovosti.
- **Base:** ocel ~0,8 mld. ve FY27/28 (střed guidance 26/27 + přecenění auto kontraktů a další úspory), KONE closing ve 2H 2027, spin-off oceli se rýsuje, ale penze v holdingu zůstávají (ve SOTP je nesu jako dluh holdingu).
- **Bull:** ocel na cestě k 1,2 mld. (1,15 v FY27/28 run-rate), spin-off i s penzemi, výnos z KONE vrácen akcionářům, holdingové náklady rychle dolů, TKMS uzavře Kanadu.
- **Vážená cena 11,41 EUR → +10,7 % za 1,5 roku (~7,0 % p. a.) vs. požadovaných 12–15 % p. a. → pod laťkou.**
- **Citlivost pravděpodobností:** 25/50/25 (jako v1) → 12,11 EUR (~11,3 % p. a., těsně pod laťkou) · 35/45/20 → 11,10 (~5,0 %) · 20/50/30 → 12,80 (~15,5 %) · 15/50/35 → 13,50 (~19,7 %). Směrodatná odchylka výnosu 47 %. **Cena pro 12 % / 15 % p. a.: 9,63 / 9,26 EUR. Pro Buy (+50 %): ~7,6 EUR.** [Výpočet]
- **Rozpor se sell-side:** můj base (11,82) je ~21 % pod konsenzem ~15 EUR a ~34 % pod JPM (18). Nejblíž je DZ (13,50) a z dřívějška Barclays (Sell 9, 5/2026). Rozdíl dělají penze, hotovost holdingu a holdingové náklady, ne násobek oceli. [Názor]

### Krok 9b – co píšou analytici (research reporty)

**1. Přímé zmínky TKA** (nejnovější nahoře)

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 10. 12. 2026 | DZ Bank | Buy, fair value 15 ⬇️ 13,50 EUR | snížení po výhledu 26/27 (dossier · Tracker 12. 12., web finanznachrichten; v tomto běhu neověřeno) |
| 9. 12. 2026 | DZ Bank (Schlamp) | Buy | čeká spíš negativní revize odhadů a krátkodobý tlak na cenu ([ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/thyssenkrupp-aktie-ausblick-enttaeuscht-den-markt/70658600)) |
| 9. 12. 2026 | Deutsche Bank (Synagowitz) | Buy, 17 EUR (=) | Q4 slabé, první signály pro 2027 opatrné ([ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/corporate-news/thyssenkrupp-aktie-deutsche-bank-research-bleibt-bei-buy/70660514)) |
| 8. 12. 2026 | JPM (O'Kane) | Overweight, 18 EUR (=) | pokles je příležitost, EBITDA výhled jen ~2 % pod jeho očekáváním ([trading-treff](https://trading-treff.de/trading/thyssenkrupp-aktie-jpmorgan-rueckt-nicht-von-18-euro-ab)) |
| 8. 12. 2026 | analytik na callu (Fairclough) | – | po očištění o vyšší odpisy guidance obepíná konsenzus 1,15 mld. ([Quartr](https://web.quartr.com/m/sources/s85856574417024685793708)) |
| 4. 12. 2026 | Jefferies (Castello) | Buy, 16,50 ⬇️ 14 EUR | před výsledky ([aktiencheck](https://aktiencheck.de/artikel/thyssenkrupp-aktie-prognose-ausblick-unter-konsens-kursziele-von-10-bis-18-euro)) |
| 2.–3. 12. 2026 | JPM (O'Kane) | Neutral ⬆️ Overweight, 15,50 ⬆️ 18 EUR | vyšší ceny oceli v EU (dossier) |
| 24. 11. 2026 | JPM | Neutral, 17 ⬇️ 15,50 EUR | ([StockAnalysis](https://stockanalysis.com/quote/etr/TKA/ratings/)) |
| 23. 11. 2026 | Kepler Cheuvreux | Buy, 17 ⬇️ 14 EUR | (dossier) |
| 18. 11. 2026 | Deutsche Bank | Buy, 17 EUR | čekala solidní Q4 a opatrný výhled, což vyšlo (dossier) |
| ~9. 11. 2026 | LBBW | Kaufen, 19 ⬇️ 18 EUR | (dossier) |
| 21. 8. 2026 | Citi / Morgan Stanley | Buy 15 ⬆️ 20 / Hold 14,50 | ([StockAnalysis](https://stockanalysis.com/quote/etr/TKA/ratings/)) |
| 12. 5. 2026 | Barclays (Zhang) | **Sell, 9 EUR** | nejnižší cíl na trhu ([StockAnalysis](https://stockanalysis.com/quote/etr/TKA/ratings/)) |

Konsenzus k 2. 12.: 8 analytiků, 5× Buy / 3× Hold, průměr ~15,0 EUR, rozpětí 10–18 ([aktiencheck 8. 12.](https://aktiencheck.de/artikel/thyssenkrupp-aktie-prognose-ausblick-unter-konsens-kursziele-von-10-bis-18-euro)). V research logu (2026-11, 2026-12) TKA jménem v žádném broker reportu není, jen v tématech.

**2. Sektor a témata (#eu-industry, #eu-energy, #eu-defense, #metals)**

- **Ocel v Evropě:** JPM (2. 12., Year Ahead) mezi atraktivními sektory eurozóny jmenuje ocel; MS Zavolock (30. 11.) řadí M&M a Cap Goods na vrchol pro odraz cyklik. GS drží EU Industrial G&S Neutral (13. 11.). (log 2026-12 · JPM 2. 12.; log 2026-11 · MS 30. 11., GS 13. 11.; house-views)
- **Energie:** SG (30. 11.): elektřina v Německu ~148 EUR/MWh, ~1,7× proti jaru, brzdí energeticky náročný průmysl. GS (4. 12.) je medvědí na TTF. SG (23. 11.): TTF ~85 přes zimu, ~63 EUR/MWh v září 2027. (log 2026-11 · SG 30. 11.; themes #eu-energy)
- **Čína a obchodní ochrana:** Alpine (30. 11.) short železná ruda, převis oceli; BCA (2. 12.) zavřela long čínských materiálů s −29 %. Proti tomu EU nástroje DiversifyEU / ReadyEU (EK 9. 12.) a další obchodní ochrana pomáhají oceli. (log 2026-12 · Alpine, BCA, SG)
- **Obrana (TKMS = 43 % mcap TKA):** GS drží EU Defense OW (25. 11., 4. 12.), MS Zavolock ji řadí pod index (20. z 31). (house-views)
- **Sazby:** ECB hike v prosinci je hotová věc (SG 7. 12., MS 4. 12.), vyšší diskontní sazby snižují účetní penze TKA. (themes #ecb)

**3. Konsenzus vs. rozpory**

- **Shoda:** všichni berou výhled 26/27 jako slabý na EBIT/FCF a krátkodobě negativní pro odhady (DZ, DB). Ratingy po výsledcích nikdo nesnížil.
- **Rozpor:** JPM (18, čte EBITDA a ceny oceli) vs. DZ (13,50, čeká škrty odhadů) vs. Barclays (Sell 9). Rozdíl je hlavně v tom, zda rozhoduje EBITDA oceli (JPM), nebo FCF a penze (můj pohled, blíž DZ/Barclays).
- **Pro tezi:** zpochybňuje sell-side bull case (penze a hotovost holdingu v jejich cílech nevidím), potvrzuje můj base kolem 11–12 EUR. Nový argument pro bull: JPM a ceny oceli v EU (spot nahoru, kontrakty se přeceňují od Q2/Q3).

**4. Z grafů:** SG (30. 11.): ceny elektřiny baseload Německo ~148, Itálie ~175, Francie ~210 EUR/MWh (log 2026-11). K TKA konkrétně nic.

## Base rate, rizika a protiargument (kroky 10–11)

### Krok 10 – base rate check

Beze změny od v1, s jedním doplněním: **TKA sama za 14 měsíců provedla dva spin-offy s 51% podílem (TKMS, tk accelis)**, takže technické provedení spin-offu oceli má vyšší base rate než prodej (Tata, Liberty, EPCG, Jindal nevyšly). U oceli je ale složitější kapitálová struktura (penze ~2,1 mld., DRI, HKM do 2028) a pozice v cyklu. Bull (20 %) dál vyžaduje, aby TKA porazila vlastní historii u oceli. [Názor]

### Krok 11 – rizika podle závažnosti

1. **Penze a struktura spin-offu oceli.** Pokud ocel odejde bez svých ~2,1 mld. penzí, nebo s hotovostním věnem, je to přímý odpis hodnoty na akcii (~2,7 EUR při × 0,8). [Odhad]
2. **Ocel v 1H 26/27.** Q4 adj. EBITDA 12 mil. a stejné vlivy (Rýn, energie, odstávky) potrvají v Q1–Q2; guidance stojí na 2H a přecenění auto kontraktů. [Fakt/Názor]
3. **Spalování hotovosti v holdingu.** FCF 26/27 −0,4 až −0,7 mld. proti holdingové hotovosti ~2 mld.; capex roste na 1,4–1,6 mld. [Fakt/Odhad]
4. **KONE × TKE.** DOJ hloubková prověrka, EU dosud bez notifikace (k 28. 10.), ~75 % plnění v akciích KONE. [Fakt]
5. **DRI.** Rozpočet beze změny, ale vlastní čisté příspěvky porostou 3 roky; vodíkový tendr běží. [Fakt]
6. **Korelace s obranou.** TKMS je ~43 % mcap TKA; u Tomáše look-through expozice na TKMS ~9,4 % a obrana celkem 27 % portfolia. [Výpočet]
7. **Automotive a Decarbon.** Tržby AT −7 až −10 %, nucera na historických minimech (23. 11., [Deutsche Börse](https://live.deutsche-boerse.com/nachrichten/AKTIE-IM-FOKUS-Thyssenkrupp-Nucera-auf-Rekordtief---Ein-Jahr-zum-Vergessen-04530f01-53d0-4c0e-942e-ccff11696ca8)). [Fakt]
8. **Odbory, AKBH, politika.** Beze změny; nově spor EU–US o ocel s termínem na konci roku ([aktiencheck 11. 12.](https://aktiencheck.de/artikel/thyssenkrupp-aktie-mdax-verlierer-am-mittag-2026-12-11)). [Fakt]

**Nejsilnější protiargument proti mé (opatrné) tezi:** JPM má pravdu, že se výhled zhoršil hlavně opticky: EBITDA oceli je zhruba tam, kde se čekalo, a FCF táhne dolů jednorázová restrukturalizace (0,4 mld.). Cena přitom už neplatí nic za cestu k 1,2 mld. EBITDA, penze klesly o 0,6 mld. a spin-off oceli je poprvé konkrétní. K tomu přijde ~3,5 mld. z KONE (54 % market capu), o jehož využití se rozhodne v 2027. Pokud Q3 26/27 ukáže přecenění kontraktů a spin-off vezme penze, base je spíš 13–14 EUR a redukce pod 11 EUR by byla prodej u dna cyklu oceli. [Názor]

## Conviction, pozice, katalyzátory a monitoring (kroky 12–13)

### Krok 12 – conviction a velikost pozice

- **Conviction: nízká až střední (beze změny).** Rozptyl −47 % až +88 %, edge interpretační. Pozitivní je, že cena už nese méně optimismu; negativní, že hotovost holdingu a FCF jsou horší, než v1 počítal. [Názor]
- **Tomáš:** rámcová velikost **TKA 5–8 %**, současná **12,3 %** (`tools/portfolio.py`, ceny 11. 12.) → **převážená ~1,5×**.
    - **Rodina thyssenkrupp:** TKA 12,3 % + TKMS 4,1 % + TKCC 0,7 % = **17,1 %**. Look-through TKMS ~9,4 %, obrana celkem 27 %. Strop pro rodinu ~10–12 %. [Výpočet/Názor]
    - **Dopad bear scénáře:** ~−5,8 p. b. na portfoliu při 12,3 %, ~−3,8 p. b. při 8 %. [Výpočet]
    - **→ ⚡ Ke zvážení: redukovat TKA k ~8 %** (o ~4 p. b. portfolia). Postupně při odrazu nad ~10,8–11 EUR; pod ~9,5 EUR při stejných fundamentech redukci pozastavit (vážený výnos ≥ 12 % p. a.). Malé pozice TKMS a TKCC neřešit. [Názor]
    - Pozice je ~+35 % v zisku (`tools/portfolio.py`); před prodejem zkontroluj data nákupů kvůli 3letému časovému testu.
- **Michal:** TKA nedrží.
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

### Krok 13 – katalyzátory a monitoring

| Datum | Událost | Co sledovat |
|---|---|---|
| 17. 12. 2026 | ECB (hike) | diskontní sazby → penze |
| konec 12/2026 | spor EU–US o ocel | cla na evropskou ocel |
| 5. 2. 2027 | Valná hromada | dividenda 0,15, případně struktura oceli |
| **11. 2. 2027** | **Q1 2026/27** ([Quartr](https://web.quartr.com/m/events/735368)) | EBITDA oceli (Q4 bylo 12 mil.), potvrzení guidance 0,5–0,7 a FCF −0,7 až −0,4, H1/H2 split (CFO: „po Q1“) |
| 13. 5. 2027 | Q2 2026/27 ([Quartr](https://web.quartr.com/m/events/802167)) | první efekt přecenění auto kontraktů, restrukturalizační výdaje |
| 2Q–3Q 2027 | Closing KONE × TKE (12–18 M od 4/2026, tj. do ~10/2027) | nápravná opatření EU/DOJ, rozhodnutí o využití výnosu (buyback / zvláštní dividenda) |
| 2027 | Struktura a termín spin-offu oceli | **kolik z ~2,1 mld. penzí odejde s ocelí**, počáteční rozvaha oceli, velikost menšinového podílu TKA |
| 8/2027 | Q3 2026/27 | plný efekt cen oceli (CEO) |
| 12/2027 | FY 2026/27 | EBITDA oceli vs. 0,6, FCF, holdingová hotovost, holdingové náklady |
| 2027–2029 | DRI | čisté příspěvky TKA, vodíkový tendr, start 2029 |

**Potvrdí tezi (nové body):**
- Q1 26/27 (11. 2. 2027): potvrzená guidance oceli 0,5–0,7 mld. a FCF −0,7 až −0,4 mld.; Q2 (13. 5. 2027): adj. EBITDA oceli za 1H ≥ ~0,2 mld. s viditelným přeceněním auto kontraktů. [Odhad]
- FY 26/27 (12/2027): adj. EBITDA oceli ≥ 0,6 mld. a FCF před M&A ≥ −0,55 mld. (horní polovina guidance).
- Zveřejněná struktura spin-offu oceli do konce 2027, ve které s ocelí odejdou její penze (≥ ~2 mld.) bez hotovostního věna z holdingu nad ~0,5 mld.
- Closing KONE × TKE do 10/2027 bez podstatných ústupků a oznámené vrácení části výnosu akcionářům (≥ ~0,5 mld.).
- Holdingový cost base ve FY26/27 < 0,18 mld. (z ~0,22).
- Holdingová net cash (bez TKMS, nucera, tk accelis) ≥ ~1,5 mld. k 30. 9. 2027 před výnosem z KONE.

**Vyvrátí tezi (🔴, nové body):**
- Snížení guidance oceli pod 0,5 mld. během FY26/27, nebo skutečnost < 0,43 mld.
- FCF před M&A 26/27 horší než −0,7 mld. (snížení guidance v Q1–Q3).
- Spin-off oceli bez jejích penzí, s hotovostní dotací z holdingu > ~0,5 mld., nebo odklad za 2028.
- Zablokování / výrazné ústupky v dealu KONE × TKE, nebo closing po 10/2027.
- Holdingová net cash < ~1,0 mld. před výnosem z KONE.
- Přečerpání rozpočtu DRI (3 mld.) nebo nový odklad.

**KPI pro Tracker:** adj. EBITDA oceli (kvartálně, EUR/t, Mt) · FCF před M&A · holdingová net cash (konsolidovaná − TKMS − nucera + dluh tk accelis) · penze (konsolidované, holding, ocel) · holdingový cost base · ceny TKMS, TKCC, nucera, KONE (SOTP) · diskont k NAV · KONE × TKE (regulace, closing) · struktura spin-offu oceli · DRI · backlog TKMS.

## Zdroje (krok 14)

- **Quartr – TKA FY 2025/26 (8. 12. 2026):** [event + summary](https://web.quartr.com/m/events/722119) · [prezentace + Facts & Figures](https://web.quartr.com/m/documents/5129350) · [transcript analytického callu](https://web.quartr.com/m/documents/5133656) · [transcript tiskovky](https://web.quartr.com/m/documents/5132255) · [výroční zpráva](https://web.quartr.com/m/documents/3942217) · [earnings release](https://web.quartr.com/m/documents/3942218); konkrétní pasáže jsou odkázané u čísel v textu.
- **Quartr – dceřinky:** [TKMS FY prezentace (net financial position)](https://web.quartr.com/m/sources/s53239947999) · [TKMS výroční zpráva (backlog)](https://web.quartr.com/m/sources/s46322643515) · [tk accelis FY prezentace (čistý dluh, penze)](https://web.quartr.com/m/sources/s51719324292) · [tk accelis guidance](https://web.quartr.com/m/sources/s54489155691)
- **Repo:** companies/TKA/deep-dive-v1.md · companies/TKA/dossier.md · briefs/alerts/2026-12-09.md · research/log/2026-11.md, 2026-12.md · research/house-views.md · research/themes.md (#eu-industry, #eu-energy, #eu-defense, #metals, #ecb) · `state/prices.json` (11. 12.) · `tools/portfolio.py` (11. 12.)
- **Sell-side (web):** [aktiencheck 8. 12. – konsenzus, Jefferies, cena](https://aktiencheck.de/artikel/thyssenkrupp-aktie-prognose-ausblick-unter-konsens-kursziele-von-10-bis-18-euro) · [ad-hoc-news 9. 12. – DB](https://www.ad-hoc-news.de/boerse/news/corporate-news/thyssenkrupp-aktie-deutsche-bank-research-bleibt-bei-buy/70660514) · [ad-hoc-news 9. 12. – DZ](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/thyssenkrupp-aktie-ausblick-enttaeuscht-den-markt/70658600) · [trading-treff 9. 12. – JPM](https://trading-treff.de/trading/thyssenkrupp-aktie-jpmorgan-rueckt-nicht-von-18-euro-ab) · [ad-hoc-news – JPM upgrade](https://www.ad-hoc-news.de/boerse/news/corporate-news/thyssenkrupp-aktie-jpmorgan-stuft-auf-overweight-hoch/70608927) · [StockAnalysis – ratingy](https://stockanalysis.com/quote/etr/TKA/ratings/) · [MarketScreener – konsenzus 25. 11.](https://www.marketscreener.com/quote/stock/THYSSENKRUPP-AG-436698/consensus/)
- **Ceny:** [aktiencheck 9. 12.](https://aktiencheck.de/artikel/thyssenkrupp-aktie-mdax-gewinner-des-tages-2026-12-09) · [aktiencheck 11. 12.](https://aktiencheck.de/artikel/thyssenkrupp-aktie-mdax-verlierer-am-mittag-2026-12-11) · [onvista – nucera](https://www.onvista.de/aktien/DE000NCA0001) · [Stockopedia – KONE](https://www.stockopedia.com/share-prices/kone-oyj-HEL:KNEBV/) · [Deutsche Börse – nucera 23. 11.](https://live.deutsche-boerse.com/nachrichten/AKTIE-IM-FOKUS-Thyssenkrupp-Nucera-auf-Rekordtief---Ein-Jahr-zum-Vergessen-04530f01-53d0-4c0e-942e-ccff11696ca8)
- **KONE × TKE, ocel:** [MLex 28. 10.](https://www.mlex.com/mlex/articles/2543307) · [boerse-global 3. 11.](https://www.boerse-global.de/thyssenkrupp-aktie-stahl-boersengang-in-sicht/838531) · v1 zdroje (Reuters/GBAF, Investment Monitor, GMK Center)
- **Neověřeno:** DZ 13,50 EUR (převzato z dossieru, Tracker 12. 12.) · cena KONE (nízká jistota) a TKCC (nízká jistota) · net cash nucera k 30. 9. (použit stav 30. 6.) · alokace penzí mezi segmenty mimo ocel · multiples peers (stav 9–10/2026) · RSI · 52W rozpětí.

## Uložení (krok 15)

- Uloženo: `companies/TKA/deep-dive-v2.md`.
- Zbývá (hlavní běh): Claude Doc „Deep dive: thyssenkrupp (TKA) – 13. 12. 2026“, aktualizace dossieru (signál, historie signálu, scénáře, Potvrdí/Vyvrátí, KPI, katalyzátory, Deník změn, odkaz na v2), `universe.yaml → last_deep_dive: 2026-12-13`, odebrat TKA ze `refresh_queue` a přidat nový záznam (since: deep-dive-v2).

[Analýza uložena: companies/TKA/deep-dive-v2.md]
