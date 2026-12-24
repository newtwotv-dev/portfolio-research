# Deep dive: Micron Technology (MU) – v1 – 24. 12. 2026

_Claude Doc: https://claude.ai/artifact/YFXxA1xL4EuP4iUhYcPqf7_

## Verdikt

- **Signál:** 🟢 **Teze posílena: držet** (beze změny od 18. 12., deep dive ho potvrzuje). K tomu podmíněný ⚡ **ke zvážení přikoupit u Tomáše k ~4,5 %**, ale jen **pod ~730 USD** (hranice Buy, viz krok 9) nebo po splnění bodů „Potvrdí“ za FQ2 (17. 3. 2027) při ceně do ~850 USD. Nad ~875 USD už vážený výnos nedosahuje požadovaných 12 % p. a., takže tam nepřikupovat. Nad ~1 050–1 100 USD (base a vážený cíl) ke zvážení redukovat zpět k ~3 %. U Michala držet, nepřikupovat. [Názor]
- **Teze v jedné větě:** Trh za 771 USD (P/E 4,3× na konsenzus FY27) správně čeká konec cyklu, ale cenu skládá jen z normalizovaného zisku (~10× můj base normalizovaný EPS 72 USD po odečtení hotovosti). Málo počítá s tím, že do konce 2028 firma ze zasmluvněných objemů (80 % FY27, ~50 % FY28) vygeneruje ještě ~250 USD hotovosti na akcii a že cenové podlahy SCA, trade ratio HBM a struktura tří hráčů drží normalizovanou marži nad historií (38 % čistá vs. 19 % v průměru FY15–25). Edge je reálný, ale úzký: výsledek visí na násobku v 12/2028 a na normalizované marži. [Názor/Odhad, Python]
- **Scénáře (horizont ~2 roky, cíl k 12/2028 = ex-cash P/E × normalizovaný EPS + čistá hotovost na akcii po odečtení vratných záloh):** bear **550 USD** (−29 %, 30 %) · base **1 066 USD** (+38 %, 45 %) · bull **1 809 USD** (+135 %, 25 %). **Vážený cíl 1 097 USD = +42 % za 2 roky, ~19,3 % p. a.** [Odhad, Python]
- **Požadovaný výnos 12–15 % p. a.** Vážený výnos je nad pásmem, hranici Buy (+50 % váženě) ale nesplňuje: ta vychází při ceně **≤ ~731 USD**. Laťku 12 / 13,5 / 15 % p. a. splňuje cena pod **874 / 852 / 829 USD**. S opatrnějšími násobky (8/9/10× místo 10/11/12×) vážený výnos klesne na **~10,9 % p. a.**, tedy pod laťku. [Odhad, Python]
- **Vrchol cyklu:** marže už je na vrcholu (87 % tři kvartály po sobě a „podobné úrovně“ do konce FY27). Vrchol tržeb a EPS čekám v CY2027 až na začátku FY28 (konsenzus FY28 EPS 204 > FY27 180). Ceny začnou klesat nejspíš ve 2H CY2028, až naběhnou ID1, Tongluo, Japonsko a konkurenční faby (Omdia: komoditní DRAM −12 % v 2028 a −30 % v 2029). Akcie podle historie vrcholí dřív než EPS a za sebou má −39 % od maxima. [Fakt/Názor]
- **Velikost pozice:** Tomáš **3,5 %**, rámec **3–5 %** (conviction střední), tedy ve spodní polovině. Michal **3,5 %**, rámec **2–3,5 %** (konzervativní portfolio, beta MU 2,46), tedy na horní hraně. Bear ubere při dnešní váze ~1,0 p. b. portfolia, bull přidá ~4,7 p. b. [Názor, `tools/portfolio.py` k 23. 12., Python]
- **Co rozhodne:** podpis nebo veto balíku exportních kontrol (do ~3. 1. 2027), valná hromada 14. 1., výsledky Samsungu a SK hynix (konec ledna), **FQ2 FY27 17. 3. 2027** (marže ≥ 86,5 %, guidance FQ3 ≥ ~72 mld., podíl zasmluvněného FY28 ≥ 60 %) a jednání o cenách HBM na 2028 ve 2H CY2027.

_Verze v1, předchozí verze neexistuje. Cena pro výpočty **771,03 USD** (close 23. 12. 2026, StockAnalysis, `state/prices.json`). Váhy a P&L z `tools/portfolio.py` k 23. 12. (kurzy ČNB 23. 12.). Fiskální rok Micronu končí koncem srpna nebo začátkem září: FQ1 FY27 = září–listopad 2026, FQ2 FY27 = prosinec 2026 – únor 2027, FY28 = září 2027 – srpen 2028. Výpočty v Pythonu (logika v kroku 9). Analýza po FQ1 FY27 (17. 12.), po zahájení buybacku (9. 12.) a před podpisem či vetem balíku exportních kontrol._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Semiconductors (GICS). Paměti: DRAM vč. HBM a LPDDR (73 % tržeb FQ1) a NAND, hlavně datacentrová SSD (26 %) [Fakt] | [Quartr FQ1](https://web.quartr.com/m/events/832670), [Quartr](https://web.quartr.com/m/sources/s81333463890359701947029) |
| HQ, listing, ticker | Boise, Idaho, USA. Nasdaq **MU**, S&P 500, ISIN US5951121038 [Fakt] | [Quartr](https://web.quartr.com/m/companies/5199), `universe.yaml` |
| Cena, 52W low–high | **771,03 USD** (close 23. 12.). 52W **192,59–1 255,00 USD**, od maxima **−38,6 %**. Close 18. 12. po výsledcích 806,37 (−6,2 %) [Fakt, výpočet] | `state/prices.json`, [StockAnalysis](https://stockanalysis.com/stocks/mu/), [StockAnalysis stats](https://stockanalysis.com/stocks/mu/statistics/) |
| Market cap / EV | **871,8 mld. USD** na 1,1307 mld. akcií (titulní strana 10-Q). Po buybacku 25 mil. akcií od 9. 12. ~1,11 mld. akcií a ~856 mld. USD. EV ~**761 mld.** (čistá hotovost ~95 mld. po buybacku), ~**801 mld.**, když vratné zálohy zákazníků (~40 mld.) počítám jako dluh [Fakt/Odhad, Python] | [Quartr 10-Q](https://web.quartr.com/m/documents/4210925), [Quartr](https://web.quartr.com/m/sources/s80029853261679242204597) |
| Free float / insideři | Free float ~1,13 mld. akcií (prakticky 100 %), insideři **0,21 %**, instituce **78,9 %**. Kontrolní akcionář není [Fakt] | [StockAnalysis](https://stockanalysis.com/stocks/mu/statistics/) (k 20. 12.) |
| Tržby | FY26 **133,2 mld. USD (+256 %)**, TTM **183,2 mld.**, FQ1 FY27 **63,6 mld.** [Fakt] | [Quartr FY26](https://web.quartr.com/m/documents/4110514), [Quartr FQ1](https://web.quartr.com/m/documents/5267754) |
| Marže TTM (GAAP) | hrubá **84,6 %**, provozní **79,7 %**, čistá **69,3 %**, FCF **~50 %**. FQ1 non-GAAP: hrubá 87,0 %, provozní 83,6 % [Fakt, výpočet ze čtvrtletí] | [Quartr](https://web.quartr.com/m/documents/5267754), [Quartr](https://web.quartr.com/m/sources/s78027801280), [StockAnalysis](https://stockanalysis.com/stocks/mu/statistics/) |
| Net debt / EBITDA | Čistá hotovost **114,4 mld.** (hotovost a investice 119,1, dluh 4,7) k FQ1 = **−0,73×** TTM EBITDA ~156 mld. Po buybacku ~95 mld. Rating BBB+ [Fakt/Odhad] | [Quartr](https://web.quartr.com/m/sources/s58152617130911692582770), dossier |
| Násobky | P/E **4,3× FY27** (konsenzus EPS 180,45) a **3,8× FY28** (203,77). Trailing P/E 7,3× (k 18. 12.) [Fakt/Odhad, Python] | [StockAnalysis forecast](https://stockanalysis.com/stocks/mu/forecast/), [TIKR 19. 12.](https://www.tikr.com/blog/about-half-of-our-volume-for-fiscal-2028-is-already-contracted-says-microns-ceo-the-2028-bears-have-less-room) |
| CEO / CFO | Sanjay Mehrotra (předseda, CEO), Mark Murphy (CFO); Manish Bhatia (President & COO), Scott DeBoer (President & CTPO) [Fakt] | [Quartr FQ4](https://web.quartr.com/m/sources/s55197106593992429421869) |
| IR | [investors.micron.com](https://investors.micron.com) | – |
| Konsenzus | 48 analytiků: 33 Strong Buy, 9 Buy, 5 Hold, 1 Sell. Cíl průměr **1 299 USD**, medián 1 200, rozpětí 361–3 000 (k 18. 12.). FY27: tržby 277,6 mld., EPS 180,45; FY28: tržby ~315 mld., EPS 203,77 [Fakt] | [StockAnalysis forecast](https://stockanalysis.com/stocks/mu/forecast/), [TIKR](https://www.tikr.com/blog/about-half-of-our-volume-for-fiscal-2028-is-already-contracted-says-microns-ceo-the-2028-bears-have-less-room) |
| Denní likvidita | průměr 20 dní **42,96 mil. ks** (k 18. 12.) ≈ **33 mld. USD** denně. Vůči velikosti firmy **nadprůměrná** [Fakt/Odhad] | [StockAnalysis](https://stockanalysis.com/stocks/mu/statistics/) |
| RSI 14 / beta | RSI **54,7** k 18. 12. (aktuální nedohledán), beta 5Y **2,46** [Fakt] | [StockAnalysis](https://stockanalysis.com/stocks/mu/statistics/) |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** existující pozice z `config/portfolio.yaml`. Tomáš drží 0,282 ks na XTB (nákupka 752,86 USD), Michal 0,0328 ks na Trading 212 (698,89 USD). Firma přišla do repa z Quartr watchlistu (onboarding 20. 11. 2026). Datum nákupu v repu není. [Fakt, `portfolio.yaml`, dossier]
- **Proč je cena tam, kde je:** Akcie je −38,6 % od maxima 1 255 USD. Od října ji táhly dolů obavy z vrcholu cyklu 2028, downgrady BNP (24. 11., Neutral 775), Bernsteinu (7. 12., Market Perform 760) a Wells Fargo (kolem 18. 12., Equal Weight 860) a širší AI výprodej (financování neocloudů, Nvidia). [Fakt, dossier, [Investing](https://www.investing.com/news/analyst-ratings/bnp-paribas-exane-downgrades-micron-stock-rating-on-2028-demand-risks-93CH-5047868), [Fool](https://www.fool.com/investing/2026/12/07/here-is-why-micron-stock-fell-today/)] FQ1 (17. 12.) byl nad guidance i konsenzem, akcie přesto 18. 12. ztratila 6,2 %: marže se zastavila na 87 %, NAND a spotřebitel slábnou a část trhu čekala výhled FQ2 nad 70 mld. [Fakt, [Quartr FQ1](https://web.quartr.com/m/events/832670), dossier] Od 22. 12. visí nad čipy balík exportních kontrol, který Trump zatím nepodepsal („uvidíme“). [Fakt, [SCMP](https://scmp.com/news/china/diplomacy/article/3378908/us-congress-passes-sweeping-chip-export-controls-targeting-china-pending-trumps-signature), dossier 24. 12.]
- **Trh firmy:** Tržby DRAM a NAND v odvětví mají v CY2026 dosáhnout ~1 bil. USD, tedy přes polovinu celého trhu polovodičů. HBM TAM se má v CY2027 ztrojnásobit k ~200 mld. USD. [Fakt, [Quartr](https://web.quartr.com/m/sources/s72744868037744658542433), [Quartr](https://web.quartr.com/m/sources/s84084562982628700099354)] Bity DRAM v odvětví +high-20s % v 2026 a +low-20s % v 2027 i 2028, NAND +low až mid-20s %. [Fakt, [Quartr](https://web.quartr.com/m/sources/s84294285642800516509791)]
- **Výhled:** Management vidí CY2027 a 2028 napjatější než 2026 a „nevidí, kdy nabídka dožene poptávku“. [Fakt, [Quartr](https://web.quartr.com/m/sources/s55277571191357451397840)] Externí prognózy jsou opatrnější: Omdia čeká pokles komoditních cen DRAM o 12 % v 2028 a o 30 % v 2029, TrendForce pokles smluvních cen NAND od 1Q27. [Fakt, [TIKR](https://www.tikr.com/blog/about-half-of-our-volume-for-fiscal-2028-is-already-contracted-says-microns-ceo-the-2028-bears-have-less-room), [TIKR 3. 12.](https://www.tikr.com/blog/sandisk-sells-only-nand-micron-leans-on-hbm-so-why-do-the-two-stocks-trade-in-lockstep)]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** MU je klasická paměťovka na vrcholu. Forward P/E 4,3× (FY27) a 3,8× (FY28) říká, že trh nevěří, že se dnešní zisky udrží. GS (4. 12.) z konsenzu vyčetl, že MU dá 16 % růstu EPS S&P 500 v 2026, 14 % v 2027 a jen 2 % v 2028, tedy plató zisků. BNP má EPS 2028 o 45 % pod konsenzem a dno EPS 86 USD v CY2029. Bernstein čeká vrchol cen do 6–12 měsíců. Spor je o 2028–29, ne o 2027. [Fakt, log 2026-12 · GS 4. 12., dossier · BNP 24. 11., Bernstein 7. 12.]

**Co je v ceně (reverse DCF, krok 9):** Při nákladu kapitálu 11 %, terminálním růstu 3 %, konverzi zisku na FCF 70 % a base cash flow do 12/2028 cena 771 USD implikuje normalizovaný čistý zisk ~**81 mld. USD ročně** od FY29. To je ~36 % zisku FY28 podle konsenzu (226 mld.), tedy ~64 % pod vrcholem. Při 10 % je to ~69 mld. Trh tedy počítá s poklesem zisku zhruba v historickém poměru průměr/vrchol (31 % v FY15–25). [Odhad, Python]

**Co si myslím já:**
1. **Hotovost do vrcholu je skoro jistější než cokoliv po něm.** 80 % objemů FY27 a ~50 % FY28 je zasmluvněno, HBM na CY2027 je vyprodané s pevnými cenami a objemy. Ty ceny jsou od 1. 1. 2027 výrazně vyšší. [Fakt, [Quartr](https://web.quartr.com/m/sources/s50870728307786267594239), [Quartr](https://web.quartr.com/m/sources/s54733022444023131006710)] V base do 12/2028 vznikne ~250 mld. USD FCF, tedy ~225 USD na akcii. Spolu s čistou hotovostí po odečtení záloh je to ~275 USD na akcii, víc než třetina ceny. Buyback za ~4× zisku (25 mil. akcií za 765 USD jen za 9.–17. 12.) ji mění v růst zisku na akcii. [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s80029853261679242204597), Python]
2. **Normalizovaná marže bude nad historií.** SCA mají cenové podlahy a podle CFO (UBS 1. 12.) i marže nad minulými vrcholy. Nové SCA mají vyšší podlahy i stropy a tržní ceny jsou dnes nad stropy. Trade ratio HBM roste z ~3:1 (HBM3E) k ~4:1 (HBM4E) a >5:1 (HBM5), což brzdí nabídku běžné DRAM. Hráči jsou tři. [Fakt, [Quartr](https://web.quartr.com/m/sources/s68067590805702160352630), [Quartr](https://web.quartr.com/m/sources/s62950465688343566628491), dossier · UBS 1. 12.] V base proto počítám čistou marži 38 % na tržbách 210 mld. v polovině cyklu (FY29–32), ne 19 % jako průměr FY15–25. [Odhad]

**Kde je trh vedle (a kde ne):** Trh má pravdu, že vrchol marže je tady a že 2029 může být špatný rok. Vedle je v tom, že oceňuje MU, jako by hotovost z let 2027–28 nebyla nebo ji firma propálila v capexu. Ta hotovost je přitom z velké části zasmluvněná a vrací se přes buyback. Nechávám otevřené, jestli trh v 12/2028 zaplatí za normalizovaný zisk ~11× (můj base, odpovídá nákladu kapitálu ~9,4 %), nebo jen ~9× (~11 %). V prvním případě je vážený výnos ~19 % p. a., ve druhém ~11 % p. a. [Názor/Odhad, Python]

**Závěr:** Variant perception existuje (hotovost do vrcholu a vyšší podlaha marže), ale je úzká a citlivá na násobek. Analýza pokračuje, conviction je střední a teze je „držet, přikupovat jen levně“, ne „kupovat za každou cenu“. [Názor]

## Krok 3 – byznys model

**Co firma dělá:** Micron je jeden ze tří globálních výrobců DRAM (se Samsungem a SK hynix) a menší hráč v NAND, kde je ale č. 2 v datacentrových SSD a pátým rokem po sobě v nich získává podíl. Vyrábí v USA (Idaho, Virginie, nově New York) a staví nebo rozšiřuje výrobu v Singapuru, Japonsku, na Tchaj-wanu a v Indii. [Fakt, dossier, [Quartr](https://web.quartr.com/m/sources/s80700125865924881218191), [Quartr](https://web.quartr.com/m/sources/s64253361991991716219305)]

**Segmenty FQ1 FY27 (září–listopad 2026):**

| Segment | Tržby (mld. USD) | q/q | Podíl | Hrubá marže | Co v něm je |
|---|---|---|---|---|---|
| Cloud Memory (CMBU) | 20,9 | +28 % | 33 % | 83 % (−0,2 pb) | HBM, cloudová DRAM pro hyperscalery |
| Core Data Center (CDBU) | 20,9 | +16 % | 33 % | 90 % | serverová DRAM a SSD pro OEM |
| Mobile & Client (MCBU) | 13,5 | +3 % | 21 % | 90 % | LPDDR do telefonů a PC, klientská SSD |
| Automotive & Embedded (AEBU) | 8,3 | +22 % | 13 % | 85 % (+1,6 pb) | auta, průmysl, robotika |
| **Celkem** | **63,6** | **+17 %** | | **87 %** | DRAM 46,5 mld. (+17 %), NAND 16,6 mld. (+18 %) |

Zdroj: [Quartr – segmenty](https://web.quartr.com/m/sources/s51279007211459417834054), [Quartr – MCBU, AEBU](https://web.quartr.com/m/sources/s88410867013738412865151), [Quartr – DRAM/NAND](https://web.quartr.com/m/sources/s81333463890359701947029). [Fakt]

**Jak vydělává:** Prodává paměťové bity. Zisk tak určuje cena × objem a ceny jsou historicky extrémně cyklické. Nově ho tlumí **29 SCA** (víceleté take-or-pay smlouvy s cenovými pásy a zálohami). Závazky z nich jsou 41 mld. USD (většinou hotovostní zálohy) a RPO ~172 mld. USD, oceněné na minimálních cenách. Zálohy jdou přes finanční cash flow (ve FQ1 13,7 mld.), FCF tedy nenafukují. Jsou vratné, pokud zákazník splní minimální odběr, a splatné převážně v letech 2028–2033. [Fakt, [Quartr](https://web.quartr.com/m/sources/s58156646116960896240367), [Quartr](https://web.quartr.com/m/sources/s81333463890359701947029), [Quartr – poznámky](https://web.quartr.com/m/sources/s83714322925)] S čínskými zákazníky žádné SCA nemá. [Fakt, [Quartr](https://web.quartr.com/m/sources/s68067590805702160352630)]

**Sektorové metriky (výrobce komodity: kapacita, utilizace, zásoby, zasmluvněnost):**
- **Zasmluvněnost:** 80 % objemů FY27 a ~50 % FY28 (SCA, roční smlouvy a další závazky). Požadavky SCA zákazníků na navýšení DRAM pro CY2028 dál rostou. [Fakt, [Quartr](https://web.quartr.com/m/sources/s50870728307786267594239), [Quartr](https://web.quartr.com/m/sources/s51574962893600479102831)]
- **Zásoby:** 11,0 mld. USD, **DIO 115 dní** (−14 q/q), DRAM pod 115. Firma čeká DIO na úrovni FQ1 nebo níž až do FY28. [Fakt, [Quartr](https://web.quartr.com/m/sources/s58152617130911692582770)]
- **Technologie:** 1γ DRAM (EUV) tvoří přes 2/3 bitů DRAM, 1δ naběhne ve 2H CY2027. G9 NAND (276 vrstev) je přes polovinu bitů, G11 (>400 vrstev, ~2× hustota) ve 2H CY2027. [Fakt, [Quartr](https://web.quartr.com/m/sources/s72744868037744658542433), [Quartr](https://web.quartr.com/m/sources/s62785591306839068541219)]
- **HBM:** vyprodáno na CY2027. Bity HBM4 předběhnou HBM3E začátkem 2027, HBM4E se vzorkuje (32Gb dies, 16 Gbps), NVHBM (custom HBM4E) s Nvidií a první custom HBM5 s velkým zákazníkem. [Fakt, [Quartr](https://web.quartr.com/m/sources/s94328708763016583841767), [Quartr](https://web.quartr.com/m/sources/s85197203600495475348895)]
- **Podíl na HBM:** v CY Q3 2026 (podle tržeb) SK hynix 44 %, Samsung 35 %, **Micron 21 %**. Rok předtím měl SK hynix 56 % a Samsung 23 %. Na CY2027 Counterpoint čeká podíl na dodávkách Samsung 40 %, SK hynix 37 %, **Micron 23 %** (z 22 %). [Fakt, [Korea Times / Counterpoint 13. 12.](https://koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits), [Counterpoint 21. 12.](https://counterpointresearch.com/en/insights/hbm-2027-samsung-shipment-share-lead)]
- **Kapacita (replacement cost):** ID1 (Idaho) první nástroje a wafery v polovině CY2027, ID2 čisté prostory koncem 2028, první fab v NY 2030. Singapur, Japonsko, Tchaj-wan (Tongluo) a Indie podle plánu. Pokročilé pouzdření v Marcy (NY) za 25 mld. USD s výrobou kolem 2031, od 2028 pronajatý cleanroom od Wolfspeedu. Celkový US plán 250 mld. USD. [Fakt, [Quartr](https://web.quartr.com/m/sources/s64253361991991716219305), [Quartr](https://web.quartr.com/m/sources/s50804825351392064485849)] První výstup HBM packagingu v Singapuru začátkem 2027 a dodávky z Tongluo v polovině 2027. [Fakt, dossier ([Quartr](https://web.quartr.com/m/sources/s66732233835527500060703))]

**Moat:** Středně silný a lepší než v minulých cyklech, ale pořád komoditní. Pro: oligopol tří hráčů v DRAM, vstupní náklady v desítkách mld. USD na fab, EUV a dlouhodobé smlouvy s ASML do konce dekády, custom HBM navázané na roadmapy zákazníků a geograficky diverzifikovaná výroba s US podílem (politická výhoda). [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s62424735978263341837028)] Proti: v HBM je MU č. 3 a Samsung rychle dohání (podíl 23 → 35 % za rok). Čínské CXMT a YMTC rozšiřují kapacitu s 60–70 % domácího vybavení. Zákazníci (hyperscaleři) mají vyjednávací sílu a tlačí na vlastní čipy. [Fakt, Counterpoint výše, log 2026-12 · Gavekal 21. 12., log 2026-12 · SG 7. 12.]

**Produkt a pověst:** Apple podepsal přímé závazky ~8,5 mld. USD na LPDDR5X z Manassasu (první US výroba LPDDR5X, od 2028). Nvidia s MU vyvíjí první custom HBM4E. [Fakt, [Quartr](https://web.quartr.com/m/sources/s84084562982628700099354), [Quartr](https://web.quartr.com/m/sources/s85197203600495475348895)] Gavekal (Gatley, 2. 12.) řadí MU se Samsungem a SK hynix mezi lídry HBM, které CXMT bez EUV nedožene. [Názor autora, log 2026-12 · Gavekal 2. 12.] Proti tomu stojí patentový spor s YMTC: soud v Mnichově nařídil omezení u některých 3D NAND produktů, příkaz ale zatím neplatí, protože YMTC nesložila jistotu. Další řízení přijdou v 2027. [Fakt, [Quartr](https://web.quartr.com/m/sources/s85113600732)]

## Krok 4 – finance

| FY (do ~září) | Tržby (mld. USD) | r/r | Hrubá marže | Provozní marže | Čistý zisk | Čistá marže | EPS dil. (USD) | FCF |
|---|---|---|---|---|---|---|---|---|
| 2015 | 16,2 | – | 32,2 % | 18,5 % | 2,9 | 17,9 % | 2,47 | – |
| 2016 | 12,4 | −23 % | 20,2 % | 1,4 % | −0,3 | −2,2 % | −0,27 | – |
| 2017 | 20,3 | +64 % | 41,5 % | 28,9 % | 5,1 | 25,0 % | 4,41 | 3,4 |
| 2018 | 30,4 | +50 % | **58,9 %** | 49,3 % | 14,1 | **46,5 %** | 11,51 | 8,5 |
| 2019 | 23,4 | −23 % | 45,7 % | 31,5 % | 6,3 | 27,0 % | 5,51 | 3,4 |
| 2020 | 21,4 | −8 % | 30,6 % | 14,0 % | 2,7 | 12,5 % | 2,37 | 0,1 |
| 2021 | 27,7 | +29 % | 37,6 % | 22,7 % | 5,9 | 21,2 % | 5,14 | 2,4 |
| 2022 | 30,8 | +11 % | 45,2 % | 31,5 % | 8,7 | 28,2 % | 7,75 | 3,1 |
| 2023 | 15,5 | −49 % | −9,1 % | −37,0 % | −5,8 | −37,5 % | −5,34 | −6,1 |
| 2024 | 25,1 | +62 % | 22,4 % | 5,2 % | 0,8 | 3,1 % | 0,70 | −0,9 |
| 2025 | 37,4 | +49 % | 39,8 % | 26,1 % | 8,5 | 22,8 % | 7,59 | 1,7 |
| **2026** | **133,2** | **+256 %** | **80,7 %** | **74,6 %** | **85,0** | **63,8 %** | **74,33** | **59,0** |
| FQ1 FY27 | 63,6 | +366 % r/r | 86,7 % (non-GAAP 87,0 %) | 82,9 % | 47,2 | 74,2 % | 41,19 (non-GAAP 39,93) | 36,5 (adj.) |

Zdroj: Quartr `get_financials` (GAAP): [FY26](https://web.quartr.com/m/documents/4110514), [FY25](https://web.quartr.com/m/documents/2165927), [FY24](https://web.quartr.com/m/documents/2198832), [FY23](https://web.quartr.com/m/documents/2192688), [FY22](https://web.quartr.com/m/documents/2192711), [FY21](https://web.quartr.com/m/documents/2192760), [FY20](https://web.quartr.com/m/documents/218352), [FY19](https://web.quartr.com/m/documents/218353), [FY18](https://web.quartr.com/m/documents/218354), [FY17](https://web.quartr.com/m/documents/218355), [FY16](https://web.quartr.com/m/documents/218356), [FY15](https://web.quartr.com/m/documents/218357), [FQ1 FY27](https://web.quartr.com/m/documents/5267754). Marže jsou výpočet. FCF = Quartr standardizovaný, FQ1 = adjusted FCF firmy (OCF 48,2 − čistý capex 11,7). [Fakt]

**Průřez cyklem (základ normalizace):** Za FY15–25 byla průměrná čistá marže **18,8 %** (hrubá 36,3 %). Průměrný roční zisk dělal **31 %** vrcholu (FY18). Cyklus FY16–20 měl čistou marži 25,9 %, cyklus FY20–24 jen 10,1 %. **FCF za FY17–25 bylo celkem jen 15,7 mld. USD proti zisku 46,3 mld. (konverze 34 %)**: capex v dobrých letech spolkl skoro všechno. To je nejsilnější historický argument proti „hotovosti do vrcholu“. [Fakt, výpočet z Quartru, Python]

**Kvalita zisku FQ1:**
- GAAP EPS 41,19 obsahuje nerealizovaný zisk 1,51 mld. USD z akciové investice po jejím IPO. Non-GAAP to od FQ1 vylučuje, proto je 39,93. Lepší je non-GAAP. [Fakt, [Quartr](https://web.quartr.com/m/sources/s75127100383), [Quartr](https://web.quartr.com/m/sources/s46643943758)]
- Daň 15,2 % (FY27 ~15,5 %). Opex 2,2 mld. (−0,41 mld. q/q, ve FQ4 byly mimořádné odměny a komunitní investice). Opex FY27 +~3,0 mld. (dřív +2,5). [Fakt, [Quartr](https://web.quartr.com/m/sources/s88410867013738412865151), [Quartr](https://web.quartr.com/m/sources/s79419268505860147994689)]
- Konverze: FCF 36,5 mld. = 80 % non-GAAP zisku (45,9 mld.). Pomáhá, že capex je čistý po vládních pobídkách (CHIPS). [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s72194356757956758195924), [Quartr](https://web.quartr.com/m/sources/s59493194383979447257271)]

**Kde je vrchol marže:** Hrubá marže 87 % trvá tři kvartály (FQ4 FY26, FQ1, guidance FQ2). CFO říká, že ve FQ2 cenu „z velké části vyrovnají náklady“ (odměny, materiál, náběh) a že zbytek FY27 bude na „podobných úrovních“. [Fakt, [Quartr](https://web.quartr.com/m/sources/s50034080170556035623661)] Růst cen zpomaluje: DRAM q/q +high-teens (FQ4) → ~+10 % (FQ1), NAND ~+30 % → +low-20s %. Bity NAND ve FQ1 klesly a ve FQ2 klesnou znovu. [Fakt, [Quartr](https://web.quartr.com/m/sources/s81333463890359701947029), [Quartr](https://web.quartr.com/m/sources/s51279007211459417834054)] **Čtení:** marže je na stropu (fyzicky nad 90 % moc nejde). Další růst zisku teď přijde z objemu (HBM, DRAM bity) a z cen HBM 2027, ne z marže. Vrchol EPS přijde nejspíš v FY28, vrchol tempa růstu už nastal. [Názor]

**Poslední výsledky – přechodné vs. strukturální:**
- **FQ1 FY27 (17. 12.):** tržby 63,6 mld. vs. konsenzus ~62,2 (+2,3 %), non-GAAP EPS 39,93 vs. ~38,4 (+4 %). Guidance FQ2 68 ± 1,5 mld. a EPS 43,50 ± 1 nad konsenzem 67,4 a 42,25. [Fakt, [Quartr](https://web.quartr.com/m/sources/s54905129602566381007189), dossier ([StockAnalysis](https://stockanalysis.com/news/mu-q1-fy2027-earnings-beat/))]
- **FQ4 FY26 (30. 9.):** tržby 54,2 mld. (+31 % q/q), marže 87 %, non-GAAP EPS 33,42, vše nad horní hranou guidance. Srovnání s konsenzem v tomto běhu nedohledáno. [Fakt, [Quartr](https://web.quartr.com/m/sources/s72644045003206282707917)]
- **Přechodné:** mimořádné odměny, nerealizovaný zisk z investice, timing záloh a ceny NAND (pomohl mix a krátkodobá napjatost). **Strukturální:** SCA a zasmluvněnost, ceny HBM 2027, trade ratio, 1γ a data center mix (CDBU a CMBU = 66 % tržeb). [Názor]

## Krok 5 – alokace kapitálu

- **Capex:** FY26 30,7 mld. USD (Quartr). FQ1 FY27 čistě 11,7 mld. (hrubě 13,2), 1H FY27 ~24 mld. (pod dřívějším odhadem ~25), 2H vyšší. **FY27 odhaduji na ~52–56 mld.**, analytici dřív mluvili o >50 mld. Zhruba polovina je výstavba, která krátkodobě nabídku nepřidá. [Fakt/Odhad, [Quartr FY26](https://web.quartr.com/m/documents/4110514), [Quartr](https://web.quartr.com/m/sources/s79419268505860147994689), [Quartr](https://web.quartr.com/m/sources/s86365730886985680910108), dossier] Tempo vybavování fabů má záviset na zasmluvněné poptávce ze SCA. [Fakt, [Quartr](https://web.quartr.com/m/sources/s64253361991991716219305)]
- **Buyback:** Od 9. 12. (konec omezení z CHIPS Act) do 17. 12. firma koupila **25 mil. akcií za průměrně 765 USD (~19 mld. USD, ~2,2 % akcií)**. Autorizace 35 mld. (říjen) + 36 mld. (17. 12.) = 71 mld., zbývá ~52 mld. (~6 % market capu). Tempo nezveřejňuje („oportunisticky“), časem chce vracet 100 % přebytečné hotovosti. [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s54905129602566381007189), [Quartr](https://web.quartr.com/m/sources/s80029853261679242204597), dossier]
- **Dividenda:** 0,15 USD čtvrtletně (výplata 13. 1. 2027), výnos ~0,08 %. [Fakt, [Quartr](https://web.quartr.com/m/events/832670)]
- **M&A a investice:** žádná velká akvizice. Strategické investice: zdroj zisku 1,51 mld. ve FQ1 (dossier uvádí investici 1 mld. USD do Anthropicu), zálohy ASML na EUV, investice do dodavatelského řetězce a Marcy za 25 mld. Implikovaný násobek akvizice tu nemá smysl počítat. [Fakt, [Quartr](https://web.quartr.com/m/sources/s62424735978263341837028), dossier]
- **Hodnocení:** Buyback za ~4,3× EPS FY27 je pro akcionáře výhodný, pokud normalizovaný EPS vyjde nad ~70 USD (výnos z ceny ex-cash ~10 %). V bear scénáři (normalizovaný EPS ~38) by šlo o nákup za ~19× normalizovaného zisku, tedy draze. Riziko alokace je capex: historicky konverze 34 % (krok 4). Uklidňuje mě, že ID2 a NY jsou posunuté do 2028–30 a capex 1H FY27 šel pod plán. [Názor/Odhad, Python]

## Krok 6 – rozvaha

| Položka (konec FQ1 FY27, ~27. 11. 2026) | Hodnota | Zdroj |
|---|---|---|
| Hotovost a investice | **119,1 mld. USD** (krátkodobé 71,4 + dlouhodobé 47,7) | [Quartr](https://web.quartr.com/m/documents/5267754), [Quartr](https://web.quartr.com/m/sources/s58152617130911692582770) |
| Dluh | **4,74 mld.** (FQ1 splaceno 0,44 mld.) | tamtéž |
| **Čistá hotovost** | **114,4 mld.** (~101 USD na akcii); po buybacku 9.–17. 12. ~95 mld. [Odhad] | tamtéž, Python |
| Zálohy zákazníků / závazky ze SCA | závazky celkem 41 mld. (většinou hotovost), smluvní závazky 26,69 mld.; vratné, splatné hlavně 2028–2033 | [Quartr](https://web.quartr.com/m/sources/s83714322925), [Quartr](https://web.quartr.com/m/sources/s81333463890359701947029) |
| Vlastní kapitál | 184,2 mld. | [Quartr](https://web.quartr.com/m/documents/5267754) |
| Net debt / EBITDA | **−0,73×** (EBITDA TTM ~156 mld.: provozní zisk 146 + odpisy ~10) | výpočet z Quartru |
| Rating | BBB+ | dossier |

**Čtení:** Rozvaha je pevnost, ale část hotovosti patří zákazníkům. Zálohy (~40 mld.) proto ve valuaci počítám jako dluh. „Volná“ čistá hotovost po buybacku je ~55 mld. (~50 USD na akcii). Zálohy mají i druhou stranu: zákazník, který zaplatil předem, od smlouvy v poklesu cen hůř odchází. To je reálná ochrana objemů, ne jen účetní položka. Insolvenční riziko je nulové. Riziko je jen v tom, kolik hotovosti firma propálí v capexu, než přijde pokles. [Názor/Odhad, Python]

## Krok 7 – vlastnická struktura a governance

- **Akcionáři:** rozptýlené vlastnictví bez kontrolního akcionáře. Instituce 78,9 %, insideři 0,21 %. [Fakt, [StockAnalysis](https://stockanalysis.com/stocks/mu/statistics/)] GS (19. 11.): MU byla 4. největší podvážení large-cap fondů (−82 bp), zároveň patřila k nejcrowdovanějším pozicím hedge fondů (91 fondů, GS 20. 11.). Výsledek je vysoká volatilita a riziko rychlého odbourávání. [Fakt, log 2026-11 · GS 19. 11., GS 20. 11.]
- **Insider trading:** V 2026 insideři prodali na trhu akcie za ~333 mil. USD, z toho CEO Mehrotra 182 mil. Asi 84 % objemu šlo přes předem nastavené plány 10b5-1. Nákupy insiderů žádné, poslední prodej 16. 10. [Fakt, [FourWeekMBA (Form 4 přehled)](https://fourweekmba.com/ai-micron-insiders-sold-333m-of-mu-in-2026-same-shares-now-353m/)] Po růstu akcie o stovky procent je to běžné. Pozitivní signál z insiderů ale chybí. [Názor]
- **Valná hromada 14. 1. 2027:** 8 ředitelů, say-on-pay, navýšení ESPP o 15 mil. a equity plánu o 20 mil. akcií (dohromady ~3 % akcií potenciálního ředění, buyback ho ale převýší), 2 akcionářské návrhy (board proti). Doplňkový proxy materiál DEFA14A 23. 12. [Fakt, dossier, [Quartr AGM](https://web.quartr.com/m/events/819448), [Quartr proxy 23. 12.](https://web.quartr.com/m/events/848481)]
- **Management:** Mehrotra (předseda a CEO) zdůrazňuje nabídkovou disciplínu a „páky“ na řízení nabídky: capex, tempo přechodu na nové uzly, mix a načasování nástrojů. Nově jsou dva prezidenti, Bhatia (COO) a DeBoer (CTPO), což je možná příprava nástupnictví. Délku jeho funkčního období a historii škrtů v minulých cyklech jsem v tomto běhu neověřoval. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s86365730886985680910108), dossier]
- **Spřízněné strany, auditor:** transakce se spřízněnými stranami ani změna auditora ve zdrojích nejsou. Auditor v tomto běhu neověřen. [Fakt]
- **Právní:** DRAM class action (14. 11. MU prohrála návrh na zamítnutí), patentový spor s YMTC v Německu, čínská omezení MU z roku 2023 (v tomto běhu neověřeno). [Fakt, dossier, [Quartr](https://web.quartr.com/m/sources/s85113600732)]

**Závěr:** Governance je standardní US large-cap. Bez kontrolního akcionáře, s motivací managementu přes akcie a rozumnou disciplínou kapitálu. Slabší místa jsou prodeje insiderů a ředění z equity plánů. Nic z toho tezi nemění. [Názor]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní alternativa v USD (S&P 500) ~9 % ročně na horizontu 2 let. 10Y Treasury je v pásmu ~4,8–5,1 % (Market Brief 21. 12.) a k tomu riziková prémie ~4 %. [Odhad, `briefs/market/2026-12-21.md`]

**Faktory specifické pro MU:**
1. **Cykličnost cen a marží (↑ +3 až +4 pb):** čistá marže v historii −37 % až +46 %, teď 69 % TTM. Zisk může klesnout o 50–100 % za rok (FY19 −55 %, FY23 do ztráty). Nejsilnější faktor. [Fakt, krok 4]
2. **Geopolitika a exportní kontroly (↑ +1 pb):** balík kontrol čeká na podpis, Čína je ve FY27 jednociferné % tržeb (dřív dvouciferné). Hrozí odveta a dopad na zákazníky (JV Asie, neocloudy). Firma odhaduje dopad všech faktorů na jednociferné % TAM v 2027–28. [Fakt, [Quartr](https://web.quartr.com/m/sources/s78065908809209411302439), [Quartr](https://web.quartr.com/m/sources/s59354426949681841215293)]
3. **Koncentrace poptávky na AI capex (↑ +1 pb):** CMBU + CDBU = 66 % tržeb. Poptávku nese capex hrstky hyperscalerů a neocloudů (MS: capex tech a hyperscalerů 2027 +43 %, 2028 jen +10 %) a čím dál víc se financuje dluhem. [Fakt, [Quartr](https://web.quartr.com/m/sources/s51279007211459417834054), log 2026-12 · MS Credit 18. a 20. 12.]
4. **Volatilita a positioning (↑ +0,5 pb):** beta 2,46, crowding hedge fondů, MU 2. největší brzda indexu při AI výprodeji. Likvidita akcie je naopak výborná (↓). [Fakt, [StockAnalysis](https://stockanalysis.com/stocks/mu/statistics/), dossier]
5. **Rozvaha a zasmluvněnost (↓ −1,5 až −2 pb):** čistá hotovost ~95 mld., 80 % FY27 a ~50 % FY28 prodáno, zálohy zákazníků. Riziko trvalé ztráty kapitálu je nižší než v minulých cyklech. [Fakt, krok 6]

**Implikovaný požadovaný výnos: 12–15 % p. a.** Cykličnost a politika převažují nad pevnou rozvahou a smlouvami. Spodní hrana platí, pokud SCA projdou prvním poklesem cen bez renegociace. Horní hrana platí, dokud není jasné, jak se podlahy chovají v poklesu. Proti BABA (14–17 %) je tu menší politické riziko a silnější rozvaha, proti TKMS (11–13 %) mnohem větší cykličnost. [Názor]

**Horizont: ~2 roky (do 12/2028).** Do té doby přijdou výsledky FY28 (vrchol EPS?), náběh ID1, Tongluo, Japonska a nových fabů konkurence, jednání o cenách HBM na 2029 (2H CY2028) a první test cenových podlah SCA, pokud ceny začnou klesat. [Odhad/Názor]

## Krok 9 – valuace

**Násobky proti peers:**

| Firma | Zaměření | Fwd P/E | Další násobek | Datum, zdroj |
|---|---|---|---|---|
| **MU** | DRAM/HBM 73 %, NAND 26 % | **4,3× FY27, 3,8× FY28** | EV/EBITDA TTM ~4,9× (EV 761 mld.) | 23. 12. 2026, Python, [StockAnalysis](https://stockanalysis.com/stocks/mu/forecast/), [TIKR](https://www.tikr.com/blog/about-half-of-our-volume-for-fiscal-2028-is-already-contracted-says-microns-ceo-the-2028-bears-have-less-room) |
| SK hynix | DRAM/HBM lídr, NAND (Solidigm) | ~3× | EV/EBITDA ~2,6× | data 11. 12., [24/7 Wall St](https://247wallst.com/investing/2026/12/14/sk-hynix-beats-tsmc-on-valuation-why-memory-cyclicality-still-scares-wall-street/) |
| Sandisk | čistý NAND | ~3,1× (průměr za rok 9,6×) | ~2/3 bitů FY28 zasmluvněno | ~27. 11.–2. 12., [TIKR](https://www.tikr.com/blog/sandisk-sells-only-nand-micron-leans-on-hbm-so-why-do-the-two-stocks-trade-in-lockstep) |
| Korejské paměti (Samsung, SK hynix) | – | – | P/B 0,7× = historické dno, v ceně propad zisků ~−70 % | GS 20. 11., log 2026-11 |
| US compute (NVDA, AVGO, AMD) | AI logika | ~10× | – | SG 17. 12., log 2026-12 |
| TSMC | foundry | ~14× | EV/EBITDA ~12,8× | [24/7 Wall St](https://247wallst.com/investing/2026/12/14/sk-hynix-beats-tsmc-on-valuation-why-memory-cyclicality-still-scares-wall-street/) |

**Čtení:** Paměťovky jsou na 3–4× forward zisku, MU uprostřed. Trh je oceňuje jednotně jako vrchol cyklu, bez ohledu na to, kdo má víc HBM (SK hynix) nebo NAND (Sandisk). Na špičkovém EPS násobky nic neřeknou, proto valuaci stavím na normalizovaném zisku. Samsung jsem s ověřitelným datem nedohledal. [Fakt/Názor]

**Normalizovaný zisk průřezem cyklem:** Normalizovaný EPS = tržby v polovině cyklu (FY29–32) × čistá marže průřezem cyklem ÷ 1,11 mld. akcií. Tržby v polovině cyklu stanovuji pod vrcholem (konsenzus FY28 ~315 mld.), ale nad FY26 (133 mld.), protože bity rostou o ~20 % ročně a ceny se po vrcholu vracejí (Omdia −12 % / −30 % v 2028 / 2029). Marži volím mezi historickým průměrem (18,8 %, cyklus FY16–20 25,9 %) a dnešní úrovní. Podlahy SCA ji drží výš. [Odhad]

**Reverse DCF – co je v ceně** (konverze zisku na FCF 70 %, terminální růst 3 %, cash flow FQ2 FY27–FQ1 FY29 podle scénáře, zálohy jako dluh): normalizovaný čistý zisk od FY29, který ospravedlní 771 USD:

| Náklad kapitálu | bear CF do 2028 (135 mld.) | base CF (250 mld.) | bull CF (340 mld.) |
|---|---|---|---|
| 10 % | 82 mld. | **69 mld.** | 59 mld. |
| 11 % | 96 mld. | **81 mld.** | 70 mld. |
| 12 % | 110 mld. | **93 mld.** | 80 mld. |

Při base cash flow trh počítá s normalizovaným ziskem **69–93 mld. USD ročně**, tedy s tržbami ~180–245 mld. při 38% marži, nebo s ~250–330 mld. při 28 %. To je 31–41 % zisku FY28 podle konsenzu (226 mld.). Trh tedy nečeká katastrofu typu FY23. Čeká návrat k „normálu“ o něco lepšímu než historie. Můj base (80 mld.) je velmi blízko toho, co je v ceně při 11 %. Zbytek výnosu v base pochází z násobku 11× v 12/2028 (odpovídá nákladu kapitálu ~9,4 %). [Odhad, Python]

**Scénáře (cíl k 12/2028 = ex-cash P/E × normalizovaný EPS + čistá hotovost na akcii; start 95,4 mld. po buybacku − 40 mld. záloh + FCF FQ2 FY27–FQ1 FY29; buyback beru jako hodnotově neutrální):**

| Scénář | P | EPS FY27 / FY28 | FCF do 12/2028 | Tržby v pol. cyklu | Čistá marže | Normalizovaný EPS | P/E ex-cash | Hotovost / akcie | Cíl (USD) | Výnos 2 roky | p. a. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bear | 30 % | ~156 / ~70 | 135 mld. | 150 mld. | 28 % | 37,8 | 10× | 172 | **550** | −29 % | −15,5 % |
| Base | 45 % | ~177 / ~160 | 250 mld. | 210 mld. | 38 % | 71,9 | 11× | 275 | **1 066** | +38 % | +17,6 % |
| Bull | 25 % | ~183 / ~215 | 340 mld. | 280 mld. | 48 % | 121,1 | 12× | 356 | **1 809** | +135 % | +53,2 % |
| **Vážený** | | | | | | | | | **1 097** | **+42 %** | **+19,3 %** |

- **Bear (30 %):** ceny DRAM se otočí už ve 2H CY2027. Spouštěče: čínské odvolávky a exportní kontroly, škrty capexu neocloudů, Samsung agresivní v HBM4 (podíl 40 % v 2027), CXMT v komoditní DRAM. Zákazníci tlačí na renegociaci SCA (podlahy se ohnou), marže FY28 spadne k ~35 % a FY29 je blízko nuly. Capex se škrtne až pozdě. Odpovídá BNP (EPS 2028 −45 % proti konsenzu, dno 86 v CY2029) a historii (FY19, FY23). [Odhad]
- **Base (45 %):** FY27 podle konsenzu (EPS ~177). FY28 mírně pod FY27 (EPS ~160, ~22 % pod konsenzem 204), protože ceny HBM 2028 rostou méně a komoditní DRAM a NAND od 2H CY2028 klesají (Omdia). FY29–30 je pokles, ale podlahy SCA drží čistou marži průřezem cyklem kolem 38 %. Buyback pokračuje. Blízko GS (EPS CY28 195) a Wells Fargo (FY28 ~190), jen o rok opatrnější. [Odhad]
- **Bull (25 %):** nabídka zůstane napjatá i v 2028 (trade ratio HBM4E/HBM5, ID2 až koncem 2028), ceny HBM 2028 opět výš, FY28 EPS ~215 (nad konsenzem). Custom HBM a SCA do 2031+ zvednou normalizovanou marži ke ~48 %. Odpovídá Susquehanně (cíl 1 750) a managementu („nevidíme, kdy nabídka dožene poptávku“). [Odhad]

Zdroj: vlastní výpočet v Pythonu z čísel Quartru, konsenzu (StockAnalysis, TIKR) a prognóz (Omdia, Counterpoint). [Odhad]

**Citlivost base** (cíl v USD; P/E 11×, hotovost 275 USD na akcii):

| Tržby v pol. cyklu \ čistá marže | 30 % | 38 % | 46 % |
|---|---|---|---|
| 170 mld. | 781 | 915 | 1 050 |
| 210 mld. | 899 | **1 066** | 1 232 |
| 250 mld. | 1 018 | 1 217 | 1 415 |

Base podle násobku: 8× **850** · 10× **994** · 11× **1 066** · 13× **1 210** · 15× **1 354** USD. S opatrnějšími násobky ve všech scénářích (8/9/10×) vychází bear 474, base 922, bull 1 567 a **vážený cíl 949 USD = ~10,9 % p. a.** Pravděpodobnosti 40/40/20 dávají **1 008 USD = 14,3 % p. a.**, pravděpodobnosti 20/50/30 dávají **1 186 USD = 24,0 % p. a.** [Odhad, Python]

**Proti požadovanému výnosu (krok 8):** vážený výnos **~19,3 % p. a.** je nad pásmem **12–15 %**. Při opatrných násobcích (~10,9 %) je ale pod ním. Hranice Buy (+50 % váženě za 2 roky) je **~731 USD**, dnešní cena je 5 % nad ní. Laťku 12 / 13,5 / 15 % p. a. splňuje cena pod **874 / 852 / 829 USD**. Výsledek: MU je za 771 USD **atraktivní k držení, ne jasný nákup**. [Odhad, Python]

## Krok 9b – co píšou analytici

**Přímé zmínky MU (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl (USD) | Co říká |
|---|---|---|---|
| 21. 12. 2026 | Hawkeye Terminal | – | HBM 2027 vyprodané, nové SCA s vyššími podlahami i stropy (sedí s callem), MU −0,8 %; výrobci zařízení −3 až −4 % na zákon o kontrolách (log 2026-12 · Hawkeye 21. 12.) |
| 18. 12. 2026 | BCA (Dyson, Gertken) / MS (sales) | – | BCA: Micron má z Číny ~6–20 % tržeb, poptávka se kontrolami spíš přesune; „prodávat sílu čínských čipů“. MS: po FQ1 zklamala plochá marže a slabší spotřebitelská NAND (log 2026-12 · BCA 18. 12., MS 18. 12.) |
| ~18. 12. 2026 | Wells Fargo (Quatrochi) | OW → **EW** ⬇️, 1 400 → **860** ⬇️ | EPS FY28 ~190 pod konsenzem ([TIKR](https://www.tikr.com/blog/about-half-of-our-volume-for-fiscal-2028-is-already-contracted-says-microns-ceo-the-2028-bears-have-less-room)) |
| 18. 12. 2026 | JPM / RJ / MS / TD Cowen / Freedom / Needham | OW 1 540 → **1 075** ⬇️ / OP 1 500 → **990** ⬇️ / OW 1 080 → **1 000** ⬇️ / Buy 1 600 → **1 200** ⬇️ / Buy 1 600 → **1 250** ⬇️ / Buy 1 650 → **1 100** ⬇️ | po FQ1 škrty cílů, ratingy drží (dossier, [StockAnalysis](https://stockanalysis.com/stocks/mu/forecast/)) |
| 18. 12. 2026 | BofA / Melius | Buy 950 → **1 100** ⬆️ / Buy 1 000 → **1 150** ⬆️ | zvýšení po FQ1 (dossier) |
| 18. 12. 2026 | GS / Mizuho / Susquehanna / Cantor / Wedbush / Bernstein | Buy 1 100 / Buy 1 100 / Positive 1 750 / OW 1 500 / OP 1 200 / MP 760 | potvrzeno (dossier, [StockAnalysis](https://stockanalysis.com/stocks/mu/forecast/)) |
| 15. 12. 2026 | Baird (Gerra) | OP, 1 520 | růst nabídky DRAM v 2027 zpomalí, omezení Číny hlavně NAND (dossier) |
| 14. 12. 2026 | BofA / MS / Wedbush / Cantor / Susquehanna | 1 550 → 950 ⬇️ / 1 200 → 1 080 ⬇️ / 1 400 → 1 200 ⬇️ / 2 000 → 1 500 ⬇️ / 2 000 → 1 750 ⬇️ | škrty před FQ1, ratingy beze změny. JPM: paměti OW, >40 % výnos za 2 roky (dossier) |
| 8. 12. 2026 | Stifel | cíl 1 000 (rating neověřen) | (dossier) |
| 7. 12. 2026 | Bernstein (Mark Li) | OP → **MP** ⬇️, 1 300 → **760** ⬇️ | vrchol cen DRAM/NAND do 6–12 měsíců (dossier, [Fool](https://www.fool.com/investing/2026/12/07/here-is-why-micron-stock-fell-today/)) |
| 3. 12. 2026 | GS (Schneider) | Neutral → **Buy** ⬆️, 1 250 → **1 100** ⬇️ | DRAM/HBM napjatá celý 2027, rizika CY28 v ceně přehnaná; EPS CY27/28 185,50 / 195,00 (ulice 187,46 / 207,80) (log 2026-12 · GS 3. 12.) |
| 24. 11. 2026 | BNP Paribas Exane (Ackerman) | OP → **Neutral** ⬇️, 1 700 → **775** ⬇️ | rovnováha DRAM/NAND už od pol. 2027, méně HBM ve Vera Rubin Ultra, EPS 2028 −45 % proti konsenzu, dno EPS 86 v CY2029 (dossier) |
| 17. 11. 2026 | RBC | Buy, 1 500 | (dossier) |
| 8. 11. 2026 | MS (Global Thematics) | OW, 1 200 | paměti jako taktický nákup po propadu (log 2026-11 · MS 8. 11.) |

Konsenzus k 18. 12.: 33 Strong Buy / 9 Buy / 5 Hold / 1 Sell, cíl průměr 1 299, medián 1 200 (rozpětí 361–3 000). Za měsíc průměrný cíl klesl z ~1 560 (MarketScreener, polovina listopadu) na ~1 300 (−17 %). [Fakt, [StockAnalysis](https://stockanalysis.com/stocks/mu/forecast/), dossier]

**Sektor a témata (#semis-cycle, #ai-capex):**
- **Ceny a nabídka:** GS (3. 12.): WFE 2027/28 218 / 281 mld. USD a DRAM WFE +50 % v 2027, tedy nabídka přijde v 2028. MS (7. 12.): DDR5 kontrakt +475 % r/r, spot TLC NAND −40 % od vrcholu, debata se přesouvá na ceny 2028. TrendForce (25. 11.): růst smluvních cen DRAM ve 2H27 se může zastavit. [Fakt, log 2026-12 · GS 3. 12., MS 7. 12., themes #semis-cycle]
- **Marže:** SG (7. 12.): EBITDA marže MU a SK hynix ~80 %, nad všemi předchozími vrcholy, „marže jednoho je náklad druhého“. SG Asia (26. 11.): konsenzus staví na čisté marži korejského tech 53 % (historicky 10–15 %). GS (4. 12.): čistá marže polovodičů 40 %+ vs. historických 10–30 %. [Fakt/Názor autorů, log 2026-12 · SG 7. 12., themes #semis-cycle]
- **AI capex:** MS Credit (18.–20. 12.): capex tech a hyperscalerů 2027 +43 %, 2028 jen +10 %. JPM (2. 12.): 2027 +87 % na ~1,7 bil. USD, 2028 +19 %, pak plató. BCA Peta (19. 12.): zpomalení nečeká aspoň 2 kvartály, signály škrtů 2028 až ve 2H27. Kaletsky (Gavekal): AI boom vyvrcholil v říjnu, capex 2027 výrazně zpomalí. [Fakt/Názor, themes #ai-capex]
- **Financování:** MS Patkar: čipové financování 350 mld. USD v 2027, short CDS AI polovodičů (CDS ~4× od ledna). BI snížila capex neocloudů 2027–30 z 1,27 bil. na 755 mld. USD. [Fakt, themes #ai-capex, #semis-cycle]
- **Čína:** Gavekal Dragonomics (21. 12.): YMTC a CXMT rychle rozšiřují kapacitu s 60–70 % domácího vybavení. Huawei má domácí HBM3E jen na ~800 tis. akcelerátorů (Reuters přes Hawkeye). MS (14.–19. 12.): nedostatek pamětí se v 2027 může rozšířit na TV a auta. [Fakt, themes #semis-cycle, #ai-capex]
- **Historie:** BCA Berezin (9. 12.): Micron v pěti cyklech ztratil 20–48 % ještě před prvními škrty forward EPS a akcie vrcholí ~9 měsíců před škrty EPS. [Fakt, log 2026-12 · BCA 9. 12.]

**Konsenzus vs. rozpory:**
- **Shoda:** 2027 bude pro DRAM a HBM silný (GS, MS, JPM, IDC, Baird, management). Spor je o 2028–29 a o tom, kolik je v ceně. [Fakt]
- **Rozpor č. 1 – EPS 2028:** GS 195 (−6 % proti ulici) a WF ~190 proti BNP (−45 %, ~112). Rozdíl 70 % je největší, jaký u MU máme. Můj base (~160) leží mezi nimi. [Fakt/Odhad]
- **Rozpor č. 2 – cíle:** Bernstein 760 a BNP 775 (≈ dnešní cena) proti Susquehanně 1 750 a Cantoru 1 500. Medián 1 200 je blízko mého base (1 066) a váženého cíle (1 097). [Fakt]
- **Rozpor č. 3 – compute vs. paměti:** MS sektor (Moore) „favor compute over memory“, MS analytik MU OW 1 000, MS Wilson býčí na semis. BCA a Alpine mají paměti podváženy („supply-side trap“). [Fakt, log 2026-12, house-views]
- **Co z toho plyne:** Rozpory potvrzují šíři mých scénářů (550–1 809). BNP je můj bear, GS a WF jsou můj base, Susquehanna je bull. Nový argument přinesla BCA historie: akcie vrcholí dřív než EPS, a to už se stalo (−39 % od maxima). Bear tedy není „nezačatý“, část je v ceně. Opatrnost mi zvyšují Counterpoint (Samsung č. 1 v HBM 2027) a Omdia (DRAM −30 % v 2029). [Názor]

**Z grafů:**
- MS (Huberty, 8. 12.): MU nejsilnější AI polovodič 2026, ale ~−40–45 % od zářijového vrcholu. [Fakt, log 2026-12 · MS 8. 12.]
- MS Asia (Exh. 16): čistá marže storage ~+190 % nad 10letým průměrem při P/E ~−18 % pod průměrem. Trh rekordní marže diskontuje jako vrchol. [Fakt/Názor, log 2026-12]
- GS (3. 12., Exh. 14, most WFE): DRAM přidává +16 / +24 / +25 mld. USD WFE v 2026/27/28. Kapacita se nejvíc rozšiřuje přesně v letech, kdy GS čeká uvolnění trhu. [Fakt, log 2026-12 · GS 3. 12.]
- JPM (2. 12., graf s. 52): AI capex plató ~1,4 bil. USD do 2031 a kolem přelomu 2027/28 kvartál s plochým výhledem capexu. [Fakt, themes #ai-capex]

## Krok 10 – base rate check

- **Paměťové cykly MU:** Po vrcholu FY18 (čistá marže 46,5 %) spadl zisk v FY19 o 55 % a v FY20 o dalších 57 %. Po FY22 (28 %) přišla v FY23 ztráta −5,8 mld. Za posledních 10 let nebyl ani jeden vrchol bez propadu zisku o víc než polovinu do 1–2 let. [Fakt, Quartr, krok 4]
- **„Tentokrát je to jinak“:** Narativ o strukturální změně (tři hráči, datacentra) zazněl už v cyklu 2017–18 a skončil poklesem zisku o 55 %. Nové jsou tentokrát smlouvy se zálohami a podlahami, víceletá viditelnost (50 % FY28) a trade ratio HBM. Historický test, jak se podlahy SCA chovají v poklesu, zatím neexistuje. [Fakt/Názor]
- **Kapitálová náročnost:** FCF za FY17–25 jen 15,7 mld. USD (34 % zisku). Paměťovky historicky propálí boom v capexu. Proti tomu dnes: zasmluvněný capex, posunuté ID2 a NY a buyback 19 mld. za týden. [Fakt/Názor]
- **Akcie vs. EPS:** BCA: akcie MU v pěti cyklech ztratila 20–48 % ještě před škrty forward EPS. Teď je −39 % od maxima, odhady EPS FY27/28 přitom rostou. Precedent říká, že akcie umí odrazit ještě před dnem EPS, ale i to, že po prvních škrtech EPS přijde další propad. [Fakt, log 2026-12 · BCA 9. 12., Názor]
- **Peers jako precedens:** SK hynix (~3× fwd) a Sandisk (~3×) jsou na stejně nízkých násobcích. Celý sektor je oceněný na vrchol, takže precedens „přecenění jedné firmy“ tu nepomůže. [Fakt/Názor]
- **Závěr:** Base rate mluví pro bear s pravděpodobností aspoň 30 %, ne 15–20 %. Moje váhy (30/45/25) to respektují. [Názor]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Obrat cen dřív a hlouběji (bear):** nabídka od 2H CY2027 (ID1, Tongluo, Samsung Taylor, SK hynix), spotřebitel a NAND slabší, de-spec. Omdia DRAM −12 % / −30 % (2028/29). Spouštěč by byl první q/q pokles smluvních cen DRAM. [Fakt/Názor, [TIKR](https://www.tikr.com/blog/about-half-of-our-volume-for-fiscal-2028-is-already-contracted-says-microns-ceo-the-2028-bears-have-less-room)]
2. **SCA nevydrží pokles:** podlahy se renegociují a zálohy vrací (2028–2033). Zatím nevyzkoušené. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s83714322925)]
3. **AI capex a jeho financování:** capex 2028 +7 až +19 % (MS, JPM), neocloudy pod tlakem (CDS, Nscale). Pomalejší capex = méně HBM v 2028–29. [Fakt, themes #ai-capex]
4. **Exportní kontroly a Čína:** balík kontrol na stole Trumpa (podpis, veto, nebo kapesní veto po 3. 1.), riziko čínské odvety vůči MU, dopady na zákazníky v JV Asii. Firma tvrdí jednociferné % TAM. [Fakt, [Quartr](https://web.quartr.com/m/sources/s59354426949681841215293), dossier 24. 12.]
5. **Konkurence v HBM:** Samsung 23 → 35 % podílu za rok, na 2027 č. 1 se 40 % (Counterpoint). Tlak na ceny HBM 2028+. [Fakt, [Counterpoint](https://counterpointresearch.com/en/insights/hbm-2027-samsung-shipment-share-lead)]
6. **Capex discipline:** pokud FY28 capex vystřelí nad ~70 mld. bez SCA krytí, opakuje se historie s konverzí 34 %. [Názor]
7. **Sentiment a volatilita:** beta 2,46, crowding HF, akcie reaguje −6 až −11 % denně na downgrady a zprávy. [Fakt, dossier]
8. **Právní:** DRAM class action, YMTC v Německu. Malé proti velikosti firmy. [Fakt]
9. **Měna:** USD aktivum, oba vlastníci v CZK (GS USD/CZK 21,0 by znamenalo ~−8 % proti 22,9). [Fakt/Odhad, `briefs/market/2026-12-21.md`]

**Nejsilnější protiargument proti tezi:** Paměti jsou komodita a „hotovost do vrcholu“ je přesně to, co investoři říkali v roce 2018. Tehdy firma hotovost utratila za capex, zisk spadl o 55 % a akcie se dál propadala. Dnešních 87 % marže je extrém, jaký odvětví nikdy nevidělo. Zákazníci, kteří platí 6× víc za DDR5, mají největší motivaci podepsat nové smlouvy jinde (Samsung) nebo omezit obsah. Pokud CY2028 ukáže první pokles cen, trh nebude oceňovat 11× normalizovaného zisku, ale 15–20× trough zisku blízko nuly, tedy pod 600 USD. Podlahy SCA jsou nevyzkoušené a v poklesu jsou smlouvy vždycky renegociovatelné. [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: střední.** Rozptyl scénářů je velmi široký (550–1 809 USD) a edge proti ceně je úzký (hotovost do vrcholu a podlaha marže) a citlivý na násobek. Pro vyšší conviction chybí důkaz, že SCA projdou poklesem. [Názor]
- **Rámec Tomáš: 3–5 %.** Dnes **3,5 %**, tedy ve spodní polovině rámce, P&L +2,4 % v CZK. V portfoliu je to jediná polovodičová pozice (polovodiče 3 %), na AI capex je navázaný jen MU, takže koncentrace nehrozí. Bear by při dnešní váze ubral ~1,0 p. b. portfolia, bull přidal ~4,7 p. b. [Fakt/Odhad, `tools/portfolio.py` k 23. 12., Python]
- **Doporučení Tomáš:** držet. ⚡ **Ke zvážení přikoupit k ~4,5 %**, ale jen pod **~730 USD** (Buy hranice), nebo když FQ2 splní body „Potvrdí“ a cena bude do ~850 USD (≥ 13,5 % p. a.). Mezi ~875 a ~1 050 USD držet bez přikupování. Nad ~1 050–1 100 USD (base a vážený cíl) ke zvážení redukovat zpět k ~3 %. [Názor]
- **Michal: rámec 2–3,5 %.** Dnes **3,5 %** (P&L +10,3 %), tedy na horní hraně. Jeho portfolio je z 62 % ETF a MU s betou 2,46 patří k jeho nejvolatilnějším jednotlivým akciím. Navíc MU drží nepřímo v CSPX a SPYY. Doporučení: **držet, nepřikupovat**. Při růstu nad ~4 % váhy (nebo nad ~1 050 USD) ke zvážení zredukovat zpět k ~3 %. Bear by mu ubral ~1,0 p. b. [Názor, `tools/portfolio.py`]

## Krok 13 – katalyzátory a monitoring

| Kdy | Událost | Co sledovat | 🟢 Potvrdí | 🔴 Vyvrátí |
|---|---|---|---|---|
| do ~3. 1. 2027 | podpis, veto nebo kapesní veto balíku exportních kontrol (Export Controls Modernisation Act, MATCH) | rozsah pro paměti a zařízení, reakce Číny | veto, nebo podpis bez čínské odvety vůči MU | podpis + čínská odveta (zákaz MU, cla) nebo dopad nad jednociferné % TAM |
| 13.–14. 1. 2027 | dividenda, [AGM](https://web.quartr.com/m/events/819448) | equity plány (+35 mil. akcií), say-on-pay | schváleno bez překvapení | – |
| konec ledna 2027 | výsledky Samsungu a SK hynix za 4Q | ceny DRAM/HBM 1Q27, capex 2027, HBM4 podíly | ceny 1Q27 nahoru, capex discipline | capex 2027 výrazně nahoru, signály slev v HBM |
| únor–březen 2027 | smluvní ceny DRAM/NAND (TrendForce), GTC Nvidie | kontraktní ceny 1Q/2Q27, HBM obsah Rubin Ultra | DRAM dál nahoru | první q/q pokles smluvních cen DRAM |
| **17. 3. 2027** | [**FQ2 FY27**](https://web.quartr.com/m/events/839700) | tržby, marže, guidance FQ3, SCA, buyback, capex | viz laťky níže | viz laťky níže |
| 2. polovina 2027 | jednání o cenách a objemech HBM na 2028, náběh ID1, Tongluo, 1δ, G11 | ceny HBM 2028 proti 2027, podíl zasmluvněného FY28 | HBM 2028 vyprodané za vyšší ceny, FY28 ≥ 70 % zasmluvněno | ceny HBM 2028 dolů, Samsung bere podíl |
| 2028 | ID2, Japonsko, Apple Manassas | nabídka v odvětví vs. poptávka | ceny drží do 2H CY2028 | pokles cen v 1H CY2028 |

**Laťky FQ2 FY27 (17. 3. 2027):**
- **🟢 Potvrdí:** (1) tržby **≥ 68,0 mld.** (střed guidance), ideálně ≥ 69,5; (2) non-GAAP hrubá marže **≥ 86,5 %**; (3) guidance FQ3 tržby **≥ ~72 mld.** (konsenzus FY27 277,6 mld. potřebuje ve 2H ~146 mld., tedy ~73 za kvartál) při marži ≥ 86 %; (4) podíl zasmluvněných objemů FY28 **≥ 60 %** (z ~50 %), počet SCA ≥ 32 nebo RPO ≥ 180 mld.; (5) DIO **≤ 115 dní**; (6) buyback od 9. 12. celkem **≥ 30 mld. USD** (při ~4× zisku) a capex FY27 potvrzený do ~56 mld. [Názor]
- **🔴 Vyvrátí:** (1) tržby **< 66,5 mld.** (pod spodní hranou) nebo marže **< 85 %**; (2) guidance FQ3 tržeb **pod FQ2** (q/q pokles), nebo marže < 85 %; (3) ceny DRAM **q/q záporné** ve FQ2 nebo v guidance; (4) renegociace nebo zrušení SCA, pokles závazků ze záloh pod 41 mld., zasmluvněnost FY28 bez růstu; (5) DIO **> 125 dní**; (6) capex FY27 nad ~60 mld. nebo velký skok capexu FY28 bez krytí SCA. Definitivně by tezi rozbil pokles smluvních cen DRAM ve 2 kvartálech po sobě spolu s renegociací SCA. [Názor]

**KPI do dossieru:**
1. Non-GAAP hrubá marže (87 % = vrchol, < 85 % = varování).
2. Ceny DRAM a NAND q/q a bity (DRAM ceny ~+10 % ve FQ1).
3. HBM: ceny 2028, podíl MU (21 % CY Q3 2026, 23 % 2027E), HBM4/HBM4E/HBM5.
4. Zasmluvněnost a SCA (80 % FY27, ~50 % FY28; 29 SCA; závazky 41 mld.; RPO 172 mld.).
5. DIO (115 dní) a zásoby.
6. Capex FY27 (~52–56 mld. odhad, 1H ~24) a FCF.
7. Buyback (19 mld. do 17. 12.; zbývá 52 mld.) a počet akcií (~1,11 mld.).

**Cenové hranice:** pod ~730 USD je MU na hranici Buy (⚡ přikoupit ke zvážení u Tomáše). Mezi ~830 a ~875 USD vážený výnos klesá k 12–15 % p. a. Nad ~1 050–1 100 USD je cena na base a váženém cíli (redukovat ke zvážení). [Odhad, Python]

## Krok 14 – zdroje

- **Quartr:** [firma](https://web.quartr.com/m/companies/5199) · [FQ1 FY27 event, transcript a souhrn (17. 12. 2026)](https://web.quartr.com/m/events/832670) · [FQ1 FY27 financials (8-K)](https://web.quartr.com/m/documents/5267754) · [10-Q FQ1 FY27](https://web.quartr.com/m/documents/4210925) · [FQ4 FY26 event](https://web.quartr.com/m/events/699706) · [FY26 financials](https://web.quartr.com/m/documents/4110514) · [FQ4 FY26 financials](https://web.quartr.com/m/documents/4110513) · historické FY15–FY25 (odkazy v kroku 4) · [UBS konference 1. 12.](https://web.quartr.com/m/events/801563) · [TomorrowX 18. 11.](https://web.quartr.com/m/events/801555) · [AGM 14. 1. 2027](https://web.quartr.com/m/events/819448) · [proxy 23. 12.](https://web.quartr.com/m/events/848481) · [FQ2 FY27 (17. 3. 2027)](https://web.quartr.com/m/events/839700)
- **Research log a repo:** log 2026-12 (GS 3. 12. a 4. 12., MS 7. 12. a 8. 12., MS Credit 18.–20. 12., SG 7. 12. a 17. 12., BCA 9. 12. a 18. 12., Gavekal 2. 12. a 21. 12., Hawkeye 17.–21. 12.), log 2026-11 (GS 19. a 20. 11., MS 8. 11., BCA 19. 11.), `research/themes.md` (#semis-cycle, #ai-capex), `research/house-views.md`, `companies/MU/dossier.md`, `briefs/market/2026-12-21.md`, `config/portfolio.yaml`, `state/prices.json`, `tools/portfolio.py`
- **Cena, konsenzus, statistiky:** [StockAnalysis – statistiky](https://stockanalysis.com/stocks/mu/statistics/) · [StockAnalysis – forecast](https://stockanalysis.com/stocks/mu/forecast/) · [StockAnalysis – přehled](https://stockanalysis.com/stocks/mu/) · [TIKR 19. 12. (FY28 konsenzus, Omdia, Wells Fargo)](https://www.tikr.com/blog/about-half-of-our-volume-for-fiscal-2028-is-already-contracted-says-microns-ceo-the-2028-bears-have-less-room)
- **Peers a trh:** [24/7 Wall St – SK hynix 14. 12.](https://247wallst.com/investing/2026/12/14/sk-hynix-beats-tsmc-on-valuation-why-memory-cyclicality-still-scares-wall-street/) · [TIKR – Sandisk vs. Micron 3. 12.](https://www.tikr.com/blog/sandisk-sells-only-nand-micron-leans-on-hbm-so-why-do-the-two-stocks-trade-in-lockstep) · [Korea Times / Counterpoint – HBM podíly Q3 2026](https://koreatimes.co.kr/business/tech-science/20261213/gap-between-sk-samsung-in-hbm-market-share-narrows-to-single-digits) · [Counterpoint – HBM 2027](https://counterpointresearch.com/en/insights/hbm-2027-samsung-shipment-share-lead)
- **Politika a governance:** [SCMP – exportní kontroly 22. 12.](https://scmp.com/news/china/diplomacy/article/3378908/us-congress-passes-sweeping-chip-export-controls-targeting-china-pending-trumps-signature) · [FourWeekMBA – prodeje insiderů 2026](https://fourweekmba.com/ai-micron-insiders-sold-333m-of-mu-in-2026-same-shares-now-353m/) · [Investing – BNP 24. 11.](https://www.investing.com/news/analyst-ratings/bnp-paribas-exane-downgrades-micron-stock-rating-on-2028-demand-risks-93CH-5047868) · [Fool – Bernstein 7. 12.](https://www.fool.com/investing/2026/12/07/here-is-why-micron-stock-fell-today/)
- **Nedostupné nebo neověřené v tomto běhu:** aktuální RSI 14 (jen k 18. 12.), forward P/E Samsungu, statistiky Sandisku z data (stránka StockAnalysis SNDK nedostupná), auditor, konsenzus k FQ4 FY26, přesný počet akcií po buybacku (odhad 1,11 mld.), přesná výše vratných záloh v rozvaze (41 mld. jsou závazky celkem, většinou hotovost), čínská omezení MU z roku 2023, datum downgradu Wells Fargo (kolem 18. 12.).

## Krok 15 – uložení

`[Analýza uložena: companies/MU/deep-dive-v1.md]` · dossier aktualizován (teze, scénáře, KPI, katalyzátory, signál, odkaz na v1). Zápis `last_deep_dive` do `universe.yaml`, odebrání z `deep_dive_queue` a nový záznam v `refresh_queue` (`state/state.json`) nechávám na hlavním běhu. Návrh: MU do `refresh_queue` s termínem po FQ2 FY27 (18. 3. 2027), dřív při podpisu exportních kontrol s čínskou odvetou, při prvním q/q poklesu smluvních cen DRAM nebo při ceně pod ~730 USD.
