# Deep dive: tk accelis (TKCC) – v1 – 26. 12. 2026

_Claude Doc: https://claude.ai/artifact/AgrWnj1rLuCx2GjgGBKNDV_

## Verdikt

- **Signál:** 🟡 **Sledovat: držet, nepřikupovat.** Mění se jen nuance: ruším dovětek „s pozitivním sklonem“ ze 7. 12. Cena od té doby vyskočila z ~23 na 28,98 EUR (od minima 21,18 EUR +37 %) a teze o technickém výprodeji po spin-offu se z velké části vybrala. Žádný ⚡. Přikoupit je ke zvážení až pod **~24,8 EUR** (hranice Buy) a jen po snížení TKA. [Názor]
- **Teze v jedné větě:** Na násobcích vypadá TKCC levně (5,3× EV/EBITDA na střed guidance 26/27, P/B 0,78×). ROCE je ale jen 6,6 %, tedy pod nákladem kapitálu. Reverse DCF ukazuje, že dnešní cena už počítá s trvalou maržou EBITDA ~3,7 % (dnes 2,8 %). Variant perception je proto malá. Vidím ji v tom, že pracovní kapitál tlumí propad (bear nekončí v dluzích) a že horní polovina guidance je s JV se Steel Europe a restockingem v EU reálná. Proti stojí sell-side (průměr 38,25 EUR), který počítá s re-ratingem. Ten podle mě blokuje kontrola thyssenkruppu (51 % + 100 % komplementáře KGaA). [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 12/2028 = EV/EBITDA × adj. EBITDA FY 28/29E − dluh + dividenda za FY 26/27):** bear **20,96 EUR** (−28 %, 25 %) · base **36,31 EUR** (+25 %, 50 %) · bull **55,36 EUR** (+91 %, 25 %). **Vážený cíl 37,24 EUR = +28,5 % za 2 roky, ~13,4 % p. a.** [Odhad, Python]
- **Požadovaný výnos 11–14 % p. a.** (krok 8). Vážený výnos je uvnitř pásma, ne nad ním. Laťku 11 / 12,5 / 14 % p. a. splňuje cena pod **30,2 / 29,4 / 28,7 EUR**, takže 28,98 je zhruba na středu. **Hranice Buy (+50 % váženě) je ≤ ~24,8 EUR.** Při pravděpodobnostech 30/50/20 klesne vážený výnos na ~10,7 % p. a., pod laťku. [Odhad, Python]
- **Velikost pozice:** Tomáš **0,87 %** napřímo (`tools/portfolio.py` k 24. 12.). Přes TKA (51 % TKCC ≈ 14 % market capu TKA) drží dalších ~1,8 %, efektivně tedy **~2,6 %**. Rámec pro TKCC samotnou je **0,5–2 %** (nízká až střední conviction). Rodina thyssenkrupp ale dělá **17,6 %** (TKA 12,5 + TKMS 4,2 + TKCC 0,9) proti stropu ~10–12 % z TKA v2. Koncentraci řeš přes TKA (⚡ redukovat k ~8 % platí), ne prodejem TKCC. TKCC drž, nepřikupuj. [Názor, Python]
- **Michal:** TKCC nedrží a **nehodí se mu**. Je to cyklická small cap s ovládajícím akcionářem a slabou likviditou, zatímco jeho portfolio je konzervativní (62 % ETF). Kdyby vůbec, tak max. 1 % a až pod hranicí Buy. [Názor]
- **Co rozhodne:** Q1 26/27 (**15. 2. 2027**: marže, sezónní FCF, „dobrý start“), zúžení guidance v 1H (střed ≥ 380 mil.), uzavření JV se Steel Europe (1H 2027), první akvizice v Severní Americe (cena vs. 8,5× u Klöckneru), ceny mědi a hliníku (windfall vs. odpisy zásob), nový režim kvót a cla 50 % na ocel v EU.

_Verze v1, předchozí verze neexistuje. Deep dive na povel Tomáše z chatu. Cena pro výpočty **28,98 EUR** (Xetra close 23. 12. 2026, `state/prices.json`; Xetra 24.–25. 12. zavřená). Kurz EUR/CZK 24,47 (ČNB 23. 12.). Váhy z `tools/portfolio.py` k 24. 12. Výpočty v `companies/TKCC/valuation-v1.py`. Fiskální rok končí 30. 9., takže FY 25/26 = říjen 2025 až září 2026. Hlavní zdroj: výroční zpráva FY 25/26 (vyšla 18. 12., auditovaná KPMG bez výhrad) a transcript FY callu ze 7. 12._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Distribuce, zpracování a supply-chain služby pro kovy a materiály, nezávislá na hutích. Segmenty Materials, Processing, Solutions [Fakt] | [Quartr – výroční zpráva s. 13](https://web.quartr.com/m/sources/s60731243644) |
| HQ, listing, ticker | Essen. Xetra Prime Standard od 28. 10. 2026, **TKCC**, ISIN DE000TKCC1S8. Forma **AG & Co. KGaA** [Fakt] | [Quartr – VZ s. 9](https://web.quartr.com/m/sources/s76009333137) |
| Cena, rozpětí | **28,98 EUR** (close 23. 12.). Od listingu min. **21,18 EUR** (25. 11.), max. 29,08 EUR (23. 12.) podle wallstreet-online. Onvista uvádí intraday max. 30,70 EUR z 28. 10. (rozpor zdrojů). Od minima +37 %, za 22.–23. 12. +11,2 % [Fakt, výpočet] | `state/prices.json`, [wallstreet-online](https://www.wallstreet-online.de/aktien/tk-accelis-group-aktie), dossier |
| Market cap / EV | **1,84 mld. EUR** (63 523 647 akcií × 28,98). EV **2,02 mld.** (+ upr. čistý dluh 144 vč. leasingu, + menšiny 33). S penzemi 461 mil. **2,48 mld.** [Fakt/výpočet, Python] | [Quartr – VZ s. 140](https://web.quartr.com/m/sources/s49766964721), [s. 34](https://web.quartr.com/m/sources/s66478193067), [s. 93](https://web.quartr.com/m/sources/s51694606215) |
| Free float / insideři | thyssenkrupp 51 % (přes tkTB), Krupp-Stiftung ~10 %, free float ~39 %. Hlasovací práva: Rubric Capital 5,18 % (z 3,22 %), Morgan Stanley 4,78 % (pod 5 %). CFO Wodera koupil 2× ~3 000 ks (29. 10. za 27,18, 9. 12. za 23,46 EUR) [Fakt] | [Quartr – VZ s. 9](https://web.quartr.com/m/sources/s76009333137), [wallstreet-online 24. 12.](https://www.wallstreet-online.de/nachricht/21882192-tk-accelis-morgan-stanley-faellt-5-prozent-rubric), dossier |
| Tržby | **12,32 mld. EUR** FY 25/26 (+7,8 %). Severní Amerika 4,44 mld. (36 %) [Fakt] | [Quartr – VZ s. 24](https://web.quartr.com/m/sources/s84011774547) |
| Marže | hrubá **14,8 %**, adj. EBITDA **2,8 %**, adj. EBIT **1,6 %**, FCF 1,5 % (182 mil.), čistá ~0 % (−2 mil.). ROCE **6,6 %** [Fakt] | [Quartr – VZ s. 23](https://web.quartr.com/m/sources/s60098477303) |
| Net debt / EBITDA | **0,4×** (upr. čistý dluh 144 mil. k 30. 9.). Během roku sezónně víc (2,3× k 6/2026) [Fakt] | [Quartr – VZ s. 34](https://web.quartr.com/m/sources/s66478193067) |
| Násobky | EV/EBITDA **5,9×** FY 25/26, **5,3×** střed 26/27 (s penzemi 7,3× / 6,5×). P/B **0,78×**. P/E normalizovaně ~17× FY 25/26, ~14–17× FY 26/27. FCF yield 9,9 % podle firmy, **5,3 % po splátkách leasingu** [Odhad, Python] | `valuation-v1.py` |
| CEO / CFO | **Ilse Henne** (CEO, v 2024 jmenována i do představenstva thyssenkrupp AG), **Daniel Wodera** (CFO), Jennifer Weihs (CHRO od 1. 10.). Šéf dozorčí rady Dr. Volkmar Dinstuhl [Fakt] | [Quartr – VZ s. 4](https://web.quartr.com/m/sources/s69118543658), [s. 6](https://web.quartr.com/m/sources/s84966306382) |
| IR | [investors.tkaccelis.com](https://www.investors.tkaccelis.com/) | – |
| Konsenzus | 4 analytici, průměrný cíl **38,25 EUR** (37–40). Jmenovitě **DB Buy 39** (8. 12., dřív 40), **Berenberg Buy 37** (8. 12.). Na FY callu se ptali i Intesa, ODDO a Kepler Cheuvreux [Fakt] | [wallstreet-online](https://www.wallstreet-online.de/aktien/tk-accelis-group-aktie), [finanznachrichten – DB](https://www.finanznachrichten.de/nachrichten-2026-12/70331093-deutsche-bank-research-stuft-tk-accelis-auf-buy-322.htm), [finanznachrichten – Berenberg](https://www.finanznachrichten.de/nachrichten-2026-12/70331266-berenberg-stuft-tk-accelis-auf-buy-322.htm), [Quartr – FY call](https://web.quartr.com/m/events/821957) |
| Denní likvidita | Xetra 100–400 tis. ks denně (3.–9. 11.), 20. 11. 264 tis. ks (~5,8 mil. EUR, ~0,4 % mcap). Vzhledem k velikosti **průměrná** [Fakt/Odhad] | dossier ([MarketScreener](https://de.marketscreener.com/kurs/aktie/TK-ACCELIS-GROUP-AG-CO-KG-219437440/kurse/), [onvista](https://www.onvista.de/aktien/handelsplaetze/tk-accelis-Group-Aktie-DE000TKCC1S8)) |
| RSI 14 | nedohledáno (po +11 % za dva dny pravděpodobně vysoko, neověřeno) | – |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** pozice ze spin-offu thyssenkruppu (28. 10. 2026, 1 akcie TKCC za 20 TKA). Tomáš má 1,7573 ks na Trading 212, nákupka 0. Michal nedrží. [Fakt, `config/portfolio.yaml`, dossier]
- **Proč je cena tam, kde je:** První den close 27,28 EUR. Pak tlačily technické prodeje (indexové fondy a drobní akcionáři TKA s malými pozicemi) a 25. 11. minimum 21,18 EUR. [Fakt, dossier, [wallstreet-online](https://www.wallstreet-online.de/aktien/tk-accelis-group-aktie)] Obrat přinesly předběžné výsledky (7. 12.: EBITDA 341 mil., páka 0,4×), nákup CFO (9. 12.) a hlášení Rubric Capital nad 5 % (23. 12.). 22.–23. 12. akcie přidala 11 % bez firemní zprávy. [Fakt, dossier]
- **Trh firmy:** Evropa slabá, Severní Amerika roste. Evropská výroba aut 2026 +0,7 % (konvenční −12 %, elektrifikované +14 %), stavebnictví EU +1,7 %, výroba kovů EU +1,6 % (S&P Global ve VZ). [Fakt, [Quartr – VZ s. 21](https://web.quartr.com/m/sources/s84066550437)] V EU platí od 1. 7. 2026 nový režim kvót na ocel: kvóty −47 % proti 2024 a clo mimo kvótu **50 %**. HRC v severní Evropě vystoupal na ~790–810 EUR/t a odběratelé doplňují zásoby na Q1. [Fakt, [Loharo](https://loharo.com/eu-steel-tariff-quota-regime-melt-and-pour/), [Kalkine 2. 12.](https://kalkine.co.uk/news/general-news/why-european-hot-rolled-coil-climbed-to-790t-import-quotas-are-exhausted-and-buyers-are-restocking-for-q1)]
- **Výhled:** Firma čeká FY 26/27 tržby +6–9 % a adj. EBITDA 330–430 mil. EUR. Střednědobě chce >4 % CAGR a marži 4–5 %. CEO vidí od začátku 2027 restocking v Evropě. [Fakt, [Quartr – VZ s. 39](https://web.quartr.com/m/sources/s44807800280), [Quartr call](https://web.quartr.com/m/sources/s71012990676250879807488)]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Distributor oceli s tenkou marží, ovládaný thyssenkruppem. Platí za něj 5,3× EV/EBITDA na střed guidance a 0,78× účetní hodnoty. Peers s vyšší marží (Reliance, Russel) mají 8–11×. [Odhad, Python, krok 9] Sell-side (DB 39, Berenberg 37, průměr 38,25) čte firmu jako příběh růstu marže a čeká re-rating k ~8× (Berenberg). [Fakt, krok 0, dossier]

**Co si myslím já:**
1. **Nízký násobek je zasloužený, ne chyba trhu.** ROCE 6,6 % je pod nákladem kapitálu ~9–10 %. Pracovní kapitál dělá ~19 % tržeb, takže růst při dnešní marži hodnotu spíš ničí. Reverse DCF při WACC 9,5 % vychází tak, že dnešní cena počítá s trvalou maržou EBITDA **~3,7 %** (8,5 %: 3,5 %; 10,5 %: 4,0 %). To je zhruba bod, kde ROCE dosáhne ~10 %. [Odhad, Python]
2. **Část zlepšení FY 25/26 je windfall.** CFO na callu přiznal mimořádné zisky z cen kovů hlavně ve Q2 a Q3. Proti nim stály ztráty ze zajištění v řádu desítek milionů. [Fakt, [Quartr call](https://web.quartr.com/m/sources/s52313720869681566029354)] Q4 marže stagnovala na 2,6 %. [Fakt, [Quartr – shrnutí](https://web.quartr.com/m/events/821957)]
3. **Opravuji dřívější tezi z dossieru:** licenční poplatek thyssenkruppu (53 mil.) **není v adj. EBITDA ani v adj. EBIT**, je pod nimi. Jeho konec zvedne čistý zisk a dividendovou kapacitu, ne EBITDA. Za značku firma jednorázově zaplatila thyssenkruppu **121 mil. EUR** (věčné užívací právo). [Fakt, [Quartr – VZ s. 27](https://web.quartr.com/m/sources/s49433914751), [s. 32](https://web.quartr.com/m/sources/s52717338575)] Do EBITDA reálně přibude jen úspora korporátních nákladů z 89 na cílových 60–70 mil. (+20–30 mil.), a to až po dočasných IT nákladech ve FY 26/27. [Fakt, [Quartr call](https://web.quartr.com/m/sources/s51146303020000231161510)]
4. **Kde vidím edge (malý):** (a) Pracovní kapitál je proticyklický. V propadu se uvolní hotovost, takže bear nekončí v dluzích (bear má čistý dluh ~50 mil.). [Fakt/Názor, [Quartr call](https://web.quartr.com/m/sources/s78410323453053917478096)] (b) Horní polovina guidance (≥ 380 mil.) je reálná: plný roční efekt cen, JV se Steel Europe (víc tun do evropských service center), kvóty a clo 50 % v EU a „dobrý start“ do roku. [Fakt/Názor, [Quartr call](https://web.quartr.com/m/sources/s65044971040529739335428), [VZ s. 39](https://web.quartr.com/m/sources/s44807800280)] (c) Mix se posouvá k neželezným kovům (26 → 29 % tržeb) a k výrobě (měděné přípojnice pro datacentra v Santa Teresa a Clevelandu). [Fakt, [Quartr call](https://web.quartr.com/m/sources/s70130873882776332493350), [VZ s. 25](https://web.quartr.com/m/sources/s55687399422)]

**Kde je trh vedle (a kde ne):** Proti dnešní ceně je trh zhruba férový: vážený výnos ~13,4 % p. a. sedí v laťce 11–14 %. Proti sell-side jsem opatrnější. Re-rating k 8× vyžaduje marži nad ~3,7 % **a** cestu, jak se minoritní akcionář dostane ke strategické hodnotě. Klöckner šel za 8,5× EBITDA ([8-K](https://www.sec.gov/Archives/edgar/data/1968487/000119312526019521/d97867dex991.htm)), u TKCC ale převzetí blokuje thyssenkrupp. Drží 51 % i komplementáře a 8. 12. řekl, že si majoritu chce ponechat. [Fakt/Názor, [Quartr TKA](https://web.quartr.com/m/sources/s63255395791508684133739)]

**Závěr:** Variant perception je **malá**. Míří proti sell-side, ne proti ceně. Analýza pokračuje, conviction je nízká až střední a signál neakční (držet). [Názor]

## Krok 3 – byznys model

**Co firma dělá:** Nakupuje ocel, nerez, hliník, měď, plasty a suroviny od ~11 000 dodavatelů, skladuje je, zpracovává a dodává ~250 000 zákazníkům. Má >400 míst ve >30 zemích a ~15 300 lidí. Je č. 1 v Evropě a č. 3 v Severní Americe. Top 10 zákazníků dělá pod 10 % tržeb. [Fakt, [Quartr – VZ s. 13](https://web.quartr.com/m/sources/s60731243644), dossier]

**Segmenty FY 25/26:**

| Segment | Tržby | Adj. EBITDA | Marže | Střednědobý cíl marže | Zaměstnanci |
|---|---|---|---|---|---|
| Materials (sklad, obchod, výroba) | 7 602 mil. | 172 mil. | 2,3 % (z 1,4 %) | ~3 % | 7 384 |
| Processing (service centra, ploché válcované) | 3 403 mil. | 113 mil. | 3,3 % (z 2,5 %) | 3–4 % | 2 040 |
| Solutions (3PL/4PL, supply chain, Industrial Services) | 1 383 mil. | 146 mil. | 10,5 % | 12–14 % | 5 113 |
| Korporát a konsolidace | – | −89 mil. | – | −60 až −70 mil. | – |

[Fakt, [Quartr – VZ s. 13](https://web.quartr.com/m/sources/s60731243644), [s. 31](https://web.quartr.com/m/sources/s61390898916), [s. 38](https://web.quartr.com/m/sources/s65925376122)] Solutions dělá 11 % tržeb, ale ~34 % EBITDA před korporátem. [Výpočet]

**Jak vydělává:** Marže je rozdíl nákupní a prodejní ceny plus poplatek za službu (řezání, dělení, logistika). Materials je transakční byznys s krátkými zakázkami. Processing jede na smlouvách na 6–12 měsíců. Solutions má smlouvy na 1–10 let. [Fakt, [Quartr – VZ s. 25](https://web.quartr.com/m/sources/s55687399422)] Cenu kovů firma zajišťuje, takže pohyb cen jde hlavně do pracovního kapitálu a do jednorázových windfallů a odpisů. [Fakt, [Quartr call](https://web.quartr.com/m/sources/s55653337928732738521080)]

**Mix:** podle materiálu uhlíková ocel 33 %, neželezné kovy 29 %, suroviny 12 %, nerez 10 %, plasty 5 %. Podle odvětví auta 17 %, velkoobchod 14 %, výroba kovů 11 %, stavebnictví 9 %, elektro 8 %, strojírenství 8 %, letectví a obrana 7 %. Podle regionu Německo 27 %, zbytek Evropy 29 %, Severní Amerika 36 %. [Fakt, [Quartr – VZ s. 13](https://web.quartr.com/m/sources/s60731243644), [s. 24–25](https://web.quartr.com/m/sources/s84011774547)]

**Sektorové metriky:** tonáž ze skladu 4 039 tis. t (−1,5 %), ONWC 2 231 mil. EUR = 18,1 % tržeb, ROCE 6,6 %, net capex 77 mil. (0,6 % tržeb), hrubá marže 14,8 %. Kapacita je levná (capex ~1 % tržeb), takže replacement cost není bariéra. Bariéra je síť, nákupní síla a vztahy. [Fakt, [Quartr – VZ s. 24](https://web.quartr.com/m/sources/s84011774547), [s. 36](https://web.quartr.com/m/sources/s67694624463)]

**Moat:** Slabý až střední. Pomáhá velikost v roztříštěném trhu (top 5 hráčů ~14 %), nezávislost na huti a dlouhé smlouvy v Solutions. Ceny ale určuje cyklus a konkurence je silná. [Fakt/Názor, dossier, Berenberg přes [stock3](https://stock3.com/news/tk-accelis-das-sagt-berenberg-zum-boersenneuling-17360638)]

**Zákazníci a produkt:** Spotřebitelské recenze tu nedávají smysl. Signály od zákazníků: pětiletá smlouva s Dynamatic na program Airbus A220, prodloužená smlouva s TK Elevator, nové prodloužení velké 3PL smlouvy v Severní Americe (proto skok v right-of-use aktivech). [Fakt, [Quartr – shrnutí](https://web.quartr.com/m/events/821957), [Quartr call](https://web.quartr.com/m/sources/s94179975988308082885137), [VZ s. 32](https://web.quartr.com/m/sources/s52717338575)]

## Krok 4 – finance

| FY (do 30. 9.) | Tržby | Adj. EBITDA | Marže | FCF | Čistý výsledek |
|---|---|---|---|---|---|
| 22/23 | 13,6 mld. | 283 mil. | ~2,1 % | kumulativně 22/23–24/25: 829 mil. | – |
| 23/24 | – | 303 mil. | – | (viz výše) | – |
| 24/25 | 11,42 mld. | 229 mil. | 2,0 % | 108 mil. | −29 mil. |
| 25/26 | 12,32 mld. | 341 mil. | 2,8 % | 182 mil. | −2 mil. |

[Fakt, [Quartr CMD s. 120](https://web.quartr.com/m/sources/s48047676909), [Quartr – VZ s. 23](https://web.quartr.com/m/sources/s60098477303), dossier ([CMD](https://web.quartr.com/m/sources/s59236409014))] Tržby FY 23/24 nemám ze zdroje, proto chybí.

**Kvalita zisku (FY 25/26):** adj. EBITDA 341 − odpisy 143 = adj. EBIT 198. Pod tím zvláštní položky −81 (restrukturalizace 39, odpisy 29, spin-off 13), licenční poplatek TKA −53, finanční výsledek −65 (úroky z cash poolu TKA). EBT −8, daň +6, výsledek −2 mil. [Fakt, [Quartr – VZ s. 26–27](https://web.quartr.com/m/sources/s50410503918)] Normalizovaně (adj. EBIT 198 − finanční náklady ~50, daň 25 %) vychází ~108 mil. EUR, tedy EPS ~1,70 a P/E ~17×. [Odhad, Python]

**Konverze na FCF:** FCF 182 mil. = OCF 208 + licenční poplatek 53 − upravené investice 79. **Nezahrnuje splátky leasingu 85 mil.** (jsou ve financování). Po nich zbývá ~97 mil., tedy FCF yield 5,3 % místo 9,9 %. [Fakt/výpočet, [Quartr – VZ s. 140](https://web.quartr.com/m/sources/s49766964721), [s. 35](https://web.quartr.com/m/sources/s57002493674)] Pracovní kapitál vzal 401 mil. (zásoby a pohledávky), vrátil ho růst závazků (+346 mil.). [Fakt, [Quartr – VZ s. 35](https://web.quartr.com/m/sources/s57002493674)]

**Přechodné vs. strukturální:**
- Přechodné (+): windfall z cen neželezných kovů ve Q2–Q3, nízká základna 1H 24/25. Přechodné (−): kurz USD (rozpočet 26/27 počítá s 1,15 USD/EUR), ztráty ze zajištění, slabší international trading, náklady IT separace. [Fakt, [Quartr call](https://web.quartr.com/m/sources/s52313720869681566029354), [s50994149842125862120742](https://web.quartr.com/m/sources/s50994149842125862120742), [s69508467524309826460791](https://web.quartr.com/m/sources/s69508467524309826460791)]
- Strukturální (+): mix k mědi a hliníku, výroba v Severní Americe, program MXimize (zavřené sklady, restrukturalizace ve Francii a Německu), konec alokací TKA. Strukturální (−): objemy ze skladu v Evropě klesají (Materials −2,6 %). [Fakt, [Quartr – VZ s. 26](https://web.quartr.com/m/sources/s50410503918), [s. 28](https://web.quartr.com/m/sources/s45392079321)]

**Guidance 26/27:** Proč jen +40 mil. EBITDA při stejném přírůstku tržeb jako loni? CFO: tržby táhne plný efekt cen, international trading roste s nízkou marží a spodní hranice počítá s poklesem cen i objemů. To zatím firma nevidí. Guidance zúží během roku. [Fakt, [Quartr call](https://web.quartr.com/m/sources/s69508467524309826460791), [s83636843486737142382406](https://web.quartr.com/m/sources/s83636843486737142382406)] TKA pro stejný segment (svou metodikou bez standalone nákladů) čeká adj. EBIT 180–280 mil. (FY 25/26: 230). [Fakt, [Quartr TKA](https://web.quartr.com/m/sources/s68775824278210916897520)]

## Krok 5 – alokace kapitálu

- **Priority:** organický růst a bolt-on M&A v Severní Americe a v Solutions, selektivní prodeje v Evropě, dividenda **30–50 % IFRS čistého zisku** poprvé za FY 26/27 (výplata 2028), pokud ji pokryje FCF. [Fakt, [Quartr – VZ s. 38](https://web.quartr.com/m/sources/s65925376122), [s. 90](https://web.quartr.com/m/sources/s46990665415)]
- **Capex:** hrubé investice 209 mil., z toho 121 mil. značka. Net capex 77 mil. (0,6 % tržeb, 113 % odpisů bez leasingu). Rozšíření Richburg (SC), slitting line Stuttgart, Cleveland (78 000 sq ft) a Santa Teresa. [Fakt, [Quartr – VZ s. 36](https://web.quartr.com/m/sources/s67694624463)]
- **M&A:** majorita v Aceroteca Trading (Mexiko). Cena zveřejněná není, implikovaný násobek proto spočítat nejde. CEO mluví o „dobře naplněné pipeline“ v Severní Americe a o zprávách „v příštích obdobích“. [Fakt, [Quartr call](https://web.quartr.com/m/sources/s83611094168343327570833)] Benchmark: Worthington Steel koupil Klöckner za 8,5× EBITDA před synergiemi a 5,5× po nich (150 mil. USD synergií). [Fakt, [8-K 15. 1. 2026](https://www.sec.gov/Archives/edgar/data/1968487/000119312526019521/d97867dex991.htm)] Akvizice nad ~7× EBITDA bez synergií by při ROCE skupiny 6,6 % hodnotu spíš ředila. [Názor]
- **Prodeje:** magnety, Solutions v Brazílii. Prodej francouzské jednotky Mutaresu v listopadu padl. [Fakt, [Quartr – shrnutí](https://web.quartr.com/m/events/821957), dossier]
- **Pravomoci od valné hromady:** buyback až 10 % (do 2031), konvertibilní dluhopisy až 500 mil. EUR, schválený kapitál 17,5 mil. akcií (~28 % základního kapitálu) a podmíněný 7,5 mil. Nic z toho zatím nevyužito. [Fakt, [Quartr – VZ s. 140](https://web.quartr.com/m/sources/s49766964721)] Prostor pro ředění kvůli větší akvizici je velký. [Názor]
- **Hodnocení:** Disciplína zatím OK (capex ~odpisy). Skutečný test přijde s první větší akvizicí. [Názor]

## Krok 6 – rozvaha

- **Dluh:** upravený čistý finanční dluh **144 mil. EUR** (leasing 280 + banky 4 − hotovost 175 − cenné papíry 15 + nevyrovnané platby TKA 110 − přebytek cash poolu 60) = **0,4×** EBITDA. Cíl: pod ~1,0× ke konci každého FY. [Fakt, [Quartr – VZ s. 34](https://web.quartr.com/m/sources/s66478193067)]
- **Financování:** zajištěná ABL linka **1,7 mld. EUR** od 13. 10. 2026, 3 roky + 2× rok. Zástavou jsou pohledávky a zásoby v DE, ES, PL, HU, US, CA, UK a MX. Čerpání během roku ve „středních stovkách milionů“, úrok nízké až střední jednotky procent. [Fakt, [Quartr – VZ s. 141](https://web.quartr.com/m/sources/s69244166599)]
- **Kovenanty:** current ratio > 1,10 (skutečnost ~1,7), tangible net worth > 750 mil. (po spin-offu ~2,3 mld.). Velká rezerva. [Fakt, [Quartr – VZ s. 142](https://web.quartr.com/m/sources/s85592156531)]
- **Mimo rozvahu:** faktoring pohledávek. Firma ho chce ve FY 26/27 navýšit o „nízké stovky milionů“. Část dluhu se tak schová mimo vykázanou páku. [Fakt/Názor, [Quartr – VZ s. 33](https://web.quartr.com/m/sources/s77031188533)]
- **Penze:** 461 mil. EUR (DE, NL, CH, US = 98,6 %). [Fakt, [Quartr – VZ s. 93](https://web.quartr.com/m/sources/s51694606215)]
- **Ručení za TKA:** podle § 133 UmwG ručí TKCC společně a nerozdílně za závazky thyssenkruppu existující ke dni zápisu spin-offu. Firma odliv považuje za nepravděpodobný. [Fakt, [Quartr – VZ s. 34](https://web.quartr.com/m/sources/s66478193067)] Při problémech TKA (penze ~4,7 mld., ocel) jde o chvostové riziko. [Názor]
- **Sezónnost:** Q1 bude mít záporný FCF (budování zásob). [Fakt, [Quartr call](https://web.quartr.com/m/sources/s94043512186379867412239)]

## Krok 7 – vlastnictví a governance

- **Kontrola:** TKA drží 51 % přes thyssenkrupp Technologies Beteiligungen GmbH. Ta zároveň vlastní **100 % komplementáře tk accelis Management AG**, který firmu řídí. Komplementář nemá kapitál ani podíl na zisku. [Fakt, [Quartr – VZ s. 10](https://web.quartr.com/m/sources/s53715625075), [s. 15](https://web.quartr.com/m/sources/s76250030164)] Minoritní akcionáři tak vedení fakticky neovlivní. Převzetí třetí stranou bez thyssenkruppu je prakticky nemožné. [Názor]
- **Plán TKA s podílem:** CEO López 8. 12. řekl, že TKA si u TKMS a tk accelis majoritu ponechá („as we do with TKMS and tk accelis“). [Fakt, [Quartr TKA](https://web.quartr.com/m/sources/s63255395791508684133739)] Blok strategickému investorovi tedy v dohledu není. Overhang je spíš trvalý (nízký float) než akutní (prodej do trhu). [Názor]
- **Personální propojení:** CEO Henne byla v 2024 jmenována do představenstva TKA. Prvním šéfem dozorčí rady byl Dr. Axel Hamann, CFO thyssenkruppu. Od 22. 9. 2026 rada volí Dinstuhla a rozšiřuje se na 10 členů s výborem pro transakce se spřízněnými stranami. [Fakt, [Quartr – VZ s. 4–6](https://web.quartr.com/m/sources/s67820607022), [s. 16](https://web.quartr.com/m/sources/s62404446701), [Quartr TKA call](https://web.quartr.com/m/sources/s58705177035133774654994)]
- **Spřízněné strany:** (1) 121 mil. EUR thyssenkruppu za věčné právo na značku, (2) **JV se Steel Europe:** TKSE kupuje 40 % tk accelis Processing Europe a dostane **call opci na zbylých ~60 %**, uplatnitelnou nejspíš po 31. 3. 2030. Ocenění není zveřejněné. (3) Firma vydává zprávu o závislosti (Abhängigkeitsbericht). KPMG potvrdila, že protiplnění nebylo nepřiměřené. [Fakt, [Quartr – VZ s. 14](https://web.quartr.com/m/sources/s73119224499), [s. 6](https://web.quartr.com/m/sources/s84966306382)] Kupní cena za opci rozhodne, jestli evropský Processing neodejde za hubičku do skupiny TKA. [Názor]
- **Auditor:** KPMG, výrok bez výhrad. Poplatky 11 mil. EUR, z toho 7 mil. ostatní ověřovací služby kvůli separaci. [Fakt, [Quartr – VZ s. 142](https://web.quartr.com/m/sources/s85592156531)]
- **Interní systémy:** ve FY 26/27 firma ještě používá kontrolní a rizikové systémy TKA. [Fakt, [Quartr – VZ s. 16](https://web.quartr.com/m/sources/s62404446701)]
- **Insideři:** CFO Wodera koupil 29. 10. ~3 000 ks za 27,18 a 9. 12. 3 000 ks za 23,46 EUR (~70 tis. EUR). Prodeje insiderů nevidím. Hlasovací práva: Rubric Capital (David Rosen) 5,18 % k 17. 11., Morgan Stanley 4,78 % k 16. 12. [Fakt, dossier, [wallstreet-online](https://www.wallstreet-online.de/nachricht/21882192-tk-accelis-morgan-stanley-faellt-5-prozent-rubric)]
- **Hodnocení:** governance je **slabší než průměr** (KGaA + 51 % + komplementář u matky). Zatím bez známek zneužití. [Názor]

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** evropské akcie ~8–9 % p. a. (bezriziková sazba v EUR ~2,5–3 % + prémie ~5,5 %). JPM čeká SX5E +12 % do konce 2027. [Odhad; Fakt: research/house-views.md · JPM]

**Faktory:**
1. **Cyklus a tenké marže (zvyšuje, výrazně).** Adj. EBITDA 2,0–2,8 % za 4 roky, firma sama hodnotí makro riziko jako „vysoké“. Pokles cen kovů = odpisy zásob a konec windfallů. [Fakt, [Quartr – VZ s. 45](https://web.quartr.com/m/sources/s52880389912)]
2. **Ovládající akcionář a KGaA (zvyšuje).** Minorita nemá vliv ani cestu k převzetí. Transakce s TKA (JV, opce, značka) jdou přes zprávu o závislosti. [Fakt/Názor, krok 7]
3. **Malý free float a likvidita (zvyšuje, mírně).** ~39 % free float, mcap 1,8 mld., ~5 mil. EUR obchodů denně. [Fakt, krok 0]
4. **Rozvaha a proticyklický cash flow (snižuje).** Páka 0,4×, kovenanty s rezervou, v propadu se uvolňuje pracovní kapitál. [Fakt, krok 6]
5. **Track record a exekuce (zvyšuje, mírně).** Cíl 4–5 % je historicky nevídaný (max. 2,8 %). Nový management samostatné firmy, IT separace, plus antimonopolní žaloba v Portoriku (nároky „středně trojciferné mil. USD“ proti všem žalovaným). [Fakt/Názor, [Quartr – VZ s. 46](https://web.quartr.com/m/sources/s68329396984)]
6. **Diverzifikace zákazníků a regionů (snižuje, mírně).** Top 10 pod 10 %, 36 % tržeb v Severní Americe. [Fakt, krok 3]

**Požadovaný výnos: 11–14 % p. a.** Cyklus a struktura kontroly přidávají 3–4 p. b. nad baseline. Silná rozvaha a diverzifikace část vrací. Spodek pásma platí, pokud firma ve FY 26/27 ukáže marži ≥ 3 %. Horní pásmo, pokud se cyklus otočí dřív, než se ukáže strukturální zlepšení. [Názor]

**Horizont: 2 roky (do 12/2028).** Do té doby budou známé výsledky FY 26/27 a většina FY 27/28, uzavřený JV a nejspíš první akvizice v Severní Americe. Střednědobé cíle (4–5 %) se testují později, ve FY 29/30. [Názor]

## Krok 9 – valuace

**Trading multiples:**

| Firma | EV/EBITDA | P/B | FCF yield | Pozn. | Zdroj |
|---|---|---|---|---|---|
| **tk accelis** | **5,9×** FY 25/26 / **5,3×** FY 26/27E | **0,78×** | 9,9 % (firma) / **5,3 %** po leasingu | ROCE 6,6 %, marže 2,8 % | Python |
| Russel Metals (CA) | 8,4× | 2,05× | 1,6 % | P/E 12,4× | [StockAnalysis 23. 12. 2026](https://stockanalysis.com/quote/tsx/RUS/financials/ratios/) |
| Reliance (US) | 10,6× 2026E / 11,2× 2027E | 2,8× | 2,7 % / 6,0 % | prémiový US distributor | [MarketScreener 22. 10. 2026](https://ca.marketscreener.com/quote/stock/RELIANCE-INC-14292/valuation/) |
| Jacquet Metals (FR) | ~6,1× | 0,55× | ~13,9 % | datum dat neuvedeno (stav nejspíš 1Q 2026) | [StockAnalysis](https://stockanalysis.com/quote/fra/I43/statistics) |
| Klöckner & Co (převzetí) | **8,5×** před synergiemi / 5,5× po | – | – | Worthington, 11 EUR/akcie, EV 2,4 mld. USD, dokončeno 3. 6. 2026 | [8-K](https://www.sec.gov/Archives/edgar/data/1968487/000119312526019521/d97867dex991.htm), [SMU](https://www.steelmarketupdate.com/2026/06/03/worthington-steel-completes-acquisition-of-kloeckner/) |

Ryerson a Olympic Steel se v únoru 2026 sloučily (akciová fúze, násobek nedohledán). [Fakt, [Willkie](https://www.willkie.com/news/2026/02/ryerson-holding-corporation-completes-merger-with-olympic-steel)] Salzgitter Trading samostatně kotovaný není, násobek nemám. Peers s vyšší marží a ROCE mají 8–11× a P/B 2–3×. Evropský low-margin peer Jacquet je na 6× a P/B 0,55×. TKCC sedí mezi nimi blíž Jacquetu, což její ROCE odpovídá. Transakční srovnání (Klöckner 8,5×) ukazuje strategickou hodnotu. Minorita se k ní ale u TKCC nedostane (krok 7). [Fakt/Názor]

**Reverse DCF (FCFF; tržby FY 26/27 +7,5 %, pak +4 %, terminál 2 %; capex 0,75 % + leasing 0,7 % tržeb; NWC 19 % přírůstku tržeb; EV bez penzí 2,02 mld.):**
- WACC 8,5 / 9,5 / 10,5 % → trh počítá s trvalou adj. EBITDA marží **3,5 / 3,7 / 4,0 %** (EBITDA FY 29/30 ~520–590 mil.). S penzemi v EV 4,05 %. [Odhad, Python]
- Při 3,7 % vychází ROCE ~10 %, tedy na úrovni WACC. Růst je při ní hodnotově neutrální, proto vychází stejně i bez růstu. Při marži 2,8 % (dnes) by DCF dalo jen ~9 EUR, při 3,1 % ~16 EUR, při 4,0 % ~35 EUR. [Odhad, Python]
- **Čtení:** násobky říkají „levné“, DCF „už počítá se zlepšením“. Oboje platí: nízký násobek odráží nízkou návratnost kapitálu. Upside potřebuje marži nad ~3,7 % a disciplínu v pracovním kapitálu. [Názor]

**Normalizovaný zisk FY 26/27 (D&A 150, finanční náklady ~50, zvláštní položky ~30, daň 25 %):**

| Adj. EBITDA | IFRS čistý zisk | EPS | P/E | Bez zvl. položek P/E | Dividenda 30–50 % |
|---|---|---|---|---|---|
| 330 (spodek) | 72 mil. | 1,13 | 25,6× | 19,5× | 0,34–0,57 EUR (1,2–2,0 %) |
| 380 (střed) | 110 mil. | 1,72 | 16,8× | 13,9× | 0,52–0,86 EUR (1,8–3,0 %) |
| 430 (horní) | 147 mil. | 2,31 | 12,5× | 10,9× | 0,69–1,16 EUR (2,4–4,0 %) |

[Odhad, Python] Berenberg čeká čistý zisk 292 mil. EUR do FY 29/30 (EPS ~4,6). To je bull. [Fakt: dossier · [stock3](https://stock3.com/news/tk-accelis-das-sagt-berenberg-zum-boersenneuling-17360638); výpočet]

**Tři scénáře (cíl k 12/2028 = EV/EBITDA × adj. EBITDA FY 28/29E − upr. čistý dluh − menšiny 33 + dividenda za FY 26/27):**

| Scénář | P | Adj. EBITDA 26/27 / 27/28 / 28/29 | EV/EBITDA | Čistý dluh 9/2028 | Cíl vč. dividendy | Výnos 2 roky | p. a. | Klíčový předpoklad |
|---|---|---|---|---|---|---|---|---|
| Bear | 25 % | 320 / 300 / 310 | 4,5× | ~50 mil. | **20,96 EUR** (div. 0,30) | −28 % | −15,0 % | ceny kovů a oceli padnou, konec windfallů a odpisy zásob, Evropa slabá, JV přinese málo; marže ~2,3 %; WC uvolní hotovost; násobek na dno cyklu |
| Base | 50 % | 375 / 410 / 445 | 5,5× | ~150 mil. | **36,31 EUR** (div. 0,67) | +25 % | +11,9 % | guidance 26/27 kousek pod středem, pak marže +0,1 p. b. ročně (korporát 89 → ~65, náběh USA, JV); tržby ~14,4 mld., marže ~3,1 %; násobek jako dnes forward |
| Bull | 25 % | 420 / 480 / 540 | 7,0× | ~300 mil. | **55,36 EUR** (div. 1,10) | +91 % | +38,2 % | horní polovina guidance, restocking v EU (kvóty, clo 50 %, CBAM downstream), akvizice v Severní Americe, marže ~3,8 %; částečný re-rating k Berenbergu (8×) / Klöckneru (8,5×) |

[Odhad, Python]

- **Vážený cíl 37,24 EUR = +28,5 % za 2 roky = ~13,4 % p. a.** Směrodatná odchylka výnosu scénářů 42 %. [Odhad, Python]
- **Proti požadovanému výnosu 11–14 %:** uvnitř pásma. Laťka 11 / 12,5 / 14 % p. a. ↔ cena **30,22 / 29,42 / 28,65 EUR**. Hranice Buy (+50 % váženě) **24,82 EUR**, +100 % 18,62 EUR. [Odhad, Python]
- **Citlivost:** násobky −0,5× → 8,0 % p. a., +0,5× → 18,5 % p. a. Pravděpodobnosti 30/50/20 → 10,7 %, 20/50/30 → 15,9 %. Base s penzemi jako dluhem (6,5× na EV s penzemi) dává 35,40 místo 35,65 EUR, závěr se tedy nemění. [Odhad, Python]
- **Dopad na Tomášovo portfolio (0,87 %):** bear −0,24 p. b., base +0,22 p. b., bull +0,79 p. b. [Výpočet, Python]
- **Srovnání se sell-side:** můj vážený cíl (37,24 včetně dividendy za 2 roky) je zhruba průměr cílů analytiků (38,25 na 12 měsíců). Liším se tedy hlavně v čase a v pravděpodobnosti re-ratingu. [Názor]

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře):**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 8. 12. 2026 | Deutsche Bank (Lars Vom-Cleff) | Buy, cíl 40 → **39 EUR** ⬇️ | silné předběžné FY 25/26 a solidní rozvaha |
| 8. 12. 2026 | Berenberg (Robert-Jan van der Horst) | Buy, **37 EUR** = | solidní čísla, růstové tempo zůstane vysoké |
| k 25. 12. 2026 | konsenzus (4 analytici) | průměr **38,25 EUR** (37–40) | upside +32 % z 28,98 |
| 29. 10. 2026 | Deutsche Bank | Buy, 40 EUR (zahájení) | zisk táhnou služby s přidanou hodnotou; před listingem EV 2,4 mld. (base), přes 4 mld. strategicky |
| 29. 10. 2026 | Berenberg | Buy, 37 EUR (zahájení) | ~8× EBITDA, čistý zisk z −34 na 292 mil. do FY 29/30, tržby ~4,5 % ročně |
| 21. 10. 2026 | Jefferies / BofA | EV 3,6 mld. (2,6–4,8) / 3,5 mld. EUR | odhady před listingem |
| 18. 11. 2026 | DB (k TKA) | Buy TKA 17 EUR | tk accelis jako jeden z motorů TKA |

Zdroje: [finanznachrichten – DB 8. 12.](https://www.finanznachrichten.de/nachrichten-2026-12/70331093-deutsche-bank-research-stuft-tk-accelis-auf-buy-322.htm), [finanznachrichten – Berenberg 8. 12.](https://www.finanznachrichten.de/nachrichten-2026-12/70331266-berenberg-stuft-tk-accelis-auf-buy-322.htm), [wallstreet-online](https://www.wallstreet-online.de/aktien/tk-accelis-group-aktie), dossier (finanzen.net, stock3, Börsen-Zeitung). V research logu (2026-11, 2026-12) žádný report TKCC jménem nerozebírá. Firma se objevuje jen v řádcích „Relevance pro portfolio“.

**2. Sektor a témata (#eu-industry, #eu-energy, #metals, #us-politics):**
- **Evropský průmysl:** GS drží Industrial Goods & Services na Neutral a čeká, že v 2027 budou z veřejných investic těžit německé akcie. Koše German Fiscal jsou ale YTD ~−1 %. Gavekal vidí evropské firmy jako relativního vítěze 2027 (rychlejší přenos sazeb, veřejné investice 3,8 % HDP). (log 2026-11 · GS 13. 11.; research/themes.md · GS, Gavekal 17. 12.)
- **Energie:** SG uvádí elektřinu v Německu ~148 EUR/MWh koncem listopadu, což brzdí energeticky náročné obory. Plynaři GS jsou medvědí na TTF. (log 2026-11 · SG 30. 11.; log 2026-12 · GS 4. 12.)
- **Kovy:** GS drží prognózu mědi 15 150 / 15 350 USD/t na 1Q/2Q27 při spotu 11 543. Alpine (Xu) vidí taktickou korekci, ale je short železná ruda a ocel kvůli čínským nadkapacitám. BCA (Ibrahim) čeká měď 0–3M neutrálně, do 12M výš. L. Gave (Gavekal) kovy odepisuje až do nové likvidity. (themes #metals · GS 16. 12., Alpine 30. 11., BCA 26. 11., Gavekal 3. 12.)
- **Čína a ocel:** Gavekal (Batson) čeká, že čínská výstavba klesne i v 2027 (zahájené plochy ~−27 %). BCA uzavřela long China Materials s −29 % kvůli plošným nadkapacitám. (themes #metals · Gavekal 4. 12., BCA 2. 12.)
- **Cla a obchod:** Section 301 v USA (EU 15 % se stropem, finále do 11. 3. 2027). EU chystá DiversifyEU a rychlejší obchodní obranu proti nadkapacitám, což je plus pro evropskou ocel. (themes #us-politics · Gavekal 27. 11.; log 2026-12 · 9. 12.)
- **US ocel:** GS má Buy na NUE a STLD (nesoulad fundamentů a valuace). JPM vidí v Evropě atraktivní ocel. (themes #metals · GS 4. 12.; research/house-views.md · JPM)

**3. Konsenzus vs. rozpory:**
- **Shoda:** obě pokrývající banky jsou na Buy s cíli 37–39. Makrohouses čekají v 2027 mírné oživení evropského průmyslu přes německé veřejné investice. [Fakt]
- **Rozpor u kovů:** býci Alpine (Xu), MS a GS (měď 15 000+) proti medvědům BCA MacroQuant a L. Gave. Pro TKCC je to přímo osa bear/bull: windfall a hodnota zásob vs. odpisy. [Fakt/Názor]
- **Rozpor mezi bankami a cenou:** odhady EV před listingem byly 2,4–4,8 mld. (DB, BofA, Jefferies), trh dnes platí ~2,0 mld. Začátkem prosince (cena ~23 EUR) to bylo ~1,6 mld., mezera se tedy zužuje. [Fakt/výpočet]
- **Co z toho plyne:** sell-side potvrzuje base a bull (marže nahoru), makro podporuje spíš horní polovinu guidance pro 1H 2027 (restocking, kvóty). Kovy jsou hlavní riziko bear. Nový argument: nikdo z bank neřeší kontrolu thyssenkruppu jako strop re-ratingu. [Názor]

**4. Z grafů:** Alpine (30. 11.): od 1. 10. měď ~−15 %, hliník až koncem listopadu na ~90 (index), ocel a ruda ~98–100. Zásoby hliníku na COMEX+LME+SHFE ~700 tis. t, nejníž od 2016. Čínské zahájené byty ~400 mil. m² (2020: ~1 600). (log 2026-11 · Alpine 30. 11.) GS (16. 12., Exh. 38): sub-sektor Steel ~+32 % YTD v Evropě. (log 2026-12 · GS 17. 12.)

## Krok 10 – base rate check

- **Spin-offy obecně:** studie (Cusatis, Miles a Woolridge 1993) ukazují, že spin-offy v průměru překonávají trh v prvních 2–3 letech, hlavně ty malé, které indexoví a drobní akcionáři prodají hned po oddělení. TKCC tenhle vzorec zatím kopíruje: propad o −22 % po listingu a odraz o +37 %. [Fakt: literatura; Názor]
- **Spin-offy s majoritou matky:** u TKCC i TKMS si TKA nechala 51 %. U takových struktur se prémie za převzetí typicky nerealizuje, dokud matka neodejde. TKA ale odchod vylučuje (8. 12.). [Názor, [Quartr TKA](https://web.quartr.com/m/sources/s63255395791508684133739)]
- **Rodinný precedent TKMS:** spin-off 10/2025, první rok úspěšný (dnes 89,40 EUR), guidance prvního roku byla konzervativní (TKMS v1). U TKCC je pásmo 330–430 podobně široké a CFO ho chce zúžit. [Fakt/Názor, companies/TKMS/deep-dive-v1.md]
- **Distributoři kovů:** Klöckner se léta obchodoval s nízkou marží a skončil převzetím (Worthington, 8,5×). Ryerson se sloučil s Olympic Steel. Konsolidace v sektoru běží a velikost má cenu. [Fakt, krok 9] Zdvojnásobení marže distributora (2 → 4–5 %) je ale historicky výjimečné. TKCC sama měla za 4 roky max. 2,8 %. [Fakt/Názor]
- **Závěr:** base rate mírně pro držení (spin-off efekt, konsolidace), proti velkému re-ratingu (majorita matky, historie marží). [Názor]

## Krok 11 – rizika a nejsilnější protiargument

1. **Cyklus kovů a konec windfallu (vysoké).** Pokles cen mědi, hliníku nebo oceli znamená odpisy zásob a nižší marži. FY 25/26 část windfallu obsahoval. Spodní hranice guidance (330) přesně tenhle scénář popisuje. [Fakt/Názor, [Quartr call](https://web.quartr.com/m/sources/s83636843486737142382406)]
2. **Kontrola thyssenkruppu (vysoké).** Komplementář 100 % v rukou TKA, transakce se spřízněnými stranami (call opce TKSE na ~60 % evropského Processing po 3/2030, značka 121 mil.), propojení vedení. Minorita nemá vliv. [Fakt, krok 7]
3. **Nízká návratnost kapitálu (střední).** ROCE 6,6 % < WACC. Růst při dnešní marži hodnotu ničí (NWC 19 % tržeb). [Odhad, krok 9]
4. **Drahá akvizice v Severní Americe (střední).** Pipeline je „dobře naplněná“, firma má rezervu ve financování i schválený kapitál ~28 %. Riziko přeplacení a ředění. [Fakt/Názor, krok 5]
5. **Evropská poptávka a energie (střední).** Objemy ze skladu v Evropě klesají, auta 17 % tržeb, elektřina v Německu ~148 EUR/MWh. [Fakt, krok 3, krok 9b]
6. **Právní a chvostová rizika (nízké až střední).** Antimonopolní žaloba v Portoriku (nároky ve středních stovkách mil. USD proti všem žalovaným), ručení podle § 133 UmwG za závazky TKA. [Fakt, krok 6, krok 8]
7. **Kurz USD (nízké až střední).** Translace výsledků ze Severní Ameriky (36 % tržeb), rozpočet na 1,15 USD/EUR. [Fakt, krok 4]
8. **Technika akcie (nízké).** Malý float a nová hlášení (Rubric nahoru, Morgan Stanley dolů) dělají cenu citlivou na toky. Po +37 % od minima hrozí vrácení. [Fakt/Názor]

**Nejsilnější protiargument:** TKCC není levná, jen vypadá levně. Při ROCE 6,6 % je 5,3× EBITDA férový násobek. Reverse DCF už dnes počítá s marží ~3,7 %, kterou firma nikdy neměla (max. 2,8 %, a to s windfallem). Strategickou hodnotu (Klöckner 8,5×) si minorita nevybere, protože thyssenkrupp drží majoritu i komplementáře a chce je držet. Pokud ceny kovů v 2027 klesnou, guidance se posune ke 330 mil. a akcie se může vrátit k ~21 EUR. [Názor]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká až střední.** Rozptyl scénářů je velký (σ 42 %, −28 % až +91 %), edge proti ceně malý (vážený výnos ≈ laťka). [Názor, Python]
- **Rámec pro TKCC samotnou: 0,5–2 % portfolia.** Strop drží nízká conviction a kontrola TKA. [Názor]
- **Tomáš:** přímá váha **0,87 %** (`tools/portfolio.py` k 24. 12.). Přes TKA (51 % TKCC = 14,1 % mcap TKA, váha TKA 12,5 %) drží dalších ~1,76 %, **efektivně ~2,6 %**. Přímá pozice je ve spodní části rámce, efektivní mírně nad ním. [Výpočet, Python]
- **Rodina thyssenkrupp:** TKA 12,5 % + TKMS 4,2 % + TKCC 0,9 % = **17,6 %** proti stropu ~10–12 % (TKA v2). Po redukci TKA k ~8 % (⚡ z TKA v2) by rodina měla ~13,1 %. [Výpočet, Python]
- **→ Držet, nepřikupovat, neprodávat.** Prodej 0,9 % koncentraci nevyřeší a TKCC má vážený výnos ≈ laťka. Páka na snížení rodiny je TKA (⚡ redukovat k ~8 %). Přikoupit až pod ~24,8 EUR, a to jen do ~1,5–2 % a po snížení TKA. Nad ~37 EUR (vážený cíl) bez zlepšení fundamentů ke zvážení vybrat zisk. [Názor]
- **Michal:** nedrží. Do konzervativního portfolia (62 % ETF) se nehodí: cyklus, ovládající akcionář, nízká likvidita. Kdyby vůbec, tak max. 1 % pod hranicí Buy. [Názor]

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Na co se dívat |
|---|---|---|
| leden 2027 | Nové čtvrtletní kvóty EU na ocel (režim od 1. 7. 2026, clo mimo kvótu 50 %) | ceny HRC, restocking v Evropě |
| 15. 2. 2027 | **Q1 FY 26/27** ([Quartr](https://web.quartr.com/m/events/826563)) | adj. EBITDA a marže vs. Q1 loni, sezónně záporný FCF, potvrzení „dobrého startu“, korporátní náklady |
| 11. 3. 2027 | Finále US cel podle Section 301; jednání USMCA o ocli 232 (Kanada, Mexiko) | tok kovů v Severní Americe, Mexiko (Aceroteca) |
| 1H 2027 | Uzavření JV evropských service center s TK Steel Europe (60/40) | ocenění, objemy, podmínky call opce TKSE |
| 1H 2027 (květen, datum nedohledáno) | H1 26/27 + **zúžení guidance** | střed ≥ 380 mil. = base/bull, ≤ 350 = bear |
| 2027 (datum nedohledáno) | První valná hromada | složení dozorčí rady, využití pravomocí (buyback, kapitál) |
| průběžně | Akvizice v Severní Americe | násobek vs. 8,5× (Klöckner), financování |
| průběžně | Ceny mědi, hliníku, oceli | windfall vs. odpisy zásob |
| průběžně | Hlasovací práva a insideři | Rubric, další nákupy CFO a CEO |
| 12/2027 | Výsledky FY 26/27 + první návrh dividendy | dividenda 30–50 % zisku, FCF, páka < 1,0× |

**Potvrdí (s čísly):**
- FY 26/27 adj. EBITDA **≥ 400 mil. EUR** (marže ≥ 3,0 %), guidance zúžená v 1H se středem **≥ 380 mil.**
- Marže Materials **≥ 2,5 %** i bez windfallu (rok s klesajícími cenami kovů) a Processing ≥ 3,5 %.
- Korporátní náklady **≤ 80 mil.** ve FY 26/27, cesta k 60–70 mil. ve FY 27/28.
- ONWC **≤ 19 %** tržeb a páka **< 1,0×** k 30. 9. 2027, FCF po leasingu **≥ 100 mil.**
- Akvizice v Severní Americe za **≤ 7× EBITDA** bez synergií, financovaná dluhem při páce < 1,5×.
- Další insider nákupy (CEO, CFO).

**Vyvrátí (s čísly):**
- Guidance snížená ke **330 mil.** nebo níž, případně FY 26/27 EBITDA **< 350 mil.**
- Marže Materials **< 2,0 %** nebo odpisy zásob a ztráty ze zajištění **> 30 mil.** za rok.
- FCF po leasingu záporný za FY 26/27 při EBITDA < 360 mil. (pracovní kapitál bez zisku).
- Akvizice **> 9× EBITDA** nebo financovaná emisí akcií (schválený kapitál).
- Transakce s TKA v neprospěch minority (call opce TKSE za nízkou cenu, další poplatky).

**KPI pro Tracker:** adj. EBITDA a marže (skupina, segmenty) · tonáž ze skladu (Evropa vs. Severní Amerika) · podíl neželezných kovů · ONWC % tržeb · FCF po leasingu · páka a čerpání ABL · korporátní náklady · ceny HRC v EU, mědi a hliníku · M&A · hlasovací práva a insideři · plán TKA s 51 %.

**Návrh do refresh_queue:** `reason`: „Q1 FY 26/27 – marže, sezónní FCF, korporátní náklady, JV s TKSE, M&A Severní Amerika“, `trigger_date`: **2027-02-16**.

## Krok 14 – zdroje

- **Quartr (tk accelis, id 25241):** [výroční zpráva FY 25/26 (18. 12. 2026)](https://web.quartr.com/m/documents/4968669) · [FY call 7. 12. 2026 – event a shrnutí](https://web.quartr.com/m/events/821957) · [transcript](https://web.quartr.com/m/documents/5074736) · [earnings release](https://web.quartr.com/m/documents/4968671) · [slides](https://web.quartr.com/m/documents/4968674) · [CMD 2026 slides](https://web.quartr.com/m/documents/4364133) · [Company presentation 10/2026](https://web.quartr.com/m/documents/4364129) · [Q1 26/27 (15. 2. 2027)](https://web.quartr.com/m/events/826563)
- **Quartr – citované stránky VZ:** [governance s. 4](https://web.quartr.com/m/sources/s69118543658) · [dozorčí rada s. 5–6](https://web.quartr.com/m/sources/s67820607022), [s84966306382](https://web.quartr.com/m/sources/s84966306382) · [struktura s. 9–10](https://web.quartr.com/m/sources/s76009333137), [s53715625075](https://web.quartr.com/m/sources/s53715625075) · [trhy s. 13](https://web.quartr.com/m/sources/s60731243644) · [JV a call opce s. 14](https://web.quartr.com/m/sources/s73119224499) · [KGaA s. 15](https://web.quartr.com/m/sources/s76250030164) · [s. 16](https://web.quartr.com/m/sources/s62404446701) · [odvětví s. 21](https://web.quartr.com/m/sources/s84066550437) · [ukazatele s. 23](https://web.quartr.com/m/sources/s60098477303) · [výsledovka s. 24](https://web.quartr.com/m/sources/s84011774547) · [mix s. 25](https://web.quartr.com/m/sources/s55687399422) · [s. 26](https://web.quartr.com/m/sources/s50410503918) · [rekonciliace s. 27](https://web.quartr.com/m/sources/s49433914751) · [Materials s. 28](https://web.quartr.com/m/sources/s45392079321) · [rozvaha s. 31](https://web.quartr.com/m/sources/s61390898916) · [značka 121 mil. s. 32](https://web.quartr.com/m/sources/s52717338575) · [financování s. 33](https://web.quartr.com/m/sources/s77031188533) · [ABL, páka, § 133 s. 34](https://web.quartr.com/m/sources/s66478193067) · [cash flow s. 35](https://web.quartr.com/m/sources/s57002493674) · [investice s. 36](https://web.quartr.com/m/sources/s67694624463) · [cíle s. 38](https://web.quartr.com/m/sources/s65925376122) · [výhled s. 39](https://web.quartr.com/m/sources/s44807800280) · [rizika s. 45](https://web.quartr.com/m/sources/s52880389912) · [Portoriko s. 46](https://web.quartr.com/m/sources/s68329396984) · [dividendová politika s. 90](https://web.quartr.com/m/sources/s46990665415) · [penze s. 93](https://web.quartr.com/m/sources/s51694606215) · [akcie a pravomoci s. 140](https://web.quartr.com/m/sources/s49766964721) · [ABL kovenanty s. 141](https://web.quartr.com/m/sources/s69244166599) · [s. 142](https://web.quartr.com/m/sources/s85592156531) · [historie EBITDA (CMD)](https://web.quartr.com/m/sources/s48047676909)
- **Quartr – thyssenkrupp (id 5770):** [FY call 8. 12. 2026 – majorita v TKMS a tk accelis](https://web.quartr.com/m/sources/s63255395791508684133739) · [guidance Materials Services](https://web.quartr.com/m/sources/s68775824278210916897520)
- **Repo:** `config/portfolio.yaml`, `state/prices.json`, `tools/portfolio.py` (24. 12.), `research/log/2026-11.md` (GS 13. 11., Alpine 30. 11., BCA 26. 11., SG 30. 11.), `research/log/2026-12.md` (GS 4. 12., GS 17. 12., Gavekal), `research/themes.md` (#eu-industry, #metals, #us-politics), `research/house-views.md` (JPM), `companies/TKA/deep-dive-v2.md`, `companies/TKMS/deep-dive-v1.md`, `companies/TKCC/dossier.md`
- **Web:** [finanznachrichten – DB 8. 12.](https://www.finanznachrichten.de/nachrichten-2026-12/70331093-deutsche-bank-research-stuft-tk-accelis-auf-buy-322.htm) · [finanznachrichten – Berenberg 8. 12.](https://www.finanznachrichten.de/nachrichten-2026-12/70331266-berenberg-stuft-tk-accelis-auf-buy-322.htm) · [wallstreet-online – kurz, konsenzus](https://www.wallstreet-online.de/aktien/tk-accelis-group-aktie) · [wallstreet-online – hlasovací práva 24. 12.](https://www.wallstreet-online.de/nachricht/21882192-tk-accelis-morgan-stanley-faellt-5-prozent-rubric) · [Worthington 8-K (Klöckner)](https://www.sec.gov/Archives/edgar/data/1968487/000119312526019521/d97867dex991.htm) · [SMU – dokončení Klöckner](https://www.steelmarketupdate.com/2026/06/03/worthington-steel-completes-acquisition-of-kloeckner/) · [Willkie – Ryerson/Olympic](https://www.willkie.com/news/2026/02/ryerson-holding-corporation-completes-merger-with-olympic-steel) · [StockAnalysis – Russel Metals](https://stockanalysis.com/quote/tsx/RUS/financials/ratios/) · [MarketScreener – Reliance](https://ca.marketscreener.com/quote/stock/RELIANCE-INC-14292/valuation/) · [StockAnalysis – Jacquet Metals](https://stockanalysis.com/quote/fra/I43/statistics) · [Loharo – kvóty EU](https://loharo.com/eu-steel-tariff-quota-regime-melt-and-pour/) · [Kalkine – HRC 2. 12.](https://kalkine.co.uk/news/general-news/why-european-hot-rolled-coil-climbed-to-790t-import-quotas-are-exhausted-and-buyers-are-restocking-for-q1) · [stock3 – Berenberg 29. 10.](https://stock3.com/news/tk-accelis-das-sagt-berenberg-zum-boersenneuling-17360638)
- **Nedohledáno / nízká jistota:** RSI 14 · denní objem Xetra v prosinci · tržby FY 23/24 · data Jacquet Metals (datum neuvedeno) · násobek Ryerson/Olympic · jména dalších 2 analytiků v konsenzu · cena call opce TKSE a ocenění JV · cena Aceroteca · datum valné hromady 2027 · zda CEO Henne dál sedí v představenstvu TKA · kdo stál za pohybem +11 % 22.–23. 12.

## Krok 15 – uložení

- `companies/TKCC/deep-dive-v1.md` (tento soubor) a `companies/TKCC/valuation-v1.py`.
- Aktualizovaný `companies/TKCC/dossier.md` (teze, scénáře, signál, KPI, katalyzátory, odkaz na v1).
- Claude Doc: https://claude.ai/artifact/AgrWnj1rLuCx2GjgGBKNDV
- `state/state.json` (odebrání z deep_dive_queue, refresh_queue) a `universe.yaml` (`last_deep_dive`) zapíše hlavní běh.

[Analýza uložena: companies/TKCC/deep-dive-v1.md]
