# Deep dive: thyssenkrupp Marine Systems (TKMS) – v1 – 14. 12. 2026

_Claude Doc: https://claude.ai/artifact/DkgW2BJsARzjUV9TLd4nXm_

## Verdikt

- **Signál:** 🟡 **Sledovat: držet, nepřikupovat.** Přikoupit je ke zvážení až pod ~77 EUR, nebo po podpisu Kanady či Indie, pokud zůstane marže nad 7 %. Žádný ⚡ přímo na TKMS. Koncentraci řeš přes TKA (viz krok 12). [Názor]
- **Teze v jedné větě:** Sell-side (cíle 115–140 EUR) čte TKMS jako stroj na backlog s 9 lety tržeb. Tempo konverze ale určuje kapacita loděnic (Wismar naplno až 2028, kanadské ponorky do roku 2043), ne poptávka. Cena 86 EUR už počítá s tržbami kolem 6 mld. EUR v FY 2032/33 (reverse DCF) a s Kanadou i Indií. Edge proto vidím v marži (dobíhají staré ponorky, Atlas a zbraně), ne v růstu tržeb. [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 12/2028 = EV/EBIT × adj. EBIT FY 28/29 + čistá finanční pozice + dividendy):** bear **56,6 EUR** (−34 %, 25 %) · base **99,2 EUR** (+15 %, 50 %) · bull **137,2 EUR** (+60 %, 25 %). **Vážený cíl 98,1 EUR = +14 % za 2 roky, ~6,8 % p. a.** [Odhad, Python]
- **Požadovaný výnos 11–13 % p. a.** Vážený výnos je pod spodní hranicí. Laťku 11 / 12 / 13 % splňuje cena pod ~79,6 / 78,2 / 76,8 EUR. Hranice Buy (+50 % váženě) je ~65 EUR. [Odhad, Python]
- **Velikost pozice:** přímá váha **4,1 %** (rámec 3–5 %). Přes TKA (TKMS ≈ 43 % jeho market capu) ale Tomáš drží dalších ~5,3 %, takže **efektivní expozice na TKMS je ~9,4 %** a obrana celkem 27 % > limit 25 %. Po redukci TKA k ~8 % (TKA v2) klesne efektivní expozice na ~7,5 %, tedy do rámce. Michal TKMS nedrží. [Odhad, `tools/portfolio.py`, Python]
- **Co rozhodne:** podpis Kanady (až 12 ponorek) a Indie P75(I) před CMD 9.–10. 6. 2027, Q1 26/27 (10. 2. 2027: marže nad 7 %), nové střednědobé cíle na CMD a náběh Wismaru (plný provoz do 2028).

_Verze v1, předchozí verze neexistuje. Cena pro výpočty **86,00 EUR** (Xetra close 11. 12. 2026, `state/prices.json`; 14. 12. dopoledne 85,20–86,00 EUR na [boerse.de](https://www.boerse.de/aktien/TKMS-Aktie/DE000TKMS001)). Váhy z `tools/portfolio.py` k 11. 12. (kurzy ČNB 11. 12.). Výpočty v `companies/TKMS/valuation-v1.py`. Fiskální rok TKMS končí 30. 9., takže FY 25/26 = říjen 2025 až září 2026._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Aerospace & Defense. Námořní obrana: konvenční ponorky (212CD, 214, 218), hladinová plavidla (MEKO, F128), ATLAS ELEKTRONIK (sonary, torpéda, námořní zbraně) [Fakt] | [Quartr](https://web.quartr.com/m/companies/21594) |
| Země HQ, listing | Kiel, Německo. XETRA od 20. 10. 2025 (spin-off z thyssenkrupp 20:1), MDAX od 22. 12. 2025, ISIN DE000TKMS001 [Fakt] | [thyssenkrupp](https://www.thyssenkrupp.com/en/newsroom/press-releases/pressdetailpage/thyssenkrupp-ag-announces-planned-date-for-stock-market-listing-of-tkms-308582), [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-wachstumschancen-sichern-852691) |
| Cena, 52W low–high | **86,00 EUR** (close 11. 12.); 52W 64,00–105,40 EUR (Tradegate) [Fakt] | [boerse.de](https://www.boerse.de/aktien/TKMS-Aktie/DE000TKMS001), [Börse Online](https://www.boerse-online.de/aktie/tkms-de000tkms001.html) |
| Market cap / EV | **5,46 mld. EUR** (63,52 mil. akcií). EV po odečtení čisté finanční pozice 1,35 mld. vč. penzí: **4,12 mld. EUR** [Fakt/Odhad, Python] | [Quartr](https://web.quartr.com/m/events/401365) |
| Free float / insideři | thyssenkrupp 51 %, Krupp-Stiftung ~10 % (akcie z rozdělení svého podílu v TKA), free float ~39 % [Fakt/Odhad] | [Wikipedia](https://en.wikipedia.org/wiki/TKMS) |
| Tržby FY 25/26 | **2,697 mld. EUR (+24 %)** [Fakt] | [Quartr](https://web.quartr.com/m/sources/s51535953431) |
| Marže FY 25/26 | hrubá 18,6 % (501/2 697), adj. EBIT **6,5 %** (176 mil.), reportovaný EBIT 5,8 % (157 mil.), FCF 11,3 % (304 mil.), čistá 3,9 % (106 mil. na akcionáře) [Fakt, výpočet] | [Quartr financials](https://web.quartr.com/m/documents/3685647) |
| Net debt / EBITDA | Čistá hotovost. Net financial position **1,347 mld. EUR** (likvidita 1,73 mld., dluh 39 mil., penze 344 mil.). Provozní NWC −1,7 mld. díky zálohám [Fakt] | [Quartr](https://web.quartr.com/m/sources/s53239947999) |
| Násobky | P/E trailing 51,5×, na konsenzus FY 26/27 33,7× a FY 27/28 25,4×. EV/adj. EBIT trailing 23,4× [Odhad, Python] | [Börse Online](https://www.boerse-online.de/aktie/tkms-de000tkms001.html) |
| CEO / CFO | Oliver Burkhard (CEO), Paul Glaser (CFO); předseda dozorčí rady Volkmar Dinstuhl [Fakt] | [Quartr call](https://web.quartr.com/m/events/401365), [Wikipedia](https://en.wikipedia.org/wiki/TKMS) |
| IR | [tkms.com/investor-relations](https://www.tkms.com/en/investor-relations) | – |
| Konsenzus | Bernstein Outperform 115 EUR (potvrzeno 7. 12.), Deutsche Bank Buy 115 EUR (9. 12.), mwb Buy 140 EUR (18. 11.). Konsenzus FY 26/27: tržby 2,90 mld., EPS 2,55 EUR, dividenda 0,90 EUR [Fakt] | [Deutsche Börse](https://live.deutsche-boerse.com/nachrichten/ANALYSE-FLASH-Bernstein-belaesst-TKMS-auf-Outperform---Ziel-115-Euro-7dec118d-18e0-4117-944e-f388bdb9a5eb), [aktiencheck](https://aktiencheck.de/artikel/tkms-aktie-mdax-gewinner-des-tages-2026-12-09), [Börse Online](https://www.boerse-online.de/aktie/tkms-de000tkms001.html) |
| Denní likvidita | Xetra 7. 12. (den výsledků) 320 tis. ks ≈ 26 mil. EUR. Průměr nedohledán. Při free floatu ~2,1 mld. EUR **průměrná** pro MDAX mid cap [Fakt/Odhad] | [aktiencheck](https://aktiencheck.de/aktien/tkms-aktie) |
| RSI 14 | nedohledán (chybí denní řada). 10. 12. akcie překročila 100denní průměr [Fakt] | [boerse.de](https://www.boerse.de/aktien/TKMS-Aktie/DE000TKMS001) |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** pozice ze spin-offu thyssenkruppu (říjen 2025), nákupní cena 0. Celých 2,757 ks na t212_tomas je zisk. Do fronty deep dive šla jako největší dosud neanalyzovaná Tomášova pozice. [Fakt, `config/portfolio.yaml`]
- **Proč je cena tam, kde je:** po výsledcích 7. 12. akcie spadla o 5,2 % na 80,90 EUR (intraday až 77,80), protože trh zklamal výhled tržeb FY 26/27 jen +2 až +5 %. Do 10. 12. se vrátila na 87,20 EUR díky sektoru (Putinovo oznámení zbrojení v Kaliningradu) a podpoře DB a Bernsteinu. [Fakt, [investing.com](https://de.investing.com/news/stock-market-news/tkmsaktie-rekordjahr-mit-246-mrd-euro-auftragen--der-ausblick-bremst-3801945), [aktiencheck](https://aktiencheck.de/artikel/tkms-aktie-mdax-gewinner-des-tages-2026-12-10)] Od maxima 105,40 EUR je akcie −18 %, za 12 měsíců ale zhruba +19 %. [Fakt, [aktiencheck](https://aktiencheck.de/aktien/tkms-aktie)]
- **Trh firmy:** management odhaduje dosažitelný trh (ponorky, hladinová plavidla, elektronika) na 37 mld. EUR v 2025 a 82 mld. EUR v 2033, tedy ~10 % ročně. Obranné rozpočty NATO podle něj porostou do 2033 o ~5 % ročně. [Fakt, [Quartr](https://web.quartr.com/m/sources/s66889051803), [Quartr](https://web.quartr.com/m/sources/s256204879581099601512)] Trh se podle CEO přesunul od kupujícího k prodávajícímu a úzkým hrdlem je kapacita loděnic. [Fakt, [Quartr](https://web.quartr.com/m/sources/s256391476321414415098)]
- **Výhled:** Německo zrušilo F126 a objednalo 8 fregat MEKO A-200 DEU (F128) a v roce 2027 má rozhodnout o F127. Kanada vybrala TKMS jako preferovaného dodavatele až 12 ponorek. Indie jedná už jen s dvojicí MDL–TKMS. [Fakt, [Wikipedia](https://en.wikipedia.org/wiki/TKMS), [Quartr](https://web.quartr.com/m/sources/s59492875091), [Quartr](https://web.quartr.com/m/sources/s295952058363525141067)]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Sell-side je jednotný Buy s cíli 115–140 EUR. Argumentuje rekordním backlogem 24,6 mld. EUR (9× tržeb), trhem prodávajícího a pipeline (Kanada, Indie, F127), která může backlog dál výrazně zvednout (mwb čeká po 2. tranši F128 téměř 30 mld.). Výhled tržeb FY 26/27 bere jako konzervativní. [Fakt, [Quartr](https://web.quartr.com/m/sources/s251905207762140460431), [trading-treff](https://trading-treff.de/trading/tkms-aktie-analysten-sehen-tiefstapelei)] Konsenzus má tržby FY 26/27 2,90 mld. EUR, tedy **nad horní hranicí guidance** (2,83 mld.), a FY 27/28 3,51 mld. (+21 %). [Fakt/Odhad, [Börse Online](https://www.boerse-online.de/aktie/tkms-de000tkms001.html), Python]

**Co si myslím já:** Backlog není úzké hrdlo, tím je kapacita. Management to říká sám: nechce stavět „cihly a kameny“ do zásoby a chce růst stabilně s trhem. Kanadská ponorka č. 12 má přijít až v roce 2043. Wismar bude naplno až v roce 2028 (počet lidí ~600 → 1 500). [Fakt, [Quartr](https://web.quartr.com/m/sources/s64727683420853592187821), [Quartr](https://web.quartr.com/m/sources/s82157419077044969983092), [Quartr](https://web.quartr.com/m/sources/s326505804002942379790)] Velké nové zakázky proto prodlužují backlog do 2040. letech, ale tempo tržeb do 2029 mění jen málo. Reverse DCF ukazuje, že 86 EUR potřebuje ~14% roční růst tržeb do FY 32/33 při 9% marži (~6,2 mld. EUR). To je víc než tempo trhu podle managementu (~10 %). [Odhad, Python]

**Kde je trh vedle (a kde je edge):** Riziko je u tržeb. Sell-side je na FY 26/27–27/28 nad tím, co kapacita a guidance unesou. Upside je u marže. Staré ztrátové ponorky dobíhají do konce dekády, nové 212CD mají podle CFO „velmi dobrou“ marži a materiálové balíčky (Indie) ještě vyšší. ATLAS má díky velké zakázce na torpéda vyšší vytížení. [Fakt, [Quartr](https://web.quartr.com/m/sources/s85957647391442306388592), [Quartr](https://web.quartr.com/m/sources/s52445507008377591011130)] Pokud adj. EBIT marže dojde k 9 %+ do FY 28/29 (bull), zisk roste rychleji než tržby a cena 135 EUR je reálná. Base ale počítá jen s 8,3 %.

**Závěr:** Vůči sell-side mám variant perception: tržby rostou pomaleji, marže rychleji. Vůči **ceně** je edge slabý, protože 86 EUR už zaplatilo podpis Kanady i Indie. Analýza pokračuje, conviction je ale nízká až střední a teze je spíš „držet za správnou cenu“ než „kupovat“. [Názor]

## Krok 3 – byznys model

**Co firma dělá:** TKMS navrhuje a staví konvenční (nejaderné) ponorky a fregaty a přes ATLAS ELEKTRONIK dodává sonary, torpéda, námořní zbraně a bojové systémy. Vlastní loděnice jsou Kiel (HDW) a Wismar, ATLAS sídlí v Brémách. Ocelové trupy fregat staví subdodavatelé (Rönner/Stahlbau Nord v Bremerhavenu), což šetří vlastní kapacitu. [Fakt, [Wikipedia](https://en.wikipedia.org/wiki/TKMS), [Quartr](https://web.quartr.com/m/sources/s77681443463244254585594)] Podle kanadského premiéra dodává TKMS ponorky více než třetině členů NATO. [Fakt, [ABC/AP](https://abcnews.com/International/wireStory/canada-selects-germanys-thyssenkrupp-build-submarine-fleet-boosts-134529876)]

**Segmenty FY 25/26:**

| Segment | Tržby (mil. EUR) | r/r | Adj. EBIT (mil.) | Marže | Order intake | Poznámka |
|---|---|---|---|---|---|---|
| Submarines | 1 403 | +23 % | 71 | 5,1 % (z 1,4 %) | ~1,4 mld. [Odhad, dopočet] | dobíhají staré zakázky, předány 3 legacy ponorky |
| Surface Vessels | 650 | +29 % | 49 | 7,5 % (z 10,2 %) | 5,079 mld. | 1. dávka F128. Loni jednorázové zisky přes 50 mil. |
| ATLAS ELEKTRONIK | 843 | +19 % | 84 | 10,0 % (z 8,9 %) | 2,533 mld. | velká zakázka na torpéda |
| **Skupina** | **2 697** | **+24 %** | **176** | **6,5 %** | **9,033 mld. (BtB 3,3×)** | backlog 24,6 mld. (+35 %) |

Zdroj: [Quartr – Submarines](https://web.quartr.com/m/sources/s60027126055), [Surface](https://web.quartr.com/m/sources/s48192889847), [ATLAS](https://web.quartr.com/m/sources/s53191901087), [skupina](https://web.quartr.com/m/sources/s45351299951). Součet segmentů přesahuje skupinu o konsolidaci. [Fakt]

**Jak vydělává:** Dlouhé vládní kontrakty se zálohami (Indie počítá s první ponorkou 7 let po podpisu, [ThePrint](https://theprint.in/defence/centre-okays-mazagon-dock-german-maker-thyssenkrupps-bid-for-multi-billion-dollar-submarine-deal/2458495)) a milníkovými platbami. Výsledkem je záporný pracovní kapitál (−1,7 mld. EUR) a velká hotovost, ale i kolísavé FCF podle milníků. Tržby se uznávají podle postupu prací, takže marže závisí na tom, jaký mix zakázek se zrovna staví. [Fakt, [Quartr](https://web.quartr.com/m/sources/s53239947999), [Quartr](https://web.quartr.com/m/sources/s85957647391442306388592)] Rozšíření kapacity (Wismar, výroba zbraní) platí z velké části zákazníci. Capex tedy podle CFO cílům FCF neublíží. [Fakt, [Quartr](https://web.quartr.com/m/sources/s82307892090597983698144)]

**Sektorové metriky (obrana: backlog, book-to-bill):**
- Backlog **24,6 mld. EUR = 9,1× tržeb** FY 25/26. Po 2. tranši F128 (podepsána po 30. 9.) ~28–29 mld. [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s251905207762140460431)]
- Book-to-bill **3,3×** (order intake 9,0 mld.) díky F128, dvěma dalším norským 212CD a torpédům. [Fakt, [Quartr](https://web.quartr.com/m/sources/s45351299951)]
- Kapacita: Kiel má „nejvyšší výstup a nejplnější dům v historii“, Wismar první řez oceli 29. 9. 2026, investice přes 200 mil. EUR včas a v rozpočtu, plný provoz do 2028. [Fakt, [Quartr](https://web.quartr.com/m/sources/s71042018547733271509953), [Quartr](https://web.quartr.com/m/sources/s242944744106930196761)]
- Pracovní síla: 60 tis. žádostí o práci za rok, zaměstnanců 9 748 (30. 9. 2026). [Fakt, [Quartr](https://web.quartr.com/m/sources/s71042018547733271509953), [Wikipedia](https://en.wikipedia.org/wiki/TKMS)]

**Moat:** Silný. Konvenčních ponorek s AIP umí ve velkém v Evropě jen pár loděnic (TKMS, Naval Group, Saab Kockums, Navantia S-80), mimo Evropu Hanwha Ocean. TKMS je podle vlastních slov světová jednička v nejaderných ponorkách. [Fakt/Názor, [Börse Online/dpa](https://www.boerse-online.de/dpa-afx/roundup-marinesparte-von-thyssenkrupp-soll-selbststaendig-werden-463518.html)] Platforma 212CD je společná pro Německo a Norsko a s Kanadou by šlo o flotilu až 24 lodí. Výcvik, servis a upgrady se tak budou sdílet desítky let. [Fakt, [Naval News](https://www.navalnews.com/naval-news/2026/07/canada-selects-tkms-cpsp-submarine-project/)] Slabinou moatu je kapacita. Kdo nedodá včas, prohraje: Kanada má jako zálohu Hanwhu. [Fakt, [defence-industry.eu](https://defence-industry.eu/canadian-patrol-submarine-project-prime-minister-confirms-germanys-tkms-as-preferred-supplier/)]

**Partnerství na kapacitu:** MoU s Navantií (Španělsko) míří hlavně na 209NG, které Kiel ani Wismar v rozumném čase nepostaví. Rámec chtějí uzavřít do konce 2026. Fincantieri je podle CEO o 3–6 měsíců pozadu. Brazílie: rozšíření programu fregat Tamandaré. [Fakt, [Quartr](https://web.quartr.com/m/sources/s64548938339120407353500), [Quartr](https://web.quartr.com/m/sources/s59468974450987013747748), [Defense Post](https://thedefensepost.com/2026/07/27/tkms-navantia-submarine-partnership/)]

**Produkt a pověst:** Kanada popsala 212CD jako jednu z nejtišších ponorek na světě. Výběr TKMS proti Hanwze odůvodnila ověřenou platformou a vhodností pro Arktidu. [Fakt, [defence-industry.eu](https://defence-industry.eu/canadian-patrol-submarine-project-prime-minister-confirms-germanys-tkms-as-preferred-supplier/), [ABC/AP](https://abcnews.com/International/wireStory/canada-selects-germanys-thyssenkrupp-build-submarine-fleet-boosts-134529876)] Stinné stránky: turecký kontrakt na 6 ponorek 214 z roku 2009 má zatím 2 předané lodě a izraelská zakázka Dakar z roku 2017 skončila korupčním vyšetřováním. [Fakt, [Wikipedia](https://en.wikipedia.org/wiki/TKMS)] V Kielu IG Metall 2026 vyhlásila 24hodinovou výstražnou stávku. [Fakt, [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-ig-metall-macht-druck-in-kiel-967796)]

## Krok 4 – finance

| FY (do 30. 9.) | Tržby (mil. EUR) | r/r | Adj. EBIT | Marže | Čistý zisk | EPS (EUR) | OCF | FCF |
|---|---|---|---|---|---|---|---|---|
| 23/24 | 1 990 | – | – | – | ~90 | 1,31 | – | – |
| 24/25 | 2 171 | +9 % | 131 | 6,0 % | 108 | 1,65 | 948 | 784 |
| 25/26 | **2 697** | **+24 %** | **176** | **6,5 %** | 113 (106 na akcionáře) | **1,67** | 525 | **304** |
| 26/27 guidance | 2 751–2 832 | +2 až +5 % | ≥193–198 | >7,0 % | – | konsenzus 2,55 | – | 3letý kumulativ >400 od FY 25/26 |

Zdroj: [Quartr FY 25/26](https://web.quartr.com/m/sources/s51535953431), [Quartr guidance](https://web.quartr.com/m/sources/s56077420293), [Quartr FCF](https://web.quartr.com/m/sources/s80034799892), [Quartr financials](https://web.quartr.com/m/documents/3685647), FY 23/24 a konsenzus [Börse Online](https://www.boerse-online.de/aktie/tkms-de000tkms001.html). FCF 24/25 je podle srovnání v aktuální zprávě 784 mil. Quartr standardizovaná data uvádějí 943 mil. (carve-out úpravy). [Fakt]

**Kvalita zisku:**
- Adj. EBIT FY 25/26 **obsahuje ~21 mil. EUR** nákladů spin-offu a nové struktury (hlavně daň z nemovitostí 12–13 mil.). Bez nich by marže byla ~7,3 % už letos. [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s332771012084271726982), [Quartr](https://web.quartr.com/m/sources/s329518220737940819791)] Analytik DB se na callu ptal přesně na tohle: guidance „>7 %“ tak znamená **skoro nulové podkladové zlepšení**, nebo hodně konzervativní start. CFO jmenoval jako tahouny F128, dobíhání starých ponorek a zbraně v ATLASu, segmentovou guidance ale nedává. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s85785094169968562042812), [Quartr](https://web.quartr.com/m/sources/s82578516576732666106171)]
- Surface Vessels měly loni jednorázové zisky přes 50 mil. EUR (FX, rozpouštění rezerv). Pokles marže 10,2 → 7,5 % je proto hlavně efekt srovnávací základny. [Fakt, [Quartr](https://web.quartr.com/m/sources/s243601221817155547160)]
- Ponorky: skok marže o 3,7 pb se podle CFO každý rok opakovat nebude. Segment ale má dál zavírat mezeru k hladinovým plavidlům a časem ji překonat. [Fakt, [Quartr](https://web.quartr.com/m/sources/s85957647391442306388592)]

**Konverze na FCF:** FCF 304 mil. = 2,7× čistého zisku. Táhly ho zálohy a milníky ve 4Q (9M −204 mil., 4Q ~+508 mil.). [Fakt, [Quartr](https://web.quartr.com/m/sources/s270113481388026887812)] Cíl „>400 mil. kumulativně za 3 roky od FY 25/26“ je po letošních 304 mil. nízká laťka. Na FY 26/27 a 27/28 dohromady zbývá ~100 mil. To naznačuje, že management čeká **nízké FCF** (capex 300 mil., čerpání záloh) a nové FCF cíle dá až na CMD. [Odhad, [Quartr](https://web.quartr.com/m/sources/s56077420293)]

**Přechodné vs. strukturální:** Přechodné: náklady spin-offu (~21 mil.), loňské jednorázovky v Surface, timing záloh ve FCF a capex Wismaru. Strukturální: dobíhání legacy ponorek (do konce dekády), F128 v produkci, ATLAS zbraně a kapacitní strop do 2028. [Názor]

## Krok 5 – alokace kapitálu

- **Dividenda:** návrh **0,70 EUR** na akcii (44,5 mil. EUR, výplata 42 % zisku), politika 30–50 % s ohledem na FCF. Výplata po AGM 2027. Dividendový výnos 0,8 %. [Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s302671335196096759271)]
- **Capex:** FY 25/26 netto **221 mil. (8,2 % tržeb)**, FY 26/27 **~300 mil.** (Wismar rychleji, výroba námořních zbraní). Pak postupně k ~4 % tržeb. Podle CFO je capex z velké části placen zákazníky. Případný kanadský program by capex nezvedl, nebo by šel na účet zákazníka. [Fakt, [Quartr](https://web.quartr.com/m/sources/s298275976939834379847), [Quartr](https://web.quartr.com/m/sources/s82307892090597983698144), [Quartr](https://web.quartr.com/m/sources/s51861652208037852952077)]
- **M&A:** dokoupení zbývajících aktiv ze spin-offu snížilo likviditu dočasně o ~280 mil. EUR. V lednu 2026 TKMS podal nezávaznou nabídku na German Naval Yards Kiel, výsledek není znám. Implikovaný násobek nelze spočítat (cena nezveřejněna). [Fakt, [Quartr](https://web.quartr.com/m/sources/s270113481388026887812), [Wikipedia](https://en.wikipedia.org/wiki/TKMS)]
- **Buyback:** žádný. Hotovost je z velké části zákaznická (zálohy), takže buyback je nepravděpodobný. [Názor]
- **Hodnocení:** Disciplinovaná a opatrná alokace, hlavně do kapacity placené zákazníky. Management záměrně odmítá „předinvestovat“. Pro akcionáře to znamená nízké riziko, ale i pomalejší růst. [Názor]

## Krok 6 – rozvaha

| Položka (30. 9. 2026) | Hodnota | Zdroj |
|---|---|---|
| Likvidita | 1,730 mld. EUR | [Quartr](https://web.quartr.com/m/sources/s53239947999) |
| Finanční dluh | 39 mil. EUR | tamtéž |
| Penze | 344 mil. EUR | tamtéž |
| **Net financial position** | **+1,347 mld. EUR (≈ 21 EUR na akcii)** | tamtéž, Python |
| Provozní NWC | −1,7 mld. EUR (zálohy zákazníků) | [Quartr](https://web.quartr.com/m/sources/s298275976939834379847) |
| Vlastní kapitál / aktiva | 1,122 / 6,089 mld. EUR (18,4 %) | [Wikipedia](https://en.wikipedia.org/wiki/TKMS) |
| Nečerpaná RCF | 300 mil. EUR | dossier ([Quartr Q3](https://web.quartr.com/m/sources/s44420019370)) |

**Čtení:** Bez dluhu, net debt/EBITDA je záporný (~−5× EBITDA 255 mil.). Hotovost je ale krytá zálohami: kdyby backlog přestal růst a zálohy se spotřebovaly, část hotovosti zmizí. Proto ve scénářích počítám s čistou finanční pozicí, ne s celou likviditou, a v bear ji snižuji na 1,25 mld. Nízký vlastní kapitál (18 %) je u loděnic s velkými zálohami normální. Riziko jsou spíš rezervy na ztrátové zakázky než dluh. [Fakt/Názor, Python]

## Krok 7 – vlastnická struktura a governance

| Akcionář | Podíl | Poznámka |
|---|---|---|
| thyssenkrupp AG (přes holding) | 51 % | strategický většinový akcionář, TKMS plně konsoliduje |
| Alfried Krupp von Bohlen und Halbach-Stiftung | ~10 % | akcie z rozdělení svého podílu v TKA |
| Free float | ~39 % | MDAX od 22. 12. 2025 |

Zdroj: [thyssenkrupp](https://www.thyssenkrupp.com/en/newsroom/press-releases/pressdetailpage/supervisory-board-of-thyssenkrupp-ag-approves-executive-board's-plans-for-a-stand-alone-solution-for-the-marine-business-miguel-lopez's-ceo-contract-extended-by-five-years-298873), [Wikipedia](https://en.wikipedia.org/wiki/TKMS), [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-wachstumschancen-sichern-852691). [Fakt/Odhad]

- **Forma KGaA:** TKMS AG & Co. KGaA je komanditní společnost na akcie. Akcionáři mají kmenové „Kommanditaktien“ a řízení drží komplementář. Minoritní akcionáři mají menší vliv než v běžné AG. U firmy s 51% vlastníkem to prakticky nic nemění, ale převzetí třetí stranou je velmi obtížné. [Fakt/Názor, [Linklaters](https://www.linklaters.com/about-us/news-and-deals/deals/2025/august/linklaters-advises-thyssenkrupp-comprehensively-on-the-spin-off-of-its-marine-business)]
- **Práva německého státu:** podle předběžné dohody s thyssenkruppem z července 2025 má stát právo schválit prodej podílu 25 % a víc a předkupní právo, pokud thyssenkrupp prodává třetí straně 5 % a víc. [Fakt, [Wikipedia](https://en.wikipedia.org/wiki/TKMS)] Prodej balíku do trhu nebo finančnímu investorovi je tím omezený. Na druhou stranu je reálná varianta, že stát část podílu odkoupí. [Názor]
- **Overhang thyssenkruppu:** TKA má na holdingu po FY 25/26 jen ~1,96 mld. EUR hotovosti a ocel pálí peníze (TKA v2). Podíl 51 % v TKMS má tržní hodnotu ~2,8 mld. EUR a je to jeho nejlikvidnější aktivum. Zatím tvrdí, že zůstane strategickým většinovým akcionářem. Tlak na prodej ale s každým horším rokem oceli roste. [Fakt/Odhad, `companies/TKA/deep-dive-v2.md`, [thyssenkrupp](https://www.thyssenkrupp.com/en/newsroom/press-releases/pressdetailpage/thyssenkrupp-ag-announces-planned-date-for-stock-market-listing-of-tkms-308582)]
- **Transakce se spřízněnými stranami:** dokoupení zbývajících aktiv ze spin-offu od skupiny thyssenkrupp za ~280 mil. EUR v FY 25/26. Podmínky ve zdrojích nejsou. Ověřit ve výroční zprávě (related parties). [Fakt, [Quartr](https://web.quartr.com/m/sources/s270113481388026887812)]
- **Management:** CEO Oliver Burkhard (dřív personální ředitel TKA), CFO Paul Glaser, COO Andreas Görgen (mezinárodní partnerství). Podle médií přichází Christian Ellsiepen z RWE, roli zdroj neuvádí. Burkhard opakovaně zdůrazňuje, že nechce guidance opravovat směrem dolů („moje měna je důvěra“). Za první rok guidance dvakrát zvýšil a splnil horní konec. [Fakt, [Quartr](https://web.quartr.com/m/sources/s64727683420853592187821), [Börse Online/dpa](https://www.boerse-online.de/dpa-afx/roundup-deutschlands-groesste-marinewerft-tkms-wird-eigenstaendig-463637.html), [Navalnews](https://www.navalnews.com/naval-news/2026/07/tkms-and-navantia-advance-strategic-submarine-partnership-with-ambition-to-establish-joint-collaboration-framework-by-year-end/), [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-ellsiepen-wechselt-von-rwe-954647), [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-gewinnmitnahmen-trotz-rekordjahr-969712)]
- **Historie compliance:** izraelská zakázka Dakar (2017) vedla ke korupčnímu vyšetřování, vyšetřovací komisi a trestnímu stíhání. [Fakt, [Wikipedia](https://en.wikipedia.org/wiki/TKMS)]
- **Insider trading, auditor:** transakce managementu za posledních 12 měsíců jsem nedohledal. Auditor ani jeho změna ve zdrojích nejsou. Doplnit z výroční zprávy. [Fakt]
- **Odbory:** IG Metall drží v Kielu silnou pozici (24hodinová výstražná stávka 2026). U firmy, kde roste počet lidí o stovky ročně, jde o tlak na mzdy. [Fakt/Názor, [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-ig-metall-macht-druck-in-kiel-967796)]

**Závěr:** Governance je typicky německá „státní strategická“: stabilní, ale s omezenými právy minority a se stálým otazníkem nad tím, co thyssenkrupp se svými 51 % udělá. Pro Tomáše platí dvojí expozice: TKA i TKMS. [Názor]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní alternativa v EUR (široký evropský nebo globální akciový index) ~7–8 % ročně na horizontu 2–3 let. Stejný základ používá deep dive RHM. [Odhad]

**Faktory specifické pro TKMS:**

1. **Exekuce fixně oceněných projektů (↑ +1,5 až +2 pb):** loďařství má historii zpoždění a překročených rozpočtů. U TKMS je příkladem turecký program 214 (od 2009 dvě předané lodě ze šesti). Ponorky mají podle CEO „nulovou toleranci“ a dlouhé testy, takže každé zpoždění se táhne roky. [Fakt/Názor, [Wikipedia](https://en.wikipedia.org/wiki/TKMS), [Quartr](https://web.quartr.com/m/sources/s62611172069868895314614)]
2. **Binární tendry a politika (↑ +0,5 až +1 pb):** Kanada, Indie a F127 jsou rozhodnutí vlád bez pevných termínů. Kanada má v záloze Hanwhu, F127 závisí na Bundestagu. [Fakt, [Quartr](https://web.quartr.com/m/sources/s365667403228659448466), [defence-industry.eu](https://defence-industry.eu/canadian-patrol-submarine-project-prime-minister-confirms-germanys-tkms-as-preferred-supplier/)]
3. **Struktura vlastnictví (↑ +0,5 pb):** 51 % thyssenkruppu s finančním tlakem v oceli, KGaA a předkupní právo státu. Overhang i omezený takeover premium. [Názor]
4. **Viditelnost a rozvaha (↓ −1 až −1,5 pb):** backlog 9× tržeb, vládní zákazníci s vysokou bonitou, čistá hotovost 21 EUR na akcii a zálohy. Cash flow má nízké riziko bankrotu i ředění. [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s251905207762140460431)]
5. **Sentiment a valuace sektoru (↑ +0,5 pb):** EU obrana je citlivá na zprávy o příměří na Ukrajině a na rotace (MS: obrana z definice cyklik vyřazená, slabé momentum). TKMS je na trailing P/E 51× drahý, pokud tržby zklamou. [Fakt/Názor, log 2026-11 · MS 15. 11., Python]

**Implikovaný požadovaný výnos: 11–13 % p. a.** Riziko exekuce a struktury převažuje nad jistotou backlogu a hotovosti. Proti RHM (11–13 %) je exekuční riziko vyšší, rozvaha naopak silnější, takže výsledek je stejný. [Názor]

**Horizont: ~2 roky (do 12/2028).** Do té doby by se mělo potvrdit, jestli Kanada a Indie budou podepsané (CEO je čeká před CMD 6/2027), jak vypadají cíle z CMD, jestli je Wismar naplno (2028) a jak se marže vyvíjí ve FY 27/28 (výsledky 12/2028). [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s73989306103461265647586), [Quartr](https://web.quartr.com/m/sources/s59468974450987013747748)]

## Krok 9 – valuace

**Násobky proti peers:**

| Firma | Zaměření | Fwd P/E | EV/EBITDA nebo EV/EBIT | Datum, zdroj |
|---|---|---|---|---|
| **TKMS** | ponorky, fregaty, námořní elektronika | **33,7× FY 26/27, 25,4× FY 27/28** (bez hotovosti ~25× FY 26/27) | EV/EBITDA 16,1× trailing (EV 4,12 mld.) | 11. 12. 2026, Python, konsenzus [Börse Online](https://www.boerse-online.de/aktie/tkms-de000tkms001.html) |
| HII | US ponorky (s GD) a lodě | 15,2× | EV/EBITDA 11,9× | 11. 12. 2026, [StockAnalysis](https://stockanalysis.com/stocks/hii/statistics/) |
| Fincantieri | lodě civilní i vojenské | 19,1× 2027 | EV/EBIT 11,2× 2027 | datum nejisté, [MarketScreener](https://uk.marketscreener.com/quote/stock/FINCANTIERI-S-P-A-16796084/valuation/) |
| Hanwha Ocean | lodě, ponorky KSS-III | 18,8–23,8× 2027 | – | rozpor mezi snímky, [MarketScreener](https://www.marketscreener.com/quote/stock/HANWHA-OCEAN-CO-LTD-6494147/) |
| Saab (vč. Kockums) | elektronika, rakety, ponorky A26 | 37,0× | EV/EBITDA 28,0× | 10/2026, `companies/CSG/deep-dive-v1.md` |
| Koš EU obrany (GS) | – | ~20× | – | log 2026-11 · GS 13. 11. |

**Čtení:** TKMS stojí na prémii proti námořním peers (HII 15×, Fincantieri 19×) i proti koši EU obrany (20×). I po odečtení hotovosti (21 EUR na akcii) je na ~25× FY 26/27. Prémii obhájí jen to, že marže poroste rychleji než u peers a backlog vydrží přes 2030. Data peers mimo HII mají nízkou jistotu data. [Odhad/Názor, Python]

**Reverse DCF** (WACC 9 %, terminální růst 3 %, konverze NOPAT → FCF 85 %, start FY 26/27 tržby 2,8 mld. a marže 7,2 %): cena 86 EUR implikuje růst tržeb FY 27 → FY 33 o **14 % ročně při cílové marži 9 %** (FY 32/33 ~6,2 mld.), 12 % ročně při 10 % a 16 % ročně při 8 %. DCF při 10% růstu a 9% marži dává ~75 EUR, při 8 % ~70 EUR. [Odhad, Python] Trh tedy počítá s růstem nad tempem trhu podle managementu (~10 %) a nad guidance FY 26/27. DCF je pro firmu s backlogem do 2040. let přísná metoda, proto váhu dávám hlavně scénářům níže. [Názor]

**Scénáře (cíl k 12/2028: EV/EBIT × adj. EBIT FY 28/29 + čistá finanční pozice + dividendy):**

| Scénář | P | Tržby FY 26/27 → 28/29 (mld.) | Marže FY 28/29 | EPS FY 28/29 | EV/EBIT | Cíl (EUR) | Výnos 2 roky | p. a. |
|---|---|---|---|---|---|---|---|---|
| Bear | 25 % | 2,75 → 3,15 | 6,5 % | 2,42 | 11× | **56,6** | −34 % | −19 % |
| Base | 50 % | 2,80 → 3,50 | 8,3 % | 3,32 | 16× | **99,2** | +15 % | +7 % |
| Bull | 25 % | 2,83 → 3,85 | 9,3 % | 4,02 | 19× | **137,2** | +60 % | +26 % |
| **Vážený** | | | | | | **98,1** | **+14 %** | **+6,8 %** |

- **Bear:** Kanada nebo Indie se odloží či padnou (Hanwha je v záloze), overrun na starých ponorkách, sektorový de-rating na úroveň HII a Fincantieri. Čistá finanční pozice 1,25 mld.
- **Base:** guidance splněna, F128 a Wismar zrychlí růst na ~11 % od FY 27/28, legacy dobíhají, Kanada podepsaná 2027, ale tržby z ní přijdou až po 2029. Čistá finanční pozice 1,55 mld.
- **Bull:** Kanada, Indie i F127 do CMD, materiálové balíčky s vyšší marží, ATLAS zbraně, CMD zvedne cíle. Čistá finanční pozice 1,80 mld.

Zdroj: `companies/TKMS/valuation-v1.py`. [Odhad]

**Proti požadovanému výnosu (krok 8):** vážený výnos **~6,8 % p. a.** je pod pásmem **11–13 %**. Laťku 11 / 12 / 13 % splňuje cena pod **79,6 / 78,2 / 76,8 EUR**. Hranice Buy (+50 % váženě) je **~65 EUR**, tedy jen kousek nad 52W minimem 64 EUR. Moje base (EPS FY 27/28 2,85) je ~16 % pod konsenzem (3,38). V tom je rozdíl mezi mnou a sell-side. [Odhad, Python]

## Krok 9b – co píšou analytici

**Přímé zmínky TKMS (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 9. 12. 2026 | Deutsche Bank | Buy, 115 EUR | po výsledcích potvrzeno ([aktiencheck](https://aktiencheck.de/artikel/tkms-aktie-mdax-gewinner-des-tages-2026-12-09)) |
| 7.–8. 12. 2026 | Bernstein (Rabier), Citi (Armitage) | Outperform 115 EUR / – | výhled tržeb považují za konzervativní, pokles po výsledcích Bernstein bere jako příležitost ([Deutsche Börse](https://live.deutsche-boerse.com/nachrichten/ANALYSE-FLASH-Bernstein-belaesst-TKMS-auf-Outperform---Ziel-115-Euro-7dec118d-18e0-4117-944e-f388bdb9a5eb), [trading-treff](https://trading-treff.de/trading/tkms-aktie-analysten-sehen-tiefstapelei), dossier) |
| 18. 11. 2026 | mwb research | Buy, 140 EUR | backlog po F128 téměř 30 mld. EUR (dossier, [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-mwb-research-bestaetigt-kaufempfehlung-964436)) |
| 13. 11. 2026 | Bernstein | Outperform, 115 EUR | věří F127, ale připouští odklad nebo menší rozsah (dossier) |
| 20. 10. 2026 | Bernstein / DB | 120 → 115 EUR ⬇️ / 110 → 115 EUR ⬆️ | oba pozitivní ([Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-ellsiepen-wechselt-von-rwe-954647)) |
| 12. 8. 2026 | Bernstein | Market-Perform → Outperform ⬆️, 76 → 125 EUR | po Q3 a zvýšené guidance ([Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-2033-erste-212cd-fuer-kanada-942848), [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-bernstein-sieht-76-euro-933050)) |

**Sektor a témata (#eu-defense, #nato-spending, #ukraine):**
- GS drží Defense OW (11. 12.). EU obranu vidí na ~19–20% růstu EPS při fwd P/E ~20× a ~50% diskontu vůči US obraně (13. 11.). [Fakt, log 2026-12 · GS 11. 12., log 2026-11 · GS 13. 11.]
- MS čeká zrychlení německých zakázek ke konci roku a sezónní rally evropské obrany od pol. 4Q do 1Q. Data o zakázkách 2026 ale ukazují skluz za cíli vlády. [Fakt, log 2026-11 · MS (2027 EEMEA Outlook)]
- MS (sales): EU obrana +7 % za týden a HF přidávají longy v A&D (4. 12.), další týden +2,5 % (11. 12.). [Fakt, log 2026-12 · MS 4. 12., MS 11. 12.]
- JPM se ke zbrojovkám otočil pozitivněji a preferuje modernizační tituly (9. 11.). SG vysvětluje propad asijské obrany dražšími vstupy a posunutým uznáním tržeb. De-rating podle SG už je v cenách. [Fakt, log 2026-11 · JPM 9. 11., SG (Asia 2027 Outlook)]
- Riziko: Gavekal varuje před blokační menšinou proti financování Ukrajiny z EU po volbách 2027. Národní rozpočty to neohrožuje. [Fakt/Názor, log 2026-12 · Gavekal 10. 12.]

**Konsenzus vs. rozpory:** Banky se shodují na Buy a cíli 115 EUR (mwb 140). Rozpor je v tom, jak číst výhled: Bernstein, Citi i DB ho mají za konzervativní, trh za zklamání. Historicky se sell-side rozcházel víc: Bernstein byl v létě na Market-Perform s cílem 76 EUR. Pro moji tezi: konsenzus tržeb nad guidance **potvrzuje**, že sell-side sází na „beat and raise“. Pokud ho Burkhard nedodá, cíle půjdou dolů. Sektorové pozadí (OW u GS a MS, HF longy) je spíš podpora pro base. [Názor]

**Z grafů:** relevantní graf přímo k TKMS v extraktech není. [Fakt]

## Krok 10 – base rate check

- **Lodě a ponorky:** obor má dlouhou historii zpoždění. TKMS sám má turecký program 214 z roku 2009 se 2 předanými loděmi z 6. Scorpène pro Indii (MDL a Naval Group) se také výrazně zpozdil. Proto Indie u P75(I) chce první loď do 7 let a analytici o tom pochybují. [Fakt, [Wikipedia](https://en.wikipedia.org/wiki/TKMS), [ThePrint](https://theprint.in/defence/choppy-ride-for-indias-submarine-ambition-project-p-751-chugs-forward-scorpenes-a-stinging-tale/2735801)]
- **Spin-off s většinovým rodičem pod tlakem:** obecný precedent je, že rodič s potřebou hotovosti dřív či později prodává (umístění balíků s diskontem). Tady to brzdí předkupní právo státu. Kvantitativní statistiku úspěšnosti jsem nedohledal. [Názor]
- **Rekordní backlog a ocenění:** peers s velkým backlogem (Fincantieri, HII) se dlouhodobě obchodují na nízkých násobcích kvůli tenkým maržím. Prémie TKMS stojí na předpokladu, že nový trh prodávajícího marže trvale zvedne. Historický důkaz pro to v námořním sektoru zatím chybí. [Názor]
- **Závěr:** base rate mluví spíš pro opatrnost u exekuce a marže, ne proti poptávce. [Názor]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Exekuce a overruny** (legacy ponorky, náběh Wismaru, nábor 900 lidí): jedna ztrátová rezerva umí smazat rok růstu EBIT. [Názor]
2. **Valuace a očekávání:** konsenzus FY 26/27 je nad guidance a P/E ~34×. Druhé zklamání by akcii poslalo k 52W minimu. [Odhad]
3. **Tendry:** Kanada (Hanwha v záloze), Indie (čeká na CCS, kontrakt ~70 tis. crore rupií), F127 (Bundestag). Odklad posune upside. Ztráta by poškodila base. [Fakt, [Indian Masterminds](https://indianmasterminds.com/news/mdl-tkms-project-75i-submarine-contract-preparations-255038/), [USNI](https://news.usni.org/2026/07/08/canada-selects-german-firm-to-build-12-attack-boats-for-royal-canadian-navy)]
4. **Overhang thyssenkruppu (51 %)** a dvojí expozice Tomáše přes TKA. [Názor]
5. **Sentiment EU obrany:** příměří na Ukrajině nebo rotace z obrany. TKMS má delší cyklus než munice, takže by měl být méně citlivý. Trh to ale v listopadu nerozlišoval. [Názor, dossier]
6. **Mzdy a odbory** (IG Metall) při rychlém náboru. [Názor]

**Nejsilnější protiargument proti mé tezi:** Podceňuji kapacitu přes partnery. Trupy F128 staví Rönner, Indie jsou materiálové balíčky pro MDL a Navantia a Fincantieri mohou stavět 209NG. Růst tedy nemusí být omezen vlastními loděnicemi. Pokud CMD v červnu 2027 dá ~10% růst a 9–10% marži a podepíše se Kanada i Indie, konsenzus EPS FY 27/28 3,38 je dosažitelný a cíl 115 EUR (+34 %) je fér. Moje opatrnost by pak znamenala propásnout přikoupení pod 80 EUR. [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká až střední.** Rozptyl scénářů je široký (56–137 EUR) a edge proti ceně je jen v marži. [Názor]
- **Rámec Tomáš:** přímá pozice **3–5 %** a efektivní expozice (přímá + přes TKA) **max. ~8 %**. Dnes přímo **4,1 %** (v rámci), efektivně **~9,4 %** (nad rámcem, 2,757 ks TKMS + 5,3 % přes TKA). Obrana celkem 27 % > limit 25 %. [Odhad, `tools/portfolio.py`, Python]
- **Doporučení:** TKMS přímo neredukovat. Je to nejlevnější část obranné expozice z hlediska kvality rozvahy a nákupka je 0. Převahu řešit přes TKA, kde v2 už má ⚡ redukovat k ~8 %. Po ní klesne efektivní expozice na TKMS na ~7,5 %. Přikoupit TKMS ke zvážení až pod ~77 EUR (13 % p. a.), nebo po podpisu Kanady či Indie s marží Q1 ≥ 7 %. [Názor]
- **Michal:** TKMS nedrží a nedoporučuji ho přidávat. Obrana u něj tvoří 15 % (RHM 10,6 %, CSG 4,6 %) a jeho profil je konzervativní. [Názor, `tools/portfolio.py`]

## Krok 13 – katalyzátory a monitoring

| Kdy | Událost | Co sledovat | 🟢 Potvrdí | 🔴 Vyvrátí |
|---|---|---|---|---|
| do konce 2026 | rámec TKMS–Navantia | rozsah kapacity (209NG) | podpis rámce | odklad bez data |
| 1H 2027 | Indie P75(I): CCS a podpis | podíl TKMS (materiálové balíčky), marže | podpis před CMD | další odklad za CMD nebo nová soutěž |
| 2027 | Kanada CPSP: přechod z preferovaného dodavatele na kontrakt | počet lodí (až 12), harmonogram, kdo staví | podpis před CMD | Kanada otevře jednání s Hanwhou |
| 2027 | F127 (Bundestag) | rozsah a podíl Rheinmetallu | zakázka v plném rozsahu | odklad nebo zmenšení |
| **10. 2. 2027** | [Q1 26/27](https://web.quartr.com/m/events/790994) | adj. EBIT marže, order intake (2. tranše F128), FCF | marže ≥ 7 % a tržby na cestě k +5 % | marže < 6,5 % nebo FCF výrazně záporné bez vysvětlení |
| AGM 2027 | dividenda 0,70 EUR | – | schválení | – |
| **9.–10. 6. 2027** | CMD Hamburk | nové střednědobé cíle a FCF | růst ~10 % a marže ≥ 9 % do FY 29/30 | jen „>7 %“ a růst pod 8 % |
| 2028 | Wismar naplno, 1 500 lidí | tempo náboru a předání | bez zpoždění | zpoždění nebo overrun |
| průběžně | thyssenkrupp a jeho 51 % | prodej podílu, role státu | stát jako kotevní akcionář | umístění balíku do trhu |

Zdroj: [Quartr](https://web.quartr.com/m/sources/s56077420293), [Quartr](https://web.quartr.com/m/sources/s73989306103461265647586), [Defense Post](https://thedefensepost.com/2026/07/27/tkms-navantia-submarine-partnership/), [Indian Masterminds](https://indianmasterminds.com/news/mdl-tkms-project-75i-submarine-contract-preparations-255038/), dossier. [Fakt/Názor]

**KPI do dossieru:**
1. Adj. EBIT marže skupiny a po segmentech (ponorky vs. hladinová plavidla, ATLAS ≥ 10 %).
2. Tržby r/r proti guidance +2 až +5 % a proti konsenzu 2,90 mld.
3. Order intake a backlog (po F128 ~28–29 mld.; Kanada a Indie jako skoky).
4. FCF a čistá finanční pozice (pod 1,0 mld. = varování).
5. Stav Wismaru (lidé, první předání) a capex proti ~300 mil.
6. Podíl thyssenkruppu a role státu.

**Cenové hranice:** pod ~77 EUR je TKMS na 13 % p. a. (přikoupit ke zvážení). Nad ~115 EUR je cena na úrovni sell-side cílů a bull scénáře bez marže 9 %+ (redukovat ke zvážení). [Odhad, Python]

## Krok 14 – zdroje

- **Quartr:** [firma](https://web.quartr.com/m/companies/21594) · [Q4 a FY 25/26 (7. 12. 2026), event a transcript](https://web.quartr.com/m/events/401365) · [výroční zpráva FY 25/26](https://web.quartr.com/m/documents/3685647) · [slides FY 25/26](https://web.quartr.com/m/documents/4277587) · [FY 24/25](https://web.quartr.com/m/documents/2487415) · [Q1 26/27 (10. 2. 2027)](https://web.quartr.com/m/events/790994)
- **Research log a repo:** log 2026-12 (GS 11. 12., MS 4. 12. a 11. 12., Gavekal 10. 12.), log 2026-11 (JPM 9. 11., GS 13. 11., MS 15. 11., MS 2027 EEMEA Outlook, SG Asia 2027 Outlook), `companies/TKMS/dossier.md`, `companies/TKA/deep-dive-v2.md`, `companies/CSG/deep-dive-v1.md`, `companies/RHM/deep-dive-v1.md`, `state/prices.json`, `tools/portfolio.py`
- **Cena a konsenzus:** [boerse.de](https://www.boerse.de/aktien/TKMS-Aktie/DE000TKMS001) · [Börse Online](https://www.boerse-online.de/aktie/tkms-de000tkms001.html) · [aktiencheck (profil)](https://aktiencheck.de/aktien/tkms-aktie) · [aktiencheck 9. 12.](https://aktiencheck.de/artikel/tkms-aktie-mdax-gewinner-des-tages-2026-12-09) · [aktiencheck 10. 12.](https://aktiencheck.de/artikel/tkms-aktie-mdax-gewinner-des-tages-2026-12-10) · [investing.com 7. 12.](https://de.investing.com/news/stock-market-news/tkmsaktie-rekordjahr-mit-246-mrd-euro-auftragen--der-ausblick-bremst-3801945)
- **Analytici:** [Deutsche Börse – Bernstein 7. 12.](https://live.deutsche-boerse.com/nachrichten/ANALYSE-FLASH-Bernstein-belaesst-TKMS-auf-Outperform---Ziel-115-Euro-7dec118d-18e0-4117-944e-f388bdb9a5eb) · [trading-treff](https://trading-treff.de/trading/tkms-aktie-analysten-sehen-tiefstapelei) · [Börse Express 18. 11. (mwb)](https://www.boerse-express.com/news/articles/tkms-aktie-mwb-research-bestaetigt-kaufempfehlung-964436) · [Börse Express 20. 10.](https://www.boerse-express.com/news/articles/tkms-aktie-ellsiepen-wechselt-von-rwe-954647) · [Börse Express (Bernstein 12. 8.)](https://www.boerse-express.com/news/articles/tkms-aktie-2033-erste-212cd-fuer-kanada-942848) · [Börse Express (Bernstein 76 EUR)](https://www.boerse-express.com/news/articles/tkms-aktie-bernstein-sieht-76-euro-933050) · [Börse Express 7. 12.](https://www.boerse-express.com/news/articles/tkms-aktie-gewinnmitnahmen-trotz-rekordjahr-969712)
- **Peers:** [StockAnalysis – HII](https://stockanalysis.com/stocks/hii/statistics/) · [MarketScreener – Fincantieri](https://uk.marketscreener.com/quote/stock/FINCANTIERI-S-P-A-16796084/valuation/) · [MarketScreener – Hanwha Ocean](https://www.marketscreener.com/quote/stock/HANWHA-OCEAN-CO-LTD-6494147/)
- **Tendry a vlastnictví:** [Wikipedia – TKMS](https://en.wikipedia.org/wiki/TKMS) · [USNI – Kanada](https://news.usni.org/2026/07/08/canada-selects-german-firm-to-build-12-attack-boats-for-royal-canadian-navy) · [defence-industry.eu – Kanada](https://defence-industry.eu/canadian-patrol-submarine-project-prime-minister-confirms-germanys-tkms-as-preferred-supplier/) · [ABC/AP – Kanada](https://abcnews.com/International/wireStory/canada-selects-germanys-thyssenkrupp-build-submarine-fleet-boosts-134529876) · [Naval News – Kanada](https://www.navalnews.com/naval-news/2026/07/canada-selects-tkms-cpsp-submarine-project/) · [Indian Masterminds – P75(I) 2. 12.](https://indianmasterminds.com/news/mdl-tkms-project-75i-submarine-contract-preparations-255038/) · [ThePrint – P75(I)](https://theprint.in/defence/centre-okays-mazagon-dock-german-maker-thyssenkrupps-bid-for-multi-billion-dollar-submarine-deal/2458495) · [ThePrint – Scorpène](https://theprint.in/defence/choppy-ride-for-indias-submarine-ambition-project-p-751-chugs-forward-scorpenes-a-stinging-tale/2735801) · [Defense Post – Navantia](https://thedefensepost.com/2026/07/27/tkms-navantia-submarine-partnership/) · [Navalnews – Navantia (Görgen)](https://www.navalnews.com/naval-news/2026/07/tkms-and-navantia-advance-strategic-submarine-partnership-with-ambition-to-establish-joint-collaboration-framework-by-year-end/) · [thyssenkrupp – listing](https://www.thyssenkrupp.com/en/newsroom/press-releases/pressdetailpage/thyssenkrupp-ag-announces-planned-date-for-stock-market-listing-of-tkms-308582) · [thyssenkrupp – stand-alone](https://www.thyssenkrupp.com/en/newsroom/press-releases/pressdetailpage/supervisory-board-of-thyssenkrupp-ag-approves-executive-board's-plans-for-a-stand-alone-solution-for-the-marine-business-miguel-lopez's-ceo-contract-extended-by-five-years-298873) · [Linklaters – KGaA](https://www.linklaters.com/about-us/news-and-deals/deals/2025/august/linklaters-advises-thyssenkrupp-comprehensively-on-the-spin-off-of-its-marine-business) · [Börse Online/dpa](https://www.boerse-online.de/dpa-afx/roundup-deutschlands-groesste-marinewerft-tkms-wird-eigenstaendig-463637.html) · [Börse Express – IG Metall](https://www.boerse-express.com/news/articles/tkms-aktie-ig-metall-macht-druck-in-kiel-967796) · [Börse Express – MDAX](https://www.boerse-express.com/news/articles/tkms-aktie-wachstumschancen-sichern-852691)
- **Nedostupné v tomto běhu:** RSI 14 a průměrný denní objem (chybí denní řada), insider transakce, auditor, podmínky related-party transakce za ~280 mil. EUR. Data peers mimo HII mají nejisté datum.

## Krok 15 – uložení

`[Analýza uložena: companies/TKMS/deep-dive-v1.md]` · výpočty `companies/TKMS/valuation-v1.py` · dossier, `universe.yaml` (`last_deep_dive`) a fronta v `state/state.json` aktualizovány. TKMS jde do `refresh_queue` s termínem po Q1 26/27 (11. 2. 2027), dřív při podpisu Kanady nebo Indie.

