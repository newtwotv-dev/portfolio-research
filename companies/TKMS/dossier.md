# TKMS (ThyssenKrupp Marine Systems) (TKMS) – dossier

_Poslední aktualizace: 28. 12. 2026 · Tier: A · Skupina: Obrana · Quartr: [TKMS (id 21594)](https://web.quartr.com/m/companies/21594) · IR: [tkms.com/investor-relations](https://www.tkms.com/en/investor-relations)_
_Poslední deep dive: [v1 – 14. 12. 2026](deep-dive-v1.md) · [Claude Doc](https://claude.ai/artifact/DkgW2BJsARzjUV9TLd4nXm)_

## Signál

**Aktuální:** 🟡 **Sledovat: držet, nepřikupovat** (deep dive v1). Vážený cíl **98,1 EUR** k 12/2028 (bear 56,6 / base 99,2 / bull 137,2 EUR, 25/50/25) = **~6,8 % p. a.** proti požadovaným **11–13 %**. Laťku splňuje cena pod ~77–80 EUR, hranice Buy ~65 EUR. Cena 86 EUR už počítá s Kanadou i Indií (reverse DCF: ~14 % růst tržeb ročně do FY 32/33 při 9% marži). Edge je v marži, ne v růstu tržeb, který brzdí kapacita. Přímá váha 4,1 % je v rámci 3–5 %, **efektivní expozice přes TKA ~9,4 %** je nad rámcem ~8 %. Řešit přes redukci TKA (TKA v2), ne přes TKMS. ⚡ přikoupit ke zvážení až pod ~77 EUR nebo po podpisu Kanady/Indie s marží Q1 ≥ 7 %. [Názor/Odhad, `deep-dive-v1.md`, `valuation-v1.py`] · _od 14. 12. 2026_
**Co by ho zvrátilo:** 🟢 podpis Kanady i Indie před CMD, Q1 26/27 s marží ≥ 7 % a CMD (9.–10. 6. 2027) s cíli ~10 % růstu a marže ≥ 9 %; cena pod ~77 EUR. 🔴 marže pod 6,5 %, Kanada otevře jednání s Hanwhou, odklad Indie za CMD, overrun na legacy ponorkách nebo ve Wismaru, prodej balíku thyssenkruppu do trhu.

| Datum | Signál | Důvod | Zdroj |
|---|---|---|---|
| 19. 11. 2026 | 🟡 Sledovat | Onboarding. Rekordní zakázky (fregaty ~5,3 mld. EUR), backlog nad 25 mld. EUR, zvýšená guidance, ale nízká marže a FCF −204 mil. EUR za 9M. Výchozí stav do deep dive | [Quartr Q3 25/26](https://web.quartr.com/m/events/401350), briefs/alerts/2026-11-18.md |
| 14. 12. 2026 | 🟡 Sledovat: držet, nepřikupovat (deep dive v1) | Vážený výnos ~6,8 % p. a. vs. 11–13 %; cena už počítá s Kanadou i Indií; edge jen v marži. Efektivní expozice přes TKA ~9,4 % | [deep-dive-v1.md](deep-dive-v1.md) |
| 7. 12. 2026 | 🟡 Sledovat (potvrzeno) | FY 25/26 na horním konci guidance (tržby +24 %, marže 6,5 %, FCF 304 mil., dividenda 0,70 EUR), backlog 24,6 mld. Výhled 26/27: marže >7 % (cíl o rok dřív), ale tržby jen +2–5 % | [Quartr slides](https://web.quartr.com/m/documents/4277587) |

## Pozice

| Účet | Vlastník | Počet | Prům. cena | Měna | Váha v portfoliu vlastníka |
|---|---|---|---|---|---|
| t212_tomas (Trading 212) | Tomáš | 2,75732783 | 0 (spin-off z thyssenkrupp) | EUR | **3,5 %** (k 17. 11. 2026, `tools/portfolio.py`) |
| – | Michal | – | – | – | 0 % |

Nákupka 0 = celá hodnota je zisk (spin-off). **Pozor na koncentraci:** Tomáš drží i TKA (13,4 %) a TKCC (0,7 %). thyssenkrupp vlastní 51 % TKMS, takže skutečná expozice na TKMS je vyšší než 3,5 % [Názor].

## Snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Aerospace & Defense (GICS). Námořní obrana: ponorky (třídy 212CD, 214, 218), hladinová plavidla (fregaty MEKO), Atlas Elektronik (sonary, torpéda, námořní zbraně a elektronika) [Fakt] | [Quartr](https://web.quartr.com/m/companies/21594), [Quartr Q3](https://web.quartr.com/m/events/401350) |
| Země HQ, listingy | HQ Kiel (Německo), loděnice Kiel a Wismar. Frankfurt/XETRA od října 2025 (spin-off z thyssenkrupp). ISIN DE000TKMS001 [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s83501801074), universe.yaml |
| Market cap / EV | 4,76 mld. EUR ([Quartr](https://web.quartr.com/m/companies/21594)). Při 73,90 EUR cca 4,68 mld. EUR [Odhad, z počtu akcií implikovaného Quartr kapitalizací při 75,30 EUR]. Čistá finanční aktiva 834 mil. EUR (6/2026) → EV cca 3,8 mld. EUR [Odhad] | [Quartr Q3](https://web.quartr.com/m/sources/s65928844758) |
| Cena, 52W low–high | **73,90 EUR** (18. 11. 2026, 21:13, −1,60 % d/d, předchozí close 75,10), týden −8,2 %, měsíc −10,1 %. 52W 57,85–104,60 EUR [Fakt] ([Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-mwb-research-bestaetigt-kaufempfehlung-964436)). Tradegate 74,00 EUR, roční rozpětí 56,75–108,80 EUR [Fakt] ([t-online](https://www.t-online.de/finanzen/boerse/aktien/tkms-aktie/de000tkms001/)) | |
| Free float / insider ownership | thyssenkrupp 51 %, free float 49 % (akcie rozdělené akcionářům TKA) [Fakt] | [Maritime Executive](https://maritime-executive.com/article/thyssenkrupp-spins-off-submarine-builder-tkms-at-last) |
| Tržby (TTM) | cca 2,47 mld. EUR (FY 24/25 2,17 mld. + 9M 25/26 1,89 mld. − 9M 24/25 cca 1,59 mld.) [Fakt, výpočet] | [Quartr FY 24/25](https://web.quartr.com/m/documents/2487415), [Quartr 9M 25/26](https://web.quartr.com/m/events/401350) |
| Gross / EBIT / FCF / net margin | 9M 25/26: adj. EBIT 110 mil. EUR (marže 5,8 %), čistý zisk 56 mil. EUR (3,0 %), FCF −204 mil. EUR. Q3 samotné: hrubá marže 17,6 % (127/722 mil.) [Fakt] | [Quartr Q3](https://web.quartr.com/m/events/401350), [Quartr report](https://web.quartr.com/m/documents/3685644) |
| Net debt / EBITDA | Bez dluhu, čistá finanční aktiva 834 mil. EUR (−37 %), hotovost 1,218 mld. EUR, nečerpaná RCF 300 mil. EUR. Záporný pracovní kapitál díky zálohám [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s44420019370) |
| CEO | Oliver Burkhard (CEO) [ověřit v deep dive] | – |
| Konsenzus (rating, cílová cena) | 4× Buy, 0 Hold/Sell, konsenzuální cíl 115 EUR (+55 %) [Fakt] ([Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-mwb-research-bestaetigt-kaufempfehlung-964436)). mwb research Buy 140 EUR (potvrzeno 18. 11.), Bernstein Outperform 115 EUR (13. 11.), Deutsche Bank Buy 115 EUR (19. 10.) [Fakt] ([t-online](https://www.t-online.de/finanzen/boerse/aktien/tkms-aktie/de000tkms001/)) | |
| Denní likvidita | doplnit (objem nedostupný). Free float 49 % → pravděpodobně průměrná pro mid cap [Odhad] | – |

## Byznys v kostce

TKMS staví konvenční (nejaderné) ponorky, fregaty a korvety a přes Atlas Elektronik dodává sonary, torpéda a námořní elektroniku. [Fakt] Segmenty za 9M 25/26: Submarines 1,001 mld. EUR (marže 4,6 %), Surface Vessels 408 mil. EUR (7,4 %), Atlas Elektronik 612 mil. EUR (9,6 %, nejrychleji rostoucí). [Fakt, [Quartr Q3](https://web.quartr.com/m/sources/s343965494071134742232)] Vydělává na dlouhých vládních kontraktech se zálohami, takže má záporný pracovní kapitál a hotovost, ale nízké marže, protože doznívají staré ztrátové zakázky. Nové kontrakty mají podle managementu lepší podmínky, protože trh se změnil z trhu kupujícího na trh prodávajícího. [Fakt, [Quartr](https://web.quartr.com/m/sources/s368180374310675072638)] Moat: omezený počet loděnic schopných stavět ponorky, dlouhé vztahy s námořnictvy (zákaznickou bázi doplní deep dive) a servis po dobu životnosti lodí. Úzkým hrdlem je kapacita, proto náběh loděnice Wismar (první ponorka ve výrobě od září). [Fakt/Názor, [Quartr](https://web.quartr.com/m/sources/s220062580409559713410)]

## Investiční teze

**Tomášova teze:** (doplnit)

**Teze z deep dive v1 (14. 12. 2026):** Sell-side (cíle 115–140 EUR) čte TKMS jako stroj na backlog s 9 lety tržeb. Tempo konverze ale určuje kapacita loděnic (Wismar naplno 2028, kanadská ponorka č. 12 až 2043), ne poptávka. Konsenzus tržeb FY 26/27 (2,90 mld.) je nad guidance (max. 2,83 mld.). Cena 86 EUR už počítá s Kanadou i Indií. Edge je v marži (dobíhají legacy ponorky, ATLAS zbraně, materiálové balíčky), ne v růstu. Pozor: adj. EBIT FY 25/26 obsahuje ~21 mil. nákladů spin-offu, takže guidance „>7 %“ znamená skoro nulové podkladové zlepšení. Conviction nízká až střední. [Názor]

**Scénáře** (z posledního deep dive):

| Scénář | Pravděpodobnost | Cílová cena | Klíčový předpoklad |
|---|---|---|---|
| Bear | 25 % | 56,6 EUR | Kanada/Indie odklad či ztráta, overrun legacy, de-rating na HII/Fincantieri (EV/EBIT 11×), tržby FY 28/29 3,15 mld., marže 6,5 % |
| Base | 50 % | 99,2 EUR | guidance splněna, F128 a Wismar → růst ~11 % od FY 27/28, tržby FY 28/29 3,50 mld., marže 8,3 %, EV/EBIT 16× |
| Bull | 25 % | 137,2 EUR | Kanada + Indie + F127 do CMD, marže 9,3 %, tržby FY 28/29 3,85 mld., EV/EBIT 19× |

Cíl k 12/2028 = EV/EBIT × adj. EBIT FY 28/29 + čistá finanční pozice + dividendy. Vážený 98,1 EUR (+14 % za 2 roky, ~6,8 % p. a.). Požadovaný výnos 11–13 % p. a. Hranice: 11/12/13 % p. a. pod 79,6/78,2/76,8 EUR, Buy (+50 %) pod ~65 EUR. [Odhad, `valuation-v1.py`]

**Potvrdí (v1):** Q1 26/27 marže ≥ 7 % a tržby na cestě k +5 %; podpis Kanady i Indie před CMD; CMD s cíli ~10 % růstu a marže ≥ 9 % do FY 29/30; Wismar bez zpoždění. · **Vyvrátí (v1):** marže < 6,5 %; Kanada jedná s Hanwhou; Indie odložena za CMD; CMD jen „>7 %“ a růst pod 8 %; overrun legacy/Wismar; balík thyssenkruppu do trhu. [Názor]

## KPI ke sledování

| KPI | Poslední hodnota | Předchozí | Trend | Zdroj |
|---|---|---|---|---|
| Backlog | **24,6 mld. EUR (9/2026, +35 % r/r)**; po 2. tranši F128 (~4 mld., 1Q 26/27) cca 28–29 mld. [Odhad]. Dřív 20,1 mld. EUR (6/2026), po dalších zakázkách „přes 25 mld.“ (8/2026). Po 2. tranši fregat (~5,3 mld.) čeká mwb téměř 30 mld. EUR | – | ↑ [Fakt/Odhad] | [Quartr Q3](https://web.quartr.com/m/sources/s229681704166220460845), [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-mwb-research-bestaetigt-kaufempfehlung-964436) |
| Order intake / book-to-bill | 9M 25/26 přes 3,6 mld. EUR, book-to-bill cca 2x | – | ↑ [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s294975772427061201009) |
| Tržby a adj. EBIT marže | **FY 25/26: 2,697 mld. EUR (+24 %), marže 6,5 % (4Q 8,2 %)**. Guidance 26/27: +2–5 %, >7 %. Dřív 9M: 1,89 mld. EUR (+19 %), marže 5,8 % | 9M 24/25 marže 6,1 %. Guidance dřív růst 2–5 % | tržby ↑, marže → [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s361115213965580382885) |
| Marže podle segmentů | FY 25/26: Submarines 5,1 % (4Q 6,1 %), Surface 7,5 %, Atlas 10,0 % (4Q 11,2 %); 9M: 4,6 / 7,4 / 9,6 % | – | ↑ u ponorek (doznívají staré zakázky) [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s343965494071134742232) |
| FCF a čistá finanční aktiva | **FY 25/26 FCF +304 mil. EUR** (9M −204 mil., 4Q tedy ~+508 mil.), čistá finanční pozice 1,347 mld. EUR vč. penzí (9/2026) | FY 24/25 FCF +943 mil. EUR | ↓ (timing milníků) [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s319148607011257069540), [Quartr FY 24/25](https://web.quartr.com/m/documents/2487415) |
| Pipeline velkých tendrů | Kanada (až 12 ponorek, preferovaný dodavatel, podpis podle CEO a kanadského ministra v 1Q27), Indie P75(I) (6 ponorek s MDL, čeká na vládu), F127 (německé fregaty), Belgie | – | ⏳ [Fakt] | [Quartr Q3](https://web.quartr.com/m/sources/s253149721886117355060), briefs/alerts/2026-11-18.md |

## Poslední výsledky

**FY 25/26 (zveřejněno 7. 12. 2026):** tržby **2,697 mld. EUR (+24 % r/r)**, 4Q 806 mil. (+38 %). Adj. EBIT **176 mil. EUR (+35 %), marže 6,5 %** (FY 24/25 6,0 %), 4Q 66 mil. / **8,2 %**. Segmenty FY: Submarines tržby 1,403 mld. (+23 %), marže **5,1 %** (z 1,4 %, „turnaround“), Surface Vessels 650 mil. (+29 %), marže 7,5 % (z 10,2 %, loni jednorázové zisky >15 mil.), Atlas Electronics 843 mil. (+19 %), marže **10,0 %**. Order intake 9,033 mld. (book-to-bill 3,3×, 4Q 5,4 mld. díky 1. tranši F128). Čistý zisk 113 mil., EPS 1,67 EUR. Provozní CF 525 mil., net capex 221 mil. (8,2 % tržeb), **FCF 304 mil. EUR** (loni 784 mil. díky mimořádné záloze). Čistá finanční pozice 1,347 mld. EUR (likvidita 1,73 mld.), čistý provozní NWC −1,57 mld. (zálohy). Návrh dividendy **0,70 EUR** (42 % zisku). [Fakt, [Quartr slides](https://web.quartr.com/m/documents/4277587), [výroční zpráva](https://web.quartr.com/m/documents/3685647)]

**9M / Q3 FY 25/26 (zveřejněno 12. 8. 2026):** tržby 1,89 mld. EUR (+19 % r/r), samotné Q3 722 mil. EUR (+37 %). Adj. EBIT 110 mil. EUR (+13 %), marže 5,8 % (vs. 6,1 % r/r) kvůli náběhu nových projektů a vyšším administrativním nákladům po spin-offu. Čistý zisk 56 mil. EUR (vs. 75 mil.), EPS 0,77 EUR. [Fakt, [Quartr Q3](https://web.quartr.com/m/events/401350), [report](https://web.quartr.com/m/documents/3685644)] Order intake přes 3,6 mld. EUR (book-to-bill ~2x), backlog 20,1 mld. EUR. FCF −204 mil. EUR kvůli načasování milníkových plateb. [Fakt, tamtéž] Přechodné: náklady spin-offu a timing záloh. Strukturální: doznívání starých ztrátových zakázek u ponorek a rostoucí podíl Atlasu se ziskovější marží. [Názor] Výsledky za celý FY 25/26 vyjdou 7. 12. 2026.

## Guidance a management

- **FY 26/27 (7. 12. 2026): růst tržeb +2 až +5 %, adj. EBIT marže >7,0 %** (střednědobý cíl dosažen o rok dřív), capex ~300 mil. EUR včetně Wismaru (pak postupně k ~4 % tržeb), D&A ~4 % tržeb, kumulativní FCF >400 mil. EUR za 3 roky od FY 25/26, dividenda 30–50 % zisku. **Nové střednědobé cíle na CMD 9.–10. 6. 2027 (Hamburk).** [Fakt, [Quartr](https://web.quartr.com/m/sources/s56077420293)]
- FY 25/26 splněn: tržby +24 %, tedy nad zvýšenou guidance růstu 10–12 % (rozdíl proti 9M +19 % zatím nevysvětlen, ověřit v callu/deep dive), marže 6,5 % = horní hranice; firma píše „na horním konci očekávání“. [Fakt, [Quartr](https://web.quartr.com/m/sources/s51535953431)]
- FY 25/26 (do 30. 9. 2026): růst tržeb **10–12 % (dřív 2–5 %)**, adj. EBIT marže **až 6,5 %**. [Fakt, [Quartr](https://web.quartr.com/m/sources/s361115213965580382885)]
- Střednědobě: růst tržeb ~10 % ročně, adj. EBIT marže nad 7 %, kumulativní FCF přes 400 mil. EUR za 3 roky. Strategické investice ~200 mil. EUR hlavně do Wismaru. [Fakt, [Quartr](https://web.quartr.com/m/sources/s44727480711)]
- Dividenda: výplatní poměr 30–50 % od roku 2027. [Fakt, [Quartr](https://web.quartr.com/m/sources/s51244445280)]
- Tón: management zdůrazňuje trh prodávajícího a lepší podmínky nových smluv (všechny strukturované jako cash pozitivní). Kanadu výslovně označuje za nepodepsanou a stále v soutěži, u F127 přiznává riziko odkladu kvůli parlamentnímu schválení. [Fakt, [Quartr](https://web.quartr.com/m/sources/s333244014711716714963), [Quartr](https://web.quartr.com/m/sources/s194729090104658445888)] Partnerství s Navantií (Španělsko) a Embraerem (Brazílie). [Fakt, [Quartr](https://web.quartr.com/m/sources/s190847358140247352314)]

## Katalyzátory

| Datum | Událost | Proč na tom záleží |
|---|---|---|
| 7. 12. 2026 | [Výsledky Q4 a FY 25/26](https://web.quartr.com/m/events/401365) – **proběhlo** (call 11:00 UTC) | Guidance splněna, výhled 26/27 marže >7 %, tržby +2–5 % |
| 1Q 2027 (posunuto z konce 2026) | Podpis kontraktu Kanada (až 12 ponorek) | Největší možná zakázka v historii firmy. Zatím jen status preferovaného dodavatele |
| bez data | Indie P75(I): 6 ponorek s MDL (indický partner 51 %). Interní schválení hotovo 17. 11., čeká na vládní výbor a podpis | Další velký kus backlogu |
| bez data | F127 (německé protiponorkové fregaty), schválení Bundestagem | Bernstein (13. 11.) věří v zakázku, ale připouští odklad nebo menší rozsah |
| 9.–10. 6. 2027 | CMD Hamburk | Nové střednědobé cíle |
| 10. 2. 2027 | [Výsledky Q1 26/27](https://web.quartr.com/m/events/790994) | První kvartál s fregatami v backlogu, trend marže |

## Rizika

1. **Exekuce projektů:** loďařské zakázky jsou náchylné k cost overrunům a zpožděním. Marže ponorek jen 4,6 %, náběh Wismaru. [Fakt/Názor]
2. **Binární tendry:** Kanada (podle managementu stále předmět jednání a soutěže, zatím jen preferovaný dodavatel), Indie (politické schválení), F127 (možný odklad nebo menší rozsah, Bernstein 13. 11.). [Fakt, [Quartr](https://web.quartr.com/m/sources/s333244014711716714963), [aktiencheck](https://aktiencheck.de/artikel/tkms-aktie-rund-51-kurspotenzial-doch-das-f127-projekt-birgt-zuendstoff)]
3. **FCF a kapitál:** FCF 9M −204 mil. EUR, čistá finanční aktiva −37 %, vlastní kapitál jen 19,9 % aktiv. Milníkové platby dělají FCF volatilní. [Fakt, [Quartr Q3](https://web.quartr.com/m/events/401350)]
4. **Overhang thyssenkruppu:** TKA drží 51 %, případný prodej by zvýšil nabídku akcií. U Tomáše navíc dvojí expozice přes TKA. [Fakt/Názor]
5. **Sentiment EU obrany:** sektor je po výsledcích CSG a řezu cíle u RHM pod tlakem (FT: analytici snižují odhady 2030 u CSG a RHM). TKMS se tomu přes vlastní zakázky neubránil (týden −8 %). [Fakt, research/themes.md, [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-mwb-research-bestaetigt-kaufempfehlung-964436)]

## Broker views a zmínky

| Datum | Instituce | Co říká | Odkaz do logu |
|---|---|---|---|
| 18. 12. 2026 | MPCM | **Hold → Buy, cíl 82 → 108 EUR** (důvody zdroj neuvádí). **Rozpor:** Citi 16. 12. Neutral (ocenění) | web: [aktiencheck](https://aktiencheck.de/artikel/mdax-analyse-des-tages-2026-12-18) |
| 17. 12. 2026 | GS (Jaisson, strategie Evropa) | V koši obrany GSSBDEFE s váhou 2,8 % (kapitalizace 5,4 mld. USD, ADV 16,6 mil. USD). Bez ratingu | log 2026-12 · GS 17. 12. (Strategy in Style: baskets) |
| 16. 12. 2026 | Citi (Armitage) | **Buy → Neutral (High Risk), cíl 100 EUR beze změny**: ocenění po růstu ceny férové; krátkodobý růst silný, dlouhodobě brzdí plató německého rozpočtu, nízké marže, nerovnoměrný cash flow. Preferuje RENK a MTU | web: [aktiencheck](https://aktiencheck.de/artikel/warum-faellt-tkms-aktie-heute-16-dezember-2026), [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-citigroup-setzt-lieber-auf-renk-972352) |
| 11. 12. 2026 | GS (Europe Weekly Kickstart) | Defense OW potvrzen v tabulce sektorových doporučení | log 2026-12 · GS 11. 12. (Europe Weekly Kickstart) |
| 10. 12. 2026 | Gavekal (Gemehl) | Riziko blokační menšiny FR+IT+ES proti financování Ukrajiny z EU po volbách 2027 (nepřímo) | log 2026-12 · Gavekal 10. 12. (Video) |
| 18. 11. 2026 | mwb research | Buy potvrzeno, cíl 140 EUR. Čeká backlog téměř 30 mld. EUR | web: [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-mwb-research-bestaetigt-kaufempfehlung-964436) |
| 18. 11. 2026 | Tracker | 2. tranše MEKO A-200 DEU, 4 fregaty ~5,3 mld. EUR (16.–17. 11.). Indie P75(I) interní schválení. Bernstein OP 115 EUR. FY výsledky 7. 12. | briefs/alerts/2026-11-18.md |
| 15. 11. 2026 | MS | 2027 Outlook: Evropa EW → OW, v EU Aerospace OW. Výprodej v obraně bere jako příležitost ke vstupu (US) | log 2026-11 · MS 15. 11. |
| 13. 11. 2026 | GS | Europe Strategy 2027: Defense OW, EU obrana ~19–20% růst EPS, fwd P/E 20x, PEG pod 1, ~50% diskont vůči US obraně | log 2026-11 · GS 13. 11. |
| 13. 11. 2026 | Bernstein | Outperform, cíl 115 EUR. Věří v F127, ale připouští odklad nebo menší rozsah | web: [t-online](https://www.t-online.de/finanzen/boerse/aktien/tkms-aktie/de000tkms001/), [aktiencheck](https://aktiencheck.de/artikel/tkms-aktie-rund-51-kurspotenzial-doch-das-f127-projekt-birgt-zuendstoff) |
| 9. 11. 2026 | JPM | Obrana: JPM se před dvěma měsíci otočil pozitivněji, preferuje modernizační tituly | log 2026-11 · JPM 9. 11. |
| 19. 10. 2026 | Deutsche Bank | Buy, cíl zvýšen na 115 EUR | web: [t-online](https://www.t-online.de/finanzen/boerse/aktien/tkms-aktie/de000tkms001/) |

**Rozpor:** Banky jsou k TKMS i k EU obraně jednoznačně pozitivní (GS OW, JPM pozitivněji, 4× Buy s cíli 115–140 EUR), trh ale akcii za měsíc stáhl o ~10 % i přes rekordní zakázku. Rozpor tu není mezi bankami, ale mezi analytiky a cenou. Sektorový sentiment (CSG, RHM) zatím převažuje nad firemními daty. [Fakt/Názor]

## Deník změn

| Datum | Změna | Zdroj |
|---|---|---|
| 28. 12. 2026 | **Kanada až v 1Q27:** kanadský ministr pro nákupy Stephen Fuhr 21. 12. řekl, že jednání s TKMS jsou velmi pokročilá a patří k jeho prioritám na začátek 2027; CEO Burkhard už 7. 12. (Dow Jones) čekal podpis v 1Q27 a Hanwhu označil za velmi nepravděpodobnou [Fakt]. Termín „do konce 2026“ v Katalyzátorech a kalendáři neplatí, posunuto na 1Q27. Tezi to nemění, cena s Kanadou počítá [Názor]. Close 23. 12. 89,40 EUR (Xetra), od weekly +6,2 %. Signál 🟡 beze změny (týdenní souhrn 28. 12.) | [boerse-express 25. 12.](https://www.boerse-express.com/news/articles/tkms-aktie-kanada-gespraeche-sind-weit-gediehen-974466), [finanzen.at 7. 12.](https://www.finanzen.at/nachrichten/aktien/tkms-ceo-rechnet-2027-fest-mit-zuschlag-fuer-u-boot-grossauftrag-aus-kanada-1036828152) |
| 19. 12. 2026 | Close 18. 12. **84,10 EUR (+7,54 %)**, odraz po downgradu Citi; MPCM Hold → **Buy, cíl 82 → 108 EUR**. Hranice ⚡ přikoupit (~77 EUR) se vzdálila. Pod 8 % → bez alertu. Signál 🟡 držet beze změny | [aktiencheck](https://aktiencheck.de/artikel/mdax-analyse-des-tages-2026-12-18), [ariva/dpa-AFX](https://www.ariva.de/news/roundup-aktien-frankfurt-schluss-dax-knuepft-an-12246820) |
| 17. 12. 2026 | **Citi (Armitage) Buy → Neutral, cíl 100 EUR beze změny** kvůli ocenění; akcie 16. 12. **−6,7 % na 79,20 EUR**, od weekly −7,9 % [Fakt]. Vážený cíl 98,1 EUR dává z téhle ceny ~11,3 % p. a., tedy spodní hranu laťky 11–13 % [Odhad]. ⚡ přikoupit až pod ~77 EUR zůstává, navíc efektivní expozice přes TKA a celá obrana (26 %) jsou nad rámcem → 🟡 držet, nepřikupovat beze změny [Názor] | [aktiencheck](https://aktiencheck.de/artikel/warum-faellt-tkms-aktie-heute-16-dezember-2026), [Investing.com](https://ca.investing.com/news/analyst-ratings/tkms-stock-drops-as-citi-downgrades-on-valuation-concerns-5015997), briefs/alerts/2026-12-17.md |
| 14. 12. 2026 | **Deep dive v1** (na povel z chatu): signál 🟡 držet, nepřikupovat; scénáře 56,6/99,2/137,2 EUR (25/50/25), vážený 98,1 EUR ~6,8 % p. a. vs. 11–13 %; efektivní expozice přes TKA ~9,4 %; do refresh_queue k 11. 2. 2027 | [deep-dive-v1.md](deep-dive-v1.md), [Claude Doc](https://claude.ai/artifact/DkgW2BJsARzjUV9TLd4nXm) |
| 8. 12. 2026 | Reakce na výsledky: 7. 12. **−4,45 % na 81,50 EUR** (Xetra, ráno až −6 %), trh zklamal výhled tržeb 26/27 jen +2–5 %; Citi (Armitage) i Bernstein (Rabier) považují výhled za konzervativní, nové cíle zatím nejsou [Fakt]. Od weekly −4,5 %. CMD 9. 6. 2027 (Quartr). Signál 🟡 beze změny | [aktiencheck](https://aktiencheck.de/artikel/tkms-aktie-mdax-verlierer-des-tages-2026-12-07), [finanznachrichten/dpa](https://www.finanznachrichten.de/nachrichten-2026-12/70318344-aktien-im-fokus-ruestungswerte-kontern-erholung-mit-verlusten-vor-allem-tkms-016.htm), [Quartr](https://web.quartr.com/m/events/827328) |
| 19. 11. 2026 | Onboarding (rychlý dossier) | Tracker |
| 7. 12. 2026 | **Výsledky FY 25/26 (ráno 7. 12.):** tržby 2,697 mld. (+24 %), adj. EBIT 176 mil. / 6,5 % (4Q 8,2 %), ponorky 5,1 %, FCF 304 mil., dividenda 0,70 EUR, backlog 24,6 mld. **Výhled 26/27: tržby +2–5 %, marže >7 %**, capex ~300 mil.; CMD 9.–10. 6. 2027. Signál 🟡 potvrzen (marže = Potvrdí, tržby pod 🟢 laťkou 10 %). Reakce akcie v době běhu neznámá (Xetra otvírá 8:00 CET). Alert 7. 12. Close 4. 12. 85,30 EUR | [Quartr slides](https://web.quartr.com/m/documents/4277587), [Quartr výroční zpráva](https://web.quartr.com/m/documents/3685647) |
| 19. 11. 2026 | Novinky od 18. 11.: mwb research potvrdil Buy s cílem 140 EUR (18. 11.). Close 73,90 EUR (−1,60 %, 18. 11.). Dodavatel Rönner-Gruppe potvrzen pro všechny objednané fregaty | [Börse Express](https://www.boerse-express.com/news/articles/tkms-aktie-mwb-research-bestaetigt-kaufempfehlung-964436) |

## Zdroje

- Quartr: [firma](https://web.quartr.com/m/companies/21594) · [Q3 25/26 event](https://web.quartr.com/m/events/401350) · [interim report](https://web.quartr.com/m/documents/3685644) · [earnings release](https://web.quartr.com/m/documents/3681765) · [slides](https://web.quartr.com/m/documents/4007630) · [FY 24/25 report](https://web.quartr.com/m/documents/2487415) · [Q4 25/26 (7. 12.)](https://web.quartr.com/m/events/401365) · [Q1 26/27 (10. 2. 2027)](https://web.quartr.com/m/events/790994)
- Research log: research/log/2026-11.md (JPM 9. 11., GS 13. 11., MS 15. 11.), research/themes.md (#eu-defense), briefs/alerts/2026-11-18.md
- Web: [Börse Express 18. 11. (cena, mwb, konsenzus)](https://www.boerse-express.com/news/articles/tkms-aktie-mwb-research-bestaetigt-kaufempfehlung-964436) · [t-online (Tradegate, Bernstein, DB)](https://www.t-online.de/finanzen/boerse/aktien/tkms-aktie/de000tkms001/) · [aktiencheck 13. 11. (F127)](https://aktiencheck.de/artikel/tkms-aktie-rund-51-kurspotenzial-doch-das-f127-projekt-birgt-zuendstoff) · [Maritime Executive (vlastnictví)](https://maritime-executive.com/article/thyssenkrupp-spins-off-submarine-builder-tkms-at-last)
