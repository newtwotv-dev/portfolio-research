# Deep dive: Nu Holdings (NU) – v2 – 14. 12. 2026

_Aktualizace v1 (26. 11. 2026) z `refresh_queue`. Cena pro výpočty **12,62 USD** (close 11. 12. 2026, `state/prices.json`; MarketBeat 11. 12.: +3,2 % z 12,23). US trh od té doby neobchodoval. Váhy z `tools/portfolio.py` k 11. 12. (Tomáš 5,8 %, Michal 3,6 %). Výpočty v `companies/NU/valuation-v2.py`, které navazuje na `valuation-v1.py`._

## Co se změnilo od v1

**Spouštěč:** První Investor Day 8. 12. 2026 v New Yorku ([Quartr event](https://web.quartr.com/m/events/744463)). Přinesl ilustrativní cíle na rok 2031 „přes cyklus“: ROE > 40 %, ARPAC ~30 USD, RA NIM ~12 % a efficiency ~15 % ([slide 30](https://web.quartr.com/m/sources/s48054548103)). Navíc nový buyback **2 mld. USD do konce 2027**, platný od 9. 12., poté co se vyčerpal první program za 1 mld. z června ([CFO](https://web.quartr.com/m/sources/s94421272051448110175254), [slide 21](https://web.quartr.com/m/sources/s69117234300)). Tím se splnil bod „Potvrdí“ z v1, který se týkal cílů a kapitálu. Tracker zařadil refresh 9. 12. Další spouštěč budou výsledky Q4 2026 24. 2. 2027. [Fakt]

**Tabulka změn**

| Co | v1 (26. 11. 2026) | v2 (14. 12. 2026) | Změna | Proč |
|---|---|---|---|---|
| Signál | 🟡 Sledovat (držet, přikupovat pod ~11,4 USD) | 🟢 **Teze posílena** (držet, ⚡ přikoupit ke zvážení pod ~12,1 USD nebo po Q4) | ⬆️ | Investor Day splnil bod Potvrdí ke kapitálu a cílům. Úvěrová kvalita se ověří až ve Q4. Signál 🟢 platí od 9. 12. (dossier), v2 ho potvrzuje výpočtem |
| Cíle managementu | žádné | 2031: ROE > 40 %, ARPAC 30 USD, RA NIM 12 %, efficiency 15 %. Brazílie: zisk víc než 2×. Mexiko: zisk ≥ 60 % dnešní Brazílie | 🆕 | Investor Day, ilustrativní, ne guidance |
| Alokace kapitálu | „buyback nenalezen“ (**chyba v1**) | 1 mld. USD vyčerpána (~78,6 mil. akcií) + nová 2 mld. do konce 2027 (3,3 % market capu) | 🆕 ⬆️ | Snižuje počet akcií a drží ROE |
| Pravděpodobnosti bear/base/bull | 25/50/25 | **20/55/25** | ⬆️ | Riziko kapitálu a governance (M&A, US) je menší, úvěrové riziko trvá |
| Cíle bear/base/bull (USD) | 7,96 / 17,10 / 26,26 | **8,17 / 17,70 / 27,32** | ⬆️ | Stejný zisk, ale méně akcií díky buybackům (1 / 2 / 3 mld. USD) |
| Vážený cíl, výnos p. a. vs. požadovaný | 17,10 USD, ~17,6 % vs. 14–18 % | **18,20 USD, ~20,5 %** vs. **14–17 %** | ⬆️ | Vážený výnos se dostal nad pásmo požadovaného výnosu |
| Požadovaný výnos | 14–18 % p. a. | 14–17 % p. a. | ⬆️ | Faktor governance a alokace kapitálu klesl z +0,5–1 na 0–0,5 pb |
| Hranice Buy (+50 %) | ~11,4 USD | **~12,1 USD** | ⬆️ | Vyšší vážený cíl. Dnešní cena je 4 % nad hranicí |
| Velikost pozice Tomáš | rámec 4–6 % (5,7 %) | rámec **5–7 %** (5,8 %) | ⬆️ | Vyšší vážený výnos, conviction střední se sklonem nahoru |
| Velikost pozice Michal | rámec 2–3 % (3,6 %) | rámec 2–3 % (3,6 %) | = | Konzervativní portfolio. Riziko jedné země a úvěrového cyklu se nezměnilo |
| Mexiko (cíl) | base ~70 % Brazílie (Vélez, Q3 call, bez data) | ≥ 60 % **dnešního zisku** Brazílie do 2031, efficiency 39 % (z 68 %) | 🆕 | Poprvé číslo s datem |
| 🆕 bod „Vyvrátí“ | – | Buyback pozastavený nebo výrazně pomalejší. Makroprudenční limity BCB omezí karty a nezajištěné úvěry. Cena vkladů v Mexiku trvale > 100 % TIIE | 🆕 | Nová rizika z Investor Day |
| ❌ katalyzátor | Investor Day 8. 12. | splněno, vypuštěno | ❌ | – |

**Teze**

- v1: Trh oceňuje Nu jako brazilskou banku před úvěrovým cyklem (10,5× konsenzu zisku 2027, P/TBV ~4,5×). I když zisk poroste jen ~20 % ročně, tedy o ~15–20 % pod konsenzem, a násobek se nezvedne, vychází výnos kolem požadované laťky. Na Buy je ale potřeba buď nižší cena, nebo důkaz, že růst NPL je mix, ne cyklus.
- v2: Trh oceňuje Nu jako brazilskou banku před úvěrovým cyklem (**10,7×** konsenzu zisku 2027, P/TBV ~**4,6×**) **a nepočítá s tím, že přebytečný kapitál půjde zpět akcionářům (buyback 2 mld. USD do konce 2027) a že ROE vydrží nad 30 %**. I když zisk poroste jen ~20 % ročně, tedy o ~15–20 % pod konsenzem **a zhruba tempem, které implikují cíle managementu**, a násobek se nezvedne, vychází výnos **nad** požadovanou laťkou (**~20 % p. a.**). Na Buy je ale potřeba buď **cena pod ~12,1 USD**, nebo důkaz **ve Q4 a Q1**, že růst NPL je mix, ne cyklus.
- Proč: Investor Day vyřešil otázku alokace kapitálu, která v v1 tlačila ROE v base dolů (hromadění kapitálu). Úvěrovou otázku nevyřešil. [Názor]

**Body „Potvrdí / Vyvrátí“ z v1**

_U bodů „Vyvrátí“ znamená ✅, že se riziko nenaplnilo, a ❌, že se naplnilo._

| Bod (v1) | Stav | Čísla |
|---|---|---|
| Potvrdí: Investor Day s cílem ROE ≥ 28 % a rámcem návratu kapitálu | ✅ | ROE > 40 % přes cyklus (2031), buyback 2 mld. USD do konce 2027, priority kapitálu 1–5 ([slide 21](https://web.quartr.com/m/sources/s69117234300), [slide 30](https://web.quartr.com/m/sources/s48054548103)). Výhrada: cíle jsou ilustrativní a CFO odmítl dát číslo zisku na 2031 ([CFO](https://web.quartr.com/m/sources/s68279023062201941678694)) [Fakt] |
| Potvrdí: číselné cíle pro Mexiko (z tabulky katalyzátorů v1) | ✅ | zisk ≥ 60 % dnešní Brazílie do 2031 ([slide 22](https://web.quartr.com/m/sources/s53350238522)) [Fakt] |
| Potvrdí: Q4 s NPL 15–90 na IEP ≤ 8,0 %, NPL 90+ ≤ 7,5 % a růstem ≥ 25 % FXN | ⏳ 24. 2. 2027 | Poslední hodnoty (Q3): 8,0 % / 7,3 % / +33 %. Nepřímý ukazatel z Investor Day: NPL 90+ u karet klientů pod 3 minimální mzdy 9,2 % vs. 14,7 % u bank S1 (srpen 2026; v 12/2024 to bylo 8,6 % vs. 10,2 %) ([slide 14](https://web.quartr.com/m/sources/s81598408427)) [Fakt] |
| Potvrdí: ROE ≥ 27 % i v Q1 2027 | ⏳ ~5/2027 | Q3: 32 % [Fakt] |
| Potvrdí: efficiency pod 20 % i v 2027 | ⏳ (směr ✅) | Q3 19,3 %. Investice do Nu U.S. a Nu Global kumulativně < 100 bp do konce 2027, cíl 2031 ~15 % ([CFO](https://web.quartr.com/m/sources/s66453377448878475254989)) [Fakt] |
| Potvrdí: Mexiko viditelně ziskové | ⏳ | Segmentový zisk Nu nezveřejňuje. Efficiency Mexika 39 % (z 68 % v Q3 24), banková licence udělena ([slide 5](https://web.quartr.com/m/sources/s72857854306)) [Fakt] |
| Potvrdí: USD/BRL k 5,25 a začátek snižování Selic | ⏳ (trend spíš ❌) | USD/BRL ~5,70 po vrcholu ~6,00 (log 2026-12 · SG 7. 12.). JPM čeká Selic 13,75 % až do 6/2028 (`themes.md` 9. 12.). Fed 9. 12. +25 bp s jestřábími doty [Fakt] |
| Vyvrátí: NPL 90+ > 8 % nebo NPL 15–90 > 5,3 % | ✅ zatím ne (⏳ Q4) | 7,3 % / 4,9 % (Q3) [Fakt] |
| Vyvrátí: rekurentní RA NIM < 11 % | ✅ zatím ne | 12,7 % (Q3), cíl přes cyklus ~12 % [Fakt] |
| Vyvrátí: ROE < 26 % ve dvou kvartálech | ✅ zatím ne | 32 % [Fakt] |
| Vyvrátí: růst úvěrů pod ~20 % | ✅ zatím ne (⏳ Q4) | +33 % FXN (Q3) [Fakt] |
| Vyvrátí: stropy BCB na úroky karet | ⏳ | Makroprudenční pravidla jsou podle CEO LatAm zatím „volně definovaná“ ([Chanes](https://web.quartr.com/m/sources/s93171414083665912016887)). U revolvingu už strop platí, Vélez ho popisuje jako limit na 2× ([Vélez](https://web.quartr.com/m/sources/s66903700745557114555467)) [Fakt] |
| Vyvrátí: dopad Nu U.S. nad 100 bp efficiency | ✅ | Management znovu potvrdil kumulativně < 100 bp do konce 2027 [Fakt] |
| Vyvrátí: velká akvizice | ✅ | M&A jen „oportunisticky“ s vysokou laťkou. Organický plán je base case ([Vélez](https://web.quartr.com/m/sources/s57705815020545340102529), [CFO](https://web.quartr.com/m/sources/s71122304034798172896915)) [Fakt] |
| Vyvrátí: USD/BRL dlouhodobě nad 6,2 | ✅ zatím ne | ~5,70 [Fakt] |

**Co zůstává stejné**
- Hlavní riziko je pořád brazilský úvěrový cyklus: náklady na úvěr +73 % r/r proti portfoliu +33 %. Nová data přijdou až 24. 2. 2027.
- Zisk v base 2027–29 (4,9 / 5,9 / 7,0 mld. USD) a násobky scénářů (8,5× / 12× / 15×) jsou beze změny. Mění se jen počet akcií.
- Horizont do 11/2028 a conviction střední.

---

## Verdikt

- **Signál:** 🟢 **Teze posílena: držet. ⚡ Přikoupit ke zvážení pod ~12,1 USD, nebo po Q4 (24. 2. 2027), pokud ukáže NPL 15–90 na IEP ≤ 8,0 %, NPL 90+ ≤ 7,5 % a růst ≥ 25 % FXN.** [Názor]
- **Scénáře (cíl k 11/2028 na forward zisk 2029E):** bear **8,17 USD** (−35 %, 20 %) · base **17,70 USD** (+40 %, 55 %) · bull **27,32 USD** (+116 %, 25 %). **Vážený cíl 18,20 USD = +44 % za ~1,96 roku, ~20,5 % p. a.** [Odhad, Python]
- **Požadovaný výnos 14–17 % p. a.** Vážený výnos je nad pásmem, ale pod hranicí Buy (+50 %), která vychází pod ~12,1 USD. [Odhad]
- **Velikost pozice:** Tomáš rámec 5–7 %, dnes 5,8 %, tedy v rámci. Michal rámec 2–3 %, dnes 3,6 %, tedy mírně převážený: držet, nepřikupovat. [Názor]
- **Co rozhodne:** Q4 2026 (24. 2. 2027: NPL, tempo buybacku, výhled 2027), konkrétní makroprudenční pravidla BCB, Q1 2027 (sezónně nejhorší úvěrový kvartál), Selic a BRL.

## Krok 0 – snapshot

Změněné řádky. Ostatní (sektor, HQ, listing, CEO/CFO, IR, beta, struktura hlasů) jsou beze změny od v1.

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Cena, 52W | **12,62 USD** (close 11. 12., +3,2 %). 8. 12.: 12,01 · 9. 12.: 13,03 (+8,5 %) · 10. 12.: 12,23 (−6,1 %, ten den S&P 500 −2,9 %). 52W 11,20–18,98 USD. Close konce 2025 16,74 USD → **YTD −24,6 %** [Fakt / výpočet] | `state/prices.json`, [MarketBeat 11. 12.](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-shares-up-32-whats-next-2026-12-11/), [24/7 Wall St. 10. 12.](https://247wallst.com/investing/2026/12/10/nubank-stock-jumps-8-5-on-a-2-billion-buyback/) |
| Akcie, market cap | 4,84 mld. akcií (StockAnalysis, nejisté, zda už zahrnuje celý první buyback 78,6 mil. ks) → **61,1 mld. USD** [Fakt / výpočet] | [Yahoo 12. 12.](https://finance.yahoo.com/markets/stocks/articles/nubank-bought-back-stock-first-152411933.html), `valuation-v2.py` |
| Násobky | P/E TTM **15,6×**, na konsenzus EPS 2027 (1,18) **10,7×**, 2028 8,4×. P/B 4,26×, **P/TBV ~4,6×** (TIKR: 4,4× k 8. 12. vs. 5letý průměr 7,4×; Yahoo: 4,8× k 10. 12. vs. 3letý 8,2×) [Fakt / výpočet] | `valuation-v2.py`, [TIKR 9. 12.](https://www.tikr.com/blog/nu-holdings-soars-7-on-doubled-2-billion-buyback-after-first-investor-day), [Yahoo 12. 12.](https://finance.yahoo.com/markets/stocks/articles/nubank-bought-back-stock-first-152411933.html) |
| Kapitál | **34 % manažerského kapitálu k RWA**, vlastní kapitál 14,3 mld. USD (+36 % r/r), krytí 90+ 234 %, čisté úvěry / funding 57 %, vklady 47,5 mld. (+19 %) [Fakt] | [Quartr slide 19](https://web.quartr.com/m/sources/s79326517667) |
| Konsenzus | MarketBeat: Moderate Buy, 9 B / 3 H / 1 S, průměrný cíl **17,91 USD** (11. 12.). 24/7 Wall St.: průměr 17,19 USD (10. 12.). v1: 17,63 USD (StockAnalysis, 23 analytiků) → zdroje se liší, trend je spíš mírně ⬇️ [Fakt] | [MarketBeat](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-shares-up-32-whats-next-2026-12-11/), [24/7 Wall St.](https://247wallst.com/investing/2026/12/10/nubank-stock-jumps-8-5-on-a-2-billion-buyback/) |
| Likvidita | 9. 12. 118 mil. akcií (průměr ~66,7 mil.) → ~0,8 mld. USD denně, **nadprůměrná** [Fakt / Odhad] | [MarketBeat 9. 12.](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-shares-climb-81-whats-next-2026-12-09/) |
| RSI 14 | **~49**, neutrální (Wilder, closy do 11. 12.; chybí 2. a 7. 12., 3. a 4. 12. jsou vnitrodenní, **nízká jistota**) [Odhad] | `valuation-v2.py` |

## Krok 1 – zdroj a kontext idey

Zdroj idey je beze změny od v1 (stávající pozice, dossier od 19. 11. 2026).

**Pohyb ceny od v1:** 27. 11. +4,5 % na 12,92 USD po jmenování Trabuca ministrem financí. 4. 12. ~11,98 USD, protože Brazílie byla za týden −6 % (log 2026-12 · GS 4. 12.). 8. 12. close 12,01 USD v den Investor Day. **9. 12. +8,5 % na 13,03 USD při objemu 118 mil. akcií**, první den nového buybacku. 10. 12. −6,1 % na 12,23 USD spolu s celým trhem (S&P 500 −2,9 %, `state/prices.json` notes). 11. 12. 12,62 USD. Akcie je tedy zpátky u úrovně v1 a reakce na Investor Day se zhruba ze tří čtvrtin vrátila. [Fakt, zdroje v kroku 0]

**Trh a výhled (nové z Investor Day):** Brazílie, Mexiko a Kolumbie tvoří zisková pole (profit pool) ~160 mld. USD. V Brazílii má Nu 65 % dospělých, ale jen ~8 % ziskového poolu spotřebitelů a malých firem, který je 110 mld. USD ([Vélez](https://web.quartr.com/m/sources/s68414452439279116232098), [Chanes](https://web.quartr.com/m/sources/s51748249987785821890272)). Nu jako primární banku má 27 % Brazilců, druhá banka 12 % ([Brazil Journal](https://braziljournal.com/nubank-projeta-roe-acima-de-40-acao-dispara)). US konzumní ziskový pool je podle Nu 563 mld. USD, tedy ~6× Brazílie ([slide 27](https://web.quartr.com/m/sources/s65826453425)). [Fakt] Makro se od v1 spíš zhoršilo: JPM snížil Brazílii na N a čeká Selic 13,75 % až do 6/2028, Fed 9. 12. zvedl sazby s jestřábími doty a USD je silný (`themes.md` 9. a 11. 12.). Mexiko domy naopak zvedají (GS a JPM OW). [Fakt] [Názor] Investor Day posunul debatu z otázky „kam s kapitálem“ na otázku „vydrží úvěr“.

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Beze změny od v1. Cena odpovídá ~10,7× konsenzu EPS 2027 a reverse excess-return model při ke 13–14 % implikuje, že ROE zestárne na **24,4–27,9 %** (v1: 24,0–27,4 %). Sell-side po Investor Day oceňuje dlouhodobou vizi, ale čeká hrbolatý rok 2027: BTG čeká příležitosti koupit levněji během roku, Itaú BBA chce lepší cenu nebo jasno v úvěrech ([Seu Dinheiro 9. 12.](https://www.seudinheiro.com/2026/empresas/nubank-roxo34-promete-lucrar-como-nunca-ate-2031-mas-analistas-querem-ver-2027-primeiro-mazv/)). [Fakt / Odhad]

**Co si myslím já (nové body tučně):**
1. Růst NPL je z velké části mix, ne jen cyklus (beze změny od v1). **Nová data z Investor Day jdou stejným směrem:** u karet klientů pod 3 minimální mzdy vzrostlo NPL 90+ u Nu za 20 měsíců z 8,6 na 9,2 %, u velkých bank (S1) z 10,2 na 14,7 %. Podíl Nu v tomto segmentu přitom stoupl na 27 % ([slide 14](https://web.quartr.com/m/sources/s81598408427)). Soukromé payroll půjčky mají NPL 90+ 6,9 % proti 10,9 % trhu ([Quartr summary](https://web.quartr.com/m/sources/s78868387014)). Nu tedy roste do rizika pomaleji než trh. Jde ale o data managementu, ne o nezávislou kontrolu. [Fakt / Názor]
2. ROE stojí na nákladech (beze změny od v1). **Investor Day to kvantifikoval:** Brazílie má ROE 42 % při efficiency 16 %. Se stejnými maržemi a efficiency 50 % (průměr incumbentů) by měla ROE ~10 % ([CFO](https://web.quartr.com/m/sources/s73750399308434089161508), [slide 13](https://web.quartr.com/m/sources/s85252197522)). [Fakt]
3. **🆕 Kapitál přestává ředit ROE.** Bez přebytečného kapitálu by ROE v Q3 bylo 56 % místo 32 % ([slide 20](https://web.quartr.com/m/sources/s67292826081)). Buyback 2 mld. USD (~3,3 % market capu) a cíl LDR 70–80 % (dnes 57 %) ukazují, že management chce ROE držet vysoko, ne nechat kapitál hromadit. V v1 jsem v base počítal s ROE 2028 kolem 25 % bez buybacku. Teď vychází ~27 % i s konzervativním ziskem. [Fakt / Odhad]
4. I opatrný base dává výnos. Zisk 2027/28/29 4,9 / 5,9 / 7,0 mld. USD (CAGR ~20 %) zhruba odpovídá tempu, které implikují cíle managementu (~10,8 mld. v 2031 podle Itaú BBA, CAGR ~21,5 %). Je pod konsenzem 2027–28 a nad vlastním odhadem Itaú BBA (~8,2 mld. v 2031, CAGR ~15 %). [Odhad, `valuation-v2.py`]

**Proč je trh vedle (a kde ne):** Trh se bojí, že ROE spadne k ~25 % (Citi). Pokud ale Q4 a Q1 nepotvrdí úvěrový cyklus, kapitálová disciplína drží ROE nad 30 % a cena 4,3× knihy je při ROE 30 % a růstu 8 % v pásmu férové hodnoty (krok 9). Variant perception je **mírná až střední** (v1 mírná): přibyl argument kapitálu, úvěrový argument trvá. Vlastní informační výhodu nemám. Analýza pokračuje. [Názor]

## Krok 3 – byznys model

Struktura P&L, portfolio a reporting jsou beze změny od v1 (Q3 2026). **Nová data z Investor Day:** [Fakt, zdroje u bodů]

| Oblast | Data | Zdroj |
|---|---|---|
| Efficiency po zemích | Brazílie 16 % (z 23 % v Q3 24), **Mexiko 39 % (z 68 %)**, **Kolumbie 52 % (ze 105 %)**. Peers: Itaú Retail 41 %, Inter 45 %, BBVA MX 33 %, Bancolombia 44 % | [slide 5](https://web.quartr.com/m/sources/s72857854306) |
| ROE vs. efficiency (peers, Q3 26 anual.) | Nu Brazílie 45 % / 16 %, Kaspi 42 % / 23 %, Nu Holdings 32 % / 19 %, Revolut 35 % / 49 % (2025), Itaú Retail 26 % / 41 % | [slide 15](https://web.quartr.com/m/sources/s53655357472) |
| Výnos vkladů v % benchmarku | Brazílie 86 % Selic (Itaú 70 %), Kolumbie 78 % IBR, **Mexiko 114 % TIIE** (Banorte 39 %), Nu US 96 % fed funds | [slide 11](https://web.quartr.com/m/sources/s71579234607) |
| Ceny úvěrů v Brazílii | revolving karet na úrovni Banco do Brasil, levnější než Itaú (1,07×) a Mercado Pago (1,37×); INSS payroll nejlevnější na trhu | [slide 12](https://web.quartr.com/m/sources/s62376638638) |
| Produktivita | tržby na zaměstnance 2,4 mil. USD (Brazílie 3,2), SoFi 1,2, Itaú 0,9. Klienti na zaměstnance ~14 500 vs. ~1 000 u velkých bank v Americe | [slide 8](https://web.quartr.com/m/sources/s43977481082), [Quartr summary](https://web.quartr.com/m/sources/s61979077862) |
| Páky v Brazílii | ~1 mil. nových klientů měsíčně, ARPAC v 8. roce ~6× proti 1. roku, primární klient ~3× ARPAC, 35 mld. USD karet a půjček + 25 mld. payrollu primárních klientů jinde, soukromý payroll ~4× originace od Q4 25, affluent ~5× ARPAC, 7 mil. firem | [slide 23](https://web.quartr.com/m/sources/s52164800714) |
| Mexiko | ~300 tis. nových klientů měsíčně, 17 % dospělých, primacy 8 % (z ~2 % v 2023), 41 mil. payroll účtů dostupných díky licenci, SPEI financování +89 % r/r | [slide 25](https://web.quartr.com/m/sources/s50544449931) |
| Kolumbie | „fee card“ zvedla schválení karet o 33 pb r/r, >3 mil. držitelů, č. 1 vydavatel karet | [Chanes](https://web.quartr.com/m/sources/s74711105970022325633919) |
| Nebankovní příjmy | **NuCel** (MVNO) >1 mil. uživatelů, č. 1 MVNO v Brazílii, +47 % ARPAC u uživatelů. NuCoin 12 mil. příjemců výhod za 60 dní. NuPay u 55 % top 100 e-shopů | [Chanes](https://web.quartr.com/m/sources/s63719195893610335076641), [Chanes](https://web.quartr.com/m/sources/s58314704635526636908774) |
| Nu U.S. | spuštěno 10. 9., bez placeného marketingu, 67 % žadatelů chce celý balíček, 70 % aktivace do 30 dní, 50 % prvních klientů už má účet u Nu v LatAm. Ilustrace: 10 mil. klientů (< 4 % dospělých) × ~800 USD hrubého zisku × efficiency 20 % ≈ **4,8 mld. USD čistého zisku**, „není guidance“ | [Quartr summary](https://web.quartr.com/m/sources/s47493263406), [Junqueira](https://web.quartr.com/m/sources/s78127665454599755723229) |
| AI | AI private banker 18 mil. měsíčních uživatelů, AI vyřeší 48 % chatů bez člověka. Underwriting podle Nu za 18 měsíců získal zlepšení ~7 let | [Quartr summary](https://web.quartr.com/m/sources/s192945914050004515984), [Ramanath](https://web.quartr.com/m/sources/s93445724748448375358532) |

**Moat:** [Názor] Hodnocení v1 (silný v nákladech, střední v underwritingu) platí. Investor Day ho podložil srovnáním s globálními peers, ale data jsou z „Nu analysis“, ne nezávislá. **Nový varovný signál:** v Mexiku platí Nu za vklady 114 % TIIE, takže tam si podíl kupuje drahým fundingem. Banková licence to má změnit přes payroll účty a vyšší pojištění vkladů. To je metrika k hlídání.

**Produkt a recenze:** beze změny od v1. NPS 77 v Brazílii a 79 v Mexiku uvádí management ([Quartr summary](https://web.quartr.com/m/sources/s55656097851)). [Fakt]

## Krok 4 – finance

Beze změny od v1. Nové výsledky nejsou, Q4 2026 vyjde 24. 2. 2027. Investor Day potvrdil čísla za LTM (Q4 25–Q3 26): tržby 22,3 mld. USD, čistý zisk 3,9 mld., efficiency 19 % a ARPAC 16,5 USD za LTM, resp. 17,7 USD v Q3 ([slide 18](https://web.quartr.com/m/sources/s49993686415)). [Fakt] Konsenzus EPS 2026 se podle TIKR a Yahoo pohybuje kolem 0,87–0,88 USD ([TIKR](https://www.tikr.com/blog/nu-holdings-soars-7-on-doubled-2-billion-buyback-after-first-investor-day), [Yahoo](https://finance.yahoo.com/markets/stocks/articles/nubank-bought-back-stock-first-152411933.html)). V v1 to bylo 0,93 (adj., StockAnalysis), tedy mírně ⬇️, ale zdroje se liší. [Fakt] Guidance na 2027 management nedal. [Fakt]

## Krok 5 – alokace kapitálu

**Oprava v1:** V v1 jsem psal, že program zpětného odkupu jsem nenašel. To bylo chybně. První buyback za 1 mld. USD byl ohlášen 3. 6. 2026 a 8. 12. byl vyčerpaný ([CFO](https://web.quartr.com/m/sources/s61076272727297774419542)). [Fakt]

- **Buyback 1 (6–12/2026):** 1 mld. USD, podle Yahoo ~78,6 mil. akcií (~1,6 %). Implikovaná průměrná cena ~12,7 USD [Odhad, výpočet]. Jiný zdroj uvádí v průběhu programu 41 mil. akcií za ~12,30 USD (~15× zisku), takže **čísla nejsou konzistentní** ([Yahoo 12. 12.](https://finance.yahoo.com/markets/stocks/articles/nubank-bought-back-stock-first-152411933.html)). [Fakt / Odhad]
- **Buyback 2 (9. 12. 2026 – 31. 12. 2027):** až 2 mld. USD = **3,3 % market capu**, tedy ~158 mil. akcií při 12,62 USD. Zhruba 35 % přebytku (2,1 mld. v regulovaných entitách + 3,6 mld. na holdingu) a ~40 % zisku 2027 v base. Program nezavazuje firmu k nákupu ([TIKR](https://www.tikr.com/blog/nu-holdings-soars-7-on-doubled-2-billion-buyback-after-first-investor-day)). [Fakt / Odhad, výpočet]
- **Priority kapitálu (CFO):** (1) prohloubit Brazílii, Mexiko a Kolumbii se stávajícími produkty, (2) nové produkty a segmenty (payroll, malé firmy, affluent), (3) Nu U.S. a Nu Global, kumulativně < 100 bp efficiency do konce 2027, (4) oportunisticky M&A: schopnosti, talent nebo trhy, kam se model přenese, (5) přebytek zpět přes buybacky ([CFO](https://web.quartr.com/m/sources/s66453377448878475254989), [slide 21](https://web.quartr.com/m/sources/s69117234300)). Dividenda v plánu není. [Fakt]
- **Páky ROE (ilustrace Nu):** po odečtení přebytečného kapitálu ROE v Q3 56 %. Po využití přebytečné likvidity RA NIM 16,7 %. LDR 70–80 % označil CFO za rozumný cíl ([slide 20](https://web.quartr.com/m/sources/s67292826081), [CFO](https://web.quartr.com/m/sources/s49438379639820778259777)). [Fakt]
- **M&A:** laťka podle CFO „bez kompromisu“, akvizice by „musela být skvělá“. Příklad talentové akvizice je Hyperplane ([Vélez](https://web.quartr.com/m/sources/s57705815020545340102529), [CFO](https://web.quartr.com/m/sources/s71122304034798172896915)). Implikovaný násobek spočítat nejde, žádná transakce není ohlášena. [Fakt]
- [Názor] Tohle je hlavní posun proti v1. Riziko „zisk se hromadí a ROE klesá“ je menší. Bull scénář v v1 počítal s návratem kapitálu a ten se teď stal součástí base. Na druhou stranu cíl ROE > 40 % stojí z velké části na **vyšší páce** (méně přebytečného kapitálu a vyšší LDR, tedy víc úvěrů stejným domácnostem). Kvalita růstu se tím přesouvá zpátky na underwriting.

## Krok 6 – rozvaha

Beze změny od v1. Investor Day uvádí k Q3 34 % manažerského kapitálu k RWA, krytí 234 % (podle CFO „zůstane v tomto pásmu“), LDR 57 % a vklady 47,5 mld. USD (+19 % r/r) ([slide 19](https://web.quartr.com/m/sources/s79326517667), [CFO](https://web.quartr.com/m/sources/s71805715217162777456375)). Na 48 mld. vkladů je podle CFO ~20 mld. USD, které „by mohly, možná měly“ jít do úvěrů. [Fakt] [Názor] Rozvaha je dál silná. Buyback 2 mld. ji nijak nenapíná.

## Krok 7 – vlastnická struktura a governance

Beze změny od v1 (Vélez 74,4 % hlasů, controlled company, KPMG). Nové:
- **Insider prodeje:** Cristina Junqueira (spoluzakladatelka, CEO Nu U.S.) prodala 27. 11. 250 tis. akcií za 12,96 USD (~3,2 mil. USD) a přímo drží 2,28 mil. akcií. Ředitel Fragelli prodal 30. 11. 20 tis. akcií za 13,00 USD. Insideři za kvartál prodali 295 tis. akcií za ~3,9 mil. USD ([MarketBeat 9. 12.](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-shares-climb-81-whats-next-2026-12-09/)). [Fakt] [Názor] Vůči podílu Junqueiry je to malé, ale prodej 11 dní před Investor Day při ceně blízko 52W minima není dobrý signál.
- **Management:** Investor Day představil tým: Livia Chanes (CEO Latinská Amerika), Emilia Lopez (Chief Credit Officer, dřív Capital One a JPMorgan Chase, u Nu ~3 roky), Rohan Ramanath (AI) a **Roberto Campos Neto** (bývalý guvernér BCB) jako EVP pro veřejnou politiku ([slide Q&A](https://web.quartr.com/m/sources/s67123460432), [Lopez](https://web.quartr.com/m/sources/s70032490589333119378529), [Campos Neto](https://web.quartr.com/m/sources/s74952917239039290425856)). [Fakt] [Názor] Bývalý guvernér BCB ve vedení posiluje vyjednávací pozici u makroprudenčních pravidel. Je to ale i riziko „revolving door“ v politicky citlivém prostředí Lulovy vlády.
- **Crowding:** beze změny (HF ~10 % kapitalizace, GS 20. 11.).

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** 10Y UST 4,88 % (11. 12., `state/prices.json`) plus akciová prémie ~4,5–5 % → **9–10 % p. a.**, beze změny. [Odhad]

**Faktory (změny proti v1):**
1. **Koncentrace na Brazílii a politiku: beze změny (+3 až +4 pb).** Makro je spíš horší: JPM Brazílie OW → N a Selic 13,75 % do 6/2028, GS skeptický k fiskálu (deficit > 8 % HDP), HDP 3Q −0,4 % q/q. Proti tomu Gavekal čeká silnější BRL a prostor pro Selic (`themes.md` 2.–13. 12.).
2. **Nezajištěný úvěr v pozdní fázi cyklu: beze změny (+1,5 až +2,5 pb).** Investor Day ukázal lepší vývoj NPL než u bank S1, ale Q4 a Q1 teprve přijdou. Makroprudenční pravidla BCB jsou zatím nejasná.
3. **Kurz: beze změny (+0,5 až +1 pb).** Jestřábí Fed a silný USD tlačí na EM FX (MS, ING 11. 12.).
4. **Governance a alokace kapitálu: snižuje se z +0,5–1 na 0 až +0,5 pb.** Buyback, strop na US investice < 100 bp a vysoká laťka pro M&A odstranily největší obavu („drahá akvizice v USA“). Zůstává status controlled company a insider prodeje.
5. **Nákladová výhoda a kapitál: beze změny (−1,5 až −2,5 pb).** Investor Day ji potvrdil daty.

**Závěr:** **Požadovaný výnos 14–17 % p. a.** (v1 14–18 %). Horní hranice klesla díky jasné alokaci kapitálu. Dolní zůstává, dokud Q4 a Q1 nepotvrdí úvěrovou kvalitu. Pořád je to o něco víc než SOFI (14–17 %), protože u Nu je navíc riziko země a měny. [Názor]

**Horizont:** beze změny, do 11/2028 (~1,96 roku). [Odhad]

## Krok 9 – valuace

**Peers:** tabulka v1 platí (data k listopadu). Změny: NU P/E TTM 15,6×, P/B 4,26×, P/TBV ~4,6×. INTR při 4,00 USD (11. 12.) ~5,8× TTM (dopočet z 5,2× při 3,60 USD) [Odhad]. Investor Day přidal srovnání ROE a efficiency s globálními bankami (krok 3, [slide 15](https://web.quartr.com/m/sources/s53655357472)): jedinou podobnou kombinací je Kaspi (ROE 42 %, efficiency 23 %). [Fakt]

**Reverse excess-return model** (stejný model jako v1, cena 12,62) [Odhad, Python]
- Dnešní cena implikuje trvalé ROE_T **21,2 % při ke 12 %, 24,4 % při 13 %, 27,9 % při 14 % a 31,7 % při 15 %** (v1: 20,8 / 24,0 / 27,4 / 31,1 %).
- Varianta s návratem kapitálu (kniha roste z 18 % na 5 %, ROE startuje na 32 %): ROE_T 28,3 % při ke 13 % a 32,6 % při 14 %. Když firma reinvestuje méně, musí trh věřit vyššímu ROE. Ilustrace: **ROE trvale 40 % (cíl 2031) při ke 14 % dává 15,50 USD**, ROE 30 % dává 11,61 USD a ROE 22 % (Itaú) 9,55 USD.
- Závěr: trh počítá s ROE ~25–30 %. Cíl managementu (> 40 %) v ceně není ani z poloviny.

**Justified P/B = (ROE − g)/(ke − g)** [Odhad, Python]: při ROE 30 % a g 8 % vychází 4,4× (ke 13 %) až 3,1× (ke 15 %). Při ROE 40 % je to 6,4× až 4,6×. Dnešní P/B je 4,26×. Cena tedy odpovídá ROE ~30 % při ke 13 % nebo ROE ~40 % při ke 15 %.

**Kontrola proti Investor Day („management case“)** [Odhad, Python]: Itaú BBA spočítala, že cíle implikují zisk 2031 ~10,8 mld. USD, tedy 2,6× jejich odhadu na 2026 (4,2 mld.) a o 32 % nad jejich vlastním odhadem 2031 ([Brazil Journal](https://braziljournal.com/nubank-projeta-roe-acima-de-40-acao-dispara), [Seu Dinheiro](https://www.seudinheiro.com/2026/empresas/nubank-roxo34-promete-lucrar-como-nunca-ate-2031-mas-analistas-querem-ver-2027-primeiro-mazv/)). Při P/E 12× koncem 2030 a diskontu 15 % to dává dnešní hodnotu **15,60 USD**, při 17 % 14,56 USD a při P/E 10× 13,00 USD. Vlastní odhad Itaú BBA (~8,2 mld.) dává 11,0–11,8 USD. **Cena 12,62 USD tak leží mezi Itaú BBA a managementem, blíž Itaú.**

**Tři scénáře** (cíl k 11/2028 = forward P/E × zisk 2029E / akcie v 11/2028; ředění ~0,5 % ročně, buybacky podle scénáře) [Odhad, Python]

| Scénář | P | Zisk 2027 / 28 / 29 (mld. USD) | Buybacky do 11/2028 | Akcie 11/2028 | P/E | EPS 2029 | Cíl | Výnos (celkem / p. a.) | ROE 2028, P/B v cíli | Klíčový předpoklad |
|---|---|---|---|---|---|---|---|---|---|---|
| Bear | 20 % (z 25) | 3,8 / 4,1 / 4,6 | 1 mld. za ~10 USD (program zpomalí) | 4,79 mld. | 8,5× | 0,96 | **8,17 USD** | −35 % / −20 % | 20 %, 1,8× | Brazilská recese a předlužení, BCB limity na karty, USD/BRL 6+, ocenění jako Itaú |
| Base | 55 % (z 50) | 4,9 / 5,9 / 7,0 | 2 mld. za ~14 USD (program splněn) | 4,75 mld. | 12× | 1,48 | **17,70 USD** | +40 % / +19 % | 27 %, 3,5× | Zisk ~15–20 % pod konsenzem 2027, tempo blízko cílů managementu, NPL 90+ 7–7,5 %, Mexiko roste, BRL ~5,5–5,7 |
| Bull | 25 % (=) | 5,4 / 6,9 / 8,6 | 3 mld. za ~18 USD (další program 2028) | 4,72 mld. | 15× | 1,82 | **27,32 USD** | +116 % / +48 % | 32 %, 5,2× | Měkké přistání, Selic dolů od 2H27, BRL 5,25, zisk blízko konsenzu, trh začne věřit ROE > 35 % |

- **Vážená cílová cena 18,20 USD → +44,2 % za ~1,96 roku, ~20,5 % p. a.** (v1: 17,10 USD, ~17,6 % p. a.)
- Rozklad změny: samotné buybacky při vahách v1 (25/50/25) dávají 17,72 USD (+0,62). Nové váhy přidávají dalších +0,48.
- **Požadovaný výnos 14–17 % p. a. → vážený výnos je nad pásmem, ale pod hranicí Buy.** +50 % k váženému cíli vychází při ceně **~12,13 USD**, tedy 4 % pod dnešní cenou.
- Citlivost na pravděpodobnosti: 25/50/25 → 17,72 USD (18,9 % p. a.) · 30/50/20 → 16,76 (15,6 %) · 20/50/30 → 18,68 (22,1 %) · 15/55/30 → 19,16 (23,7 %).
- Cena, při které vážený výnos vychází 14 / 16 / 17 % p. a.: 14,08 / 13,60 / 13,38 USD. Nad ~13,4 USD je pozice „držet bez přikupování“, nad ~14,1 USD je výnos pod laťkou.
- Citlivost na BRL (~80 % zisku z Brazílie): BRL −10 % proti USD ≈ −8 % zisku v USD, base cíl ~16,3 USD. BRL +5 % ≈ base ~18,4 USD. [Odhad]
- Rozptyl scénářů je pořád široký (−35 % až +116 %).

## Krok 9b – co píšou analytici

**Přímé zmínky (nejnovější nahoře; starší než 26. 11. viz v1):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 11. 12. 2026 | Needham | Buy potvrzen (cíl na stránce neuveden, naposledy 19 USD, 13. 11.) | ([MarketBeat 11. 12.](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-shares-up-32-whats-next-2026-12-11/)) |
| 11. 12. 2026 | konsenzus (MarketBeat) | Moderate Buy, 9 B / 3 H / 1 S, **17,91 USD** | jiný vzorek než StockAnalysis (23 analytiků, 17,63 v v1). 24/7 Wall St. 10. 12.: 17,19 USD → průměrný cíl spíš mírně ⬇️ |
| 10. 12. 2026 | Yahoo (Maglangit) | – | první buyback ~78,6 mil. akcií, 14× EPS 2026 (0,87), P/TBV 4,8× vs. 3letý průměr 8,2× ([Yahoo](https://finance.yahoo.com/markets/stocks/articles/nubank-bought-back-stock-first-152411933.html)) |
| 9. 12. 2026 | **Itaú BBA** (Leduc) | Neutral / market perform, **15 USD** (=) | Cíle implikují zisk 2031 ~10,8 mld. USD, o 32 % nad jejich odhadem a 2,6× jejich 2026E (4,2 mld.), CAGR 21 %. Zprávy pozitivní, ale krátkodobé regulatorní riziko a těžké makro. Čeká na lepší cenu nebo jasno v úvěrech ([Seu Dinheiro](https://www.seudinheiro.com/2026/empresas/nubank-roxo34-promete-lucrar-como-nunca-ate-2031-mas-analistas-querem-ver-2027-primeiro-mazv/), [Brazil Journal](https://braziljournal.com/nubank-projeta-roe-acima-de-40-acao-dispara)) |
| 9. 12. 2026 | **BTG** (Rosman) | Buy, **19 USD** | Dlouhodobě vítěz vedle Itaú a BTG, ale 2027 bude „hrbolatý“ a během roku přijdou příležitosti koupit levněji (tamtéž) |
| 9. 12. 2026 | **UBS BB** | Buy, **17,80 USD** (=, sníženo z 20,50 20. 11.) | (Seu Dinheiro) |
| 9. 12. 2026 | **Citi** | – (od 6/2026 Neutral, 13 USD) | Investor Day posiluje dlouhodobou tezi, ale přinesl málo nového (Seu Dinheiro) |
| 9. 12. 2026 | Monness Crespi | Buy, 20 USD (26. 10.) | Investor Day splnil „dva ze tří“ upside bodů, které firma čekala ([24/7 Wall St.](https://247wallst.com/investing/2026/12/10/nubank-stock-jumps-8-5-on-a-2-billion-buyback/)) |
| 9. 12. 2026 | TIKR | – | P/TBV 4,4× (8. 12.) vs. 5letý průměr 7,4× a maximum 12,2× (11/2024). Hlavní riziko je úvěr a buyback firmu k ničemu nezavazuje ([TIKR](https://www.tikr.com/blog/nu-holdings-soars-7-on-doubled-2-billion-buyback-after-first-investor-day)) |
| 4. 12. 2026 | MS (Hermann, Beyond Payments) | bez ratingu | Nubank je benchmark efektivity neobank: ~2× víc klientů na zaměstnance než Revolut a Chime. Je klientem Wise Platform (log 2026-12 · MS 4. 12.) |
| 30. 11. 2026 | BofA | Underperform, 12 → **11 USD** ⬇️ | (dossier, [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-nu-nyse-nu-stock-price-target-cut-by-bank-of-america-2026-11-30/)) |
| 25. 11. 2026 | Susquehanna | Neutral, 16 → **13 USD** ⬇️ | ([MarketBeat 9. 12.](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-shares-climb-81-whats-next-2026-12-09/)) |
| 20. 11. 2026 | UBS | Buy, 20,50 → **17,80 USD** ⬇️ | (dossier, [MarketBeat 10. 12.](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-stock-falls-59-should-you-sell-2026-12-10/)) |
| 6. 10. 2026 | JPM | OW, 20 → **23 USD** ⬆️ | MarketBeat. **Rozpor ve zdrojích:** v1 uváděla „GS (Labarta) Hold 23 USD, 1. 10.“ podle StockAnalysis. Je pravděpodobné, že jde o stejný cíl připsaný jiné instituci. Neověřeno |

Od v1 tedy žádný upgrade ani downgrade ratingu po Investor Day nevidím. Cíle se nehýbaly a domy si počkají na Q4. [Fakt, v rozsahu nalezených zdrojů]

**Témata #latam / #em-fx / #fintech (od 26. 11.):**
- **Brazílie podvážená:** JPM 2027 Outlook (2. 12.): Brazílie OW → N, Selic 13,75 % do konce 2027 (JPM GEO: až do 6/2028), Mexiko N → OW. GS EM (4. a 11. 12.): Brazílie MW, za týden −6 %, resp. −3 %, revize EPS 2027 Brazílie +4 % vs. Mexiko +10 %, Mexiko OW s obratem v komerčních úvěrech (log 2026-12 · JPM 2. 12., GS 4. a 11. 12.).
- **Fiskál:** GS Top of Mind (9. 12.): deficit > 8 % HDP, dluh ~84 %, CDS ~140 bp, USD/BRL 5,45 jen s dalším balíčkem. Gavekal Sikand (1. 12.) je naopak konstruktivní: BRL je reálně levný, komoditní příjmy pomohou fiskálu a Selic může klesat (log 2026-12 · GS 9. 12., Gavekal 1. 12.).
- **Inflace a Selic:** MS (1. 12.) čeká inflaci 2027 3,9 % proti konsenzu 4,7 %, IPCA za listopad 4,82 % r/r (Hawkeye 11. 12.), HDP 3Q −0,4 % q/q (Gavekal 3. 12.) (log 2026-12 · MS 1. 12., Gavekal 3. 12., `themes.md` 13. 12.).
- **BRL a USD:** MS USD/BRL 5,55 → 5,25 ve 4Q27 (výnos BRL +13,7 %). Po FOMC 9. 12. jsou MS a ING býčí na USD a tlak na EM FX trvá (log 2026-12 · MS 4. 12., `themes.md` 11. 12.).
- **Toky a pozicování:** brazilské akciové fondy měly 4 týdny po sobě odtoky a EM fondy jsou v Brazílii nejvíc nadvážené (GS 4. 12.). Opční pozicování Bovespa / MSCI Brazil je v 82.–83. percentilu (GS Vol Monitor, 7. 12.). Financials měly největší týdenní odtok (GS 4. 12.).
- **Fintech:** MS (4. 12.): platby a neobanky konvergují k super-appkám, vítězové monetizují úvěry, účty a software (log 2026-12 · MS 4. 12.).

**Konsenzus vs. rozpory:** Banky se shodují, že vize na rok 2031 je silná, ale rok 2027 bude hrbolatý (BTG, Itaú BBA, Citi). Nikdo po Investor Day nezměnil rating. Rozpor je v tom, jak dlouhodobou vizi ocenit: BTG (Buy 19) vs. Itaú BBA (15, zisk 2031 o 32 % pod managementem) vs. BofA (Underperform 11). Můj base 2029 (7,0 mld.) leží mezi Itaú BBA a managementem a vážený cíl 18,20 USD je těsně nad konsenzem 17,2–17,9. **Potvrzuje** to tezi, že cena nese skepsi Itaú BBA, ne vizi managementu. Makro rozpor (JPM a GS Brazílie N/MW vs. Gavekal konstruktivní, MS BRL 5,25) pro Nu znamená, že BRL je hlavní páka mezi base a bull. Shoda na Mexiku OW (GS, JPM) podporuje druhý motor. **Nový argument proti:** BTG i Itaú BBA výslovně čekají levnější vstup během 2027. Proto přikupuji jen pod hranicí Buy nebo po Q4. [Názor]

**Z grafů:** SG TA (7. 12.): USD/BRL po vrcholu ~6,00 kolísá kolem 5,70, rezistence 5,79/5,80 (log 2026-12 · SG 7. 12.). MS Beyond Payments s. 41: Nubank má ~10–11 tis. aktivních klientů na zaměstnance proti ~5–6 tis. u Revolutu a Chime (log 2026-12 · MS 4. 12.).

## Krok 10 – base rate check

Beze změny od v1: vysoký base rate pro to, že nízkonákladová banka projde brazilskou recesí se ziskem, a nízký pro to, že se rychle rostoucí nezajištěný věřitel vyhne škrtu odhadů. Doplněk [Názor]: dlouhodobé cíle z prvních investor days rostoucích firem bývají „ilustrativní“ a trh je v prvním roce málokdy ocení. Rozhoduje plnění v nejbližších kvartálech. Proto bull zůstává 25 % a nezvyšuji ho.

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Brazilský úvěrový cyklus:** beze změny od v1. Q4 a Q1 2027 jsou klíčové. [Fakt / Názor]
2. **Makro a politika Brazílie:** Selic 13,75 % déle (JPM, MS), fiskál (GS) a silný USD po FOMC. [Fakt]
3. **Regulace, 🆕 specifičtěji:** makroprudenční pravidla BCB proti předlužení jsou podle CEO LatAm zatím „volně definovaná“ ([Chanes](https://web.quartr.com/m/sources/s93171414083665912016887)). U revolvingu už platí strop a Kolumbie má úrokový strop. Vélez strop označuje za cenovou regulaci, která vyhání lidi k lichvářům ([Vélez](https://web.quartr.com/m/sources/s80656026872640017096580)). [Fakt]
4. **🆕 Páka jako zdroj ROE:** cíl ROE > 40 % stojí na snížení přebytečného kapitálu (ROE bez přebytku 56 %) a na LDR 70–80 %. Víc úvěrů ve špatnou fázi cyklu by riziko zvýšilo. [Fakt / Názor]
5. **🆕 Mexiko:** funding za 114 % TIIE a efficiency 39 %. Cesta k cíli ≥ 60 % zisku dnešní Brazílie vyžaduje payroll účty a levnější vklady. [Fakt / Názor]
6. **Alokace kapitálu a USA:** riziko je menší (strop < 100 bp, M&A s vysokou laťkou), ale US „opce“ je pořád nerentabilní a ilustrace 4,8 mld. USD zisku není guidance. [Fakt / Názor]
7. **Konkurence, crowding, management:** beze změny. Přibyly insider prodeje (Junqueira 27. 11.). [Fakt]

**Nejsilnější protiargument (aktualizovaný):** Investor Day přinesl cíle na 2031, ale k ROE > 40 % vede víc páky (méně přebytečného kapitálu, LDR ze 57 na 70–80 %), a to v zemi se Selic 13,75 % do poloviny 2028, slábnoucím HDP a regulátorem, který řeší předlužení domácností. CFO nedal ani číslo zisku 2031, ani guidance 2027. Na otázky o rozdělení příjmů (UBS), o velikosti USA v cílech (Citi) a o pravidlech BCB odpověděl management kvalitativně ([CFO](https://web.quartr.com/m/sources/s92792308453313881273309), [CFO](https://web.quartr.com/m/sources/s58924819518192784646110), [Chanes](https://web.quartr.com/m/sources/s93171414083665912016887)). Pokud Q4 a Q1 ukážou NPL 90+ nad 8 %, cíle 2031 budou irelevantní a trh Nu ocení jako Itaú: ~2× knihy při ROE ~22 %, tedy ~9,5 USD. Buyback 2 mld. USD je přitom jen opce, ne závazek. [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: střední, se sklonem ke střední až vysoké.** Edge se rozšířil o argument kapitálu, rozptyl scénářů (−35 % až +116 %) se ale nezúžil a úvěrová data přijdou za 2–5 měsíců. [Názor]
- **Tomáš:** rámec **5–7 %** (v1 4–6 %). Současná váha **5,8 %** (`tools/portfolio.py`, 11. 12.), tedy **v rámci**, uprostřed. → **Držet.** Přikoupit k ~6,5–7 % má smysl pod ~12,1 USD (hranice Buy), nebo po Q4 s NPL na IEP ≤ 8,0 % a 90+ ≤ 7,5 %. Pozor na korelaci: fintech blok tvoří ~20 % portfolia a NU s INTR (0,4 %) jsou společně sázka na Brazílii a BRL. Navýšení NU nad 6,5 % dává smysl jen tehdy, když se blok zároveň nezvětší jinde (SOFI). Bear při 5,8 % ubere ~2,0 pb z portfolia, base přidá ~2,3 pb. Pozice je v zisku (12,62 vs. nákupka 11,35 USD, +11 % v USD). [Fakt / Názor]
- **Michal (konzervativní, většina ETF):** rámec **2–3 %**, beze změny. Současná váha **3,6 %**, tedy **mírně převážená**. → **Držet, nepřikupovat.** Investor Day zlepšil alokaci kapitálu, ale riziko jedné země, úvěrového cyklu a BRL, které je pro konzervativní portfolio rozhodující, zůstává. Při růstu k base cíli (~17,7 USD) stáhnout na ~2,5 %. Bear ubere ~1,3 pb. Pozice je v zisku (12,62 vs. 11,20 USD, +13 % v USD). [Fakt / Názor]
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Potvrdí | Vyvrátí |
|---|---|---|---|
| průběžně 12/2026–1Q27 | Makroprudenční pravidla BCB (datum nenalezeno), COPOM (datum nenalezeno), rozpočet 2027 | pravidla bez limitů na karty a nezajištěné úvěry, fiskální balíček, USD/BRL pod 5,5 | limity zadlužení nebo stropy, které zasáhnou karty a nezajištěné půjčky; Selic nahoru |
| 24. 2. 2027 | [Výsledky Q4 2026](https://web.quartr.com/m/events/800028) | NPL 15–90 na IEP ≤ 8,0 %, NPL 90+ ≤ 7,5 %, růst portfolia ≥ 25 % FXN, RA NIM ≥ 12 %, efficiency FY26 19–19,5 %, 🆕 údaj o čerpání nového buybacku (od 9. 12.), 🆕 kvalitativní výhled 2027 | NPL 90+ > 8 %, RA NIM rekurentně < 11 %, škrt tempa úvěrů pod 20 %, 🆕 buyback pozastavený |
| ~4/2027 | 20-F 2026 | počet odkoupených akcií, segmenty a země | – |
| ~5/2027 | Q1 2027 (sezónně nejvyšší cost of risk) | ROE ≥ 27 %, NPL 15–90 v pásmu loňska, 🆕 odkup ~0,4 mld. USD za kvartál (2 mld. / ~4,7 kvartálu) | ROE < 26 %, NPL 15–90 nad 5,3 % portfolia, 🆕 odkup výrazně pod tempem |
| 2027 | Mexiko (licence, payroll účty, Digital Economy Law), Kolumbie, Nu U.S. | 🆕 cena vkladů v Mexiku pod 100 % TIIE, efficiency Mexika pod 35 % | 🆕 cena vkladů trvale > 100 % TIIE, US > 100 bp efficiency |
| 2H27 | Selic a BRL | začátek snižování Selic, USD/BRL k 5,25 | Selic 13,75 % celý rok, USD/BRL > 6,2 |

**Co by signál zvrátilo:** ⚡ přikoupit: cena pod ~12,1 USD při nezměněných fundamentech, nebo Q4 s NPL 15–90 na IEP ≤ 8,0 %, NPL 90+ ≤ 7,5 % a růstem ≥ 25 %. Pak posunu pravděpodobnosti na 15/55/30 (vážený cíl 19,16 USD, ~23,7 % p. a.). 🟡 zpět na Sledovat: Q4 smíšený (NPL 90+ 7,5–8 %), buyback zpomalený bez vysvětlení, nebo makroprudenční limity, které zasáhnou karty. 🔴: NPL 90+ > 8 % nebo NPL 15–90 > 5,3 %, rekurentní RA NIM < 11 %, ROE < 26 % ve dvou kvartálech, regulační strop na úroky karet, USD/BRL dlouhodobě nad 6,2, velká akvizice. Definitivně by tezi rozbilo, kdyby náklady na úvěr rostly víc než dvojnásobně proti portfoliu i po zpomalení růstu. [Názor]

**KPI pro Tracker:** jako v1 (NPL 15–90 a 90+ na portfolio i na IEP, náklady na úvěr vs. portfolio, RA NIM, ROE, efficiency, cena vkladů, kapitál, klienti, ARPAC, USD/BRL, Selic). Nově 🆕 **čerpání buybacku**, 🆕 **LDR** (cíl 70–80 %), 🆕 **efficiency a cena vkladů v Mexiku** (39 %, 114 % TIIE), 🆕 **makroprudenční pravidla BCB**.

## Krok 14 – zdroje

- **Quartr – Investor Day 8. 12. 2026:** [event a summary](https://web.quartr.com/m/events/744463) · [slidy](https://web.quartr.com/m/documents/4258032) · [press release](https://web.quartr.com/m/documents/4117223) · [transcript](https://web.quartr.com/m/documents/5201144)
- **Quartr – klíčové slidy:** [cíle 2031](https://web.quartr.com/m/sources/s48054548103) · [buyback 2 mld.](https://web.quartr.com/m/sources/s85345691323) · [priority kapitálu](https://web.quartr.com/m/sources/s69117234300) · [motory zisku](https://web.quartr.com/m/sources/s53350238522) · [rozvaha](https://web.quartr.com/m/sources/s79326517667) · [ROE bez přebytku kapitálu](https://web.quartr.com/m/sources/s67292826081) · [efficiency po zemích](https://web.quartr.com/m/sources/s72857854306) · [ROE vs. efficiency peers](https://web.quartr.com/m/sources/s53655357472) · [ROE Brazílie 42 %](https://web.quartr.com/m/sources/s85252197522) · [NPL karet vs. S1](https://web.quartr.com/m/sources/s81598408427) · [výnos vkladů](https://web.quartr.com/m/sources/s71579234607) · [ceny úvěrů](https://web.quartr.com/m/sources/s62376638638) · [produktivita](https://web.quartr.com/m/sources/s43977481082) · [Brazílie páky](https://web.quartr.com/m/sources/s52164800714) · [Mexiko páky](https://web.quartr.com/m/sources/s50544449931) · [US profit pool](https://web.quartr.com/m/sources/s65826453425) · [LTM přehled](https://web.quartr.com/m/sources/s49993686415)
- **Quartr – transcript:** CFO [cíle](https://web.quartr.com/m/sources/s59732797588933682802406), [ROE > 40 %](https://web.quartr.com/m/sources/s82491640357828791355434), [bez čísla 2031](https://web.quartr.com/m/sources/s68279023062201941678694), [buyback](https://web.quartr.com/m/sources/s94421272051448110175254), [1 mld. vyčerpán a M&A kritéria](https://web.quartr.com/m/sources/s61076272727297774419542), [priority kapitálu a US < 100 bp](https://web.quartr.com/m/sources/s66453377448878475254989), [kapitál a krytí](https://web.quartr.com/m/sources/s68365895027097309869011), [LDR](https://web.quartr.com/m/sources/s71805715217162777456375), [LDR 70–80 %](https://web.quartr.com/m/sources/s49438379639820778259777), [motory zisku](https://web.quartr.com/m/sources/s90523674370884291169337), [Brazílie ROE 42 %](https://web.quartr.com/m/sources/s73750399308434089161508), [efficiency po zemích](https://web.quartr.com/m/sources/s73820821046535168538367) · Q&A: [Citi – USA v cílech](https://web.quartr.com/m/sources/s86563033937954731665528) a [odpověď](https://web.quartr.com/m/sources/s58924819518192784646110), [UBS – mix příjmů](https://web.quartr.com/m/sources/s54069013352308689585993) a [odpověď](https://web.quartr.com/m/sources/s92792308453313881273309), [Autonomous – M&A](https://web.quartr.com/m/sources/s75745869532308488211397) a [Vélez](https://web.quartr.com/m/sources/s57705815020545340102529), [CFO M&A](https://web.quartr.com/m/sources/s71122304034798172896915), [Safra – BCB](https://web.quartr.com/m/sources/s63739691687503600644260) a [Chanes](https://web.quartr.com/m/sources/s93171414083665912016887), [stropy sazeb](https://web.quartr.com/m/sources/s66903700745557114555467), [FT Partners – USA](https://web.quartr.com/m/sources/s50025138897262335503458) · Chanes: [Mexiko licence](https://web.quartr.com/m/sources/s71716694607587908963936), [Kolumbie](https://web.quartr.com/m/sources/s74711105970022325633919), [NuCel](https://web.quartr.com/m/sources/s63719195893610335076641) · Junqueira: [US ilustrace 4,8 mld.](https://web.quartr.com/m/sources/s78127665454599755723229) · Vélez: [8 % profit poolu](https://web.quartr.com/m/sources/s68414452439279116232098)
- **Quartr – starší podklady:** viz v1, krok 14 · [Q4 2026 event](https://web.quartr.com/m/events/800028)
- **Research log a repo:** log 2026-12 · JPM 2. 12. (2027 Outlook), GS 4., 9. a 11. 12. (EM Kickstart, Top of Mind, FX), GS Vol Monitor (7. 12.), MS 1. a 4. 12. (Cross-Asset, Data Pack, Beyond Payments), SG 7. 12. (TA), Gavekal 1. a 3. 12., Hawkeye 11. 12. · `research/themes.md` (#latam, #em-fx, #usd, #fintech, do 13. 12.) · `research/house-views.md` (MS 4. 12.) · `companies/NU/dossier.md` · `companies/NU/deep-dive-v1.md` · `state/prices.json` (11. 12.) · `tools/portfolio.py` (11. 12.)
- **Web – reakce a ceny:** [Seu Dinheiro 9. 12. (BTG, UBS BB, Itaú BBA, Citi)](https://www.seudinheiro.com/2026/empresas/nubank-roxo34-promete-lucrar-como-nunca-ate-2031-mas-analistas-querem-ver-2027-primeiro-mazv/) · [Brazil Journal (Itaú BBA, BTG)](https://braziljournal.com/nubank-projeta-roe-acima-de-40-acao-dispara) · [TIKR 9. 12.](https://www.tikr.com/blog/nu-holdings-soars-7-on-doubled-2-billion-buyback-after-first-investor-day) · [24/7 Wall St. 10. 12.](https://247wallst.com/investing/2026/12/10/nubank-stock-jumps-8-5-on-a-2-billion-buyback/) · [MarketBeat 9. 12.](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-shares-climb-81-whats-next-2026-12-09/) · [MarketBeat 10. 12.](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-stock-falls-59-should-you-sell-2026-12-10/) · [MarketBeat 11. 12.](https://www.marketbeat.com/instant-alerts/price-nu-nyse-nu-shares-up-32-whats-next-2026-12-11/) · [Yahoo 12. 12. (buyback 1)](https://finance.yahoo.com/markets/stocks/articles/nubank-bought-back-stock-first-152411933.html) · [MarketBeat – BofA 30. 11.](https://www.marketbeat.com/instant-alerts/analyst-nu-nyse-nu-stock-price-target-cut-by-bank-of-america-2026-11-30/)
- **Výpočty:** `companies/NU/valuation-v2.py` (snapshot, RSI, reverse excess-return, justified P/B, kontrola 2031, scénáře s buybacky, citlivosti, dopad na portfolio)
- **Nejistoty v tomto běhu:** Closy 10. a 11. 12. jsou z MarketBeat (vnitrodenní data, předchozí close 12,23) a `state/prices.json`. Oficiální close 11. 12. jsem nezávisle neověřil. Počet akcií (4,84 mld.) možná ještě neodráží celý první buyback. Počet odkoupených akcií se mezi zdroji liší (78,6 mil. vs. 41 mil. v průběhu). Konsenzuální cíl se liší podle zdroje (17,19 / 17,63 / 17,91). Neověřil jsem, zda některá banka po Investor Day změnila cíl (zprávy jen přes média, ne přes research log). Data COPOM a makroprudenčních pravidel BCB nenalezena. Mexický výnos vkladů 114 % TIIE je z Q3 26 podle slidu Nu. RSI má nízkou jistotu (chybí dny).

## Krok 15 – uložení

- `companies/NU/deep-dive-v2.md` (tento soubor), `companies/NU/valuation-v2.py`
- Dossier aktualizován (signál a jeho historie, teze, scénáře, KPI, katalyzátory, body Potvrdí/Vyvrátí, odkaz na v2, Deník změn).
- `universe.yaml` (`last_deep_dive: 2026-12-14`), odebrání z `refresh_queue` ve `state.json` a Claude Doc dělá hlavní běh.

[Analýza uložena: companies/NU/deep-dive-v2.md]
