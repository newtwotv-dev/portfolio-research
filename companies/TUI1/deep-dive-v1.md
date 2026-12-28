# Deep dive: TUI (TUI1) – v1 – 28. 12. 2026

_Claude Doc: https://claude.ai/artifact/Ad35QSr5Evy4mcGp8qKHvH_

## Verdikt

- **Signál:** 🟢 **Teze posílena: držet (Michal).** Při 7,23 EUR vážený výnos \~14 % p. a. právě splňuje požadovaných 12–14 %. Přikoupit u Michala nenavrhuji (cyklický titul v konzervativním portfoliu, pozice 3,4 % je dost). Pro Tomáše jako nová pozice ke zvážení až pod \~6,3 EUR (hranice Buy). \[Názor\]
- **Teze v jedné větě:** Trh oceňuje TUI na \~6× zisku jako aerolinku a cestovku. Přes 100 % upraveného EBIT ale dělají hotely, lodě a zážitky (Holiday Experiences 1 311 mil. EUR proti skupině 1 279 mil.), tedy byznys, který se u peers obchoduje výrazně dráž. Upside nestojí na zlepšení poptávky, ale na tom, že slabá část (Global Distribution & Airline, EBIT 40 mil.) se vrátí aspoň k \~200 mil. a úspory 300 mil. EUR doběhnou. \[Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s78257680557), Python\]
- **Scénáře (horizont 2 roky, cíl k 12/2028 = P/E × upr. EPS FY 27/28 + dividendy):** bear **5,13 EUR** (−29 %, 30 %) · base **9,93 EUR** (+37 %, 45 %) · bull **13,79 EUR** (+91 %, 25 %). **Vážený 9,46 EUR = +31 % za 2 roky, \~14,4 % p. a.** \[Odhad, Python\]
- **Požadovaný výnos 12–14 % p. a.** Laťku 12 / 13 / 14 % splňuje cena pod 7,54 / 7,41 / 7,28 EUR. Hranice Buy (+50 % váženě) je \~6,3 EUR. \[Odhad, Python\]
- **Pozice:** drží jen **Michal: 3,4 %** jeho portfolia (3,23 ks za 6,41 EUR, dnes +13 %). Tomáš 0 %. \[Odhad, `tools/portfolio.py`\]
- **Co rozhodne:** Q1 FY 27 a valná hromada 9. 2. 2027 (zima, dividenda 0,18), rezervace na léto 2027 v Q2 (12. 5. 2027) a cena leteckého paliva v létě 2027 (zajištěno jen z 51 %).

*Verze v1. Cena **7,23 EUR** (Xetra close 23. 12. 2026, poslední obchodní den před svátky; [aktiencheck](https://aktiencheck.de/artikel/tui-aktie-prognose-2027-25-12-2026)). Fiskální rok končí 30. 9.: FY 27 = říjen 2026 až září 2027. Výpočty v `companies/TUI1/valuation-v1.py`.*

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
| --- | --- | --- |
| Sektor | Cestovní ruch: hotely (TUI Blue, RIU JV), výletní lodě (TUI Cruises JV, Marella), zážitky (TUI Musement), distribuce a aerolinky (Global Distribution & Airline) \[Fakt\] | [Quartr](https://web.quartr.com/m/companies/4071) |
| HQ, listing | Hannover, Xetra (MDAX), ISIN DE000TUAG505 \[Fakt\] | dossier |
| Cena, 52W | **7,23 EUR**, 52W \~6,09–9,56 EUR \[Fakt\] | [aktiencheck](https://aktiencheck.de/artikel/tui-aktie-prognose-2027-25-12-2026), dossier |
| Market cap / EV | **3,67 mld. EUR** (507,4 mil. akcií), EV s čistým dluhem IFRS 16 1,57 mld.: **5,24 mld.** \[Fakt/Odhad, Python\] | [Quartr](https://web.quartr.com/m/documents/3696215) |
| Tržby FY 26 | 23,43 mld. EUR (−3 %) \[Fakt\] | [Quartr](https://web.quartr.com/m/sources/s77011175734) |
| Marže FY 26 | upr. EBITDA 2,20 mld. (9,4 %), upr. EBIT 1 279 mil. (5,5 %), čistý zisk 548 mil. (2,3 %). Upravený FCF před dividendami jen **132 mil.** (loni 458) \[Fakt/výpočet\] | [Quartr](https://web.quartr.com/m/sources/s77011175734), [Quartr](https://web.quartr.com/m/sources/s58184040753) |
| Net debt / EBITDA | čistý dluh IFRS 16 **1,57 mld. EUR, páka 0,7×** (cíl 0,5×, s Boeingy dočasně až 1,0×). Nečerpaná RCF 1,8 mld. Rating Fitch potvrzen se stabilním výhledem \[Fakt\] | [Quartr](https://web.quartr.com/m/sources/s66707350640), [Quartr](https://web.quartr.com/m/sources/s84785774142), [Börse Express](https://www.boerse-express.com/news/articles/tui-aktie-jeden-tag-ab-auf-die-kapverden-974371) |
| Násobky | P/E upr. FY 26 **6,1×**, na konsenzus FY 27 (1,24 EUR) **5,8×**, EV/upr. EBIT 4,1× \[Odhad, Python\] | [aktiencheck](https://aktiencheck.de/artikel/tui-aktie-prognose-2027-25-12-2026) |
| CEO | Sebastian Ebel \[Fakt\] | [Börse Global](https://www.boerse-global.de/tui-aktie-ebel-rechnet-2027-wieder-mit-mehr-ergebnis/849625) |
| Konsenzus | 17× Buy, 5× Hold, 0× Sell, průměrný cíl **10 EUR** (+38 %), rozpětí 7,00 (Jefferies) až 12,30 (JPM) \[Fakt\] | [aktiencheck](https://aktiencheck.de/artikel/tui-aktie-prognose-2027) |
| Likvidita | MDAX, vysoká \[Odhad\] | – |
| RSI 14 | 27,6 k 1. 12. (přeprodaná, starší údaj) \[Fakt\] | [Börse Express](https://www.boerse-express.com/analyse/tui-aktie-kaufen-oder-verkaufen) |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** Michalova pozice na T212 (3,23 ks za 6,41 EUR). Tomáš TUI nedrží. \[Fakt, `config/portfolio.yaml`\]
- **Proč je cena tam, kde je:** FY 26 zatížila válka s Íránem a hurikán na Jamajce (−70 mil. EUR jednorázově) a slabý tour operating. Akcie byla na konci listopadu −24 % YTD, po výsledcích 9. 12. +9 až +11 % a teď kolem 7,2 EUR. \[Fakt, [Quartr](https://web.quartr.com/m/sources/s57992582506), dossier, [Börse Express](https://www.boerse-express.com/news/articles/tui-aktie-kurs-springt-um-11-prozent-970285)\] Konsenzus EPS FY 27 klesl za týden z 1,29 na 1,24 EUR. \[Fakt, [aktiencheck](https://aktiencheck.de/artikel/tui-aktie-prognose-2027-25-12-2026)\]
- **Trh:** podle TUI roste trh dovolených \~4 % ročně, rychleji mimo Evropu a u značkových produktů prodávaných napřímo. Hotely, lodě a zážitky mají zdravé základy, aerolinky a cestovky čelí tlaku na kapacitu a ceny. \[Fakt, [Quartr](https://web.quartr.com/m/sources/s77772246980)\]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** TUI je levná past. Cyklický cestovní koncern s tenkými maržemi v tour operatingu, závislostí na palivu a geopolitice, ve kterém se zákazníci rozhodují stále později. Valuace \~6× zisku tu drží roky. Opatrní analytici (Jefferies Hold 7,00, Bernstein Market-Perform 7,80, Citi Neutral 8,60) a padající odhady EPS to potvrzují. \[Fakt/Názor, [aktiencheck](https://aktiencheck.de/artikel/tui-aktie-prognose-2027), [aktiencheck](https://aktiencheck.de/artikel/tui-aktie-citigroup-kursziel-8-60-euro)\]

**Co si myslím já:** Struktura zisku se změnila. Holiday Experiences (hotely 714 mil., lodě rekordních 521 mil., Musement 76 mil.) vydělaly 1 311 mil. EUR a jsou čím dál víc „asset-light“: přes 70 z 80+ nových hotelů je bez vlastního kapitálu a JV dividendy vzrostly na 326 mil. Slabá část, distribuce a aerolinky, spadla na 40 mil. z 200 mil. Trh oceňuje celek, jako by byl celý tour operating. \[Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s78257680557), [Quartr](https://web.quartr.com/m/sources/s48271194338), [Quartr](https://web.quartr.com/m/sources/s77121242639)\]

**Kde je trh vedle:** Base nepotřebuje zázrak. Stačí dolní polovina guidance FY 27 (1,38 mld., což odpovídá konsenzu EPS 1,24) a pak \~7% růst EBIT díky úsporám 300 mil. EUR do FY 29. Při P/E 7× to dává \~10 EUR včetně dividend. To je stále diskont vůči tomu, jak se oceňují samostatné hotely a lodě. \[Odhad, Python\]

**Závěr:** Variant perception existuje, ale je **středně silná**. Valuace je nízká oprávněně kvůli slabému FCF (132 mil.), růstu dluhu a citlivosti na palivo. Edge je v tom, že trh nerozlišuje kvalitní a slabou část. Katalyzátor (stabilizace aerolinek) ale není jistý. \[Názor\]

## Krok 3 – byznys model

**Co firma dělá:** Největší evropský integrovaný cestovní koncern. Prodává dovolené přes vlastní distribuci a aplikaci, létá vlastními aerolinkami a vydělává hlavně na vlastních hotelech, lodích a zážitcích. Za FY 26 měl 34,8 mil. zákazníků. \[Fakt, [Quartr](https://web.quartr.com/m/sources/s78257680557)\]

**Segmenty FY 26 (upr. EBIT, mil. EUR):**

| Segment | FY 26 | FY 25 | KPI FY 26 | Výhled FY 27 |
| --- | --- | --- | --- | --- |
| Hotels & Resorts | 714 | 735 | obsazenost 83 %, ADR 96 EUR, Q4 obsazenost 87 % vs. 74 % u peers | mírný růst |
| Cruises | **521** | 482 | 12,4 mil. dní (+9 %), ADR 239 EUR, obsazenost 97 % | mírný růst, kapacita H1 +15 % |
| TUI Musement | 76 | 67 | 10,6 mil. zážitků | nízký dvouciferný růst |
| **Holiday Experiences** | **1 311** | 1 283 | – | – |
| Global Distribution & Airline | **40** | 200 | 19,4 mil. pasažérů (−4 %) | výrazný růst |
| **Skupina** | **1 279** | 1 413 | – | 1,3–1,5 mld. |

Zdroj: [Quartr – hotely](https://web.quartr.com/m/sources/s66707350640), [Q4 hotely](https://web.quartr.com/m/sources/s48284337842), [lodě](https://web.quartr.com/m/sources/s80781593469), [Musement a HE](https://web.quartr.com/m/sources/s78257680557), [GD&A](https://web.quartr.com/m/sources/s83390053707), [výhled](https://web.quartr.com/m/sources/s82622097979). Rozdíl mezi součtem a skupinou tvoří centrála a konsolidace. Od 1. 10. 2026 jsou říční plavby a TUI Tours v Musementu. \[Fakt/výpočet\]

**Jak vydělává:** Zákazníci platí zálohy dopředu, takže pracovní kapitál je záporný. Pozdější rezervace ale znamenají menší zálohy a vyšší dluh (FY 26 odliv −293 mil.). Hotely a lodě jsou částečně v JV (RIU, TUI Cruises s Royal Caribbean), proto je významný podíl menšinových akcionářů a JV dividend (326 mil.). \[Fakt, [Quartr](https://web.quartr.com/m/sources/s58184040753), [Quartr](https://web.quartr.com/m/sources/s77121242639)\]

**Rezervace (k 6. 12. 2026):** zima 26/27 GD&A −6 % (ceny drží), hotely H1 noci +8 % a ceny +4 %, lodě kapacita +15 %, léto 2027 je teprve na začátku. \[Fakt, [Quartr](https://web.quartr.com/m/sources/s71024235551), [Quartr](https://web.quartr.com/m/sources/s270074254481366786611)\]

**Moat:** Střední u Holiday Experiences: vlastní značky (TUI Blue, Mein Schiff, Marella), měřítko, přímý vztah se zákazníkem (loyalty 1,8 mil. členů, 76 % rezervací přes vlastní kanály). Slabý u distribuce a aerolinek: kapacita na trhu, Check24, online konkurence a možná disrupce AI agenty. \[Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s83653499845), dossier\]

## Krok 4 – finance

| FY (do 30. 9.) | Tržby (mld. EUR) | Rep. EBIT (mil.) | Upr. EBIT (mil.) | Čistý zisk (mil.) | EPS (EUR) | OCF (mil.) | Capex (mil.) | Upr. FCF před div. (mil.) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 22 | 16,5 | 320 | – | −277 | −0,17 | 2 078 | 516 | – |
| 23 | 20,7 | 999 | – | 306 | 0,80 | 1 637 | 666 | – |
| 24 | 23,2 | 1 275 | – | 507 | 1,00 | 1 911 | 713 | – |
| 25 | 24,2 | 1 369 | **1 413** | 636 (na akcionáře) | 1,25 (upr. 1,34) | 2 058 | 739 | **458** |
| 26 | **23,4** | 1 226 | **1 279** | 548 | 1,08 (upr. **1,19**) | 1 658 | 920 | **132** |
| 27 guidance | mírný růst | – | 1 300–1 500 | – | konsenzus 1,24 | – | čisté investice 780–830 | konsenzus FCF 618 |

Zdroj: [Quartr financials](https://web.quartr.com/m/documents/3696215), [Quartr FY 26](https://web.quartr.com/m/sources/s77011175734), [Quartr FCF](https://web.quartr.com/m/sources/s58184040753), [aktiencheck](https://aktiencheck.de/artikel/tui-aktie-prognose-2027-25-12-2026), [Börse Express](https://www.boerse-express.com/analyse/tui-aktie-kaufen-oder-verkaufen). Quartr standardizované FCF (OCF − capex) se liší od upraveného FCF firmy (leasingy, úroky, JV). \[Fakt\]

**Kvalita zisku:**

- FY 26 zatížilo \~70 mil. EUR jednorázově (Írán, Jamajka). Like-for-like pokles EBIT byl jen 63 mil. \[Fakt, [Quartr](https://web.quartr.com/m/sources/s57992582506)\]
- **Hlavní slabina je cash flow.** Upravený FCF před dividendami spadl na 132 mil. (z 458) a po dividendách byl −108 mil. Důvody: odliv pracovního kapitálu −293 mil. (pozdější rezervace) a vyšší investice. \[Fakt, [Quartr](https://web.quartr.com/m/sources/s58184040753)\]
- Pozitivní: konverze JV na hotovost vzrostla na \~70 % (z \~20 % ve FY 24), JV dividendy 326 mil. a cash úroky a penze o 79 mil. nižší. \[Fakt, [Quartr](https://web.quartr.com/m/sources/s77121242639)\]
- Mezi upraveným EBIT a čistým ziskem je velký rozdíl: úroky (FY 27: čisté úrokové náklady 300–320 mil.), daně a menšinoví akcionáři v JV. Z EBIT minus úroky zůstává akcionářům TUI \~59 %. \[Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s68897684829), Python\]

**Přechodné vs. strukturální:** Přechodné: Írán a Jamajka, špička investic do Boeingů (vrchol FY 27–28). Strukturální: pozdější rezervace (nižší zálohy), tlak na marže v aerolinkách, ale i růst lodí a asset-light hotelů. \[Názor\]

## Krok 5 – alokace kapitálu

- **Dividenda:** návrh **0,18 EUR** (15 % upr. EPS, z 0,10), politika 10–20 % upr. EPS. Valná hromada 9. 2. 2027. Dividendový výnos \~2,5 %. \[Fakt/Odhad, [Quartr](https://web.quartr.com/m/sources/s77121242639)\]
- **Investice:** čisté investice FY 26 736 mil. (pod plánem 810–830). FY 27 780–830 mil. a Boeingy přidají 0,4–0,45 mld. leasingů. Vrchol investic je ve FY 27–28. \[Fakt, [Quartr](https://web.quartr.com/m/sources/s66258974690), [Quartr](https://web.quartr.com/m/sources/s301095826482395645374)\]
- **Úspory:** 80 mil. ve FY 26, cíl zvýšen na 300 mil. EUR za FY 26–29 (55 % efektu ve FY 27). \[Fakt, [Quartr](https://web.quartr.com/m/sources/s232453297586708933613)\]
- **Růst:** dvě nové lodě TUI Cruises na FY 31 a FY 33 a 80+ hotelů v pipeline (73 % Asie a Afrika, 70+ asset-light). \[Fakt, [Quartr](https://web.quartr.com/m/sources/s48271194338)\]
- **Hodnocení:** Rozumně disciplinovaná alokace. Posílení asset-light modelu je správný směr. Bez zlepšení FCF ale nezbude prostor na oddlužení ani větší dividendu. Historicky TUI ředila akcionáře (emise v 2023), což je důvod nedověry trhu. \[Názor, Quartr (počet akcií)\]

## Krok 6 – rozvaha

| Položka (30. 9. 2026) | Hodnota |
| --- | --- |
| Čistý dluh IFRS 16 | 1 569 mil. EUR (loni 1 305) |
| Páka (čistý dluh / upr. EBITDA) | 0,7× (FY 19: 1,6×), cíl 0,5×, s Boeingy dočasně až 1,0× |
| RCF | 1,8 mld. EUR, nečerpaná |
| Senior dluhopis / konvertibilní dluhopis | 500 mil. / **409 mil. EUR** (= 11 % market capu) |
| Rating | Fitch potvrzen, stabilní výhled. CDS \~233 bp (BB3) |
| Penze | závazky \~69 % market capu, deficit \~15 % (GS) |

Zdroj: [Quartr](https://web.quartr.com/m/sources/s66707350640), [Quartr](https://web.quartr.com/m/sources/s84785774142), [Börse Express](https://www.boerse-express.com/news/articles/tui-aktie-jeden-tag-ab-auf-die-kapverden-974371), log 2026-12 · MS 14. 12., GS 17. 12. \[Fakt\]

**Čtení:** Rozvaha je po letech oprav zdravá (0,7×), ale čistý dluh roste a v sezónním vrcholu (červen) je výrazně vyšší (2,35 mld. v 6/2026). Konvertibilní dluhopis je potenciální ředění. Penzijní závazky jsou velké proti velikosti firmy. \[Fakt/Názor, dossier\]

## Krok 7 – vlastnická struktura a governance

| Akcionář | Podíl | Poznámka |
| --- | --- | --- |
| Instituce | 51,9 % (9/2024) | BlackRock přes 3 % (5/2026) |
| Alexej Mordashóv (přes Unifirm / Ondero, kontrolu má manželka Marina) | 10,9 % (9/2024) | pod sankcemi EU, hlasovací práva zmrazená |
| RIU Hotels | 1,1 % | partner v hotelovém JV |
| Pale Fire Capital (Česko) | nad prahem hlášení (27. 10. 2026) | přesný podíl ve zdroji není |
| Soukromí investoři | 36,1 % (9/2024) | – |

Zdroj: [TUI výroční zpráva 2024](https://tuigroup.com/damfiles/default/tuigroup-15/de/investoren/7_HV/2024/TUI_GB24_DE_Uebernahmerechtliche_Angaben.pdf-24e2b5b40cadaa29d8cd94e7efdfcfc4.pdf), [tageskarte](https://www.tageskarte.io/tourismus/detail/tui-anteile-von-grossaktionaer-mordaschow-von-ehefrau-kontrolliert.html), [trading-treff (BlackRock)](https://trading-treff.de/aktien/tui-aktie-blackrock-ueberschreitet-3-prozent-schwelle), [trading-treff (Pale Fire)](https://trading-treff.de/trading/tui-aktie-pale-fire-capital-legt-beim-anteil-nach). Aktuální struktura k 9/2026 doplnit z výroční zprávy FY 26. \[Fakt\]

- **Mordashóv:** Kdysi 34 %, před sankcemi 2022 převedený přes Unifirm na Ondero a později pod kontrolu manželky. Podíl se emisemi zředil na \~11 %. Zmrazený balík je dlouhodobý overhang: kdyby se sankce změnily, mohl by jít na trh. \[Fakt/Názor, [tageskarte](https://www.tageskarte.io/tourismus/detail/tui-grossaktionaer-mordaschow-ordnete-kurz-vor-sanktionen-beteiligung-neu.html), [touristik-aktuell](https://www.touristik-aktuell.de/veranstalter/tui-marina-mordashova-kommt-ins-spiel/)\]
- **RIU:** Rodina Riu má v hotelovém JV práva při změně kontroly nad TUI. To je brzda pro případné převzetí. \[Fakt/Názor, [TUI 2024](https://tuigroup.com/damfiles/default/tuigroup-15/de/investoren/7_HV/2024/TUI_GB24_DE_Uebernahmerechtliche_Angaben.pdf-24e2b5b40cadaa29d8cd94e7efdfcfc4.pdf)\]
- **Management:** CEO Sebastian Ebel. Od května 2026 nová pozice COO s celou operativou (cestovky, aerolinka, hotely, zážitky). \[Fakt, [Börse Express](https://www.boerse-express.com/news/articles/tui-aktie-fuehrung-neu-geordnet-886752)\]
- **Ředění v historii:** počet akcií se po covidových záchranách a emisi v 2023 změnil vícekrát (spojení akcií a emise). Od FY 24 stabilně 507,4 mil. Konvertibilní dluhopis 409 mil. EUR může přidat další akcie. \[Fakt, [Quartr](https://web.quartr.com/m/documents/3696215)\]
- **Insider transakce, auditor:** v tomto běhu nedohledáno. \[Fakt\]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní alternativa v EUR \~7–8 % ročně. \[Odhad\]

**Faktory specifické pro TUI:**

1. **Cyklická spotřeba a geopolitika (↑ +2 pb):** Írán, Jamajka, pozdější rezervace. 36 % tržeb z UK (GS). \[Fakt, log 2026-12 · GS 17. 12.\]
2. **Palivo, SAF a ETS (↑ +1 pb):** léto 2027 zajištěno jen z 51 %, zima 27/28 z 16 %. \[Fakt, [Quartr](https://web.quartr.com/m/sources/s210955415407937332701)\]
3. **Slabý FCF a sezónní dluh (↑ +1 pb):** upr. FCF 132 mil., páka dočasně až 1,0×. \[Fakt\]
4. **Overhang a ředění (↑ +0,5 pb):** zmrazený podíl Mordashóva, konvertibilní dluhopis. \[Fakt/Názor\]
5. **Diverzifikace a hodnota aktiv (↓ −1 pb):** hotely a lodě drží hodnotu i v krizi, likvidní RCF 1,8 mld. \[Fakt/Názor\]

**Implikovaný požadovaný výnos: 12–14 % p. a.** \[Názor\]

**Horizont: \~2 roky (do 12/2028).** Pokryje léto 2027 a 2028, vrchol investic do Boeingů a většinu úspor 300 mil. (55 % už ve FY 27). \[Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s232453297586708933613)\]

## Krok 9 – valuace

**Násobky:** P/E upr. FY 26 **6,1×**, konsenzus FY 27 **5,8×** a FY 28 \~4,2× (Börse Express k 1. 12.), EV/upr. EBIT **4,1×**. GS řadí TUI do koše „Recovery“ s NTM P/E 5,4×. \[Odhad/Fakt, Python, [Börse Express](https://www.boerse-express.com/analyse/tui-aktie-kaufen-oder-verkaufen), log 2026-12 · GS 17. 12.\] Aktuální násobky peers (výletní lodě, hotely, Jet2, easyJet) jsem v tomto běhu neověřil. Samostatné hotelové a lodní firmy se ale obchodují na výrazně vyšších násobcích než aerolinky a cestovky. \[Názor\]

**Sum-of-the-parts (orientačně):** Pokud by Holiday Experiences (1 311 mil. EBIT) dostaly jen 6× EV/EBIT, vyšlo by 7,9 mld. EUR. Po odečtení čistého dluhu 1,57 mld. je to \~6,3 mld. EUR, tedy \~12,4 EUR na akcii. Distribuce a aerolinky by tak byly zadarmo, ovšem před menšinovými podíly v JV a penzemi. \[Odhad, Python\]

**Scénáře (cíl k 12/2028 = P/E × upr. EPS FY 27/28 + dividendy):**

| Scénář | P | Upr. EBIT FY 27 / 28 (mil.) | EPS FY 27 / 28 | P/E | Cíl (EUR) | 2 roky | p. a. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bear | 30 % | 1 200 / 1 150 | 1,02 / 0,96 | 5,0× | **5,13** | −29 % | −16 % |
| Base | 45 % | 1 380 / 1 480 | 1,24 / 1,36 | 7,0× | **9,93** | +37 % | +17 % |
| Bull | 25 % | 1 500 / 1 650 | 1,39 / 1,57 | 8,5× | **13,79** | +91 % | +38 % |
| **Vážený** |  |  |  |  | **9,46** | **+31 %** | **+14,4 %** |

- **Bear:** drahé palivo v létě 2027, nová eskalace na Blízkém východě, slabé aerolinky, spor s Check24, slabší britský spotřebitel.
- **Base:** dolní polovina guidance FY 27 (= konsenzus EPS 1,24), pak růst díky úsporám a lodím. P/E 7× je blízko historického průměru TUI.
- **Bull:** horní konec guidance, levnější palivo (GS: valuace majorů implikuje Brent 76 USD dlouhodobě), aerolinky zpět k \~200 mil. EBIT, částečný re-rating.

Převod EBIT na EPS kalibrovaný na FY 26 (59 % z EBIT minus úroky). Zdroj: `companies/TUI1/valuation-v1.py`. \[Odhad\]

**Proti požadovanému výnosu:** vážený \~14,4 % p. a. je na horní hranici pásma 12–14 %. Laťka 12 / 13 / 14 % je pod 7,54 / 7,41 / 7,28 EUR, akcie (7,23) tedy těsně splňuje i 14 %. Hranice Buy je **\~6,30 EUR**. \[Odhad, Python\]

## Krok 9b – co píšou analytici

| Datum | Instituce | Rating / cíl | Poznámka |
| --- | --- | --- | --- |
| 17. 12. 2026 | Citigroup | Neutral, 7,20 → 8,60 EUR ⬆️ | vyšší ropa zůstává riziko pro marže ([aktiencheck](https://aktiencheck.de/artikel/tui-aktie-citigroup-kursziel-8-60-euro)) |
| 15. 12. 2026 | JPMorgan | Overweight, 12,60 → 12,30 EUR ⬇️ | kvůli vyššímu čistému dluhu, EBIT odhady beze změny ([Börse Express](https://www.boerse-express.com/news/articles/tui-aktie-winterflugplan-ist-freigeschaltet-973846)) |
| 14. 12. 2026 | Deutsche Bank | Buy, 10,10 → 10,90 EUR ⬆️ | raději lodě než aerolinky ([Börse Global](https://www.boerse-global.de/tui-aktie-deutsche-bank-legt-beim-kursziel-nach/850788), [trading-treff](https://trading-treff.de/wirtschaft/tui-aktie-deutsche-bank-lieber-schiff-als-flieger)) |
| 10. 12. 2026 | Bernstein | Market-Perform, 7,80 EUR ⬇️ | ([Börse Global](https://www.boerse-global.de/tui-aktie-deutsche-bank-legt-beim-kursziel-nach/850788)) |
| 12/2026 | Barclays | 10 EUR ⬆️ | ([Börse Global](https://www.boerse-global.de/tui-aktie-barclays-schraubt-kursziel-auf-10-euro/849952)) |
| 12/2026 | Jefferies | Hold, 7,00 EUR | nejnižší cíl ([aktiencheck](https://aktiencheck.de/artikel/tui-aktie-prognose-2027)) |
| 8. 12. 2026 | UBS | Neutral, 9,60 → 8,50 EUR ⬇️ | před výsledky (dossier) |

**Konsenzus:** 17× Buy, 5× Hold, průměrný cíl 10 EUR. EPS FY 27 klesl z 1,29 na 1,24 EUR za týden. \[Fakt, [aktiencheck](https://aktiencheck.de/artikel/tui-aktie-prognose-2027-25-12-2026)\]

**Sektor a témata (log):**

- GS (11. a 17. 12.): Travel & Leisure Neutral, revize EPS sektoru od února −21 %. TUI v koších Cyclicals (beta 1,59), Recovery a Pension Risk, 36 % tržeb z UK. \[Fakt, log 2026-12 · GS 11. 12., GS 17. 12.\]
- MS (14. 12.): CDS 233 bp (BB3), akcie −18 % YTD, v screenu „nejdražší CDS vůči akciím“, tedy akcie je levná proti kreditu. \[Fakt, log 2026-12 · MS 14. 12.\]
- GS (11. 12.): letecké palivo se normalizuje až v pol. 2027 kvůli drahým fraktům. Úlevu na palivu tak TUI uvidí se zpožděním. \[Odhad autora, log 2026-12 · GS 11. 12.\]

**Konsenzus vs. rozpory:** Rozpětí cílů 7,00–12,30 EUR je extrémní. JPM (12,30) a DB (10,90) sázejí na Holiday Experiences, Jefferies, Bernstein a Citi (7–8,60) na rizika aerolinek, paliva a cash flow. Moje base (9,93) leží mezi nimi, blíž konsenzu. \[Názor\]

## Krok 10 – base rate check

- **TUI sám:** v posledních 10 letech několikrát ředil akcionáře a valuace pod 8× zisku přetrvává roky. Levná valuace sám o sobě není katalyzátor. \[Fakt/Názor, Quartr\]
- **Integrované cestovky v Evropě:** Thomas Cook (2019) zkrachoval na kombinaci dluhu, aerolinek a online konkurence. TUI má dnes výrazně lepší rozvahu a víc vlastních aktiv. \[Fakt/Názor\]
- **Závěr:** base rate mluví pro opatrnost u násobku, proto je base jen 7×, ne 10×. \[Názor\]

## Krok 11 – rizika (podle závažnosti) a nejsilnější protiargument

1. **Palivo a geopolitika v létě 2027** (zajištěno 51 %). \[Fakt\]
2. **Cash flow a dluh:** další slabý FCF by vedl k růstu páky k 1,0× a tlaku na dividendu. \[Odhad\]
3. **Distribuce a aerolinky:** zákazníci rezervují pozdě, Check24, kapacita na trhu a disrupce AI. \[Fakt/Názor, dossier\]
4. **Britský spotřebitel** (36 % tržeb) a kurz GBP. \[Fakt, log 2026-12 · GS 17. 12.\]
5. **Overhang Mordashóva a ředění z konvertibilního dluhopisu.** \[Fakt/Názor\]
6. **Provozní události:** počasí, opravy lodí, zpoždění Boeingů. \[Fakt, dossier\]

**Nejsilnější protiargument:** TUI je levná, protože nevydělává hotovost. Upravený FCF 132 mil. EUR proti 3,7 mld. market capu je FCF yield \~3,6 %, ne \~16 % jako zisk. Dokud se zlepšení EBIT nepřemění na cash flow (pracovní kapitál, investice do Boeingů), trh nemá důvod přecenit. Bear 5 EUR je pak reálnější, než vypadá. \[Názor, Python\]

## Krok 12 – conviction a velikost pozice

- **Conviction: střední.** Valuace je nízká, ale závisí na cash flow a palivu. \[Názor\]
- **Michal:** rámec **2–4 %** jako satelit v konzervativním portfoliu. Dnes 3,4 %, držet. Nepřikupovat, protože jde o cyklický titul s pákou. Redukovat ke zvážení nad \~10 EUR (base). \[Názor, `tools/portfolio.py`\]
- **Tomáš:** nedrží. Nová pozice ke zvážení až pod \~6,3 EUR (hranice Buy), max. 2–3 %. \[Názor\]

## Krok 13 – katalyzátory a monitoring

| Kdy | Událost | 🟢 Potvrdí | 🔴 Vyvrátí |
| --- | --- | --- | --- |
| **9. 2. 2027** | [Q1 FY 27](https://web.quartr.com/m/events/796801) a valná hromada (dividenda 0,18) | zima bez dalšího poklesu, potvrzená guidance, úspory na plánu | snížení guidance, zima pod −6 % |
| **12. 5. 2027** | [Q2 FY 27](https://web.quartr.com/m/events/801304), rezervace na léto 2027 | léto s rostoucími cenami, EBIT na cestě k ≥ 1,4 mld. | propad letních rezervací, EBIT FY 27 míří pod 1,3 mld. |
| léto 2027 | cena leteckého paliva, Blízký východ | jet fuel se normalizuje (GS: pol. 2027) | eskalace, Brent nad \~95 USD |
| 12/2027 | FY 27 a FCF | upr. FCF zpět nad \~450 mil., páka ≤ 0,8× | FCF pod 200 mil., páka ≥ 1,0× |
| bez data | sloučení aerolinek, Check24, Mordashóv | úspory z aerolinek, dohoda s Check24 | prodej zmrazeného balíku na trh |

Zdroj: dossier, [Quartr](https://web.quartr.com/m/sources/s43529423710), Python. \[Fakt/Názor\]

**KPI do dossieru:**

1. Upravený EBIT proti guidance 1,3–1,5 mld. a konsenzu (EPS 1,24).
2. Upravený FCF a odliv pracovního kapitálu (laťka FCF ≥ 450 mil. ročně).
3. Čistý dluh a páka (≤ 1,0×).
4. Rezervace a ceny (GD&A, hotely, lodě).
5. EBIT GD&A (laťka návrat ke \~200 mil.).
6. Zajištění paliva na další sezónu.

**Cenové hranice:** pod \~6,3 EUR hranice Buy (nová pozice pro Tomáše ke zvážení). Nad \~10 EUR (base) redukovat u Michala ke zvážení. \[Odhad, Python\]

## Krok 14 – zdroje

- **Quartr:** [firma](https://web.quartr.com/m/companies/4071) · [FY 2026 (9. 12. 2026)](https://web.quartr.com/m/events/691155) · [výroční zpráva FY 26](https://web.quartr.com/m/documents/3696215) · [Q1 FY 27 (9. 2. 2027)](https://web.quartr.com/m/events/796801) · [Q2 FY 27 (12. 5. 2027)](https://web.quartr.com/m/events/801304)
- **Cena, konsenzus a analytici:** [aktiencheck 25. 12.](https://aktiencheck.de/artikel/tui-aktie-prognose-2027-25-12-2026) · [aktiencheck – cíle](https://aktiencheck.de/artikel/tui-aktie-prognose-2027) · [aktiencheck – Citi](https://aktiencheck.de/artikel/tui-aktie-citigroup-kursziel-8-60-euro) · [Börse Express – prognoza](https://www.boerse-express.com/analyse/tui-aktie-kaufen-oder-verkaufen) · [Börse Express – JPM](https://www.boerse-express.com/news/articles/tui-aktie-winterflugplan-ist-freigeschaltet-973846) · [Börse Express – Fitch](https://www.boerse-express.com/news/articles/tui-aktie-jeden-tag-ab-auf-die-kapverden-974371) · [Börse Express – +11 %](https://www.boerse-express.com/news/articles/tui-aktie-kurs-springt-um-11-prozent-970285) · [Börse Express – COO](https://www.boerse-express.com/news/articles/tui-aktie-fuehrung-neu-geordnet-886752) · [Börse Global – DB](https://www.boerse-global.de/tui-aktie-deutsche-bank-legt-beim-kursziel-nach/850788) · [Börse Global – Barclays](https://www.boerse-global.de/tui-aktie-barclays-schraubt-kursziel-auf-10-euro/849952) · [Börse Global – Ebel](https://www.boerse-global.de/tui-aktie-ebel-rechnet-2027-wieder-mit-mehr-ergebnis/849625) · [trading-treff – DB](https://trading-treff.de/wirtschaft/tui-aktie-deutsche-bank-lieber-schiff-als-flieger)
- **Vlastníci:** [TUI výroční zpráva 2024](https://tuigroup.com/damfiles/default/tuigroup-15/de/investoren/7_HV/2024/TUI_GB24_DE_Uebernahmerechtliche_Angaben.pdf-24e2b5b40cadaa29d8cd94e7efdfcfc4.pdf) · [tageskarte](https://www.tageskarte.io/tourismus/detail/tui-anteile-von-grossaktionaer-mordaschow-von-ehefrau-kontrolliert.html) · [tageskarte (2022)](https://www.tageskarte.io/tourismus/detail/tui-grossaktionaer-mordaschow-ordnete-kurz-vor-sanktionen-beteiligung-neu.html) · [touristik-aktuell](https://www.touristik-aktuell.de/veranstalter/tui-marina-mordashova-kommt-ins-spiel/) · [trading-treff – BlackRock](https://trading-treff.de/aktien/tui-aktie-blackrock-ueberschreitet-3-prozent-schwelle) · [trading-treff – Pale Fire](https://trading-treff.de/trading/tui-aktie-pale-fire-capital-legt-beim-anteil-nach)
- **Research log a repo:** log 2026-12 (GS 11. a 17. 12., MS 14. 12.), `companies/TUI1/dossier.md`, `tools/portfolio.py`
- **Nedostupné v tomto běhu:** násobky peers, aktuální struktura akcionářů k 9/2026, insider transakce, auditor, podmínky konvertibilního dluhopisu.

## Krok 15 – uložení

`[Analýza uložena: companies/TUI1/deep-dive-v1.md]` · výpočty `companies/TUI1/valuation-v1.py` · dossier, `universe.yaml` (`last_deep_dive`) a fronta v `state/state.json` aktualizovány. TUI jde do `refresh_queue` k Q1 FY 27 (9. 2. 2027).
