# Deep dive: Inter & Co (INTR) – v1 – 27. 12. 2026

## Verdikt

- **Signál:** ⚡ **Ke zvážení: přikoupit malou částí** z 0,4 % k **~1 %** (strop 1,5 %) Tomášova portfolia. Nejlépe ve dvou krocích: polovinu pod hranicí Buy **4,39 USD**, druhou po výsledcích Q4 (**25. 2. 2027**), pokud ukážou ROE ≥ 16,5 % a cost of risk ≤ 6,0 %. Mění se oproti dossieru (🟡 Sledovat od 18. 11.). U Michala nekupovat. [Názor]
- **Teze v jedné větě:** Za 4,07 USD trh platí 0,92× účetní hodnoty a ~6× zisku 2026E. To podle Gordonova modelu odpovídá **trvalému ROE ~16–17 %** (při ke 16–17,35 % v BRL), tedy tomu, že se ziskovost od dneška už nezlepší. Management přitom cílí ROE 26–30 % v 2029, nové úvěry dělá s mezním ROE ~19–22 % a v holdingu má 2,1–2,6 mld. BRL přebytečného kapitálu (~21–26 % market capu). Moje base počítá jen s ROE 20 % v 2029, tedy hluboko pod plánem, a i tak vychází +69 %. [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 12/2028 = BVPS 12/2028 × exit P/B ÷ USD/BRL + dividendy):** bear **2,95 USD** (−28 %, 30 %) · base **6,89 USD** (+69 %, 50 %) · bull **11,31 USD** (+178 %, 20 %). **Vážený cíl 6,59 USD = +62 % za 2 roky, ~27 % p. a.** [Odhad, Python]
- **Požadovaný výnos 16–20 % p. a.** (krok 8, výrazně víc než u NU, kde je to 14–17 %). Vážený výnos je nad pásmem. **Hranice Buy (+50 % váženě) je 4,39 USD**, dnešní cena je 7 % pod ní. Laťku 16 / 18 / 20 % splňuje cena pod **4,90 / 4,73 / 4,58 USD**. Výsledek je hodně citlivý: když zároveň snížím exit P/B o 0,2×, oslabím BRL o 0,5 a ROE o 2 p. b., vážený výnos spadne na ~9 % p. a. [Odhad, Python]
- **Velikost pozice:** Tomáš **0,4 %**, rámec **0,5–1,5 %** (conviction nízká až střední, překryv s NU). Pozice je pod rámcem a v dnešní velikosti nic neznamená: base přidá portfoliu +0,3 p. b. Buď ji dorovnat k ~1 %, nebo nedržet. Brazilský blok (NU 6,1 % + INTR) držet do ~8 %. **Michal** INTR nedrží, rámec 0 %: pro konzervativní portfolio je to moc koncentrované riziko (jedna země, kontrolní akcionář, beta k BRL). [Názor, `tools/portfolio.py` k 24. 12., Python]
- **Co rozhodne:** Copom 27. 1. a 17. 3. 2027, **Q4 2026 25. 2. 2027** (ROE, cost of risk, NPL 90+, Rule of 50 za FY26, dividenda), Q1 2027 (~5/2027, sezónně slabý kvartál pro úvěrovou kvalitu) a začátek snižování Selic ve 2H27.
- **Refresh:** po Q4, trigger **26. 2. 2027**.

_Verze v1, předchozí verze neexistuje. Deep dive z fronty (`deep_dive_queue`). Cena pro výpočty **4,07 USD** (close 24. 12. 2026, `state/prices.json`). USD/BRL **5,6476** (close 23. 12., [Canal Rural](https://www.canalrural.com.br/economia/ibovespa-fecha-em-alta-de-063-e-dolar-comercial-recua-a-r-56476/)). Váhy z `tools/portfolio.py` k 24. 12. Výpočty v `companies/INTR/valuation-v1.py`. Poslední výsledky 3Q26 (12.–13. 11. 2026), další 4Q26 25. 2. 2027._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Diversified Banks (GICS). Digitální banka se super appkou, plná banková licence v Brazílii, malá US část (globální účet pro Latinoameričany) [Fakt] | [Quartr](https://web.quartr.com/m/companies/14505), [Investor Day](https://web.quartr.com/m/sources/s229570945910966314358) |
| HQ, listing, ticker | Holding Inter&Co (Kajmanské ostrovy), provoz Banco Inter v Belo Horizonte. Nasdaq **INTR**, ISIN KYG4R20B1074. Program BDR v Brazílii se ruší (oznámeno 9. 9. a 16. 10. 2026) [Fakt] | `universe.yaml`, [investidor10](https://investidor10.com.br/noticias/ativo/inter-co-inc-class-a-common-shares-inbr34/) |
| Cena, 52W low–high | **4,07 USD** (close 24. 12.). 52W **3,58–10,36 USD** (MarketBeat), od minima +14 %, od maxima −61 %. SMA 50 dní 4,60, SMA 200 dní 5,91, tedy cena je pod oběma [Fakt] | `state/prices.json`, [MarketBeat 23. 12.](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/) |
| Market cap / EV | **1,80 mld. USD = 10,1 mld. BRL** (441,32 mil. akcií × 4,07). Quartr: 1,806 mld. USD. EV u banky nedává smysl [Fakt/Odhad, Python] | [Quartr](https://web.quartr.com/m/companies/14505), [Quartr FY25](https://web.quartr.com/m/documents/3273983) |
| Free float / insideři | Rodina Menin (Costellis) **26,2 % kapitálu a 78 % hlasů** (třída B má 10 hlasů). SBLA Holdings 13,7 %, Hottaire (J. F. Diniz) 3,7 %, ostatní 56,3 % = free float. Instituce ~22,9 % [Fakt] | [Quartr 20-F s. 107](https://web.quartr.com/m/sources/s65463241953), [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/) |
| Tržby (čisté výnosy) | 9M26 **7,80 mld. BRL** (+30 % r/r), 3Q26 2,718 mld. (+25,7 %). FY2025 8,40 mld. (+31 %) [Fakt] | [Quartr 3Q26 s. 9](https://web.quartr.com/m/sources/s84091013423), [Quartr FY25](https://web.quartr.com/m/documents/3273983) |
| Marže (u banky) | ROE **15,8 %**, ROTE 17,0 %, efficiency **41,9 %**, NIM 2.0 10,0 %, risk-adjusted NIM 5,7 %, čistý zisk 3Q26 425 mil. BRL (+26,4 %) [Fakt] | [Quartr 3Q26 s. 3](https://web.quartr.com/m/sources/s45398321625), [s. 12](https://web.quartr.com/m/sources/s74992279548) |
| Kapitál (místo ND/EBITDA) | Basel 15,6 %, Tier 1 13,4 %, CET1 Banco Inter 12,2 %. Přebytečný kapitál v holdingu 2,1 mld. (CFO) až 2,6 mld. BRL (release), konsolidovaně ~19,5 % [Fakt] | [Quartr s. 13](https://web.quartr.com/m/sources/s76403455652), [CFO](https://web.quartr.com/m/sources/s49950879940532290920550) |
| Násobky | **P/B 0,92×, P/TBV 1,14×, P/E 2026E 6,0×** (zisk 2026E 1,68 mld. BRL). Konsenzus: fwd P/E 4,9× (iocharts, 18. 12.), P/E TTM 5,8× (MarketBeat). Dividendový výnos 2,8 % [Fakt/Odhad, Python] | Python, [iocharts](https://iocharts.io/pt/acoes/INTR), [StockAnalysis](https://stockanalysis.com/stocks/intr/dividend/) |
| CEO / CFO | João Vitor Menin (Global CEO), Santiago Stel (CFO), Alexandre Riccio (nově COO), Francisco Santos (Chief Growth Officer). Předseda boardu Rubens Menin (kontrolní akcionář) [Fakt] | [Quartr 3Q26 dopis CEO](https://web.quartr.com/m/sources/s62903653334), [20-F](https://web.quartr.com/m/sources/s65463241953) |
| IR | [investors.inter.co](https://investors.inter.co/en/) | – |
| Konsenzus | MarketBeat: Moderate Buy (3 Buy, 1 Hold), **průměrný cíl 7,15 USD** (23. 12.). iocharts 7,45 USD. Starší StockAnalysis 9,16 USD (30. 10., před škrty). Upside ke konsenzu ~+76 % [Fakt] | [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/), [iocharts](https://iocharts.io/pt/acoes/INTR), dossier |
| Denní likvidita | Průměr ~14,8 mil. akcií (~58 mil. USD, data z listopadu po volbách, zkreslená nahoru). 18. 12. 4,6 mil. akcií (~18 mil. USD). Vůči velikosti firmy **průměrná až nadprůměrná** [Fakt/Odhad] | dossier ([Gotrade](https://www.heygotrade.com/en/us-stock/intr/)), [iocharts](https://iocharts.io/pt/acoes/INTR) |
| RSI 14 / beta | RSI **nedohledáno** (chybí souvislá řada closů za prosinec). Beta 0,91 (MarketBeat; při −35 % za jeden den to beta podle mě silně podceňuje) [Fakt/Názor] | [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/) |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** stávající pozice Tomáše na Trading 212 (6,268 ks, nákupka 5,65 USD, P&L −28 %). Do repa přišla z Quartr watchlistu (onboarding 18. 11. 2026). Datum nákupu v repu není. [Fakt, `portfolio.yaml`, dossier]
- **Proč je cena tam, kde je:** V první polovině roku 2026 se akcie obchodovala až kolem 10 USD (52W max 10,36, přesné datum nedohledáno, každopádně před 7. 5.). 7. 5. po 1Q26 spadla ~15 % kvůli rostoucí delikvenci a 18. 5. Citi snížila na Neutral (cíl 12 → 6,50 USD). [Fakt, [investidor10](https://investidor10.com.br/noticias/ativo/inter-co-inc-class-a-common-shares-inbr34/), [StreetInsider](https://www.streetinsider.com/rating_history.php?q=intr)] Před volbami vyskočila z ~5,3 na 7,74 USD (12. 10.). Po nečekaném vítězství Luly 26. 10. spadla o 35 % na 4,68 USD a pokračovala k ~3,6 USD. [Fakt, [StockAnalysis historie](https://stockanalysis.com/stocks/intr/history/), [TIKR](https://www.tikr.com/blog/stoneco-sinks-29-inter-co-down-36-pagseguro-down-25-on-lulas-unexpected-election-win)] 3Q26 (12. 11.) byl lehce pod konsenzem (EPS 0,18 vs. 0,19 USD) a zisk q/q skoro nevzrostl. [Fakt, [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/)] Po jmenování Trabuca ministrem financí přišla rally (27. 11. +16 %, 1. 12. ~4,76 USD). Od té doby akcie zase klesla k ~4 USD, protože fiskální obavy trvají a Copom 9. 12. nechal Selic na 13,75 % bez signálu ke snižování. [Fakt, dossier, [Suno](https://www.suno.com.br/noticias/copom-mantem-selic-dezembro-2026/)]
- **Trh firmy:** Brazilský úvěrový trh roste o vysoké jednotky procent, Inter o 25 % (~3× trh). [Fakt, [Quartr s. 6](https://web.quartr.com/m/sources/s62892119029)] Strukturální posun hraje pro Inter: hypotéky ztrácejí levný zdroj (úspory „poupança“) a přecházejí na tržní financování. Soukromé payroll půjčky jsou nový trh přes 100 mld. BRL a podle Interu může jít nad 200 mld. Regulátor tlačí k zajištěným úvěrům. [Fakt/Názor managementu, [Investor Day](https://web.quartr.com/m/sources/s78848343699980699304929), [Investor Day](https://web.quartr.com/m/sources/s49171872559625078390408), [3Q26 call](https://web.quartr.com/m/sources/s56601861384641277175742)]
- **Výhled:** Makro je nepříznivé: Selic 13,75 %, Focus čeká IPCA 2027 5,3 %, HDP 3Q −0,4 % q/q. Banky čekají snižování až ve 2H27 (SG 12,75 %, GS 12,5 % koncem 2027), JPM a MS 13,75 % celý 2027. [Fakt, [Suno](https://www.suno.com.br/noticias/copom-mantem-selic-dezembro-2026/), `themes.md` #latam]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Inter je drahá na kapitál a levná oprávněně: ROE 15,8 % je pod nákladem kapitálu v Brazílii (~16–17 %), růst zisku se ve 3Q26 zastavil (+1 % q/q) a makro po volbách je proti. Dnešní P/B 0,92× podle Gordonova modelu odpovídá trvalému ROE **16,6–16,8 %** při ke 17,35 % (Genial) a 15,3–15,6 % při ke 16 %. Reverse residual income s 10letým přechodem dává 16,6 % při ke 17,35 %. [Odhad, Python] Brazilské domy jsou opatrné: BB Investimentos drží Neutral, protože ROE je „daleko od ~20 %“ a samotná nízká cena jim nestačí. [Fakt, [BB Investimentos 13. 11.](https://investalk.bb.com.br/noticias/mercado/INBR3T26)]

**Co si myslím já:**
1. **Ziskovost má mechanické páky, které nezávisí na makru.** Úvěrová kniha jako celek vydělává ROE ~12 %, nové úvěry se dělají s mezním ROE ~19 % (soukromý payroll 30 %+, hypotéky přes 25 %). Kniha se tedy obměnou sama posouvá nahoru. [Fakt, [Investor Day](https://web.quartr.com/m/sources/s73793300185894819815793), [Investor Day](https://web.quartr.com/m/sources/s90447916776924376863828), [slide 49](https://web.quartr.com/m/sources/s78002661631)] K tomu páka 9,6× → ~11× (+1–2 p. b. ROE), splatnost starých dluhopisů IPCA + 3,5 % a FIDC (cíl 7 mld. BRL do 2029). [Fakt, [Investor Day](https://web.quartr.com/m/sources/s75847042663659127108792), [Investor Day](https://web.quartr.com/m/sources/s77504975478145710605359)]
2. **Přebytečný kapitál se v ceně počítá nulou.** V holdingu leží 2,1–2,6 mld. BRL, to je ~21–26 % market capu. Firma je od 2Q26 kapitálově soběstačná, CET1 v bance roste (11,5 → 12,2 % q/q) při růstu úvěrů o 5 % q/q. [Fakt, [Quartr s. 13](https://web.quartr.com/m/sources/s76403455652), [CFO](https://web.quartr.com/m/sources/s64197242880197262435515)] Management ho chce primárně investovat do růstu. [Fakt, [CFO](https://web.quartr.com/m/sources/s72057081277373731322579)] I tak ale znamená polštář proti bear scénáři a brzdí ředění. [Názor]
3. **Kniha z 70 % zajištěná a nejlevnější funding v sektoru.** Cost of funding 70 % CDI (normalizovaně 68 %) proti 86 % Selic u Nu v Brazílii a 70 % u Itaú. Hypotéky a home equity jsou dnes největší produkt (34 % knihy, +37 % r/r). [Fakt, [Quartr s. 8](https://web.quartr.com/m/sources/s85472637037), [CFO](https://web.quartr.com/m/sources/s69375270124792850935087), NU deep-dive-v2 krok 3]
4. **Úvěrová kvalita se podle předstihových ukazatelů láme.** NPL 15–90 kleslo ze 4,5 na 4,2 %, tvorba NPL z 1,83 na 1,74 %, u payrollu z 4,9 na 3,2 %. Cost of risk stojí na 5,9 % druhý kvartál po sobě. [Fakt, [Quartr s. 7](https://web.quartr.com/m/sources/s56414094319), [CFO](https://web.quartr.com/m/sources/s50632114242322402745244)]

**Kde je trh vedle (a kde ne):** Trh má pravdu, že Inter zaostává za vlastním plánem. Rule of 50 (růst čistých výnosů + ROE) byl ve 2Q26 48 %, ve 3Q26 jen **41,5 %** proti cíli ~50 % pro 2026E. [Fakt, [Quartr 2Q26 slide 5](https://web.quartr.com/m/sources/s69303938839), Python] Plán dával +2–3 p. b. ROE do 12 měsíců od 1Q26 (15,5 %), ve 3Q26 je to +0,3 p. b. [Fakt, [Investor Day](https://web.quartr.com/m/sources/s88909429410281416182482)] Trh se ale podle mě mýlí v tom, že cenu staví na trvalém ROE ~16–17 %. Moje base počítá ROE 17 / 18,5 / 20 % (2027 / 28 / 29), tedy o 8 p. b. pod plánem pro 2029 a zhruba na úrovni Genialu (18,1 % pro 2027). I to stačí na +69 %, protože kniha při takovém ROE roste ~15 % ročně a exit 1,1× book je pořád pod Gordonovou hodnotou při ROE 20 % (1,42×). [Odhad/Názor, Python, [Genial](https://analisa.genialinvestimentos.com.br/acoes/INBR34/Inter-INBR34--Resultado-3T26-Lucro-Recorde-ROE-Menor-e-Primeiros-Sinais-de-Alivio-no-Credito/)]

**Závěr:** Variant perception existuje: trh oceňuje stagnaci ROE, já čekám pomalý, ale mechanický růst. Je ale **mírná až střední**, ne silná. Nemám informační výhodu, management už jednou posunul cíl (60-30-30 → Rule of 50) a výsledek je citlivý na exit P/B a BRL. Analýza pokračuje. [Názor]

## Krok 3 – byznys model

**Co firma dělá:** Banco Inter je brazilská banka bez poboček s licencí na celý bankovní byznys. Nabízí účty, Pix (~9 % trhu Pix), karty, úvěry, investice (AuC 195 mld. BRL), pojištění, marketplace Intershop a globální účet v USD. Má 46,8 mil. klientů, z toho 27,1 mil. aktivních (58 %). [Fakt, [Quartr s. 3–4](https://web.quartr.com/m/sources/s63318632561)] Od 1. 12. vlastní 100 % Inter Seguros (dokoupeno 39,75 % od Wiz za 409,4 mil. BRL). [Fakt, dossier, [investidor10](https://investidor10.com.br/noticias/ativo/inter-co-inc-class-a-common-shares-inbr34/)]

**Jak vydělává (3Q26):** čistý úrokový výnos vč. treasury 2,107 mld. BRL (**78 %** čistých výnosů, +30 % r/r), poplatky 611 mil. (22 %, +13 %). [Fakt, [Quartr s. 9](https://web.quartr.com/m/sources/s84091013423)]

**Úvěrová kniha 3Q26 (58,1 mld. BRL vč. privátních cenných papírů):** hypotéky a home equity 19,9 mld. (34 %, +37 %), karty ~16–17 mld. (+18 %, záměrně zpomaleno z 30 %), veřejný payroll a osobní úvěry, soukromý payroll 3,1 mld. (+147 %), MSP +22 % (Pronampe +73 %). ~70 % knihy je zajištěno. [Fakt, [Quartr s. 6](https://web.quartr.com/m/sources/s62892119029), [CFO](https://web.quartr.com/m/sources/s85626316842728034275243)]

**Sektorové metriky (banka: NIM, CET1, cost of risk, cost of funding, efficiency, ARPAC):**

| KPI | 3Q26 | 2Q26 | 3Q25 | Zdroj |
|---|---|---|---|---|
| NIM 2.0 (IEP) / RA NIM | 10,0 % / 5,7 % | 10,1 % / 5,9 % | 9,3 % / 5,6 % | [Quartr s. 3](https://web.quartr.com/m/sources/s45398321625) |
| Cost of funding (% CDI) | 70,0 % (norm. 67,9 %) | 68,1 % | 68,2 % | [Quartr s. 8](https://web.quartr.com/m/sources/s85472637037) |
| Cost of risk / bez payrollu | 5,9 % / 5,3 % | 5,9 % / 5,5 % | 5,4 % / 5,2 % | [Quartr s. 7](https://web.quartr.com/m/sources/s56414094319) |
| NPL 90+ (rozšířené portfolio) / NPL 15–90 | 5,3 % / 4,2 % | 5,0 % / 4,5 % | 4,4 % / 3,8 % | tamtéž |
| Krytí | 135 % | 134 % | 146 % | tamtéž |
| Efficiency | 41,9 % | 42,1 % | 45,2 % | [Quartr s. 3](https://web.quartr.com/m/sources/s45398321625) |
| CET1 / Basel | 12,2 % / 15,6 % | 11,5 % / 14,4 % | 13,3 % / 14,6 % | [Quartr s. 13](https://web.quartr.com/m/sources/s76403455652) |
| Net ARPAC / cost to serve (BRL měsíčně) | 35,6 / 13,3 | 35,5 / 13,2 | 33,2 / 13,1 | [Quartr s. 5](https://web.quartr.com/m/sources/s57622543684) |
| Úvěry / vklady (LDR) | 69 % | 68 % | 65 % | [Quartr s. 8](https://web.quartr.com/m/sources/s85472637037) |

[Fakt] Pozn.: tabulka highlightů uvádí NPL 90+ 5,5 % (hrubé portfolio), text 5,3 % (rozšířené). Sleduju rozšířené. [Fakt]

**Moat:** [Názor] Nákladový: levný funding (transakční vklady 20,7 mld. BRL, 26 % fundingu), cost to serve 13 BRL na klienta měsíčně, 85 % kontaktů řeší AI asistent Seven. [Fakt, [Quartr s. 5](https://web.quartr.com/m/sources/s57622543684)] Distribuce: 27 mil. aktivních klientů levně pro cross-sell zajištěných úvěrů. Slabina: efficiency 42 % je proti Nu (Brazílie 16 %) pořád „bankovní“ a ROE je pod nákladem kapitálu, takže moat se zatím neprojevuje v návratnosti. [Fakt, NU deep-dive-v2 krok 3; Názor]

**Plán Rule of 50 (Investor Day 11. 5. 2026):** růst čistých výnosů + ROE ≥ ~50 % každý rok do 2029, ROE 2029 ~28 % (26–30 %), efficiency ~35 %. Navazuje na 60-30-30 (60 mil. klientů, efficiency 30 %, ROE 30 %, vyhlášeno v lednu 2023 jako pětiletý cíl). Mosty k ROE: úvěrový underwriting (kniha z 12 na 22 % ROE), páka, treasury, náklady a poplatky. [Fakt, [Investor Day](https://web.quartr.com/m/sources/s83889561144257546745149), [ROE 28 %](https://web.quartr.com/m/sources/s75343745767847536932038), [slide 51](https://web.quartr.com/m/sources/s46915883706), [60-30-30](https://web.quartr.com/m/sources/s79135683574552100818542), [cost-to-income 35 %](https://web.quartr.com/m/sources/s90599646682085407508626)]

**Produkt a recenze:** NPS 88 (firma, září 2026), 22 mil. přihlášení denně, 31 mil. transakcí denně. [Fakt, [Quartr s. 4](https://web.quartr.com/m/sources/s63318632561)] Nezávislé recenze (Reclame Aqui, App Store) jsem nedohledal. Odborný tisk (BB, Genial) produkt neřeší, jen čísla. [Fakt: nedohledáno] 25. 11. Inter propustil přes 200 lidí, hlavně v technologiích (podle odborů). [Fakt, [investidor10](https://investidor10.com.br/noticias/ativo/inter-co-inc-class-a-common-shares-inbr34/)]

**US (Inter&Co Payments / globální účet):** Strategie cílí na Latinoameričany v USA, ne na americký retail. [Fakt, [Investor Day](https://web.quartr.com/m/sources/s229570945910966314358)] Samostatná čísla za US v 3Q26 reportu nejsou, „Global Clients“ jsou jen definované. Materiálně podle mě zatím nehraje roli. [Fakt: nedohledáno; Názor]

## Krok 4 – finance

| Rok | Čisté výnosy (mld. BRL) | Růst | Čistý zisk akcionářům (mil. BRL) | ROE (4. Q) | Efficiency |
|---|---|---|---|---|---|
| 2023 | – | – | 302 | 8,2 % | – |
| 2024 | 6,40 | – | 907 (973 vč. minorit) | 12,5 % | – |
| 2025 | 8,40 | +31 % | 1 312 (1 397 vč. minorit) | 15,1 % | 45,2 % (3Q25) |
| 9M 2026 | 7,80 | +30 % r/r | 1 241 | 15,8 % (3Q) | 41,9 % (3Q) |
| 2026E | ~10,6 | ~+26 % | ~1 680 | ~16 % | ~42 % |
| 2027E base | ~12,8 | ~+20 % | ~2 100 | 17,0 % | ~39 % |

Zdroj: [Quartr FY25](https://web.quartr.com/m/documents/3273983), [FY24](https://web.quartr.com/m/documents/1914704), [Quartr 3Q26 s. 9](https://web.quartr.com/m/sources/s84091013423), [s. 12](https://web.quartr.com/m/sources/s74992279548). Zisk 2023 a 2025 akcionářům = součet kvartálů ze s. 12. 2026E a 2027E jsou moje odhady [Fakt/Odhad, Python].

- **Trajektorie:** 14 kvartálů růstu zisku q/q v řadě (1Q23 → 3Q26), ROE z 0,7 % (1Q23) na 15,8 %. Efficiency za 3,5 roku z 62 na 42 %. Výnosy 2,7× od 1Q23, osobní a administrativní náklady jen 1,8×. [Fakt, [CFO](https://web.quartr.com/m/sources/s91804222059870942957968)]
- **Zpomalení ve 3Q26:** zisk +1 % q/q (425 vs. 421), ROE 16,3 → 15,8 %. Přechodné: 2Q26 měl jednorázový efekt IPCA, ve 3Q26 nižší inflace snížila NII z dluhopisů vázaných na inflaci, vlastní kapitál zvedlo přecenění státních dluhopisů. [Fakt, [Quartr s. 12](https://web.quartr.com/m/sources/s74992279548), [CFO](https://web.quartr.com/m/sources/s80382595843135322999606)] Strukturální: RA NIM klesla 5,9 → 5,7 %, ARPAC q/q stagnuje, poplatky rostou jen 13 %. Analytik (G. Schroden, podle StreetInsider z Citi) se na callu ptal právě na to, proč se dobré fundamenty nepropsaly do zisku. CFO odpověděl, že pomáhá méně inflace, náklady jdou do AI a brandingu a hledají „další motor růstu“. [Fakt, [otázka](https://web.quartr.com/m/sources/s55684062906599338141054), [CFO](https://web.quartr.com/m/sources/s53981784371004286067521)]
- **Kvalita zisku:** Efektivní daňová sazba je jen ~13 % (69 / 514 mil. BRL ve 3Q26), díky JCP (úrok na vlastní kapitál) a holdingové struktuře. [Fakt, výpočet z [Quartr s. 15](https://web.quartr.com/m/sources/s54417593418)] Změna brazilského zdanění JCP by ROE snížila. Velikost dopadu jsem nespočítal. [Názor] Provize do Stage 3 kryjí 93 % přírůstku, u karet přes 110 %. [Fakt, [CFO](https://web.quartr.com/m/sources/s62059941938462171957549)] Odpisy rostou +38 % r/r (amortizace IT investic). [Fakt, [Quartr s. 15](https://web.quartr.com/m/sources/s54417593418)]
- **FCF:** u banky nemá vypovídací hodnotu. Místo něj sleduju tvorbu kapitálu: zisk banky přidal 100 bp CET1, růst RWA spotřeboval 70 bp, čistě +30 bp za kvartál. [Fakt, [CFO](https://web.quartr.com/m/sources/s64197242880197262435515)]
- **Výhled managementu:** roční guidance nedávají. Úvěry +20–25 % v 2027, NIM ~10 % na konci 2026, RA NIM aspoň na dnešní úrovni podle mixu, cost of risk ~6 %, 4Q26 sezónně dražší, v 2027 „důležitá operační páka“. Karty chtějí znovu zrychlit spíš začátkem 2027. [Fakt, [CEO](https://web.quartr.com/m/sources/s79176996486841640821007), [CFO](https://web.quartr.com/m/sources/s91341403979170207339140), [CFO](https://web.quartr.com/m/sources/s63732150025905816457540), [CFO](https://web.quartr.com/m/sources/s84080789808407740801293), [CFO](https://web.quartr.com/m/sources/s91804222059870942957968), [COO](https://web.quartr.com/m/sources/s72894900684739718845499)]

## Krok 5 – alokace kapitálu

- **Priorita:** přebytečný kapitál „primárně do byznysu“, o dividendách rozhodnou akcionáři. Na otázky na buyback nebo vyšší výplatu (Leduc na Investor Day, Batista na 3Q26) management konkrétně neodpověděl. [Fakt, [CFO](https://web.quartr.com/m/sources/s72057081277373731322579), [Investor Day Q](https://web.quartr.com/m/sources/s66126222507980816890767)]
- **Dividendy:** 0,03 USD (4/2024) → 0,08 USD (2/2025) → **0,1131 USD (ex 20. 2. 2026)**, ročně. Payout ~16–20 % zisku. [Fakt, [StockAnalysis](https://stockanalysis.com/stocks/intr/dividend/)] V 2024 drobný buyback 19 mil. BRL, od té doby žádný v datech Quartru. [Fakt, [Quartr FY24](https://web.quartr.com/m/documents/1914704)]
- **Kapitálové nástroje:** 3. 12. 2026 podřízené směnky 350 mil. BRL (Tier I perpetual 150 + Tier II 200), Basel +~0,7 p. b. Ve 3Q26 už přibyl Tier 2 z dřívějších emisí. [Fakt, dossier ([SEC 6-K](https://www.sec.gov/Archives/edgar/data/1864163/000186416326000095/a20261203-6xkissuanceofs.htm)), [Quartr s. 13](https://web.quartr.com/m/sources/s76403455652)] Kapitál tedy doplňují dluhem, ne akciemi. [Názor]
- **M&A – Inter Seguros:** 39,75 % za 409,4 mil. BRL (dohoda 20. 10., uzavřeno 1. 12.) implikuje 100 % ≈ **1,03 mld. BRL**, tedy ~10 % market capu celé Inter&Co. Zisk Inter Seguros jsem nedohledal, takže implikovaný P/E bez synergií ani se synergiemi spočítat nejde. [Fakt/Odhad, výpočet; nedohledáno]
- **Hodnocení:** [Názor] Kapitál zatím alokují rozumně: přeceňují úvěry podle ROE (Investor Day: „repricing“ hypoték a payrollu), nové produkty se zdůvodňují J-křivkou. Slabinou je, že při ceně 0,9× knihy firma nedělá buyback, i když by vrátil víc než marginální úvěr. Část přebytečného kapitálu leží v holdingu a „čeká na příležitost“.

## Krok 6 – rozvaha

| Položka 30. 9. 2026 | mld. BRL |
|---|---|
| Aktiva celkem | 107,2 |
| Čisté úvěry | 50,7 |
| Cenné papíry | 30,3 |
| Hotovost + mezibankovní + povinné rezervy | 18,0 |
| Vklady klientů | 59,4 |
| Vklady bank | 14,8 |
| Vydané cenné papíry | 17,8 (+45 % r/r) |
| Vlastní kapitál akcionářů / nehmotná aktiva | 11,05 / 2,18 |
| Páka (aktiva / VK) | ~9,6× |

Zdroj: [Quartr s. 14](https://web.quartr.com/m/sources/s68005325960). [Fakt]

- **Likvidita:** LCR 202 % (1Q26), LDR 69 %. [Fakt, [Investor Day summary](https://web.quartr.com/m/events/545989), [Quartr s. 8](https://web.quartr.com/m/sources/s85472637037)]
- **Kdo financuje:** termínované vklady 37 mld. (46 %), transakční 20,7 mld. (26 %), vydané cenné papíry 17,8 mld. (22 %). Funding je rozptýlený v drobném retailu. [Fakt, tamtéž; [Investor Day](https://web.quartr.com/m/sources/s78205146757)] Riziko: rostoucí podíl dražších zdrojů (cenné papíry +45 %) při vysokém Selic tlačí cost of funding nahoru. [Názor]
- **Kapitál:** CET1 12,2 %, Basel 15,6 % v bance, k tomu 2,1–2,6 mld. BRL v holdingu (podle CFO ~4 p. b. kapitálu banky). Genial čeká pokles CET1 na 11 % koncem 2027 kvůli růstu úvěrů a označuje to za klíčové téma roku. [Fakt, [Quartr s. 13](https://web.quartr.com/m/sources/s76403455652), [CFO](https://web.quartr.com/m/sources/s49950879940532290920550), [Genial](https://analisa.genialinvestimentos.com.br/acoes/INBR34/Inter-INBR34--Resultado-3T26-Lucro-Recorde-ROE-Menor-e-Primeiros-Sinais-de-Alivio-no-Credito/)]
- **Net debt / EBITDA:** u banky n/a. Splatnosti vydaných cenných papírů jsem nedohledal. [Fakt: nedohledáno]

## Krok 7 – vlastnická struktura a governance

- **Kontrola:** Rubens Menin (předseda boardu) ovládá přes Costellis International 100 % akcií třídy B (10 hlasů na akcii): **26,2 % kapitálu, 78 % hlasů**. CEO João Vitor Menin je jeho syn a drží 2,84 mil. akcií A vč. RSU. SBLA Holdings (mateřská firma kótovaná v Tokiu) má 13,7 %, José Felipe Diniz 3,9 %. [Fakt, [20-F s. 107–108](https://web.quartr.com/m/sources/s65463241953)]
- **Spřízněné strany (20-F, k 31. 12. 2025):** Banco Inter financuje dodavatele firem kontrolního akcionáře: Atlético Mineiro S.A.F. 78,1 mil. BRL, MRV Engenharia 76,9 mil., Conedi 73,5 mil., Arena Vencer 46,2 mil. Celkem **~275 mil. BRL ≈ 2,7 % vlastního kapitálu**. Podle firmy na tržních podmínkách. [Fakt, [20-F s. 109](https://web.quartr.com/m/sources/s45271691502); výpočet] [Názor] Objem je malý, ale u banky ovládané rodinou s developerem (MRV) a fotbalovým klubem je to trvalé governance riziko a důvod k vyšší prémii.
- **Auditor:** KPMG Auditores Independentes (2024 i 2025), audit 2025 6,8 mil. BRL. Změna auditora žádná. [Fakt, [20-F s. 140](https://web.quartr.com/m/sources/s74830037737)]
- **Insider trading:** transakce za 2026 jsem nedohledal (zahraniční emitent, Form 4 nepodává). [Fakt: nedohledáno]
- **Struktura:** Kajmanský holding s nadstandardní ochranou proti převzetí, Nasdaq listing, rušení BDR v Brazílii. [Fakt, [20-F](https://web.quartr.com/m/documents/3273983), [investidor10](https://investidor10.com.br/noticias/ativo/inter-co-inc-class-a-common-shares-inbr34/)]
- **Hodnocení:** [Názor] Rodina má zájem na hodnotě akcie (26 % kapitálu), management je motivovaný přes RSU a KPI plánu. Minoritní akcionář ale nemá žádný vliv. Kombinace dvojích hlasů a úvěrů spřízněným firmám je horší než u Nu (také controlled company, ale bez podobných transakcí v analýze NU).

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** US 10Y ~5,0 % (prosinec 2026, `state/prices.json`) + akciová riziková prémie ~4,5 % = **~9–10 % p. a.** jako výnos pasivní alternativy v USD. [Fakt/Odhad]

**Rizikové faktory INTR:**
1. **Koncentrace na Brazílii a politiku – zvyšuje (+3,5 až +4,5 p. b.).** Na rozdíl od Nu nemá Mexiko ani Kolumbii. Je to čistá sázka na Selic, fiskál Lulovy vlády a domácí úvěr. Akcie spadla za jeden den o 35 % (NU o 17 %). [Fakt, NU deep-dive-v1 krok 1]
2. **Měna – zvyšuje (+1 až +1,5 p. b.).** 100 % zisku v BRL, BRL je druhá nejvolatilnější měna v SG HFW (po BTC). [Fakt, `themes.md` #em-fx 25. 11.]
3. **Úvěrový cyklus a nový produkt (soukromý payroll) – zvyšuje (+1 až +1,5 p. b.).** NPL 90+ roste šest kvartálů po sobě a soukromý payroll ještě nemá vyladěné procesy. Tlumí to 70 % zajištění a předstihové ukazatele, které se zlepšují. [Fakt, krok 3]
4. **Governance a alokace kapitálu – zvyšuje (+1 až +1,5 p. b.).** 78 % hlasů jedné rodiny, úvěry spřízněným firmám, žádný buyback pod knihou a historie posouvání cílů (60-30-30 → Rule of 50). [Fakt/Názor]
5. **Subškálová ziskovost – zvyšuje (+0,5 až +1 p. b.).** ROE pod nákladem kapitálu, takže každý rok zpoždění plánu ničí hodnotu. [Názor]
6. **Levný funding, zajištěná kniha a přebytečný kapitál – snižuje (−1,5 až −2 p. b.).** [Fakt, krok 6] Likvidita akcie je přiměřená a sama prémii nepřidává.

**Požadovaný výnos:** Proti ETF přidávám ~5 p. b. za zemi a měnu, ~2 p. b. za úvěr a governance a ~1 p. b. za nízké ROE. Zpátky ubírám ~1,5–2 p. b. za funding a kapitál. Vychází **16–20 % p. a.**, tedy o 2–3 p. b. víc než u NU (14–17 %). Důvody: chybí Mexiko, ROE je poloviční, governance je slabší a historie plnění cílů horší. [Názor] Pro kontrolu: brazilští analytici počítají ke v BRL ~17,35 % (Genial). Po odečtení očekávaného oslabení BRL (~2–3 % ročně) to v USD dává ~14–15 %, takže moje pásmo je přísnější než brazilský sell-side. [Fakt/Odhad]

**Horizont:** ~2 roky (do 12/2028). Do té doby budou dvě sady ročních výsledků (FY27, FY28), první dvě roční kontroly Rule of 50 a podle SG a GS začne snižování Selic ve 2H27. Bull potřebuje ROE ~21,5 % už v 2028, takže dřív se teze nepotvrdí. [Názor]

## Krok 9 – valuace

**Trading multiples (peers):**

| Firma | P/B | P/E | ROE | Profil | Zdroj |
|---|---|---|---|---|---|
| **INTR** | **0,92×** (P/TBV 1,14×) | 6,0× 2026E, ~4,9× 2027E | 15,8 % | úvěry +25 %, efficiency 42 % | Python, [iocharts](https://iocharts.io/pt/acoes/INTR) |
| NU | ~4,3× (P/TBV ~4,6×) | ~11,4× 2027E (13,41 USD) | 32 % | úvěry +33 % FXN, efficiency 19 % | NU deep-dive-v2, `state/prices.json` |
| Itaú Unibanco | 1,9× | 9,2× | 23,6 % | NPL 90+ 2,0 %, úvěry +10 % | NU deep-dive-v1 ([Investidor10](https://investidor10.com.br/noticias/itau-itub4-supera-r-12-bi-em-lucro-no-3t26-veja-os-destaques-do-balanco-123668/)) |
| StoneCo | – | ~3× forward (po volbách) | – | platby + úvěry | [TIKR](https://www.tikr.com/blog/stoneco-sinks-29-inter-co-down-36-pagseguro-down-25-on-lulas-unexpected-election-win) |
| SoFi | P/TBV 1,91× | 18,1× fwd | ROTCE 9,9 % | US digitální banka | NU deep-dive-v1 (17. 11.) |

[Fakt, data k různým dnům] **Čtení:** Na jednotku ROE stojí INTR 0,058× knihy, NU 0,133×, tedy INTR je relativně za méně než polovinu. Je to ale konzistentní s tím, že ROE INTR je pod nákladem kapitálu a ROE NU dvojnásobně nad ním. Proti Itaú (1,9× při ROE 23,6 %) by INTR při ROE 20 % „férově“ stála ~1,4×. [Odhad/Názor, Python]

**Reverse Gordon a residual income (místo reverse DCF):**
- P/B 0,92× implikuje trvalé ROE **14,7–16,8 %** při ke 15–17,35 % a **18,3–19,3 %** při ke 19–20 % (g 11 %). [Odhad, Python]
- Residual income (ROE ze 16 % lineárně na ROE_T za 10 let, kniha +17 % → +8 %, terminál 6 %): cena implikuje ROE_T **16,6 % při ke 17,35 %** a 18,8 % při 19 %. ROE_T 20 % dává 5,53 USD (+36 %), 24 % 7,26 USD (+78 %), 28 % (plán) 8,99 USD (+121 %). [Odhad, Python]
- Justified P/B (ke 17,35 %, g 11 %, parametry Genialu): ROE 16 % → 0,79× (3,49 USD), 18 % → 1,10× (4,89 USD), 20 % → 1,42× (6,28 USD), 25 % → 2,20× (9,77 USD). [Odhad, Python]
- **Závěr:** Trh věří, že ROE zůstane kolem dnešních ~16–17 %, nebo počítá s ke ~19–20 %. Plán managementu (28 %) v ceně není ani z třetiny. [Názor]

**P/E × ROE křížová kontrola:** P/E 6,0× 2026E při ROE ~16 % = P/B ~0,95×. V base 2029 (ROE 20 %) odpovídá exit 1,1× forward P/E ~5,1×, což je pořád pod Itaú (9,2×) a na úrovni malých brazilských bank. Base tedy nepočítá s prémiovým oceněním. [Odhad, Python]

**Transakční srovnání:** výkup Inter Seguros ocenil 100 % pojišťovny na ~1,03 mld. BRL (~10 % dnešního market capu Inter&Co). Násobek zisku nedohledán. [Fakt/Odhad; nedohledáno]

**Tři scénáře (cíl k 12/2028 = BVPS 12/2028 × exit P/B ÷ USD/BRL 12/2028 + dividendy 2027–28; ROE na průměrný kapitál, ředění 0,5 % ročně):**

| Scénář | P | ROE 2027 / 28 / 29 | Zisk 2027 / 28 (mld. BRL) | BVPS 12/2028 (BRL) | Exit P/B (fwd P/E) | USD/BRL | Cíl 12/2028 | Výnos 2 roky / p. a. |
|---|---|---|---|---|---|---|---|---|
| Bear | 30 % | 13,5 / 12,5 / 12,5 % | 1,64 / 1,70 | 32,2 | 0,55× (4,1×) | 6,40 | **2,95 USD** | −28 % / −14,9 % |
| Base | 50 % | 17,0 / 18,5 / 20,0 % | 2,10 / 2,66 | 34,8 | 1,10× (5,1×) | 5,80 | **6,89 USD** | +69 % / +30,1 % |
| Bull | 20 % | 18,5 / 21,5 / 24,5 % | 2,30 / 3,15 | 35,8 | 1,60× (6,0×) | 5,25 | **11,31 USD** | +178 % / +66,7 % |
| **Vážený** | | | | | | | **6,59 USD** | **+62 % / +27,3 %** |

[Odhad, Python]

- **Bear:** Selic 13,75 % celý 2027 (JPM, MS), fiskální stres, BRL 6,4. Soukromý payroll a karty vytlačí cost of risk nad 7 %, ROE spadne na 12–13 % a Rule of 50 se tiše opustí. Trh ocení Inter jako malou brazilskou banku za 0,55× knihy (podobně jako na dně 2022, odhad). Proti propadu pod tuto úroveň: přebytečný kapitál a zajištěná kniha. [Odhad/Názor]
- **Base:** úvěry +20–25 %, cost of risk ~6 %, efficiency k ~38 %, Selic dolů od 2H27 (SG 12,75 % koncem 2027). ROE 2029 20 %, tedy o 8 p. b. pod plánem. Zisk 2027 2,10 mld. BRL zhruba odpovídá konsenzu (~2,03 mld. implikovaných fwd P/E 4,9× při 4,00 USD). Exit 1,1× je pod justified P/B při ROE 20 % (1,42×). BRL mírně slabší (5,80). [Odhad]
- **Bull:** Rule of 50 se zhruba plní (ROE 2029 ~25 %, pořád pod pásmem 26–30 %), Selic 12–12,5 % v 2027, USD/BRL 5,25 (GS, SG a MS se na tom shodují), re-rating k 1,6× (v 1H26 se akcie u maxima obchodovala za ~2× knihy při ROE ~15 %, odhad). [Odhad, `themes.md` #em-fx]

**Srovnání s požadovaným výnosem:** vážených **~27 % p. a.** vs. požadovaných **16–20 %**. Hranice Buy (+50 % váženě za 2 roky) = **4,39 USD**, dnešních 4,07 USD je 7 % pod ní. Cena pro laťku 16 / 18 / 20 %: **4,90 / 4,73 / 4,58 USD**. [Odhad, Python]

**Citlivost:** [Odhad, Python]
- Pravděpodobnosti 40/45/15 → 5,98 USD, 21,2 % p. a. · 35/50/15 → 6,17 USD, 23,2 % · 25/50/25 → 7,01 USD, 31,2 %.
- Exit P/B −0,2× ve všech scénářích → 5,42 USD, 15,4 % p. a. (pod laťkou). BRL o 0,5 slabší → 6,07 USD, 22,1 %. ROE −2 p. b. → 6,34 USD, 24,8 %.
- Všechno najednou → 4,80 USD, **8,6 % p. a.** Výsledek tedy nejvíc závisí na násobku a měně, ne na zisku. To je hlavní důvod, proč je conviction nízká až střední, i když vážený výnos vychází vysoko.

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře).** V `research/log/` (11–12/2026) ani v `house-views.md` není jmenovitá zpráva o INTR, jen tematické zmínky přes #latam a #em-fx. Přímé zmínky jsou z webu a z dossieru:

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 23. 12. 2026 | Weiss Ratings | hold (c) → hold (c−) ⬇️ | kvantitativní rating, bez komentáře [Fakt; web: [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/)] |
| 25. 11. 2026 | UBS | Buy, **10,00 → 6,60 USD** ⬇️ | (cíl po volbách a 3Q26) [Fakt; tamtéž] |
| 17. 11. 2026 | JPMorgan | Overweight, **11,00 → 7,50 USD** ⬇️ | [Fakt; tamtéž] |
| 16. 11. 2026 | Goldman Sachs | Buy, **9,00 → 8,00 USD** ⬇️ | [Fakt; tamtéž] |
| 13. 11. 2026 | Genial | Buy, **36 BRL** za BDR (~6,4 USD) | 3Q26 v souladu s konsenzem, pod jejich odhadem (zisk −8 %, ROE 15,8 vs. 17,2 %). Úvěr se stabilizuje, test přijde ve 4Q26. ROE 2027E 18,1 %, P/E 4,0× 2027E, ke 17,35 %, g 11 %. Klíčové téma 2027 je CET1 → 11 % [Fakt/Názor autora; web: [Genial](https://analisa.genialinvestimentos.com.br/acoes/INBR34/Inter-INBR34--Resultado-3T26-Lucro-Recorde-ROE-Menor-e-Primeiros-Sinais-de-Alivio-no-Credito/)] |
| 13. 11. 2026 | BB Investimentos | Neutral, **41 BRL** (2027, ~7,3 USD) | Zisk i ROE zpomalují. Chtějí silnější důkaz zrychlení ziskovosti. ROE daleko od ~20 % i od cíle 30 %. Levnější cena (−50 % od jejich downgradu) sama nestačí [Názor autora; web: [BB Investimentos](https://investalk.bb.com.br/noticias/mercado/INBR3T26)] |
| 9. 11. 2026 | Zacks | Strong Sell → Hold ⬆️ | [Fakt; web: [MarketBeat](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/)] |
| 20. 10. 2026 | UBS | Buy potvrzeno (před volbami) | [dossier, [Fintel](https://fintel.io/s/us/intr)] |
| 10. 6. 2026 | BTG | Buy, 9,86 USD | Po propadu o 30 % levná [Fakt; web: [investidor10](https://investidor10.com.br/noticias/ativo/inter-co-inc-class-a-common-shares-inbr34/)] |
| 18. 5. 2026 | Citi (Schroden) | Buy → Neutral ⬇️, **12 → 6,50 USD** | zhoršení kvality aktiv, růst nákladů [Fakt; web: [StreetInsider](https://www.streetinsider.com/rating_history.php?q=intr)] |

Konsenzus: Moderate Buy, průměr **7,15 USD** (MarketBeat, 23. 12.; před volbami 9,16 USD podle StockAnalysis). Všechny velké US domy snížily cíle o 11–40 %, ratingy ale nezměnily. [Fakt]

**2. Sektor a témata (`themes`: latam, em-fx, fintech):**
- **Selic:** Copom 9. 12. jednomyslně 13,75 %, bez signálu ke snižování, inflační projekce 2Q28 zvýšena na 3,6 %. Focus: IPCA 2027 5,3 % [Fakt, [Suno](https://www.suno.com.br/noticias/copom-mantem-selic-dezembro-2026/)]. SG 13,75 → 12,75 % až ve 2H27 (log 2026-12 · SG 18.–20. 12.), GS 12,5 % koncem 2027 (log 2026-11 · GS 13. 11.), JPM 13,75 % až do 6/2028 (themes.md 9. 12. · JPM GEO), MS 13,75 % celý 2027 (log 2026-11 · MS 23. 11.). Gavekal vidí prostor ke snižování díky silnějšímu BRL (log 2026-12 · Gavekal 1. 12.). [Fakt]
- **Fiskál a riziková prémie:** GS: deficit nad 8 % HDP, dluh ~84 %, CDS ~140 bp po jmenování Trabuca, USD/BRL 5,45 jen s dalším balíčkem (log 2026-12 · GS 9. 12., Top of Mind). GS 16. 12.: brazilské sazby po povolebním resetu znovu atraktivní (5Y IRS −107 bp za měsíc), podmínkou je fiskální jasno (log 2026-12 · GS 16. 12.). [Fakt]
- **BRL:** GS, SG a MS se shodují na USD/BRL ~5,25 za 12 M (SG pod 5,20). MS Tang počítá s výnosem BRL/USD ~+17 % na 12 M (log 2026-12 · MS 18.–19. 12.). JPM drží long USD i v 2027 a EM FX UW (themes.md 5. 12. · JPM 2. 12.). [Fakt]
- **Alokace:** JPM Brazílie OW → N, GS MW (preferuje Mexiko), MS UW. Brazilské akciové fondy měly 4 týdny po sobě odtoky, EM fondy jsou v Brazílii nejvíc nadvážené. Sazbově citlivé tituly −4,3 % za týden do 11. 12. (log 2026-12 · JPM 2. 12., GS 4. a 11. 12.). [Fakt]
- **Fintech:** MS (4. 12.): platby a neobanky konvergují k super-appkám, vítězové monetizují úvěry, účty a software. To je model Interu (log 2026-12 · MS 4. 12., Beyond Payments). [Názor autora]

**3. Konsenzus vs. rozpory:**
- **Shoda:** sell-side drží většinou Buy (GS, JPM, UBS, Genial, BTG), cíle 6,4–8,0 USD. Shodují se, že 3Q26 nebyl špatný, ale ROE zaostává. [Fakt]
- **Rozpor 1 (rating vs. cíl):** BB Investimentos má Neutral s cílem 41 BRL (~7,3 USD), Genial Buy s cílem 36 BRL (~6,4 USD). Neutral tak má vyšší cíl než Buy. Liší se tedy hlavně v tom, jak moc věří zrychlení ROE, ne v ocenění. [Fakt/Názor]
- **Rozpor 2 (Selic):** Gavekal a SG (snižování od 2H27) proti JPM a MS (13,75 % do 2027/28). Pro INTR je to páka mezi base a bear: cost of funding je 70 % CDI, takže každý 1 p. b. Selic dolů pomůže marži i dlužníkům. [Fakt/Názor]
- **Rozpor 3 (BRL):** GS, SG a MS 5,25 vs. JPM silný USD. Moje base 5,80 je opatrnější než všechny tři domy. [Názor]
- **Co z toho plyne:** Můj vážený cíl 6,59 USD je pod konsenzem (7,15) a base 6,89 USD leží uprostřed cílů domů (6,4–8,0). Scénáře tedy nejsou agresivnější než sell-side, jsou proti trhu akcií. Rozpor BB vs. Genial potvrzuje, že klíčová proměnná je ROE 2027, proto ji dávám jako hlavní bod Potvrdí/Vyvrátí. **Nový argument proti:** všechny US domy po volbách škrtaly cíle o 11–40 % a nikdo ještě neotočil směr. [Názor]

**4. Z grafů:** SG TA (7. 12.): USD/BRL po vrcholu ~6,00 kolísá kolem 5,70, rezistence 5,79 / 5,80 (log 2026-12 · SG 7. 12.). MS Cross-Asset (1. 12.): Bovespa fwd P/E 8,4×, reálný 10Y výnos 8,75 % (log 2026-12 · MS 1. 12.). [Fakt]

## Krok 10 – base rate check

- **Brazilské banky po politickém/makro šoku:** V krizi 2015–16 spadly brazilské banky hluboko pod knihu (malé až k ~0,5×) a po změně vlády a zahájení snižování Selic (od 10/2016) se přecenily výrazně nahoru. [Názor, přesná čísla nedohledána] Sám Inter po nástupu Luly 2022 a vysokém Selic prošel dnem a podle managementu se akcie za tři roky do 5/2026 zvedla 2,7×, s tím, jak ROE rostlo z ~0 na 15 %. [Fakt, [Investor Day summary](https://web.quartr.com/m/sources/s47257414895)] Base rate pro „přežije cyklus se ziskem a přecení se, až začne snižování Selic“ je u bank se silným fundingem vysoká. [Názor]
- **Value trap:** Brazilské banky a fintechy s ROE pod nákladem kapitálu (malé banky, StoneCo, PagSeguro) se obchodují dlouhodobě pod knihou nebo na 3–5× zisku a přecenění nepřijde, dokud ROE nepřekročí ~18–20 %. [Názor, [TIKR](https://www.tikr.com/blog/stoneco-sinks-29-inter-co-down-36-pagseguro-down-25-on-lulas-unexpected-election-win)] Tohle je pro INTR hlavní base rate proti.
- **Plnění cílů managementem:** 60-30-30 (leden 2023): klienty a efficiency plní, ROE 30 % ne. Plán se posunul na ROE 28 % v 2029 (o pár let později a o 2 p. b. níž) a Rule of 50 už ve 3Q26 zaostává (41,5 % vs. ~50 %). [Fakt, [60-30-30](https://web.quartr.com/m/sources/s79135683574552100818542), [ROE 28 %](https://web.quartr.com/m/sources/s75343745767847536932038)] [Názor] Base rate „rostoucí firma posune ilustrativní cíl“ je vysoká, proto v base dávám jen 20 %.
- **Úspěšnost:** z precedentů vychází, že výnos INTR závisí na tom, jestli ROE přeleze ~18–20 % do konce 2027. Pokud ano, přecenění bývá rychlé (Inter 2023–24). Pokud ne, akcie může zůstat pod knihou roky. Proto 30 % pro bear. [Názor]

## Krok 11 – rizika a nejsilnější protiargument

1. **ROE se nezvedne (nejvyšší):** 3Q26 ukázal stagnaci (+1 % q/q), RA NIM klesla, Rule of 50 41,5 %. Pokud ROE v 2027 nepřekročí ~17 %, base padá a trh bude mít pravdu. [Fakt/Názor]
2. **Selic a fiskál:** Copom bez signálu ke snižování, Focus IPCA 2027 5,3 %. JPM a MS čekají 13,75 % do 2027/28. Drahý funding (cenné papíry +45 % r/r) a tlak na dlužníky. [Fakt, [Suno](https://www.suno.com.br/noticias/copom-mantem-selic-dezembro-2026/), `themes.md` #latam]
3. **Úvěrová kvalita:** NPL 90+ roste šest kvartálů po sobě (4,4 → 5,3 %). Soukromý payroll má NPL problém při změně zaměstnavatele, karty jsou „blízko vrcholu“ (management). Případné zrychlení karet v 2027 je riziko. [Fakt, [Quartr s. 7](https://web.quartr.com/m/sources/s56414094319)]
4. **BRL:** zisk v BRL, akcie v USD, Tomáš v CZK. Oslabení BRL o 10 % ubere ~9 % hodnoty v USD. [Odhad]
5. **Governance:** 78 % hlasů rodiny Menin, úvěry firmám kontrolního akcionáře (~2,7 % VK), žádný buyback pod knihou. [Fakt, krok 7]
6. **Regulace a daně:** stropy úroků (INSS payroll a revolving už platí, u soukromého payrollu „na obzoru“), možná změna zdanění JCP (efektivní daň 13 %). [Fakt, [CFO](https://web.quartr.com/m/sources/s64652862354735215002511); Názor]
7. **Kapitál:** Genial čeká CET1 11 % koncem 2027. Pokud se růst nezpomalí, kapitál dotahují dluhem (Tier I/II), u horšího scénáře hrozí emise akcií pod knihou. [Fakt/Názor]
8. **Konkurence:** Nu (levnější distribuce, efficiency 16 % v Brazílii), Mercado Pago, velké banky v hypotékách. [Fakt, NU deep-dive-v2]

**Nejsilnější protiargument:** Inter je už roky „příběh o budoucím ROE“. Plán 60-30-30 sliboval 30 %, firma je na 16 % a cíl se posunul na 28 % v 2029, přičemž nový plán zaostává už v prvním plném kvartálu. Mezní ROE ~19 % je jen o 2 p. b. nad nákladem kapitálu v BRL. I když se kniha obmění, ROE skončí kolem 18–19 %, a to podle Gordona odpovídá jen ~1,1–1,3× knihy. V USD se z toho při slabším BRL stane jednociferný výnos. K tomu Tomáš už nese Brazílii přes NU (6,1 %), takže INTR přidává stejné riziko s horší kvalitou. [Názor/Odhad, Python]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká až střední.** Rozptyl scénářů −28 % až +178 % je velmi široký. Edge (trh oceňuje stagnaci ROE) je reálný, ale mírný, a výsledek nejvíc závisí na násobku a BRL, které nekontroluju. [Názor]
- **Tomáš:** rámec **0,5–1,5 %**. Dnes **0,4 %** (`tools/portfolio.py`, 24. 12.), P&L −28 % v USD. Pozice je **pod rámcem** a v dnešní velikosti nemá vliv: base přidá +0,28 p. b., bear ubere −0,11 p. b. → ⚡ **ke zvážení navýšit na ~1 %** (base +0,69 p. b., bear −0,28 p. b.), strop 1,5 %. Postup: polovinu pod 4,39 USD (dnes splněno), druhou po Q4 25. 2. 2027, pokud ROE ≥ 16,5 % a cost of risk ≤ 6,0 %. **Překryv s NU:** obě jsou sázka na Brazílii a BRL, korelace v šocích je vysoká (26. 10.: NU −17 %, INTR −35 %). Brazilský blok NU 6,1 % + INTR 1–1,5 % = 7,1–7,6 % portfolia, strop držet ~8 %. Fintech jako celek by se zvedl z 20 % na ~21 %. Pokud Tomáš nechce fintech blok zvětšovat, dává smysl financovat navýšení INTR z SOFI (13,9 %), ne z NU. NU je kvalitnější brazilská expozice, INTR je levnější opce na zlepšení ROE. Alternativa: pokud nechce INTR dorovnat, 0,4 % nemá smysl držet kvůli diverzifikaci. Prodej by ale dnes realizoval ztrátu blízko dna, ve chvíli, kdy vážený výnos vychází nad laťkou. Proto prodej nedoporučuji. [Názor, Python]
- **Michal (konzervativní, 62 % ETF):** INTR nedrží, rámec **0 %**. Brazilské riziko už nese přes NU (3,8 %). INTR přidává kontrolního akcionáře, nižší ROE a vyšší beta k BRL. [Názor]
- **Hranice pro rozhodování:** pod 4,39 USD přikupovat (Buy). 4,39–4,90 držet a přikupovat jen po splnění podmínek z Q4. Nad 4,90 USD (laťka 16 %) držet bez přikupování. Nad ~6,6 USD (vážený cíl) zvážit redukci zpět k ~0,5 %. [Názor, Python]
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Na co se dívat |
|---|---|---|
| 27. 1. 2027 | [Copom](https://investnews.com.br/economia/calendario-do-copom-2027-selic-juros/) | tón ke snižování, Selic 13,75 % |
| průběžně | měsíční data BCB o úvěrech a delikvenci, IPCA, USD/BRL, fiskální balíčky Trabuca | delikvence karet a payrollu, BRL < 5,6 |
| únor 2027 | návrh dividendy (loni s Q4, ex 20. 2.) | ≥ 0,11 USD, případně buyback |
| **25. 2. 2027** | [Výsledky Q4 2026](https://web.quartr.com/m/events/775726) (dossier dřív uváděl 8. 2., Quartr má 25. 2.) | ROE, cost of risk, NPL 90+ a 15–90, Rule of 50 za FY26, NIM, efficiency, CET1, komentář k 2027 |
| 17. 3. 2027 | Copom | první snížení? |
| ~4/2027 | 20-F 2026 | spřízněné strany, insideři, kapitál |
| ~5/2027 | Q1 2027 (sezónně slabší úvěrová kvalita), případně Owners' Day (2026: 11. 5., datum 2027 nepotvrzeno) | ROE ≥ 17 %, aktualizace Rule of 50 |
| 2H27 | Selic a BRL (SG 12,75 %, GS 12,5 % koncem 2027) | začátek snižování |

**Potvrdí:**
- Q4 2026 (25. 2.): ROE ≥ 16,5 %, cost of risk ≤ 6,0 %, NPL 90+ (rozšířené) ≤ 5,3 % a NPL 15–90 ≤ 4,3 %, úvěry ≥ +20 % r/r, efficiency ≤ 41,5 %.
- ROE ≥ 17,5 % v 1H27 a ≥ 18 % za FY27 (base 17 %, Genial 18,1 %).
- Rule of 50 za FY26 ≥ 45 % a potvrzený cíl ROE 2029 26–30 %.
- Začátek snižování Selic do 6/2027, USD/BRL ≤ 5,6.
- Dividenda ≥ 0,11 USD nebo buyback, CET1 ≥ 11,5 % bez emise akcií.

**Vyvrátí:**
- ROE < 15 % ve dvou kvartálech po sobě nebo ROE FY27 < 16 %.
- Cost of risk > 6,5 % nebo NPL 90+ > 5,8 %.
- Růst úvěrů < 18 % (ztráta motoru) nebo snížení / opuštění cíle Rule of 50.
- USD/BRL trvale > 6,2, Selic nahoru.
- Emise akcií pod knihou, nové významné transakce se spřízněnými stranami.
- Definitivní rozbití teze: ROE FY27 < 15 % zároveň s cost of risk > 6,5 % (pak platí bear a pozici zrušit).

**KPI pro Tracker:** ROE, Rule of 50 (růst čistých výnosů + ROE), NIM 2.0 a RA NIM, cost of risk (i bez payrollu), NPL 90+ a 15–90, tvorba NPL a Stage 3, cost of funding (% CDI), efficiency, CET1 a přebytečný kapitál v holdingu, růst úvěrů (payroll, hypotéky, karty), aktivní klienti a ARPAC, Selic, USD/BRL.

**Co by signál zvrátilo:** 🟡 Sledovat (bez přikupování): cena nad 4,90 USD bez nových dat, nebo smíšený Q4 (ROE 15–16,5 %, cost of risk 6,0–6,5 %). 🟢 Teze posílena: Q4 a Q1 splní body Potvrdí. Pak posunu pravděpodobnosti na 25/50/25 (vážený cíl 7,01 USD, ~31 % p. a.). 🔴 Teze oslabena: kterýkoli bod Vyvrátí. Pozici bych pak nechal dojít (neprodával bych pod 0,6× knihy), ale nepřikupoval. [Názor, Python]

## Krok 14 – zdroje

- **Quartr – firma a události:** [firma](https://web.quartr.com/m/companies/14505) · [Q3 2026 event](https://web.quartr.com/m/events/713120) · [Q3 2026 earnings release](https://web.quartr.com/m/documents/3872872) (s. [3](https://web.quartr.com/m/sources/s45398321625), [5](https://web.quartr.com/m/sources/s57622543684), [6](https://web.quartr.com/m/sources/s62892119029), [7](https://web.quartr.com/m/sources/s56414094319), [8](https://web.quartr.com/m/sources/s85472637037), [9](https://web.quartr.com/m/sources/s84091013423), [12](https://web.quartr.com/m/sources/s74992279548), [13](https://web.quartr.com/m/sources/s76403455652), [14](https://web.quartr.com/m/sources/s68005325960), [15](https://web.quartr.com/m/sources/s54417593418), [dopis CEO](https://web.quartr.com/m/sources/s62903653334)) · [Q3 slides](https://web.quartr.com/m/documents/4265753) · [Q2 2026 slides – Rule of 50](https://web.quartr.com/m/sources/s69303938839) · [Investor Day 11. 5. 2026](https://web.quartr.com/m/events/545989) ([slides](https://web.quartr.com/m/documents/3309953), [slide 49](https://web.quartr.com/m/sources/s78002661631), [slide 51](https://web.quartr.com/m/sources/s46915883706)) · [20-F 2025](https://web.quartr.com/m/documents/3273983) (s. [107](https://web.quartr.com/m/sources/s65463241953), [108](https://web.quartr.com/m/sources/s54702503366), [109](https://web.quartr.com/m/sources/s45271691502), [140](https://web.quartr.com/m/sources/s74830037737)) · [FY2024](https://web.quartr.com/m/documents/1914704) · [Q4 2026 (25. 2. 2027)](https://web.quartr.com/m/events/775726)
- **Quartr – transcript Q3 2026:** citace s odkazy v krocích 2–6 a 11 (CEO o růstu 20–25 %, CFO o guidance, NIM, cost of risk, kapitálu, CET1, operační páce, COO o kartách a payrollu, otázka Schrodena).
- **Quartr – transcript Investor Day:** [Rule of 50](https://web.quartr.com/m/sources/s83889561144257546745149), [ROE 28 % 2029](https://web.quartr.com/m/sources/s75343745767847536932038), [páka](https://web.quartr.com/m/sources/s75847042663659127108792), [mezní ROE 19 %](https://web.quartr.com/m/sources/s73793300185894819815793), [FIDC](https://web.quartr.com/m/sources/s77504975478145710605359), [blízký horizont +2–3 p. b.](https://web.quartr.com/m/sources/s88909429410281416182482), [60-30-30](https://web.quartr.com/m/sources/s79135683574552100818542), [cost-to-income 35 %](https://web.quartr.com/m/sources/s90599646682085407508626), [kapitál – otázka](https://web.quartr.com/m/sources/s66126222507980816890767), [stropy](https://web.quartr.com/m/sources/s64652862354735215002511), [payroll](https://web.quartr.com/m/sources/s49171872559625078390408), [payroll ROE 30 %+](https://web.quartr.com/m/sources/s90447916776924376863828), [hypotéky](https://web.quartr.com/m/sources/s78848343699980699304929), [US](https://web.quartr.com/m/sources/s229570945910966314358)
- **Research log a repo:** log 2026-11 (GS 13. 11., SG 16. 11., MS 20. a 23. 11., Gavekal 27. 11.) · log 2026-12 (JPM 2. 12., MS 1., 4. a 18.–19. 12., GS 4., 9., 11. a 16. 12., SG 7. a 18.–20. 12., Gavekal 1. a 14. 12., Hawkeye 11. 12.) · `research/themes.md` (#latam, #em-fx, #fintech) · `research/house-views.md` (bez zmínky INTR) · `companies/INTR/dossier.md` · `companies/NU/deep-dive-v1.md`, `deep-dive-v2.md` · `state/prices.json` · `tools/portfolio.py` (24. 12.)
- **Web:** [MarketBeat 23. 12.](https://www.marketbeat.com/instant-alerts/analyst-inter-co-inc-nasdaq-intr-downgraded-by-weiss-ratings-to-hold-c-2026-12-23/) · [Genial 13. 11.](https://analisa.genialinvestimentos.com.br/acoes/INBR34/Inter-INBR34--Resultado-3T26-Lucro-Recorde-ROE-Menor-e-Primeiros-Sinais-de-Alivio-no-Credito/) · [BB Investimentos 13. 11.](https://investalk.bb.com.br/noticias/mercado/INBR3T26) · [iocharts 18. 12.](https://iocharts.io/pt/acoes/INTR) · [StockAnalysis – historie](https://stockanalysis.com/stocks/intr/history/) · [StockAnalysis – dividendy](https://stockanalysis.com/stocks/intr/dividend/) · [StreetInsider](https://www.streetinsider.com/rating_history.php?q=intr) · [investidor10 – zprávy](https://investidor10.com.br/noticias/ativo/inter-co-inc-class-a-common-shares-inbr34/) · [Canal Rural 23. 12. (USD/BRL, CDI)](https://www.canalrural.com.br/economia/ibovespa-fecha-em-alta-de-063-e-dolar-comercial-recua-a-r-56476/) · [Suno – Copom 9. 12.](https://www.suno.com.br/noticias/copom-mantem-selic-dezembro-2026/) · [InvestNews – Copom 2027](https://investnews.com.br/economia/calendario-do-copom-2027-selic-juros/) · [TIKR – volby](https://www.tikr.com/blog/stoneco-sinks-29-inter-co-down-36-pagseguro-down-25-on-lulas-unexpected-election-win) · [SEC 6-K 3. 12.](https://www.sec.gov/Archives/edgar/data/1864163/000186416326000095/a20261203-6xkissuanceofs.htm) · [Fintel](https://fintel.io/s/us/intr) · [Gotrade](https://www.heygotrade.com/en/us-stock/intr/)
- **Výpočty:** `companies/INTR/valuation-v1.py`
- **Nedohledáno / nejisté:** RSI 14 a aktuální průměrný objem. Statistiky StockAnalysis se nepodařilo načíst (stránka statistics zablokovaná, ostatní cache jsou z října a listopadu). Insider transakce 2026. Zisk Inter Seguros (násobek výkupu). Samostatná čísla za US byznys. Splatnosti vydaných cenných papírů. Nezávislé recenze produktu. Datum Owners' Day 2027. Přesná čísla k base rate 2015–16. Close 24. 12. je z eoddata přes `state/prices.json`, nezávisle neověřen. Exit P/B a USD/BRL ve scénářích jsou moje odhady a výsledek na ně reaguje nejcitlivěji.

## Krok 15 – uložení

- `companies/INTR/deep-dive-v1.md` (tento soubor), `companies/INTR/valuation-v1.py`.
- Dossier aktualizován (teze, scénáře, signál a historie, KPI, katalyzátory, Potvrdí/Vyvrátí, Deník změn, odkaz na v1).
- Claude Doc, `deep_dive_queue`, `last_deep_dive` v `universe.yaml`, `state.json` a `calendar.md` řeší hlavní běh.

[Analýza uložena: companies/INTR/deep-dive-v1.md]
