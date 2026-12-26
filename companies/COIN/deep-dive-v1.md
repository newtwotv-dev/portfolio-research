# Deep dive: Coinbase Global (COIN) – v1 – 26. 12. 2026

_Claude Doc: https://claude.ai/artifact/HFsEPuHhNTrXitf3K2gate_

## Verdikt

- **Signál:** 🔴 **Teze oslabena** (beze změny od 4. 12.) **+ ⚡ Ke zvážení: redukovat** u Michala z 1,8 % na ~1 % (zhruba polovinu pozice), nejpozději do výsledků Q4 11. 2. 2027. Úplně vystoupit, pokud BTC uzavře měsíc pod ~40 tis. USD nebo transakční tržby Q4 vyjdou pod 550 mil. USD. Nepřikupovat. [Názor]
- **Teze v jedné větě:** Trh COIN po −61 % od 52W maxima nebere jako „mrtvou páku na BTC“, ale pořád platí za rychlé zotavení: konsenzus čeká tržby 2027 +24 % (6,4 mld.) a EPS 2,49, což chce transakce ~900 mil. USD za kvartál. Já za BTC ~49 tis. USD pod realized price a s nevyřešenou postkvantovou migrací Bitcoinu vidím 2027 spíš plochý (~5,0 mld., EPS kolem nuly). Strukturální plusy (podíl 10,7 %, S&S 49 % tržeb, predikční trhy) jsou reálné, ale v ceně už z velké části jsou. [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 12/2028 = EV/tržby a P/E na 2029E):** bear **55 USD** (−46 %, 30 %) · base **111 USD** (+10 %, 50 %) · bull **253 USD** (+149 %, 20 %). **Vážený cíl 123 USD = +20,8 % za 2 roky, ~9,9 % p. a.** [Odhad, Python]
- **Požadovaný výnos 14–18 % p. a.** (krok 8). Vážený výnos je pod laťkou i pod hranicí Buy. Laťku 14 / 16 / 18 % p. a. splňuje cena pod **95 / 91 / 88 USD**, hranice Buy (+50 % váženě) je **≤ ~82 USD**. Výsledek hodně závisí na pravděpodobnostech: při 25/50/25 vyjde 14,2 % p. a., při 40/45/15 jen 4,1 %. [Odhad, Python]
- **Velikost pozice:** Michal **1,8 %** (`tools/portfolio.py` k 24. 12., P&L −38,8 % v USD), rámec **0,5–1 %** (konzervativní portfolio, ~62 % ETF, beta COIN 3,4, conviction nízká). Pozice je **převážená** → redukovat k ~1 %. Bear ubere Michalovi ~0,8 p. b. portfolia, bull přidá ~2,7 p. b. **Tomáš** COIN nedrží a teď by ho nekupoval. Fintech má už 20 % portfolia (SOFI, NU, INTR). Dávalo by smysl až **1–2 %** pod ~82 USD, nebo po potvrzení obratu (BTC nad 60 tis., Q4 transakce ≥ 600 mil., dohoda na postkvantovém BIP). [Názor, Python]
- **Co rozhodne:** začátek pravidel GENIUS/OCC (18. 1.), migrace všech BTC cold walletů Coinbase (19. 1.), návrhy BIP pro postkvantový Bitcoin (konec ledna), **výsledky Q4 11. 2. 2027** (transakční tržby, outlook Q1, náklady 2027), BTC vůči realized price (~52 tis.) a halving v dubnu 2028.

_Verze v1, předchozí verze neexistuje. Deep dive na povel Tomáše z chatu. Cena pro výpočty **101,72 USD** (close 24. 12. 2026, `state/prices.json`), kurz USD/CZK 22,915. BTC **49 043 USD** (26. 12. ráno, Binance spot, [Cryptonomist](https://en.cryptonomist.ch/2026/12/26/bitcoin-price-s-monthly-drop-leaves-recovery-december-26-2026/)). Váhy z `tools/portfolio.py` k 24. 12. Výpočty v `companies/COIN/valuation-v1.py`._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Financial Exchanges & Data. Krypto burza a custody (retail, instituce, většina US spot BTC ETF), deriváty (Deribit), predikční trhy, USDC s Circle, L2 síť Base [Fakt] | [Quartr](https://web.quartr.com/m/companies/4189), [Quartr Q3](https://web.quartr.com/m/events/720306) |
| HQ, listing, ticker | USA (remote-first). Nasdaq **COIN**, S&P 500, ISIN US19260Q1076 [Fakt] | [Quartr](https://web.quartr.com/m/companies/4189), `universe.yaml` |
| Cena, 52W low–high | **101,72 USD** (close 24. 12.). 52W **84,70–263,07 USD** (minimum 16. 12., maximum 14. 1. 2026). Od minima +20 %, od maxima −61 % [Fakt, výpočet] | `state/prices.json`, [Benzinga 23. 12.](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening), [StockAnalysis](https://stockanalysis.com/stocks/coin/) |
| Market cap / EV | **26,9 mld. USD** (264,756 mil. akcií × 101,72). EV **~22,9 mld.** po odečtení čisté hotovosti 2,6 mld. a krypto investic ~1,4 mld. [Fakt/Odhad, Python] | [Quartr s. 38](https://web.quartr.com/m/sources/s77530318586), [Quartr s. 25](https://web.quartr.com/m/sources/s83208182128) |
| Free float / insideři | Třída A 223,7 mil. akcií (84,5 %), třída B 41,0 mil. Brian Armstrong 25,6 mil. akcií (~9,7 %) + 9,9 mil. B v trustech, **hlasy 49,6 %** (rok předtím 50,2 %) [Fakt, výpočet] | [Quartr s. 38](https://web.quartr.com/m/sources/s77530318586), [TIKR 9. 12.](https://www.tikr.com/blog/brian-armstrongs-coinbase-stake-has-lost-4-8-billion-since-last-december-his-votes-slipped-below-half) |
| Tržby | TTM (Q4 25–Q3 26) **5,63 mld. USD**, z toho transakční 2,93 a S&S 2,40 mld. Q3 2026 1,216 mld. (−35 % r/r). 2026E ~5,10 mld. [Fakt/Odhad, Python] | [Quartr s. 30](https://web.quartr.com/m/sources/s45047193170) |
| Marže TTM | hrubá (po transakčních nákladech) **85,8 %**, provozní **3,6 %**, čistá **−12,5 %** (přecenění krypta), upravená EBITDA **1,41 mld. = 25 %** tržeb. FCF 9M 2026 ~0,70 mld. (OCF 0,79 mld. minus ostatní investice) [Fakt/Odhad, výpočet] | [Quartr s. 31](https://web.quartr.com/m/sources/s68246922017), [Quartr s. 24](https://web.quartr.com/m/sources/s74043176743), [Quartr s. 39](https://web.quartr.com/m/sources/s44368613085) |
| Net debt / EBITDA | Čistá hotovost **2,6 mld. USD** (hotovost 8,60 mld. − dluh 6,0 mld.), tedy záporný poměr. Splatnosti 2028–2032 [Fakt] | [Quartr s. 25](https://web.quartr.com/m/sources/s83208182128), [Quartr 10-Q](https://web.quartr.com/m/sources/s47279030097) |
| Násobky | EV/tržby **4,5×** 2026E (4,1× TTM), EV/upr. EBITDA TTM **16×** (po odečtení SBC ~50×). Fwd P/E **70,5×** (StockAnalysis), P/E na konsenzus EPS 2027 2,49 = **41×**, na EPS 2028 4,03 = **25×** [Fakt/Odhad, Python] | [StockAnalysis](https://stockanalysis.com/stocks/coin/), [24/7 Wall St. 18. 12.](https://247wallst.com/investing/2026/12/18/bernstein-targets-330-for-coinbase-heres-what-bears-miss/), [Yahoo 14. 12.](https://finance.yahoo.com/markets/stocks/articles/could-coinbase-actually-climb-65-002115542.html) |
| CEO / CFO | Brian Armstrong (spoluzakladatel, CEO), Alesia Haas (CFO). Od 30. 11. nový CAO Saqib Baig [Fakt] | [Quartr Q3 call](https://web.quartr.com/m/events/720306), dossier (SEC 8-K) |
| IR | [investor.coinbase.com](https://investor.coinbase.com) | – |
| Konsenzus | Buy. Průměrný cíl **172,36 USD** (39 analytiků, StockAnalysis), **179,59** (22, rozpětí 104–280, Benzinga), **~160** (16 cílů, rozpětí 85–240, Tickeron). Upside +57 až +77 % [Fakt, výpočet] | [StockAnalysis](https://stockanalysis.com/stocks/coin/), [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening), [Tickeron](https://tickeron.com/blogs/coinbase-coin-what-the-160-analyst-target-really-implies-and-why-it-needs-a-64-move-61426/) |
| Denní likvidita | 7,62 mil. ks (22. 12.) ≈ **0,77 mld. USD** denně (2,9 % akcií). Vůči velikosti **nadprůměrná** [Fakt/Odhad] | [StockAnalysis](https://stockanalysis.com/stocks/coin/) |
| RSI 14 / beta / short | RSI nedohledáno. Beta **3,41**. Short interest **12 %** kapitalizace (3. nejvyšší mezi firmami nad 25 mld. USD, 20. 11.) [Fakt] | [StockAnalysis](https://stockanalysis.com/stocks/coin/), log 2026-11 · GS 20. 11. |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** existující pozice v `config/portfolio.yaml`. Michal drží 0,1258 ks na Trading 212 za průměr 166,21 USD, Tomáš COIN nedrží. Do repa firma přišla z Quartr watchlistu (onboarding 21. 11. 2026). Datum nákupu v repu není. [Fakt, `portfolio.yaml`, dossier]
- **Proč je cena tam, kde je:** Táhne to BTC. Ten je ~61 % pod vrcholem ~125 tis. USD (říjen 2025) a od 3.–4. 12. se drží pod realized price (~52 tis., MVRV pod 1). [Fakt, [Crypto Briefing 14. 12.](https://cryptobriefing.com/bitcoin-below-realized-price-halving/), log 2026-11 · MS 30. 11.] Spouštěčem prosincového propadu byla výzva NSA (2. 12.) k rychlejšímu přechodu na postkvantovou kryptografii. BTC pak spadl až na ~40,9 tis. (5. 12.). [Fakt, dossier, [Yahoo/WF](https://finance.yahoo.com/markets/stocks/articles/coin-hood-blsh-wells-fargo-052632231.html)] K tomu slabé Q3 (transakce −44 % r/r) a série snížených cílů (MS UW 120, WF 106, KBW downgrade na 104). [Fakt, dossier, [Crypto Briefing 22. 12.](https://cryptobriefing.com/kbw-downgrades-coinbase-cryptographic-uncertainty/)] Od minima 84,70 (16. 12.) +20 % na zprávy o postkvantovém plánu a odraz BTC k ~49–50 tis. [Fakt]
- **Trh firmy dnes:** Centralizované burzy měly v listopadu spot 970 mld. USD (−5,3 % m/m, druhý pokles v řadě), deriváty 4,20 bil. (+8,1 %). [Fakt, [CoinDesk Research](https://www.coindesk.com/research/exchange-review-2026-november)] Supply USDC je 69,4 mld. (rok předtím 76,5 mld., −9 %). Celý trh stablecoinů ~283 mld. (vrchol 310). [Fakt, [usdc.org](https://usdc.org/stats), log 2026-11 · MS 30. 11.] Fear & Greed 15 (extrémní strach). [Fakt, [Cryptonomist](https://en.cryptonomist.ch/2026/12/26/bitcoin-price-s-monthly-drop-leaves-recovery-december-26-2026/)]
- **Výhled:** MS (30. 11.) čeká BTC za 12 M s mediánem +27 až +45 % (~76–87 tis.), bear 25–31 tis., zhruba třetina šance na pokles. Regulaci v 2027 povedou agentury, ne zákon. Burzy jsou podle MS nejvíc exponované. [Fakt/Názor autora, log 2026-11 · MS 30. 11.] Halving přijde ~v dubnu 2028. Historická dna cyklu byla 513–542 dní před halvingem, dnes je to ~485 dní. [Fakt, [Crypto Briefing](https://cryptobriefing.com/bitcoin-below-realized-price-halving/)]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Akcie spadla na 26,9 mld. USD, takže na první pohled trh vidí čistou páku na BTC v medvědí fázi. Analytici jsou ale pořád optimisté. Konsenzus čeká tržby 2026 5,15 mld. a **2027 6,40 mld. (+24 %)**, EPS 2027 ~2,49 a 2028 4,03 USD. Průměrné cíle 160–180 USD. [Fakt, [24/7 Wall St. 18. 12.](https://247wallst.com/investing/2026/12/18/bernstein-targets-330-for-coinbase-heres-what-bears-miss/), [Yahoo 14. 12.](https://finance.yahoo.com/markets/stocks/articles/could-coinbase-actually-climb-65-002115542.html)] Reverse DCF ukazuje, že i dnešní cena chce hodně: při nákladu kapitálu 14 %, zralé marži 20 % a terminálním růstu 4 % implikuje růst tržeb **~26 % ročně do 2031 (~16 mld. USD)**. Při 12 % je to ~19 % ročně (~12 mld.). Pro srovnání rekord 2021 byl 7,84 mld. [Odhad, Python; Fakt, [Quartr](https://web.quartr.com/m/documents/214992)]

**Co si myslím já:**
1. **2027 bude spíš plochý rok, ne +24 %.** Konsenzus 6,4 mld. potřebuje transakce ~3,6 mld., tedy ~900 mil. za kvartál. Q3 dal 590 mil. při BTC kolem 80–90 tis. a Q4 se díky volatilitě (+30 % proti Q3) rýsuje na ~600–650 mil. [Fakt, [Quartr s. 21](https://web.quartr.com/m/sources/s47021013191), [Quartr Nasdaq 9. 12.](https://web.quartr.com/m/sources/s58800208017122337114771); Odhad] KBW (22. 12.) čeká tržby 2027 −5,1 %. [Fakt, [Crypto Briefing](https://cryptobriefing.com/kbw-downgrades-coinbase-cryptographic-uncertainty/)] Moje base: 2027 ~4,96 mld. a EPS ~0,1 USD. [Odhad, Python]
2. **Provozní páka funguje oběma směry.** Při upravených nákladech ~4 mld. USD dělá každých ±10 % transakčních tržeb ±0,6 USD EPS 2027. KBW uvádí, že −20 % aktivity = −37 % EBITDA 2027. [Odhad, Python; Fakt, [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening)]
3. **Opakované tržby nejsou tak „bezpečné“, jak se prezentují.** Stablecoinové tržby závisí na sazbách (~±80 mil. USD ročně na 25 bp) a na supply USDC, které za rok kleslo o 9 %. OCC posuzuje odměny z USDC případ od případu, žádný safe harbor. [Odhad, Python; Fakt, [usdc.org](https://usdc.org/stats), [Cullen](https://www.cullenllp.com/blog/occ-finalizes-first-genius-act-stablecoin-rule-drops-proposed-presumption-on-affiliate-and-third-party-rewards-revisiting-the-yield-debate/)] Staking (86 mil. za Q3, rok předtím 185) padá s cenami. [Fakt, [Quartr s. 22](https://web.quartr.com/m/sources/s78208905072)]
4. **Kvantové riziko je dlouhé, ne týdenní.** Coinbase své úložiště přestaví rychle (92 % BTC odolných, všechny cold wallety do 19. 1.). Bitcoin jako protokol ale potřebuje soft fork. Návrhy přijdou koncem ledna, aktivace nemá termín a Polymarket dává ~62,5 % na aktivaci před 2029. [Fakt, [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening), [Startup Fortune](https://startupfortune.com/blackrock-and-coinbase-back-a-bitcoin-post-quantum-upgrade-plan-due-january/)] Institucionální peníze (Gavekal: „sen o institucionálním kryptu je mrtvý“) se nejspíš vrátí až po aktivaci. [Názor; log 2026-12 · Gavekal 4. 12.]

**Kde je trh vedle (a kde ne):** Trh akcií má pravdu, že Coinbase je dnes kvalitnější firma než v 2022. Podíl na objemech je 10,7 % (Q3 2025: 5,6 %), S&S tvoří 49 % čistých tržeb a upravená EBITDA je kladná 15 kvartálů v řadě. [Fakt, [Quartr s. 7](https://web.quartr.com/m/sources/s74719591872), [Quartr s. 24](https://web.quartr.com/m/sources/s74043176743)] Vedle jsou podle mě analytici s cíli 160–180 USD: počítají s rychlým návratem objemů, který BTC pod realized price a kvantová nejistota zatím nepodporují. Edge je tedy **negativní vůči konsenzu, ne vůči ceně**: akcie není po −61 % levná. Na Buy chybí cena (≤ ~82 USD), ne příběh. [Názor/Odhad, Python]

**Závěr:** Variant perception existuje (konsenzus 2027 je podle mě příliš vysoko), ale mluví proti přikupování, ne pro ně. Analýza pokračuje kvůli rozhodnutí u Michala. [Názor]

## Krok 3 – byznys model

**Co firma dělá:** Coinbase je největší regulovaná krypto platforma v US a největší custodian krypta na světě. Aktiva na platformě 377 mld. USD = 12,5 % kapitalizace krypta (Q3). [Fakt, [Quartr s. 8](https://web.quartr.com/m/sources/s67032819028)] Strategie „Everything Exchange“: spot, deriváty (Deribit + INTX, perpetuals schválené pro US), predikční trhy (od 9. 12. vlastní licence DCO/DCM), tokenizované akcie (z Dubaje), USDC a platby, Base a „Coinbase for Agents“. [Fakt, [Quartr Nasdaq 9. 12.](https://web.quartr.com/m/sources/s86943377188709329007359), [Quartr Q3](https://web.quartr.com/m/sources/s250930895813927782751)]

**Jak vydělává (Q3 2026, mil. USD):**

| Položka | Q3 25 | Q2 26 | Q3 26 | Pozn. |
|---|---|---|---|---|
| Transakční – retail | 844 | 452 | 450 | spot −9 % q/q, polštář z predikčních trhů |
| Transakční – instituce | 135 | 100 | 92 | |
| Transakční – ostatní | 68 | 47 | 48 | |
| Stablecoiny (USDC) | 325 | 292 | 307 | rekordní průměr USDC na platformě 22 mld. |
| Blockchain rewards (staking) | 185 | 83 | 86 | závisí na cenách |
| Úroky a poplatky z úvěrů | 65 | 66 | 69 | rekordní úvěrová kniha |
| Ostatní S&S (Coinbase One aj.) | 143 | 114 | 109 | |
| Firemní úroky a ostatní | 106 | 66 | 55 | úroky z vlastní hotovosti |
| **Celkem** | **1 869** | **1 220** | **1 216** | |

Zdroj: [Quartr s. 21](https://web.quartr.com/m/sources/s47021013191), [s. 22](https://web.quartr.com/m/sources/s78208905072), [s. 30](https://web.quartr.com/m/sources/s45047193170). [Fakt]

**Sektorové metriky (burza a custodian: podíl na objemech, take rate, aktiva na platformě, opakované tržby, nákladová pružnost):**
- **Objemy:** spot 134,5 mld. USD (Q3 2025: 294,3), deriváty 985,9 mld. (845,8), celkem 1 214 mld. Retail spot jen 23,4 mld. (57,4). [Fakt, [Quartr s. 35](https://web.quartr.com/m/sources/s84554442121)]
- **Take rate retail** ≈ 450 mil. / 23,4 mld. spot ≈ 1,9 % (zahrnuje i predikční trhy a deriváty, takže hrubý odhad). [Odhad, výpočet]
- **Podíl na objemech** 10,7 % (čtvrtý kvartál růstu v řadě). [Fakt, [Quartr s. 7](https://web.quartr.com/m/sources/s74719591872)]
- **USDC:** průměr v produktech Coinbase 22 mld. (~30 % USDC). Za rok Coinbase získala ~50 % veškeré ekonomiky USDC. Jedna protistrana (pravděpodobně Circle) dala 27 % tržeb Q3. [Fakt, [Quartr s. 9](https://web.quartr.com/m/sources/s46270567775), [Quartr](https://web.quartr.com/m/sources/s61466495632)]
- **Predikční trhy** >200 mil. USD annualizovaně, růst 82 % za kvartál od spuštění. Zhruba půlka sport, půlka krypto binárky. [Fakt, [Quartr s. 12](https://web.quartr.com/m/sources/s45044599369), [Quartr Nasdaq](https://web.quartr.com/m/sources/s86943377188709329007359)]
- **Náklady:** upravené náklady 975 mil. za Q3 (Q4 2025: 1 229), FTE 4 204 (vrchol 4 988). Restrukturalizace ~700 lidí v květnu 2026. [Fakt, [Quartr s. 23](https://web.quartr.com/m/sources/s66298863650)]

**Moat:** regulatorní licence (80+, národní trustová banka OCC), důvěra a custody pro ETF, distribuce k US retailu, partnerství s Circle (obnoveno za stejných podmínek), síťový efekt USDC a Base. V panice klienti přicházejí: CFO na Nasdaq konferenci mluví o „flight to quality“ a čistých přítocích v prosinci. [Fakt, [Quartr s. 5](https://web.quartr.com/m/sources/s45047193170), [Quartr Nasdaq](https://web.quartr.com/m/sources/s80334041181372200821139)] Moat ale **není cenový**. Spot poplatky tlačí Robinhood, Kraken a DEX. DEX mají 63 % spotu tokenizovaných akcií. [Fakt, log 2026-11 · MS 27. 11.; Názor]

**Produkt a vnímání:** Coinbase One má rekord předplatitelů (+24 % r/r, 3,5× vyšší ARPU). [Fakt, [Quartr s. 13](https://web.quartr.com/m/sources/s69342535178)] Proti tomu: krádež dat zákazníků v 2025 (ztráty 307 mil. USD), další únik u dodavatele AU10TIX (19. 12.), výpadek bankovních převodů (11. 12.) a podvodník cílící na klienty (3. 12.). [Fakt, [Quartr s. 32](https://web.quartr.com/m/sources/s72547848964), dossier]

## Krok 4 – finance

| Rok | Tržby (mld. USD) | Provozní zisk | GAAP čistý zisk | Upr. EBITDA | OCF | SBC |
|---|---|---|---|---|---|---|
| 2021 | 7,84 | 3,08 | 3,62 | – | 10,73* | 0,82 |
| 2022 | 3,19 | −2,71 | −2,62 | – | −1,59* | 1,57 |
| 2023 | 3,11 | −0,16 | 0,09 | – | 0,92 | 0,78 |
| 2024 | 6,56 | 2,31 | 2,58 | 3,35 | 2,56 | 0,91 |
| 2025 | 7,18 | 1,44 | 1,26 | 2,81 | 2,43 | 0,84 |
| 9M 2026 | 3,85 | −0,07 | −0,03 | 0,84 | 0,79 | 0,72 |
| 2026E | ~5,10 | ~0 | – | ~1,2 | – | ~0,96 |

\* OCF 2021–22 zkreslený pohyby zákaznických prostředků. Zdroj: Quartr financials ([2025](https://web.quartr.com/m/documents/2814152), [2024](https://web.quartr.com/m/documents/1843100), [2023](https://web.quartr.com/m/documents/322072), [2022](https://web.quartr.com/m/documents/214991), [2021](https://web.quartr.com/m/documents/214992)), [Quartr s. 24 a 32](https://web.quartr.com/m/sources/s72547848964), [Quartr s. 39](https://web.quartr.com/m/sources/s44368613085), 2026E Python. [Fakt/Odhad]

**Kvartály (mil. USD):**

| | Q3 25 | Q4 25 | Q1 26 | Q2 26 | Q3 26 |
|---|---|---|---|---|---|
| Transakční | 1 046 | 983 | 756 | 599 | 590 |
| S&S | 717 | 695 | 584 | 555 | 570 |
| Celkové tržby | 1 869 | 1 781 | 1 413 | 1 220 | 1 216 |
| Upravené náklady | 1 089 | 1 229 | 1 133 | 1 035 | 975 |
| Upravená EBITDA | 801 | 566 | 303 | 208 | 333 |
| Upravený čistý zisk | 421 | 178 | −46 | −105 | 78 |
| GAAP čistý zisk | 433 | −667 | −394 | −360 | 719 |

Zdroj: [Quartr s. 30](https://web.quartr.com/m/sources/s45047193170). [Fakt]

- **Kvalita zisku:** GAAP zisk skáče s přeceněním vlastního krypta (Q3 +715 mil., Q4 2025 −718 mil.) a investic. Proto sleduju upravený čistý zisk a upravenou EBITDA. Upravená EBITDA ale nezahrnuje SBC ~0,95 mld. ročně, což je reálný náklad (85 % ředění firma kompenzuje buybacky). [Fakt, [Quartr s. 33](https://web.quartr.com/m/sources/s73106114808), [Quartr s. 26](https://web.quartr.com/m/sources/s59430415124); Názor]
- **Konverze na FCF:** 9M 2026 OCF 0,79 mld. proti upravené EBITDA 0,84 mld. Capex je malý (software). Daně za čisté vypořádání akcií zaměstnanců stály 0,30 mld. [Fakt, [Quartr s. 39](https://web.quartr.com/m/sources/s44368613085)]
- **Poslední výsledky (Q3, 29. 10.):** tržby 1,216 mld. (q/q beze změny), upravená EBITDA 333 mil. (+60 % q/q), upravené náklady pod outlookem. [Fakt, [Quartr](https://web.quartr.com/m/events/720306)] **Přechodné:** zisk z přecenění krypta, rozpuštění rezervy na restrukturalizaci, náhrady za krádež dat. **Strukturální:** podíl na trhu, predikční trhy, nižší nákladová základna po restrukturalizaci. Proti tomu nízká volatilita a pokles retail spotu.
- **Q4 2026 zatím:** transakce ~165 mil. do 25. 10. (~6,6 mil. denně proti 6,4 v Q3). V prosinci volatilita +30 % proti Q3, čisté přítoky retailu, výhled Q4 beze změny (9. 12.). [Fakt, [GuruFocus](https://www.gurufocus.com/news/9270823/coinbase-stock-climbs-past-100-but-nearly-half-its-revenue-isnt-trading), [Quartr Nasdaq](https://web.quartr.com/m/sources/s73149820029816661697329)] Můj odhad Q4: transakce ~620 mil., S&S ~575 mil. [Odhad]

## Krok 5 – alokace kapitálu

- **Buyback:** za 9M 2026 1,25 mld. USD (~7,1 mil. akcií), od Q4 2024 celkem 2,0 mld. a 10,2 mil. akcií. Zbývá 2,0 mld. ze 4,0 mld. autorizace. Program pokrývá i odkup dluhopisů. [Fakt, [Quartr s. 26](https://web.quartr.com/m/sources/s59430415124), [Quartr 10-Q](https://web.quartr.com/m/sources/s49087114478)] Průměrná cena ~176 USD (1,25 mld. / 7,1 mil.), tedy nad dneškem. [Odhad, výpočet]
- **Dluh:** konvertibilky 2026 (1,27 mld.) splaceny v červnu z hotovosti. [Fakt, [Quartr s. 39](https://web.quartr.com/m/sources/s44368613085)]
- **M&A:** Deribit (2025) – akvizice za hotovost i akcie, integrace dokončena v říjnu. Cenu ani implikovaný násobek z podkladů, které mám, nedohledám (9M 2025 výdaj na akvizice 0,67 mld. USD hotovosti). [Fakt, [Quartr s. 39](https://web.quartr.com/m/sources/s44368613085), [Quartr Nasdaq](https://web.quartr.com/m/sources/s68545895837371224258091); nedohledáno]
- **Vlastní krypto:** 18 000 BTC (+92 % BTC jednotek za rok) a krypto investice 2,2 mld. k 30. 9. [Fakt, [Quartr s. 25](https://web.quartr.com/m/sources/s83208182128), [Quartr](https://web.quartr.com/m/sources/s315133250453346186551)]
- **Hodnocení:** Buyback v 2026 šel za průměr ~176 USD, tedy draze. Nákup BTC do rozvahy zvyšuje citlivost na krypto. Silná stránka: náklady se dají stáhnout rychle (−700 lidí, FY26 guidance třikrát snížena). Hodnotím průměrně. [Názor]

## Krok 6 – rozvaha

| Položka (30. 9. 2026) | mld. USD |
|---|---|
| Hotovost a ekvivalenty | 8,60 (banky 2,45, stablecoiny 2,42, MMF a T-bills 3,65, burzy 0,09) |
| Krypto investice / strategické / obchodovatelné | 2,22 / 0,87 / 0,22 |
| Dlouhodobý dluh (konvertibilky 2029, 2030, 2032 + 2 série senior notes) | 5,95 (jistina 6,0) |
| Krátkodobé půjčky (financují úvěrovou knihu 1,98 mld.) | 0,75 |
| Zákaznické prostředky (mimo vlastní kapitál, aktivum = závazek) | 4,46 |
| Vlastní kapitál (z toho goodwill 4,13) | 13,94 |

Zdroj: [Quartr s. 38](https://web.quartr.com/m/sources/s77530318586), [Quartr s. 25](https://web.quartr.com/m/sources/s83208182128), [Quartr 10-Q](https://web.quartr.com/m/sources/s71914770270). [Fakt]

- **Likvidita:** „dostupné zdroje“ 11 mld. USD. Čistá hotovost 2,6 mld., s krypto investicemi ~4 mld. [Fakt/Odhad]
- **Kdo drží dluh:** hlavně konvertibilky (0% kupon u emise 2025, s capped calls) a dvě série senior notes. Nejbližší splatnost 2028. [Fakt, [Quartr 10-Q](https://web.quartr.com/m/sources/s47279030097); dossier]
- **Riziko:** krypto drženo jako kolaterál 1,3 mld. a povinnost ho vrátit 1,31 mld. V prudkém propadu přicházejí likvidace úvěrů (CFO to potvrdila pro prosinec). [Fakt, [Quartr s. 38](https://web.quartr.com/m/sources/s77530318586), [Quartr Nasdaq](https://web.quartr.com/m/sources/s58800208017122337114771)] Úvěr pro Trump Media krytý BTC (250 mil. podle Hawkeye) je reputační a kreditní položka. [Fakt, log 2026-12 · Hawkeye 3. 12.]
- **Hodnocení:** rozvaha je silná, na rozdíl od 2022 bez rizika refinancování. [Názor]

## Krok 7 – vlastnická struktura a governance

- **Dvě třídy akcií:** třída B má 20 hlasů. Armstrong má 49,6 % hlasů (rok předtím 50,2 %), takže prakticky kontroluje firmu, i když už těsně pod polovinou. Prodeje od proxy 2026 neohlásil. [Fakt, [TIKR](https://www.tikr.com/blog/brian-armstrongs-coinbase-stake-has-lost-4-8-billion-since-last-december-his-votes-slipped-below-half)]
- **Auditor:** Deloitte (PCAOB ID 34), ratifikován na 2026. Změna auditora žádná. Od 30. 11. nový Chief Accounting Officer (ex-Peloton). [Fakt, [Quartr 10-K](https://web.quartr.com/m/sources/s63987659228), [Quartr proxy](https://web.quartr.com/m/sources/s60883229545), dossier]
- **Spřízněné strany:** 10-K má poznámku 22 „Related Party Transactions“, detail jsem nečetl. Circle není spřízněná strana, ale jde o 27% koncentraci tržeb. [Fakt, [Quartr 10-K](https://web.quartr.com/m/sources/s63987659228), [Quartr](https://web.quartr.com/m/sources/s61466495632); nedohledáno]
- **Institucionální nákupy:** ARK opakovaně přikupuje (3. 12. ~13 mil. USD, 16. 12.). [Fakt, dossier]
- **Právní:** státní řízení k cenným papírům a část žalob Underwood stále otevřené. Žaloba investorů zamítnuta (listopad). [Fakt, [Quartr](https://web.quartr.com/m/sources/s57551377892), log 2026-11 · Hawkeye]
- **Hodnocení:** governance s klasickým rizikem zakladatelské kontroly, bez akutních varovných signálů. [Názor]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** US 10Y ~5,0 % + riziková prémie trhu ~4 % = ~9 % p. a. (S&P 500 jako pasivní alternativa). [Fakt: themes.md #fed (10Y 4,98–5,01 %); Odhad: ERP]

**Rizikové faktory COIN:**
1. **Krypto cyklus a provozní páka** – výrazně zvyšuje. Transakční tržby spadly v 2022 o ~60 % a upravený zisk dnes kolísá kolem nuly. Beta 3,4. [Fakt, Quartr financials, StockAnalysis]
2. **Kvantové riziko protokolu Bitcoinu** – zvyšuje. Nový, binární chvost bez historického precedentu. Řeší se soft forkem bez termínu. [Fakt, [Startup Fortune](https://startupfortune.com/blackrock-and-coinbase-back-a-bitcoin-post-quantum-upgrade-plan-due-january/)]
3. **Regulace a koncentrace** – zvyšuje. 27 % tržeb od jedné protistrany, odměny z USDC jen „case by case“, burzy podle MS nejexponovanější segment. [Fakt, Quartr, [Cullen](https://www.cullenllp.com/blog/occ-finalizes-first-genius-act-stablecoin-rule-drops-proposed-presumption-on-affiliate-and-third-party-rewards-revisiting-the-yield-debate/), log 2026-11 · MS 30. 11.]
4. **Bezpečnost a reputace** – zvyšuje. Krádež dat 2025, úniky u dodavatelů, AI usnadňuje útoky (BCA). [Fakt, log 2026-12 · BCA 9. 12.]
5. **Rozvaha, likvidita akcie, management** – snižuje. Čistá hotovost, žádné splatnosti do 2028, S&P 500 s ~0,8 mld. USD denně, management prošel třemi cykly a umí škrtat. Zakladatelská kontrola mírně zvyšuje. [Fakt/Názor]

**Požadovaný výnos:** Proti indexu přidávám ~4–5 p. b. za cyklus a páku, ~1–2 p. b. za kvantový chvost a ~1 p. b. za regulaci a koncentraci. Zpátky ubírám ~1 p. b. za rozvahu a likviditu. Vychází **14–18 % p. a.** (střed 16 %). [Názor]

**Horizont:** ~2 roky (do 12/2028). Postkvantové upgrady podle KBW zaberou většinu 2027, halving je v dubnu 2028 a do té doby uvidíme dva roky výsledků. [Fakt, [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening); Názor]

## Krok 9 – valuace

**Trading multiples (peers):**

| Firma | Fwd P/E | P/E TTM | Mcap / tržby TTM | Pozn. | Zdroj |
|---|---|---|---|---|---|
| CME | 23,7× | 25,2× | 15,8× | burza derivátů, dividenda 3,7 % | [StockAnalysis](https://stockanalysis.com/stocks/cme/) |
| HOOD | 25,0× | 31,3× | 12,0× | k 27. 11., od té doby cena níž (65,72 k 15. 12.) | [StockAnalysis](https://stockanalysis.com/stocks/hood/), [Tradingpedia](https://www.tradingpedia.com/2026/12/15/robinhood-hovers-near-support-despite-target-trims/) |
| IBKR | 26,5× | 31,7× | – | k 21. 12. | [StockAnalysis](https://stockanalysis.com/stocks/ibkr/) |
| **COIN** | **70,5×** | záporné | **4,8×** (EV/tržby 2026E 4,5×) | fwd P/E na depresivní EPS | [StockAnalysis](https://stockanalysis.com/stocks/coin/), Python |
| Kraken (soukromý) | – | – | ~20 mld. USD ocenění (kolo 11/2025) při tržbách 2024 ~1,5 mld. | IPO nejdřív v pol. 2027 | [VC Tracker](https://venturecapitaltracker.com/kraken-ipo-2026-payward-filing-valuation) |

COIN je levný na tržby, protože marže je dnes skoro nulová. Na konsenzus EPS 2027 (2,49) by násobky peers (24–28×) daly jen **59–70 USD**. Prémii nad peers trh platí za opci na krypto cyklus. [Odhad, Python]

**Reverse DCF** (upravený čistý zisk po SBC, marže roste z 6 % v 2027 na zralých 20 % v 2030, terminál 4 %, přičtena hotovost a krypto 4 mld.): cena 101,72 implikuje růst tržeb **+19 % ročně při 12 %**, **+26 % při 14 %**, **+32 % při 16 %** a +38 % při 18 % (2027–31). Tomu odpovídají tržby 2031 **12–25 mld. USD**, tedy 1,6–3,2× rekordu 2021. Jednodušeji: při 16 % a P/E 20–25× v 2030 je potřeba EPS 2030 **~7,4–9,2 USD** (2025: 4,45, 2021: 14,50). [Odhad, Python; Fakt, Quartr financials]

**Transakční srovnání:** Kraken ~20 mld. v soukromém kole (11/2025) proti COIN 26,9 mld. při ~3,5× vyšších tržbách. Kraken je ale soukromá a starší cena. [Fakt/Odhad]

**Tři scénáře (cíl k 12/2028 = průměr EV/tržby 2029E a fwd P/E na EPS 2029E + hotovost a krypto; bear jen EV/tržby):**

| Scénář | P | Tržby 2027 / 28 / 29 (mld.) | EPS 2029E | Násobek | Cíl 12/2028 | Výnos 2 roky / p. a. |
|---|---|---|---|---|---|---|
| Bear | 30 % | 4,15 / 4,23 / 4,58 | −0,13 | 2,5× EV/tržby | **55 USD** | −46 % / −26,4 % |
| Base | 50 % | 4,96 / 5,77 / 6,28 | 2,36 | 4,0× EV/tržby, 40× P/E | **111 USD** | +10 % / +4,7 % |
| Bull | 20 % | 6,23 / 8,40 / 8,96 | 7,09 | 6,0× EV/tržby, 35× P/E | **253 USD** | +149 % / +57,7 % |
| **Vážený** | | | | | **123 USD** | **+20,8 % / +9,9 %** |

[Odhad, Python]

- **Bear:** BTC 30–45 tis. celý 2027 (MS bear 25–31 tis.), spory o postkvantový soft fork, objemy −20 % (scénář KBW), Fed snižuje od konce 2027, tlak na odměny z USDC. Upravená EBITDA zůstává kladná (~0,8–1,2 mld.), GAAP zisk ne. EV/tržby 2,5× odpovídá dnu 2022–23. [Odhad/Názor]
- **Base:** BTC 65–80 tis. koncem 2027 a ~90 tis. po halvingu. Q4 run-rate transakcí drží, rostou predikční trhy a deriváty, USDC mírně roste, sazby od 2028 dolů. Násobek zůstává na dnešku (4,0× EV/tržby, implikovaně ~11× upravená EBITDA 2029E). [Odhad]
- **Bull:** postkvantový BIP dohodnut v 2027, návrat toků do ETF, BTC nové maximum nad 125 tis. v 2028. Transakce 2028 5,2 mld. (nad 2024 s 4,0, pod 2021 s 6,8). [Odhad]

**Srovnání s požadovaným výnosem:** vážených **~9,9 % p. a.** vs. požadovaných **14–18 %**. Pod laťkou. Cena pro laťku 14 / 16 / 18 %: **95 / 91 / 88 USD**. Hranice Buy (+50 % váženě): **≤ 82 USD**, +100 %: 61 USD. [Odhad, Python]

**Citlivost:** pravděpodobnosti 25/50/25 → 133 USD, 14,2 % p. a. · 20/50/30 → 143 USD, 18,4 % · 35/45/20 → 120 USD, 8,6 % · 40/45/15 → 110 USD, 4,1 %. Násobky −1× EV/tržby a −5× P/E → 102 USD (0 % p. a.), +1× a +5× → 144 USD (19,1 %). Výsledek je citlivější na pravděpodobnost bull scénáře než na base. [Odhad, Python]

**Citlivost zisku (base 2027):** transakce ±10 % → EPS ±0,6 USD (z 0,09). ±25 bp sazeb → stablecoinové tržby ±~79 mil. USD, EPS ±0,23. [Odhad, Python]

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 24. 12. 2026 | Hawkeye Terminal | – | COIN +3,5 %: pokrok v kvantové bezpečnosti úschovy BTC a zprávy, že OCC zvažuje mírnější pravidla pro stablecoiny [log 2026-12 · Hawkeye 24. 12.] |
| 22. 12. 2026 | KBW (Glagola) | **Outperform → Market Perform, 221 → 104 USD** ⬇️ | Tržby 2027 −5,1 % vs. konsenzus +21,6 %. „Kryptografická nejistota“, bear trh BTC 14 měsíců, postkvantové upgrady zaberou většinu 2027. Preferuje Bullish [web: [Crypto Briefing](https://cryptobriefing.com/kbw-downgrades-coinbase-cryptographic-uncertainty/), [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening)] |
| 22. 12. 2026 | Wedbush | Outperform, 127 USD | – [web: [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening)] |
| 21. 12. 2026 | Cantor Fitzgerald | Overweight, **200 → 133** ⬇️ | – [web: [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening)] |
| 18. 12. 2026 | Bernstein | cíl **330 USD** (rating zdroj neuvádí) | Opakované tržby a predikční trhy, nejvyšší cíl na trhu [web: [24/7 Wall St.](https://247wallst.com/investing/2026/12/18/bernstein-targets-330-for-coinbase-heres-what-bears-miss/)] |
| 15. 12. (podle Yahoo 4. 12.) | GS (Yaro) | Buy, **181 → 156** ⬇️ (třetí snížení od 244 v říjnu) | 156 = 39× EPS 2028; slabší obchodování, nižší výnos z USDC [web: [Yahoo](https://finance.yahoo.com/markets/stocks/articles/could-coinbase-actually-climb-65-002115542.html), dossier] |
| 14. 12. 2026 | Wells Fargo (Welden) | EW, **174 → 106** ⬇️ | Slabší krypto obchodování v 2027, „valuace nechávají méně prostoru pro chybu“ [web: [Yahoo](https://finance.yahoo.com/markets/stocks/articles/coin-hood-blsh-wells-fargo-052632231.html)] |
| 7. 12. 2026 | Baird / Needham / Monness | Neutral **205 → 85** ⬇️ / Buy **197 → 143** ⬇️ / Sell **100 → 90** ⬇️ | Baird je nejnižší cíl na trhu [web: [Yahoo](https://finance.yahoo.com/markets/stocks/articles/could-coinbase-actually-climb-65-002115542.html), dossier] |
| 4. 12. 2026 | GS (Snider, strategie) | – | Mezi 10 nejhoršími v S&P za týden (−15 %), fwd P/E 67×, konsenzus EPS 2027 +1 917 % [log 2026-12 · GS 4. 12.] |
| 30. 11. 2026 | Jefferies | **Buy, 151** (převzetí) | Spot objemy v listopadu +19 % m/m vs. trh +3 %, zisk podílu po hacku Binance [web, dossier] |
| 30. 11. 2026 | MS (Stratmann) | – (strategie) | Coinbase premium na 3. percentilu = slabá US poptávka; burzy regulačně nejexponovanější v 2027 [log 2026-11 · MS 30. 11.] |
| – | Barclays | Underweight, 120 | – [web: [Yahoo](https://finance.yahoo.com/markets/stocks/articles/could-coinbase-actually-climb-65-002115542.html)] |
| 18. 11. 2026 | B. Riley | Neutral, **203 → 150** ⬇️ | – [dossier] |
| 7. 11. 2026 | MS (Cyprys) | **EW → UW, 258 → 120** ⬇️ | Slabší objemy, výhled tržeb, nejistota po hacku Binance [log 2026-11 · MS 7. 11.] |
| 3. 11. 2026 | GS | – | COIN „best-positioned“ na klienty odcházející od Binance [web: TIKR, dossier] |

**2. Sektor a témata (`themes`: btc, crypto-regulation, fintech):**
- **BTC:** MS Stratmann (30. 11.): medián +27–45 % za 12 M, bez vyhlášení dna, MVRV ještě nad 1 (dnes už pod). JPM (25. 11., 2. 12.): kapitulační signály a krytí shortů CTA. BCA Berezin (9. 12.): cíl 50 tis. splněn, strukturálně medvědí. Gavekal (4. a 17. 12.): institucionální krypto je mrtvé, krypto se vyhnout. TD (11. 12.): reset prognóz kvůli kvantu, obnova podmíněná postkvantovým zabezpečením. [log 2026-11, 2026-12, house-views.md]
- **Regulace:** GENIUS / OCC od 18. 1. 2027. OCC vypustilo presumpci zákazu odměn přes třetí strany, posuzuje případ od případu. Cost-basis reporting od února 2027, senátní dohled po hacku Binance. MS: zákon o struktuře trhu v 2027 neprojde. TD Cowen: CLARITY katalyzátor 2027. [log 2026-11 · MS 30. 11., log 2026-12 · TD Cowen 10. 12., [Cullen](https://www.cullenllp.com/blog/occ-finalizes-first-genius-act-stablecoin-rule-drops-proposed-presumption-on-affiliate-and-third-party-rewards-revisiting-the-yield-debate/)]
- **Sazby:** Fed 9. 12. +25 bp na 4,00–4,25 %. GS čeká poslední hike v lednu, MS Gapen vrchol 4,75–5,00 %. Vyšší sazby pomáhají výnosu z USDC, ale tlačí na BTC a růstové tituly. [themes.md #fed]
- **Fintech a kredit:** HY Finance Companies 349 bp (+141 bp YTD), financials měly největší týdenní odliv z fondů. [log 2026-12 · MS, GS]
- **Tokenizace:** MS: tokenizované akcie budou v 2027 „experiment, ne trh“, DTCC Tokenization Service běží. Cboe zkoumá tokenizaci s Ondo, NYSE prodlužuje obchodní hodiny. Konkurence pro 24/7 výhodu COIN. [log 2026-11 · MS, log 2026-12 · Hawkeye 9. 12., themes.md #tokenization]

**3. Konsenzus vs. rozpory:**
- **Shoda:** strategové (MS, JPM, TD) se shodují, že dno BTC ještě nebylo potvrzené. Analytici akcie se shodují na snižování cílů. Za prosinec cíle klesly u GS, WF, Baird, Needham, Cantor a KBW. [Fakt]
- **Rozpor v cílech:** Bernstein 330 a BTIG/H.C. Wainwright 240 proti Baird 85, KBW 104 a WF 106. Konsenzus 160–180 je nad všemi „neutrálními“ cíli. Benzinga uvádí spodek rozpětí 104, Tickeron 85 (Baird). [Fakt]
- **Rozpor v BTC:** MS Stratmann (riziko nahoru) a JPM (kapitulace) proti Gavekalu, BCA a SG Edwards (likvidita odtéká). Uvnitř MS: konstruktivní strategie BTC proti Cyprys COIN UW. [Fakt]
- **Rozpor v roce 2027:** konsenzus tržby +21,6 až +24 % vs. KBW −5,1 %. Moje base (−3 %) je blíž KBW. [Fakt/Odhad]
- **Co z toho plyne:** neutrální cíle 104–106 (KBW, WF) sedí s mou base k 12/2028 (111). Konsenzus 160–180 je blízko mého bull mixu. Rozpor mezi bankami potvrzuje široký rozptyl scénářů, tedy nízkou conviction. [Názor]

**4. Z grafů:** MS s. 11: vějíř BTC se k 11/2027 rozevírá zhruba od 40 do 180 tis. USD, medián k ~87 tis. MS s. 22: kumulativní toky do ETP drží ~92–95 (index), zatímco cena spadla na ~52. Držitelé jsou „lepivější“ než cena, v listopadu se ale toky lámou. [log 2026-11 · MS 30. 11.]

## Krok 10 – base rate check

- **Krypto zima 2022:** tržby COIN spadly o 59 % (7,84 → 3,19 mld.), provozní ztráta 2,7 mld. Akcie skončila rok 2022 −87 % od začátku roku. [Fakt, Quartr financials, [Benzinga 12/2022](https://www.benzinga.com/markets/cryptocurrency/22/12/30161533/coinbase-stock-drops-to-new-low-down-87-since-start-of-2022)] Odraz přišel rychle: leden 2023 +90 %, tržby 2024 +111 %. [Fakt, [CryptoSlate](https://cryptoslate.com/coinbase-stock-surged-90-in-january/), Quartr] Precedent říká, že kdo vydrží dno, vydělá. Dno ale přišlo až po dalším −40 až −60 %. [Názor]
- **BTC pod realized price:** v posledních čtyřech cyklech BTC spadl pod realized price 500 dní před halvingem a později se vrátil nad ni. Průlomy ale často znamenaly další pokles o 24–44 % a trvaly měsíce. [Fakt, [Crypto Briefing](https://cryptobriefing.com/bitcoin-below-realized-price-halving/)] Úspěšnost obratu 4 ze 4, načasování nejisté. [Názor]
- **Změny protokolu Bitcoinu:** Taproot (aktivace 11/2021) trval roky návrhu. Spor o velikost bloku (2017) skončil rozštěpením řetězce. Postkvantová migrace je složitější (1,7 mil. BTC ve starých výstupech s odhalenými klíči). [Fakt, [Startup Fortune](https://startupfortune.com/blackrock-and-coinbase-back-a-bitcoin-post-quantum-upgrade-plan-due-january/)] Base rate pro rychlou dohodu je spíš nízká. [Názor]
- **Úspěšnost:** precedenty (2018–19, 2022) mluví pro obnovu do 2–3 let od dna. Nový je kvantový chvost, na který base rate neexistuje. Proto bear 30 %, ne 20 %. [Názor]

## Krok 11 – rizika a nejsilnější protiargument

1. **Prodloužená krypto zima (nejvyšší):** BTC pod realized price měsíce, objemy dolů (CEX spot listopad −5,3 % m/m), páka v nákladech. Při −20 % aktivity padá EBITDA 2027 o ~37 % (KBW). [Fakt, [CoinDesk](https://www.coindesk.com/research/exchange-review-2026-november), [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening)]
2. **Kvantové riziko protokolu:** spor o soft fork, osud ~1,7 mil. BTC s odhalenými klíči (včetně Satoshiho mincí), zdržení institucionálních toků. [Fakt/Názor, [Startup Fortune](https://startupfortune.com/blackrock-and-coinbase-back-a-bitcoin-post-quantum-upgrade-plan-due-january/)]
3. **USDC a regulace:** OCC posuzuje odměny případ od případu, supply USDC −9 % r/r, závislost na Circle (27 % tržeb), pokles sazeb od konce 2027. [Fakt, [Cullen](https://www.cullenllp.com/blog/occ-finalizes-first-genius-act-stablecoin-rule-drops-proposed-presumption-on-affiliate-and-third-party-rewards-revisiting-the-yield-debate/), [usdc.org](https://usdc.org/stats)]
4. **Bezpečnost:** úniky dat (2025, AU10TIX 12/2026), provozní výpadky, AI usnadňuje útoky. [Fakt, dossier]
5. **Konkurence:** Robinhood, Kraken (IPO 2027?), Kalshi/Polymarket, DEX, tokenizace u Cboe a NYSE. [Fakt]
6. **Ředění a governance:** SBC ~0,95 mld. ročně, zakladatelská kontrola. [Fakt]
7. **Měna:** USD aktivum, Michal je v CZK. [Fakt]

**Nejsilnější protiargument (proti redukci):** Coinbase je dnes nejsilnější hráč za celou historii krypta. Podíl se zdvojnásobil, polovina tržeb je opakovaná, náklady jsou o ~20 % níž než na vrcholu a rozvaha má čistou hotovost. Cyklus BTC se historicky otočil vždy, dno přicházelo ~500 dní před halvingem (tedy zhruba teď) a kvantový problém je technicky řešitelný (CFO: „měsíce, ne roky“). Kdo prodá blízko dna, přijde o bull scénář +149 %. U pozice 1,8 % je to v absolutní hodnotě malá sázka. [Názor; Fakt, [Quartr Nasdaq](https://web.quartr.com/m/sources/s51364671164379434118962), [Crypto Briefing](https://cryptobriefing.com/bitcoin-below-realized-price-halving/)]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká.** Rozptyl scénářů −46 % až +149 % je extrémní. Edge je negativní vůči konsenzu, ne pozitivní vůči ceně. [Názor]
- **Michal (konzervativní portfolio, ~62 % ETF):** rámec **0,5–1 %** pro sázku s betou 3,4 a nízkou conviction. Dnes **1,8 %** (`tools/portfolio.py`, 24. 12.), P&L −38,8 % v USD. Pozice je **převážená**. ⚡ **Ke zvážení: redukovat na ~1 %** (prodat zhruba polovinu), nejpozději do Q4 (11. 2.). Zbytek držet jako opci na cyklus. **Vystoupit úplně**, pokud BTC uzavře měsíc pod ~40 tis. USD, transakce Q4 vyjdou pod 550 mil. nebo upravená EBITDA bude záporná. Ztráta −39 % je utopený náklad, rozhoduje jen očekávaný výnos (~10 % p. a., zhruba jako ETF) proti trojnásobnému riziku. Dopad na portfolio při 1,8 %: bear −0,8 p. b., base +0,2, bull +2,7 p. b.; při 1 %: −0,5 / +0,1 / +1,5 p. b. [Názor, Python]
- **Tomáš (COIN nedrží):** fintech má už 20 % (SOFI 13,9 %, NU 6,1 %, INTR), vše citlivé na sazby a chuť k riziku. COIN by přidal krypto betu. Rámec by byl **1–2 %**, vstup ale až pod hranicí Buy **~82 USD**, nebo po potvrzení obratu (BTC nad 60 tis. dva měsíce, Q4 transakce ≥ 600 mil., dohoda na postkvantovém BIP) při ceně do ~95 USD. Dnes ne. [Názor, `tools/portfolio.py`]

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Na co se dívat |
|---|---|---|
| 18. 1. 2027 | GENIUS / pravidla OCC v účinnosti | výklad odměn z USDC, licence Circle, kapitálový polštář emitentů |
| 19. 1. 2027 | migrace všech BTC cold walletů Coinbase | splněno včas? |
| 27. 1. 2027 | FOMC | hike ano/ne, výhled sazeb 2027 (výnos z USDC vs. tlak na BTC) |
| konec ledna 2027 | návrhy BIP pro postkvantový Bitcoin (BIP-360/361) | podpora těžařů a burz, spor o staré mince |
| únor 2027 | cost-basis reporting pro burzy | náklady compliance |
| **11. 2. 2027** | [Výsledky Q4 2026](https://web.quartr.com/m/events/786517) | transakce Q4, outlook Q1 (S&S, náklady), buyback, kvantové náklady |
| 28. 2. 2027 | 85 % aktiv na platformě postkvantově zabezpečeno | splněno? |
| průběžně | BTC vs. realized price (~52 tis.), toky do ETF, supply USDC, měsíční objemy CEX | obrat cyklu |
| 2027 | IPO Krakenu, regulace trhu, predikční trhy | konkurence, ocenění peers |
| ~duben 2028 | halving | historický motor cyklu |

**Potvrdí:**
- Transakční tržby Q4 2026 ≥ **600 mil. USD** a Q1 2027 do zveřejnění ≥ **6,5 mil. USD denně**.
- S&S Q4 ≥ **590 mil.** a outlook Q1 S&S ≥ **550 mil.**; upravené náklady 2027 ≤ **4,1 mld. USD**.
- BTC měsíční close nad **60 tis. USD** dva měsíce po sobě (nad realized price ~52 tis.).
- Návrhy BIP do konce ledna s podporou velkých těžařů a burz; Coinbase splní 19. 1. (BTC) a 28. 2. (85 % aktiv).
- Průměr USDC na platformě ≥ **22 mld.** a supply USDC zpět nad **75 mld.**; podíl na objemech ≥ **10,7 %**.
- OCC neoznačí odměny z USDC za obcházení zákazu; smlouva s Circle beze změny.

**Vyvrátí:**
- Transakční tržby Q4 < **550 mil. USD** nebo Q1 2027 < **5 mil. USD denně**.
- Záporná upravená EBITDA v kterémkoli kvartálu (porušení slibu „kladná ve všech podmínkách“).
- BTC měsíční close pod **40 tis. USD**, nebo 3+ měsíce pod realized price s CEX spotem pod **800 mld. USD** měsíčně.
- Spor o postkvantový soft fork (hrozba rozštěpení), žádná shoda do poloviny 2027.
- Supply USDC pod **60 mld.**, změna smlouvy s Circle, nebo OCC proti odměnám.
- Podíl na objemech pod **9 %**; bezpečnostní incident nad **100 mil. USD**.
- **Definitivní rozbití teze:** BTC pod 40 tis. a záporná upravená EBITDA dva kvartály po sobě.

## Krok 14 – zdroje

- **Quartr:** [firma](https://web.quartr.com/m/companies/4189) · [Q3 2026 event](https://web.quartr.com/m/events/720306) · [Q3 2026 slides](https://web.quartr.com/m/documents/4247790) · [Q3 10-Q](https://web.quartr.com/m/documents/3924951) · [Q3 transcript](https://web.quartr.com/m/documents/4430921) · [Nasdaq London 9. 12. transcript](https://web.quartr.com/m/documents/5197771) · [GS konference 7. 12.](https://web.quartr.com/m/documents/5079816) · [10-K 2025](https://web.quartr.com/m/documents/2814152) · [10-K 2024](https://web.quartr.com/m/documents/1843100) · [10-K 2023](https://web.quartr.com/m/documents/322072) · [10-K 2022](https://web.quartr.com/m/documents/214991) · [10-K 2021](https://web.quartr.com/m/documents/214992) · [Proxy 2026](https://web.quartr.com/m/sources/s60883229545) · [Q4 2026 (11. 2. 2027)](https://web.quartr.com/m/events/786517); citace stran s odkazy výše.
- **Research log:** log 2026-11 (MS Stratmann 30. 11., MS Cyprys 7. 11., GS 19. a 20. 11., JPM 18. a 25. 11., SG Edwards, Gavekal, Hawkeye 18. 11.) · log 2026-12 (GS 4. a 11. 12., Gavekal 3., 4. a 17. 12., BCA 9. 12., TD 11. 12., TD Cowen 10. 12., JPM 2. 12., Hawkeye 1.–24. 12.) · `research/house-views.md` (Bitcoin, COIN) · `research/themes.md` (#btc, #crypto-regulation, #tokenization, #fintech, #fed, #liquidity) · dossier COIN.
- **Web:** [Cryptonomist 26. 12. (BTC)](https://en.cryptonomist.ch/2026/12/26/bitcoin-price-s-monthly-drop-leaves-recovery-december-26-2026/) · [Crypto Briefing 14. 12. (realized price)](https://cryptobriefing.com/bitcoin-below-realized-price-halving/) · [Crypto Briefing 22. 12. (KBW)](https://cryptobriefing.com/kbw-downgrades-coinbase-cryptographic-uncertainty/) · [Benzinga 23. 12.](https://www.benzinga.com/trading-ideas/movers/26/12/64412814/coinbase-stock-steadies-whats-happening) · [StockAnalysis COIN](https://stockanalysis.com/stocks/coin/) · [Tickeron 12. 12.](https://tickeron.com/blogs/coinbase-coin-what-the-160-analyst-target-really-implies-and-why-it-needs-a-64-move-61426/) · [GuruFocus 24. 12.](https://www.gurufocus.com/news/9270823/coinbase-stock-climbs-past-100-but-nearly-half-its-revenue-isnt-trading) · [Yahoo 14. 12. (GS, konsenzus EPS)](https://finance.yahoo.com/markets/stocks/articles/could-coinbase-actually-climb-65-002115542.html) · [Yahoo (Wells Fargo)](https://finance.yahoo.com/markets/stocks/articles/coin-hood-blsh-wells-fargo-052632231.html) · [24/7 Wall St. 18. 12. (Bernstein, konsenzus tržeb)](https://247wallst.com/investing/2026/12/18/bernstein-targets-330-for-coinbase-heres-what-bears-miss/) · [TIKR 9. 12. (Armstrong)](https://www.tikr.com/blog/brian-armstrongs-coinbase-stake-has-lost-4-8-billion-since-last-december-his-votes-slipped-below-half) · [Cullen (OCC final rule)](https://www.cullenllp.com/blog/occ-finalizes-first-genius-act-stablecoin-rule-drops-proposed-presumption-on-affiliate-and-third-party-rewards-revisiting-the-yield-debate/) · [Cryptonews 22. 12. (OCC polštář)](https://cryptonews.com/news/occ-stablecoin-buffer-review-genius-act) · [usdc.org (supply)](https://usdc.org/stats) · [Startup Fortune (postkvantový plán BTC)](https://startupfortune.com/blackrock-and-coinbase-back-a-bitcoin-post-quantum-upgrade-plan-due-january/) · [NewsBTC (migrace Coinbase)](https://www.newsbtc.com/bitcoin-news/coinbase-bitcoin-quantum-wallet-upgrade/) · [CoinDesk Research (objemy listopad)](https://www.coindesk.com/research/exchange-review-2026-november) · [StockAnalysis HOOD](https://stockanalysis.com/stocks/hood/) · [StockAnalysis IBKR](https://stockanalysis.com/stocks/ibkr/) · [StockAnalysis CME](https://stockanalysis.com/stocks/cme/) · [Tradingpedia 15. 12. (HOOD)](https://www.tradingpedia.com/2026/12/15/robinhood-hovers-near-support-despite-target-trims/) · [VC Tracker (Kraken)](https://venturecapitaltracker.com/kraken-ipo-2026-payward-filing-valuation) · [Benzinga 12/2022](https://www.benzinga.com/markets/cryptocurrency/22/12/30161533/coinbase-stock-drops-to-new-low-down-87-since-start-of-2022) · [CryptoSlate 1/2023](https://cryptoslate.com/coinbase-stock-surged-90-in-january/)
- **Výpočty:** `companies/COIN/valuation-v1.py`, `tools/portfolio.py` (24. 12.).
- **Nedohledáno:** RSI 14, cena a násobek akvizice Deribit, detail transakcí se spřízněnými stranami (10-K pozn. 22), insider prodeje 2026 mimo Armstronga, aktuální hodnota krypto investic (odhad ~1,4 mld.), aktuální násobky HOOD (jen k 27. 11.), datum snížení cíle GS (4. vs. 15. 12.).

## Krok 15 – uložení

- `companies/COIN/deep-dive-v1.md`, `companies/COIN/valuation-v1.py`.
- Dossier aktualizován (teze, scénáře, signál, KPI, katalyzátory, Potvrdí/Vyvrátí, Deník změn).
- Claude Doc: https://claude.ai/artifact/HFsEPuHhNTrXitf3K2gate
- `deep_dive_queue` a `last_deep_dive` v `universe.yaml` zapíše hlavní běh.

[Analýza uložena: companies/COIN/deep-dive-v1.md]
