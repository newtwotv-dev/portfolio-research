# Smart Shooter (SMSH) – dossier

_Poslední aktualizace: 30. 12. 2026 · Tier: A · Skupina: Obrana · Quartr: mimo Quartr · IR: [smart-shooter.com](https://www.smart-shooter.com/press/) · oznámení: [MAYA (TASE)](https://maya.tase.co.il), cenný papír TASE 1237742_
_Poslední deep dive: [v1 – 14. 12. 2026](deep-dive-v1.md) · [Claude Doc](https://claude.ai/artifact/8i4tQQ21eNmbM2YoirSpTu)_

## Signál

**Aktuální:** 🟢 **Teze posílena: držet** (deep dive v1). Vážený cíl **23,70 ILS** k 12/2028 (bear 9,51 / base 22,28 / bull 43,31 ILS, 30/45/25) = **~15,8 % p. a.** proti požadovaným **15–20 %**. Hranice Buy (+50 % váženě) ~15,8 ILS. Cena 17,67 ILS (14. 12.) potřebuje jen EBIT 2028 ~11 mil. USD, tedy skoro žádný IDIQ. Q3 ukázala provozní páku, slabinou jsou nové zakázky (Q3 7,7 mil.). Rámec pozice 1,5–3 % (dnes ~2,2–2,4 %). ⚡ přikoupit ke zvážení pod ~16 ILS, jen když obrana klesne pod limit 25 %. [Názor/Odhad, `deep-dive-v1.md`, `valuation-v1.py`] · _od 14. 12. 2026_
**Co by ho zvrátilo:** 🟡/🔴 nové zakázky v Q4 pod ~10 mil. USD (book-to-bill pod 1×), FY 2026 pod 52 mil., hrubá marže pod 50 %, žádný další task order z IDIQ do pol. 2027, velké prodeje insiderů po lock-upu, rychlá deeskalace (Ukrajina, Írán). 🟢 dál: nové zakázky Q4 nad ~15 mil., backlog zpět nad 45 mil., zveřejněná hodnota task orderů z IDIQ.

| Datum | Signál | Důvod | Zdroj |
|---|---|---|---|
| 14. 12. 2026 | 🟢 Teze posílena: držet (deep dive v1) | Vážený výnos ~15,8 % p. a. vs. 15–20 %; Buy pod ~15,8 ILS; cena počítá skoro bez IDIQ, slabé nové zakázky Q3 | [deep-dive-v1.md](deep-dive-v1.md) |
| 27. 11. 2026 | 🟢 Teze posílena | Q3: tržby 17,7 mil. USD (+119 %), hrubá marže 59 %, čistý zisk 6,2 mil., výhled 2026 52–54 mil., první objednávka z IDIQ. Proti: nové zakázky Q3 7,7 mil., backlog 51,6 → ~41,4 mil. | [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121) |
| 20. 11. 2026 | 🟡 Sledovat | Onboarding. Silný růst objednávek a IDIQ do 150 mil. USD, ale propad marží v Q2 a akcie u 52W minima. Výchozí stav do deep dive, test Q3 | [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358), [Army Technology 1. 10.](https://army-technology.com/news/smart-shooter-jiatf-401-smash-contract) |

## Pozice

| Účet | Vlastník | Počet | Prům. cena | Měna | Váha v portfoliu vlastníka |
|---|---|---|---|---|---|
| ibkr (Interactive Brokers) | Tomáš | 28 | 1 721,57 ILA (= 17,22 ILS) | ILS | **2,2 %** (k 26. 11. 2026, `tools/portfolio.py`) |

Michal SMSH nedrží. TASE kotuje v agorotech (ILA, 100 ILA = 1 ILS).

Nerealizovaný P&L při 16,33 ILS (close 26. 11.): Tomáš −5,1 % (`tools/portfolio.py`, kurz ČNB 26. 11.). [Fakt, výpočet]

## Snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Obrana: systémy řízení palby (fire control) SMASH pro lehké zbraně a dálkově ovládané stanice (SMASH HOPPER), hlavně proti malým dronům (C-UAS) [Fakt] | [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358), [Army Technology](https://army-technology.com/news/smart-shooter-jiatf-401-smash-contract) |
| Země HQ, listingy | Izrael. TASE od IPO 2.–3. 3. 2026 (č. 1237742), US dceřiná společnost. Zakladatelé jsou ex-Rafael, firma založena 2011 [Fakt]. Nasdaq listing CEO nevylučuje [Fakt] | [Globes 2. 3.](https://en.globes.co.il/en/article-smart-shooter-raises-nis-200m-in-tase-ipo-1001536422), [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/news/1237742), [Harush](https://mordechaiharush.substack.com/p/25) |
| Market cap / EV | 774,9 mil. ILS (19. 11. 2026), cca 240 mil. USD [Fakt; USD přepočet Odhad přes ČNB USD/ILS ~3,26]. 52,07 mil. akcií [Fakt]. EV cca 160 mil. USD při hotovosti a depozitech 81,75 mil. USD k 31. 3. 2026 [Odhad; hotovost k Q2 doplnit v deep dive] | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742), [Bizportal 28. 5.](https://www.bizportal.co.il/capitalmarket/news/article/20032938) |
| Cena, 52W low–high | **~16,33 ILS** (1 633 ILA, close 26. 11. 2026, +24,6 % d/d po výsledcích Q3; Bizportal v kotaci 1 514 – rozpor, Globes upřednostněn [Fakt, [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121)]). Předtím 13,11 ILS (25. 11.), 14,88 ILS (19. 11.). 18. 11.: 15,44 ILS (−3,02 %), Bizportal to potvrzuje, takže rozpor s 15,85 je vyřešený ve prospěch 15,44. 52W (od IPO) 14,50–27,30 ILS podle Bizportalu, Investing.com uvádí 13,90–28,19 (rozpor, ověřit). Měsíc −17,3 % [Fakt] | [Bizportal – přehled](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742), [Bizportal – zprávy](https://www.bizportal.co.il/capitalmarket/quote/news/1237742), [Investing.com](https://il.investing.com/equities/smart-shooter) |
| Free float / insider ownership | Bizportal: „Smart Shooter“ entita 14,91 % (pravděpodobně Smart Shooter LP, skupina M. Gniwische [Odhad]), Harel 11,97 %, Michal Mor 7,29 % [Fakt]. Substack (23. 7.): kanadské partnerství ~23 %, Phoenix ~21 %, chilský investor ~10 %, free float ~29 % [Fakt, sekundární zdroj]. **Rozpor**, ověřit v MAYA v deep dive | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742), [investresearch Substack](https://investresearch.substack.com/p/smart-shooter-tase-smsh-the-company) |
| Tržby (TTM) | cca 40,3 mil. USD (FY25 36,8 − H1 25 12,8 + H1 26 16,3) [Odhad, výpočet]. FY 2025: 36,8 mil. USD (+50 %), čistý zisk 6,04 mil. [Fakt] | [Substack](https://investresearch.substack.com/p/smart-shooter-tase-smsh-the-company), [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358) |
| Gross / EBIT / FCF / net margin | Q2 2026: hrubá 49,7 % (vs. 56,3 %), provozní 2,5 % (vs. >10 %), upr. EBITDA 6,4 %. H1 2026: hrubá 50,1 %, čistá ztráta 4,9 mil. USD (vč. jednorázových 5,2 mil. závazku vůči izraelskému MO) [Fakt]. FCF doplnit v deep dive | [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358) |
| Net debt / EBITDA | čistá hotovost: 81,75 mil. USD hotovosti a krátkodobých depozit k 31. 3. 2026 (po IPO) [Fakt]. Dluh doplnit v deep dive | [Bizportal 28. 5.](https://www.bizportal.co.il/capitalmarket/news/article/20032938) |
| CEO | Michal Mor (zakladatelka, CEO a předsedkyně), CTO Avshalom Ehrlich (spoluzakladatel), CFO Bruno Keren [Fakt] | [Globes 2. 3.](https://en.globes.co.il/en/article-smart-shooter-raises-nis-200m-in-tase-ipo-1001536422), [Bizportal 26. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040418) |
| Konsenzus (rating, cílová cena) | sell-side pokrytí není [Fakt, [Substack 23. 7.](https://investresearch.substack.com/p/smart-shooter-tase-smsh-the-company)]. P/E TTM 126,6x podle Bizportalu [Fakt] ([Bizportal](https://www.bizportal.co.il/capitalmarket/quote/news/1237742)). EV/tržby TTM cca 4x [Odhad, výpočet] | |
| Denní likvidita | průměrný obrat (90 dní) 3,83 mil. ILS denně, tj. cca 1,2 mil. USD [Fakt; USD Odhad]. 19. 11. jen 0,55 mil. ILS. Podprůměrná [Odhad] | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742) |

## Byznys v kostce

Smart Shooter vyrábí zaměřovače a systémy řízení palby SMASH (2000LE, 3000/3000SA), které se montují na běžnou pušku nebo dálkovou stanici HOPPER. Systém sleduje cíl a výstřel uvolní, až když zbraň míří správně, takže voják se samopalem dokáže sestřelit malý dron. [Fakt, [Army Technology](https://army-technology.com/news/smart-shooter-jiatf-401-smash-contract), [Harush](https://mordechaiharush.substack.com/p/25)] Firma vydělává na prodeji systémů, náhradních dílů, výcviku a servisu. Odběrateli jsou US Army, Marines, Navy, JIATF-401, izraelské MO a evropští i asijští zákazníci. V H1 2026 tvořily USA cca 55 % nových zakázek a 42 % backlogu, Evropa 24 % backlogu. [Fakt, [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358)] V roce 2025 dodala přes 1 000 systémů US armádě a Marines. Kapacita je cca 600 SMASH 3000 měsíčně na jednu směnu, při současném backlogu vytížená asi z 80 %. [Fakt, [Harush](https://mordechaiharush.substack.com/p/25)] Moat tvoří bojově ověřený produkt (IDF ho nasazuje jako „Pagion“) a postavení výhradního dodavatele v programu JIATF-401, kde se ucházelo 50 nabídek. Konkurence od velkých primů (Elbit, Rafael, US firmy) a od startupů ale roste. [Fakt/Názor, [hon.co.il](https://www.hon.co.il/%D7%A1%D7%9E%D7%90%D7%A8%D7%98-%D7%A9%D7%95%D7%98%D7%A8-%D7%97%D7%95%D7%96%D7%94-%D7%90%D7%9E%D7%A8%D7%99%D7%A7%D7%90%D7%99-%D7%A2%D7%93-150-%D7%9E%D7%99%D7%9C%D7%99%D7%95%D7%9F-%D7%93%D7%95%D7%9C/), [Army Technology](https://army-technology.com/news/smart-shooter-jiatf-401-smash-contract)]

## Investiční teze

**Tomášova teze:** doplnit

**Pracovní teze / variant perception:** Trh poslal akcii z vrcholu ~25–27 ILS (červen a červenec) zpět pod cenu IPO. Reagoval na propad marží v Q2 (−16 % v den výsledků) a na skepsi k IDIQ, který má jen strop a negarantuje odběr (Harush čeká čerpání pod polovinu stropu). Dnes za ~240 mil. USD market capu a ~160 mil. EV [Odhad] trh platí zhruba 4x tržby TTM a nevěří, že se růst objednávek promítne do zisku. Naše pracovní varianta: pokud firma v H2 skutečně zaúčtuje ≥34 mil. USD (FY26 by pak bylo kolem 50 mil.) při hrubé marži kolem 50 %, výrazně přeskočí break-even (cca 36 mil. USD ročně podle CFO) a provozní páka může rychle zvednout EPS. JIATF-401 (US Domestic Shield, výhradní dodavatel) je opce navíc, v ceně skoro není. Teze se tak opírá spíš o US C-UAS poptávku než o evropskou obranu. Protiargument: nepravidelné objednávky, historicky kolísavá marže (20 % v 2023, 55 % v 2025, 49,7 % v Q2 26), tenká likvidita, koncentrovaný akcionariát, závislost na M. Mor a geopolitika (mír na Ukrajině nebo s Íránem snižuje válečnou prémii). [Názor]

**Scénáře** (z posledního deep dive):

| Scénář | Pravděpodobnost | Cílová cena | Klíčový předpoklad |
|---|---|---|---|
| Bear | 30 % | 9,51 ILS | válečná prémie mizí, IDIQ symbolický, tržby 2028 ~46 mil. USD, EBIT ~0, 1,5× tržby + hotovost 80 mil. |
| Base | 45 % | 22,28 ILS | IDIQ ~23 % stropu za 2 roky, tržby 2027/28 62/72 mil., hrubá marže 55 %, 15× EBIT 2028 + hotovost 100 mil. |
| Bull | 25 % | 43,31 ILS | C-UAS na pušce jako standard pěchoty, tržby 2028 ~105 mil., marže 57 %, 17× EBIT + hotovost 120 mil. |

Cíl k 12/2028 při USD/ILS 3,32. Vážený 23,70 ILS (+34 % za 2 roky, ~15,8 % p. a.). Laťka 15/18/20 % p. a. pod 17,9/17,0/16,5 ILS, Buy pod ~15,8 ILS. [Odhad, `valuation-v1.py`]

**Potvrdí:** Q3 a Q4 tržby v tempu ~15–17 mil. USD za kvartál, hrubá marže ≥50 %, první task ordery pod JIATF-401, nové evropské zakázky (Polsko/Grot), book-to-bill nad 1x i po velkých dodávkách. · **Vyvrátí:** H2 tržby výrazně pod 34 mil. USD, marže pod ~45 %, žádné objednávky z IDIQ do pol. 2027, ztráta US zákazníka nebo exportní licence. [Názor]

## KPI ke sledování

| KPI | Poslední hodnota | Předchozí | Trend | Zdroj |
|---|---|---|---|---|
| Tržby (kvartál) | **17,7 mil. USD (Q3 26, +119 % r/r)**. 9M cca 34,0 mil. [Odhad, součet H1 + Q3] | 9,7 mil. (Q2 26, +29 %), 6,6 mil. (Q1 26) | ↑↑ [Fakt] | [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121),  [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358), [Bizportal 28. 5.](https://www.bizportal.co.il/capitalmarket/news/article/20032938) |
| Nové zakázky / book-to-bill | **Q3 7,7 mil. USD (vs. 17,9 mil. v Q3 25)**, book-to-bill Q3 cca 0,4x [Odhad, výpočet]. YTD nové závazné smlouvy 50,7 mil. (+39 %) | Q2 25 mil. (+71 %), H1 43 mil. (+133 %), B2B H1 cca 2,6x | ↓ [Fakt; B2B výpočet] | [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121),  [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358) |
| Backlog | **~41,4 mil. USD k 30. 9.** (+10 % r/r, ~−10 mil. q/q kvůli zrychleným dodávkám; IDIQ v backlogu není) | 51,6 mil. (30. 6.), 36 mil. (31. 3.), 25 mil. (konec 2025) | ↓ [Fakt] | [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121),  [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358), [Substack](https://investresearch.substack.com/p/smart-shooter-tase-smsh-the-company) |
| Hrubá marže | **59 % (Q3 26)** | 48 % (Q3 25), 49,7 % (Q2 26), 55 % FY25 | ↑ [Fakt] | [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121),  [Bizportal 26. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040418) |
| Čistý zisk / upr. čistý zisk | **6,2 mil. / 6,5 mil. USD (Q3 26)** vs. 0,55 mil. (Q3 25) | – | ↑ [Fakt] | [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121), [Globes 26. 11. – trh](https://globes.co.il/news/article.aspx?did=1001565016) |
| Upr. EBITDA / provozní zisk | Q3 v dostupných článcích chybí (doplnit z MAYA); 0,62 mil. / 0,24 mil. USD (Q2 26) | 0,94 / 0,78 mil. (Q2 25) | ↓ [Fakt] | [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358) |
| Čerpání IDIQ JIATF-401 (strop 150 mil. USD, 36 měsíců do 27. 9. 2029) | **první závazná objednávka přijata** (hodnota nezveřejněna), realizaci rámce CEO čeká „v průběhu 2027“ | žádný task order | ↑ [Fakt] | [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121),  [Army Technology](https://army-technology.com/news/smart-shooter-jiatf-401-smash-contract) |

## Poslední výsledky

**Q3 2026 (zveřejněno 26. 11. 2026):** tržby 17,7 mil. USD (+119 % r/r), hrubá marže 59 % (vs. 48 %), čistý zisk 6,2 mil. USD (vs. 0,55 mil.; víc než celý FY25), upravený čistý zisk 6,5 mil. USD. Nové zakázky 7,7 mil. USD (vs. 17,9 mil.), YTD 50,7 mil. (+39 %). Backlog ~41,4 mil. USD (+10 % r/r, ~−10 mil. proti 30. 6.). Výhled tržeb 2026 zvýšen na 52–54 mil. USD. Přijata první závazná objednávka z US IDIQ (až 150 mil. USD na 3 roky, jediný dodavatel). Doplněno 29. 11.: 9M tržby ~34,0 mil. USD (+63 %), upravená EBITDA 9M ~6,5 mil. USD, hotovost ~57 mil. USD + vklady ~27,8 mil., bez bankovního dluhu; provozní zisk doplnit z MAYA. [Fakt, [IsraelDefense](https://www.israeldefense.co.il/node/73297), sponzorovaný článek] Akcie +~25 %. [Fakt, [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121), [Globes 26. 11. – trh](https://globes.co.il/news/article.aspx?did=1001565016)] Firma tak splnila slib ≥34 mil. USD v H2 už z poloviny v jediném kvartálu a marže se vrátila nad 50 %. [Odhad/Názor]

**Q2 a H1 2026 (zveřejněno 25. 8. 2026):** Q2 tržby 9,7 mil. USD (+29 % r/r), hrubá marže 49,7 % (vs. 56,3 %), provozní zisk 0,24 mil. (−69 %), upr. EBITDA 0,62 mil. (−34 %). Upravený čistý zisk 1,9 mil. USD vznikl hlavně z finančních výnosů (úroky z peněz z IPO a FX), ne z provozu. [Fakt, [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358)] H1: tržby 16,3 mil. (+27 %), čistá ztráta 4,9 mil. USD, v níž je jednorázový náklad 5,2 mil. za prvotní zaúčtování závazku vůči izraelskému MO (v Q1 reportu uváděno 6,2 mil., rozpor). [Fakt, tamtéž, [Bizportal 28. 5.](https://www.bizportal.co.il/capitalmarket/news/article/20032938)] Akcie ten den −16 %. [Fakt, [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/news/1237742)] Přechodné: mix (inženýrské zakázky, geografie) a cca 2 pb z jednorázových grantů k IPO. [Fakt, management, [Bizportal 26. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040418)] Strukturální: R&D (+58 %) a G&A (víc než 2x) rostou rychleji než tržby, firma je veřejná a staví kapacitu. [Fakt/Názor] Konsenzus neexistuje.

## Guidance a management

- **Nově (26. 11.): výhled tržeb 2026 52–54 mil. USD** (dřív „aspoň 50 mil.“), implicitně Q4 cca 18–20 mil. [Fakt, [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121); Q4 Odhad, výpočet]. CEO M. Mor: realizace IDIQ v průběhu 2027, pokles backlogu = zrychlené dodávky. [Fakt, tamtéž]
- Formální guidance firma dřív nedávala. Management se „nezaváže k cílům, které nemusí splnit“ a kvartální run-rate odmítl. [Fakt, [Bizportal 26. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040418)]
- Z backlogu má být v H2 2026 dodáno a zaúčtováno aspoň 34 mil. USD, tedy implicitně ~17 mil. za kvartál vs. 9,7 mil. v Q2. V květnu firma mluvila o ≥40 mil. z backlogu za celý rok 2026. [Fakt, [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358), [Bizportal 28. 5.](https://www.bizportal.co.il/capitalmarket/news/article/20032938)]
- CFO B. Keren: break-even vyžaduje cca 36 mil. USD ročních tržeb. [Fakt, [Bizportal 30. 9.](https://www.bizportal.co.il/capitalmarket/quote/news/1237742)]
- Tón: CEO M. Mor žádá „zoom-out“ a za důležitější než čísla považuje výběr za výhradního dodavatele. Je otevřená Nasdaq listingu nebo strategické transakci. [Fakt, [Bizportal 26. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040418), [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/news/1237742)]

## Katalyzátory

| Datum | Událost | Proč na tom záleží |
|---|---|---|
| ~březen 2027 [Odhad] | Výsledky Q4 a FY 2026 | splnění výhledu 52–54 mil. USD, nové zakázky a backlog po slabém Q3 |
| ~16. 12. 2026 | Knesset: hlasování o nové vládě (další pokusy 13. 1. a 17. 2., případné volby ~18. 5. 2027) | #israel: kontinuita bezpečnostní politiky vs. deeskalace s Íránem (BCA 2. 11.) |
| průběžně | Task ordery pod IDIQ JIATF-401 / Domestic Shield (strop 150 mil. USD do 9/2029) | přemění strop na backlog. Zatím bez minima a bez první objednávky |
| průběžně | Evropa: integrace SMASH 3000 na polské MSBS Grot (demo WITU 9. 10.) | možný vstup do polské armády (#eu-defense) |
| doplnit | Konec lock-upů insiderů po IPO (březen 2026) | riziko převisu nabídky. Termíny doplnit v deep dive z prospektu |
| průběžně | Mírová jednání Ukrajina / Írán | nižší válečná prémie pro obranné tituly (Gavekal 6. 11.) |

## Rizika

1. **Exekuce a marže:** H2 musí přinést víc než dvojnásobek tempa H1, hrubá marže historicky kolísá (20 % → 55 % → 49,7 %). [Fakt, [Harush](https://mordechaiharush.substack.com/p/25)]
2. **Nepravidelné objednávky a IDIQ bez garance:** strop 150 mil. USD negarantuje odběr. Ve stejný den Army udělila 10 C-UAS IDIQ za ~4,15 mld. USD a SMSH dostala nejnižší strop. [Fakt, tamtéž]
3. **Koncentrace zákazníků a geopolitika:** USA jsou ~42 % backlogu, izraelské MO 15 %. Hrozí exportní licence, demokratický Kongres proti podpoře Izraele (ING 4. 11.) a mír na Ukrajině nebo s Íránem. [Fakt/Názor, [Bizportal 25. 8.](https://www.bizportal.co.il/capitalmarket/news/article/20040358)]
4. **Likvidita a akcionářská struktura:** obrat ~1,2 mil. USD denně, koncentrovaní držitelé, nejasná data o podílech, závislost na M. Mor. [Fakt/Názor]
5. **Konkurence:** velcí primové a startupy vstupují do C-UAS, dlouhodobě i laserové a směrované zbraně. [Názor, [Substack](https://investresearch.substack.com/p/smart-shooter-tase-smsh-the-company)]
6. **Měna:** tržby v USD, akcie v ILS, Tomáš počítá v CZK. GS čeká slabší šekel (USD/ILS 3,35), ING silnější (3,05). [Fakt, research log]

## Broker views a zmínky

SMSH sell-side pokrytí nemá. V logu je jen makro kontext (#israel, #eu-defense) a zmínky z Trackeru.

| Datum | Instituce | Co říká | Odkaz do logu |
|---|---|---|---|
| 16. 12. 2026 | MS (Liwag, A&D 2027 Outlook) | Peer: Elbit EW, **PT 840 → 945 USD** (~46× EPS 2027E); valuace izraelské obrany dál vysoká. SMSH jménem nezmíněn [Fakt] | log 2026-12 · MS 16. 12. (A&D 2027 Outlook) |
| 11. 12. 2026 | GS (Top of Mind) | Eisenkot premiérem Izraele; GS to řadí mezi důvody poklesu ropy (deeskalace) [Fakt]. MS sales: evropská obrana +2,5 % za týden [Fakt] | log 2026-12 · GS 11. 12. (Top of Mind in Macro Research) |
| 26. 11. 2026 | Tracker (Globes) | Výsledky Q3 nad naší laťkou (tržby 17,7 mil., marže 59 %), výhled 52–54 mil. USD; trh +~25 %. Sell-side pokrytí dál žádné | [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121) |
| 25. 11. 2026 | GS / MS (makro) | GS EM FX: dál short ILS (cca −6 % od 4. 11.); MS EEMEA: BoI 3,25 % celý horizont | log 2026-11 · GS 25. 11., MS 23. 11. |
| 19. 11. 2026 | Tracker | Bez novinek. Close 18. 11. 15,44 ILS (TradingView, Bizportal 15,85, rozpor). Q3 zatím nevyšly | state.json → pending_mentions |
| 18. 11. 2026 | Tracker | 16. 11. −5,5 % bez zprávy. Výsledky Q3 do 30. 11. [Odhad]. GS: USD/ILS 3,35 | state.json → pending_mentions |
| 13. 11. 2026 | GS | FX Outlook: slabší šekel (USD/ILS 3,35), vysoká citlivost na US tech sentiment | log 2026-11 · GS 13. 11. |
| 13. 11. 2026 | GS | Europe Equity 2027: Defense OW (~20% růst EPS, PEG pod 1), SMSH jen nepřímo | log 2026-11 · GS 13. 11. |
| 13. 11. 2026 | Gavekal | NATO je podle C. Gavea mrtvé a Evropa musí výrazně zvýšit výdaje na obranu. Izrael je ve složité pozici | log 2026-11 · Gavekal 13. 11. |
| 13. 11. 2026 | SG | Netanjahu může tlačit Washington k tvrdšímu postupu vůči Íránu, vzestup Eisenkota by to zkrátil | log 2026-11 · SG 13. 11. |
| 12. 11. 2026 | ING | FX 2027: USD/ILS 3,05 (silnější šekel, citlivý na US tech) | log 2026-11 · ING 12. 11. |
| 6. 11. 2026 | Gavekal | Mírová jednání snižují válečnou prémii obrany. Odchod Netanjahua snižuje riziko dalších útoků na Írán | log 2026-11 · Gavekal 6. 11. |
| 6. 11. 2026 | GS | FX Trader: ILS za 12M slabší, 3,35 | log 2026-11 · GS 6. 11. |
| 4. 11. 2026 | ING | Riziko zpomalení evropských obranných výdajů a vynucené dohody. Demokraté budou tlačit proti podpoře Izraele | log 2026-11 · ING 4. 11. |
| 2. 11. 2026 | BCA | Volby bez vítěze, Netanjahu úřadující premiér (kontinuita bezpečnostní politiky), riziko eskalace s Íránem 30 %. Opoziční vláda = lepší fiskální výhled | log 2026-11 · BCA 2. 11. |

**Rozpory:** (1) Izraelská politika: Gavekal (6. 11.) píše, že Netanjahu nebyl znovu zvolen. BCA (2. 11.) to upřesňuje: volby skončily bez vítěze a Netanjahu zůstává jako úřadující premiér, dokud nevznikne vláda. (2) Šekel: GS čeká USD/ILS 3,35, ING 3,05. (3) Evropská obrana: GS má sektor OW a Gavekal čeká prudký růst výdajů, ING naopak varuje před zpomalením. Pro SMSH má Evropa menší váhu (15 % nových zakázek v H1), rozhoduje US C-UAS. [Fakt/Názor]

## Deník změn

| Datum | Změna | Zdroj |
|---|---|---|
| 30. 12. 2026 | TASE 29. 12. **1 710 ag. (+5,4 % z 1 622)**, bez nalezeného oznámení (MAYA/tisk). Signál 🟢 beze změny [Fakt] | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742) |
| 29. 12. 2026 | **Doplněno se zpožděním (zpráva z 17. 12., předchozí běhy ji nezachytily):** nová zakázka izraelského MO pro IDF za **~8,5 mil. ILS (~2,6 mil. USD při USD/ILS ~3,31 z kurzů ČNB 23. 12.)** na dálkově ovládané elektro-optické systémy řízení palby včetně úprav na nové platformy IDF; inženýrské úpravy, převod do výroby a postupné dodávky během 18 měsíců. Firma letos hlásila dvě dřívější zakázky MO za ~12,5 mil. ILS. Hodnota se **započte proti závazku vůči MO z IPO** (prospekt 26. 2. 2026; v 9M ~5,3 mil. USD), takže jde spíš o vyrovnání závazku výrobou než o novou hotovost [Fakt]. Spolu se zakázkou NATO z 1. 12. (~1,1 mil. USD) je zveřejněných nových zakázek Q4 zatím ~3,7 mil. USD, laťka deep dive je ≥ 15 mil. (🟢) / pod ~10 mil. (🔴) [Odhad – firma nemusí hlásit každou zakázku]. Signál 🟢 beze změny, alert ne (malá zakázka, nehýbe tezí) [Názor] | [Funder 17. 12.](https://funder.co.il/article/218178) |
| 14. 12. 2026 | **Deep dive v1** (na povel z chatu): 🟢 držet; scénáře 9,51/22,28/43,31 ILS (30/45/25), vážený 23,70 ILS ~15,8 % p. a. vs. 15–20 %; akcionáři podle TheMarker (Harel 15,3 %, Phoenix 13,7 %, Smart Shooter Z 14,88 %, Mor 7,2 %, Migdal 6,5 %, Ehrlich 3,6 %); cena 14. 12. 17,67 ILS (+7,9 %, zpráva nedohledána); do refresh_queue (~březen 2027) | [deep-dive-v1.md](deep-dive-v1.md), [TheMarker](https://finance.themarker.com/stock/1237742) |
| 8. 12. 2026 | 7. 12. **−9,6 % na 1 620 ag. (16,20 ILS)** z 1 792 [Fakt, TheMarker 17:32, 1 zdroj]. Firemní zprávu ani oznámení na MAYA jsem nenašel; TA-35 týž den −1,75 %, evropská obrana slabá (RHM −2,8 %, TKMS −4,5 %). Cena je zpět zhruba na úrovni po výsledcích Q3 (26. 11. ~16,33 ILS), od weekly (17,92) −9,6 %. Bez fundamentální zprávy jde o pohyb ceny, ne změnu teze → 🟢 beze změny [Názor]; ověřit MAYA | [TheMarker](https://finance.themarker.com/stock/1237742), [ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/marktberichte/ta-35-closes-1-75-prozent-lower-as-tel-aviv-stocks-retreat/70655656) |
| 5. 12. 2026 | Close 4. 12. **1 792 ag. (+5,6 %)**, zpráva nedohledána. Inbox: MS A&D – Elbit (nejbližší kotovaný izraelský peer) P/E CY27 35,8×, EW, cíl 840 USD. Signál beze změny | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742), log 2026-12 · MS 4. 12. (A&D Flyby) |
| 3. 12. 2026 | Close 2. 12. **1 650 ag. (−4,24 %)** bez dohledané zprávy (TA-35 −0,34 %), od 30. 11. (1 733) −4,8 %. Signál beze změny | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742), [TheMarker](https://finance.themarker.com/stock/1237742) |
| 1. 12. 2026 | Nová zakázka ~1,1 mil. USD od MO nejmenované evropské země NATO (první zákazník v zemi): SMASH 3000 SA proti dronům, dodávka Q2/2027, opce na SMASH X4 a HOPPER do konce 2028 (~2 % výhledu tržeb 2026, strategicky další země NATO) [Fakt]. Akcie 30. 11. vnitrodenně 1 733 ag. (+3,2 %). 26. 11. Hakshara Participations prodala 60 000 akcií za 1 608 ag. (blok). Signál beze změny | [Bizportal](https://www.bizportal.co.il/capitalmarket/news/article/20050979), [Raksha Anirveda](https://raksha-anirveda.com/smart-shooter-secures-contract-worth-1-1-million-with-a-new-customer-a-european-nato-member-nation/), [Globes](https://www.globes.co.il/portal/instrument.aspx?instrumentid=640583) |
| 20. 11. 2026 | Onboarding (rychlý dossier) | Deep dive – onboarding |
| 27. 11. 2026 | **Výsledky Q3 (26. 11.)**: tržby 17,7 mil. USD (+119 %), hrubá marže 59 %, čistý zisk 6,2 mil., výhled 2026 52–54 mil., první objednávka z IDIQ; backlog ~41,4 mil. (−10 mil. q/q), nové zakázky 7,7 mil. Akcie +~25 % na ~16,33 ILS. **Signál 🟡 → 🟢.** Aktualizovány Signál, Snapshot, KPI, Poslední výsledky, Guidance, Katalyzátory | [Globes 26. 11.](https://www.globes.co.il/news/article.aspx?did=1001565121), [Globes 26. 11. – trh](https://globes.co.il/news/article.aspx?did=1001565016) |
| 25.–26. 11. 2026 | 25. 11. −4,5 % na 13,11 ILS bez zprávy (Q3 ještě nevyšly) | Tracker 26. 11. |
| 20. 11. 2026 | Rozpor ceny 18. 11. vyřešen: Bizportal potvrzuje 1 544 ILA (15,44 ILS, −3,02 %). Close 19. 11. 14,88 ILS (−3,63 %), měsíc −17,3 %, blízko 52W minima. Bez firemních zpráv | [Bizportal](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742) |
| 28. 11. 2026 | 27. 11. TASE 1 679 ag. (+2,3 %, Globes/Bizportal; implikovaný close 26. 11. 1 641, ne 1 633), od weekly 20. 11. +15,8 %. Nové oznámení na MAYA nenalezeno. CFO (Bizportal): při tržbách ~20 mil. USD za kvartál čistá marže 25–30 %; hotovost ~57 mil. USD + 27,8 mil. vklady, bez dluhu | [Bizportal](https://www.bizportal.co.il/capitalmarket/news/article/20050287), [sponser](https://m.sponser.co.il/qoute.php?symbol=1237742) |
| 29. 11. 2026 | Doplněno k Q3 (IsraelDefense, sponzorovaný článek): 9M tržby ~34,0 mil. USD (+63 %), hrubá marže 9M 55 %, upravená EBITDA 9M ~6,5 mil. / Q3 ~5,8 mil. USD, hotovost ~57 mil. USD + krátkodobé vklady ~27,8 mil., bez bankovního dluhu; náklady: R&D 9M +~15 %, administrativa +50 % a víc, jednorázový závazek vůči MO ~5,3 mil. USD v souvislosti s IPO; rizika podle článku – posilující šekel, exportní licence, cla. Signál 🟢 beze změny | [IsraelDefense 26. 11.](https://www.israeldefense.co.il/node/73297) |

## Zdroje

- Oznámení: [MAYA (TASE)](https://maya.tase.co.il) – Q3 2026 ověřit · [TASE – data cenného papíru](https://market.tase.co.il/en/market_data/security/1237742) · [web firmy – tisk](https://www.smart-shooter.com/press/)
- Izraelský tisk: [Bizportal 25. 8. (Q2)](https://www.bizportal.co.il/capitalmarket/news/article/20040358) · [Bizportal 26. 8. (rozhovor CEO/CFO)](https://www.bizportal.co.il/capitalmarket/news/article/20040418) · [Bizportal 28. 5. (Q1)](https://www.bizportal.co.il/capitalmarket/news/article/20032938) · [Bizportal – zprávy a cena 18. 11.](https://www.bizportal.co.il/capitalmarket/quote/news/1237742) · [Bizportal – přehled a cena 19. 11.](https://www.bizportal.co.il/capitalmarket/quote/generalview/1237742) · [Globes 2. 3. (IPO)](https://en.globes.co.il/en/article-smart-shooter-raises-nis-200m-in-tase-ipo-1001536422) · [hon.co.il 5. 10.](https://www.hon.co.il/%D7%A1%D7%9E%D7%90%D7%A8%D7%98-%D7%A9%D7%95%D7%98%D7%A8-%D7%97%D7%95%D7%96%D7%94-%D7%90%D7%9E%D7%A8%D7%99%D7%A7%D7%90%D7%99-%D7%A2%D7%93-150-%D7%9E%D7%99%D7%9C%D7%99%D7%95%D7%9F-%D7%93%D7%95%D7%9C/)
- Zakázky: [Army Technology 1. 10. (IDIQ JIATF-401)](https://army-technology.com/news/smart-shooter-jiatf-401-smash-contract) · [Ynet 30. 9.](https://www.ynetnews.com/business/article/s13sdi99zl) · [EDR 25. 3. (první objednávka JIATF-401)](https://www.edrmagazine.eu/?p=50928) · [IsraelDefense 31. 5. (Q1)](https://www.israeldefense.co.il/en/node/69198)
- Analýzy: [investresearch Substack 23. 7.](https://investresearch.substack.com/p/smart-shooter-tase-smsh-the-company) · [M. Harush Substack 30. 9. (IDIQ)](https://mordechaiharush.substack.com/p/25) · [Investing.com (52W)](https://il.investing.com/equities/smart-shooter)
- Research log: research/log/2026-11.md (BCA 2. 11., ING 4. 11., GS a Gavekal 6. 11., ING 12. 11., GS, Gavekal a SG 13. 11.), research/themes.md (#israel, #eu-defense), state.json → pending_mentions
