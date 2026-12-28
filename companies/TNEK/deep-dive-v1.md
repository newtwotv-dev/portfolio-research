# Deep dive: TNE Korea (TNEK) – v1 – 28. 12. 2026

_Claude Doc: https://claude.ai/artifact/JFsNsSDC4A3APbABdUgrQz_

## Verdikt

- **Signál:** 🟡 **Sledovat: teď nekupovat.** Po rally z \~11 600 na 22 150 KRW už cena počítá s náběhem zákazníka B (SOFC, pravděpodobně Bloom Energy). Vážený výnos \~3 % p. a. je hluboko pod požadovanými 18–22 %. ⚡ Koupit ke zvážení až pod \~16 000 KRW (blízko IPO ceny 15 300), ideálně po uvolnění lock-upů (29. 12. a 29. 1.) a po výsledcích FY 2026. \[Názor\]
- **Teze v jedné větě:** Technologie je reálná (8 let kvalifikace u B, vzduchová ložiska, kapacita 50 → 171 mld. KRW). Plán 2026 (55,2 mld.) ale firma nesplní: za 9M má 32,0 mld. a i růstová čísla brokerů implikují jen \~45–47 mld. Celá valuace tak stojí na roce 2027 a jednom zákazníkovi. \[Fakt/Odhad, [Job-post](https://www.job-post.co.kr/news/articleView.html?idxno=247534), Python\]
- **Scénáře (horizont 2 roky, cíl k 12/2028):** bear **9 023 KRW** (−59 %, 35 %) · base **23 853 KRW** (+8 %, 45 %) · bull **47 967 KRW** (+117 %, 20 %). **Vážený 23 485 KRW = +6 % za 2 roky, \~3 % p. a.** \[Odhad, Python\]
- **Požadovaný výnos 18–22 % p. a.** Laťku splňuje cena pod \~15 800–16 900 KRW. Hranice Buy (+50 %) je \~15 700 KRW. \[Odhad, Python\]
- **Pozice:** Tomáš ani Michal TNEK nedrží (tier B, plánovaný nákup). Při vstupu max. **1–1,5 %** portfolia. Michalovi nedoporučuji. \[Názor\]
- **Co rozhodne:** absorpce lock-upů (29. 12. 2026 → free float \~60 %, 29. 1. 2027 → \~69 %), výsledky FY 2026 (\~březen 2027) a první dodávky nové sady pro B v 1H 2027.

*Verze v1. Cena **22 150 KRW** (close 24. 12. 2026, −1,6 %, poslední známý close; 28. 12. nedán). Firma je mimo Quartr, zdroje jsou korejský tisk, IPO report Eugene a zprávy brokerů v tisku. DART přímo neověřen. Výpočty v `companies/TNEK/valuation-v1.py`.*

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
| --- | --- | --- |
| Sektor | Průmysl: vysokootáčkové turbostroje (blowery, kompresory se vzduchovými ložisky) pro SOFC palivové články, vodíková auta a průmysl \[Fakt\] | dossier ([Eugene](https://www.finuts.co.kr/datas/report/8e1a62a56727ca683320d27826eba3a3646cab8f.pdf)) |
| HQ, listing | Korea (Osong, Cheongju), KOSDAQ 0053F0 od 29. 10. 2026, technologický režim, IPO 15 300 KRW (horní hranice), 2,4 mil. akcií za 36,7 mld. KRW \[Fakt\] | [etoday](https://www.etoday.co.kr/news/view/2641486), dossier |
| Cena, od IPO | **22 150 KRW** (24. 12.). Od IPO 11 600 (26. 11.) až 34 500 KRW (intraday 1. den) \[Fakt\] | dossier, [Topstar](https://www.topstarnews.net/news/articleView.html?idxno=16261725) |
| Market cap / EV | **\~252 mld. KRW** (11,36 mil. akcií) ≈ 4,3 mld. CZK. EV \~227 mld. při čisté hotovosti \~25 mld. \[Odhad, neověřeno\] | Python |
| Tržby | 2025: 23,5 mld. KRW (+46 %). **9M 2026: \~32,0 mld. (+105,7 %)**, Q3 \~10,9 mld. (+35,8 %) \[Fakt\] | [Job-post](https://www.job-post.co.kr/news/articleView.html?idxno=247534), [WideDaily](https://www.widedaily.com/news/articleView.html?idxno=305250) |
| Marže | provozní zisk 9M 2026 \~4,6 mld. (\~14 %), Q3 \~1,1 mld. (\~10,5 %). 2025 ztráta −1,8 mld. \[Fakt/výpočet\] | tamtéž, dossier |
| Rozvaha | debt ratio 164 % (H1 2026, z 1 830 % v 2023), 5,8 mld. z IPO na splátku dluhu. Čistý dluh/hotovost po IPO neověřeny \[Fakt\] | dossier ([IB Tomato](https://www.newstomato.com/ReadNews.aspx?no=1312627)) |
| Násobky | na plán firmy 2027 (čistý zisk 15,5 mld.) P/E **16,2×**. Na 2026E (\~45 mld.) P/S \~5,6× \[Odhad, Python\] | Python |
| CEO | Park Ki-cheol (spoluzakladatel, 11,7 %) \[Fakt\] | dossier |
| Konsenzus | bez ratingů. Shinhan (22. 12.): 2027E tržby 109,4 mld., OP 17,6 mld. KIS (1. 12.): 2027E 108 mld., OP 21,4 mld. \[Fakt\] | dossier ([Asiae](https://view.asiae.co.kr/article/2026122117000501658), [WideDaily](https://www.widedaily.com/news/articleView.html?idxno=305250)) |
| Likvidita | 0,17–5 mil. ks denně, spekulativní retailový obrat. 17.–18. 12. KRX „investment warning“ \[Fakt\] | dossier, [Job-post](https://www.job-post.co.kr/news/articleView.html?idxno=247534) |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** Tomáš TNEK přidal 11/2026 jako plánovaný nákup („picks & shovels“ na on-site napájení AI datacenter přes SOFC). \[Fakt, dossier\]
- **Proč je cena tam, kde je:** IPO se zdvojnásobilo 1. den, pak propad pod IPO cenu (26. 11.: 11 600). Od 30. 11. rally o +90 % na zprávu Bloombergu, že SpaceX chce u Starbase \~4,3 GW palivových článků Bloom Energy, a díky KIS, která má TNEK za druhou volbu mezi korejskými dodavateli Bloomu. 17. 12. investment warning, 23. 12. −11,9 % před lock-upem. \[Fakt, dossier, [Vegannews](https://www.vegannews.co.kr/news/article.html?no=415305), [Job-post](https://www.job-post.co.kr/news/articleView.html?idxno=247534)\]
- **Trh:** on-site energetika pro datacentra (palivové články místo čekání na síť). MS (4. 11.) vidí Bloom mezi vítězi texaských omezení datacenter a Wilson ho přidal do FMBL. \[Fakt, log 2026-11 · MS 4. 11., MS 30. 11.\]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** TNEK je korejský dodavatel do řetězce Bloom Energy a SpaceX a jeho tržby se v 2027 zdvojnásobí až ztřojnásobí (Shinhan +143 %, KIS +131 %). Korejský retail to hraje jako téma, odtud investment warning. \[Fakt, dossier\]

**Co si myslím já:** Růst je reálný, ale už je v ceně a trh přeskakuje dvě rizika. (1) **Rok 2026 nevyjde podle plánu:** k plánu 55,2 mld. chybí ve Q4 23,2 mld., tedy dvojnásobek Q3. Brokerská růstová čísla implikují 2026E jen \~45–47 mld. První výsledky po IPO tak nejspíš budou „minout plán“. (2) **Koncentrace:** skákat se má hlavně u zákazníka B (plán on-site 30,9 → 73,3 mld., \~76 % tržeb 2027). Spojení se SpaceX je odvozené z žádosti o emisní povolení, ne ze smlouvy TNEK. \[Fakt/Odhad, Python, dossier\]

**Kde je trh vedle:** Při dnešní ceně zaplatíš \~16× čistý zisk 2027 podle plánu firmy, který už o rok dřív nesplní. V base scénáři (rampa o rok pozadě proti brokerům) vychází fér hodnota \~23 900 KRW, tedy skoro dnešní cena. Upside je jen v bull scénáři. \[Odhad, Python\]

**Závěr:** Variant perception existuje, ale je **spíš opatrná vůči trhu**: firma je kvalitní, cena předběhla. Edge je v trpělivosti, tedy počkat na lock-upy a na první výsledky pod plánem. \[Názor\]

## Krok 3 – byznys model

**Co firma dělá:** Navrhuje a vyrábí malé vysokootáčkové turbostroje (bezolejová vzduchová ložiska, vysokootáčkové motory, výkonová elektronika): vzduchové a recirkulační blowery pro SOFC, kompresory pro vodíková auta, průmyslové turbo blowery (čištění vod, procesy) a menší letecké aplikace (ACM pro KF-21). Založena 2014. \[Fakt, [Sedaily](https://m.sedaily.com/article/20107557), dossier\]

**Mix tržeb 2025:** on-site energetika 33 %, průmysl 34 %, eko-auta 13 %, letectví 6 %. \[Fakt, dossier ([Eugene](https://www.finuts.co.kr/datas/report/8e1a62a56727ca683320d27826eba3a3646cab8f.pdf))\]

**Zákazník B:** americký výrobce SOFC (podle tisku Bloom Energy, nepotvrzeno), dodávky od 2018 po 8+ letech vývoje, \~37 % tržeb H1 2026. Od 1H 2027 má TNEK dodávat novou sadu (recirkulační blower + 2 invertoři) s \~2,8× vyšší tržbou na modul (Shinhan). \[Fakt/Odhad, dossier ([Asiae](https://view.asiae.co.kr/article/2026122117000501658))\]

**Kapacita:** Osong \~50 mld. KRW tržeb ročně při vytížení 90–100 %. Rozvoj na \~171 mld. a 210+ mld. do 2030 (z peněz z IPO 8,9 mld. na 2. linku). \[Fakt, dossier\]

**Moat:** Střední. Dlouhý kvalifikační cyklus (5–8 let) a specializovaná ložiska dělají výměnu dodavatele drahou. Proti stojí malá vyjednávací síla vůči jednomu velkému odběrateli a konkurence korejských dodavatelů Bloomu (KIS má jako první volbu Vinatech). \[Názor, dossier\]

## Krok 4–6 – finance, rozvaha, kvalita zisku

**Tržby a ziskovost** \[Fakt, zdroje v tabulce\]

| Období | Tržby (mld. KRW) | Provozní zisk (mld. KRW) | Zdroj |
| --- | --- | --- | --- |
| 2023 | 10,8 | ztráta | dossier (Eugene) |
| 2024 | 16,1 | ztráta | dossier (Eugene) |
| 2025 | 23,5 | −1,8 | dossier (Eugene) |
| H1 2026 | 21,1 | 3,5 | [Sedaily](https://m.sedaily.com/article/20107557) |
| Q3 2026 | \~10,9 (+35,8 %) | \~1,1 | [Job-post](https://www.job-post.co.kr/news/articleView.html?idxno=247534) |
| 9M 2026 | \~32,0 (+105,7 %) | \~4,6 | [Job-post](https://www.job-post.co.kr/news/articleView.html?idxno=247534), [WideDaily](https://www.widedaily.com/news/articleView.html?idxno=305250) |
| 2026 plán firmy | 55,2 | 6,1 | dossier (Eugene) |
| 2027 plán firmy | 96,6 | 19,5 (NI 15,5) | dossier (Eugene) |
| 2027E Shinhan / KIS | 109,4 / 108 | 17,6 / 21,4 | dossier ([Asiae](https://view.asiae.co.kr/article/2026122117000501658)) |

- **Q3 zpomalil:** tržby proti H1 jen \~10,9 mld. a marže klesla z \~16 % na \~10,5 %. Firma je ve fázi před náběhem nové sady pro B, takže kvartály kolísají podle objednávek. \[Fakt/Odhad\]
- **Plán 2026 je mimo dosah:** Q4 by musel přinést 23,2 mld., tedy více než celé H1. Brokeři mlčky počítají s \~45–47 mld. To je první pravděpodobné zklamání po IPO. Korejský trh u technologických IPO typicky trestá nesplnění plánu, který byl podkladem pro ocenění. \[Odhad, Python; \[Názor\]\]

**Rozvaha:** Debt ratio kleslo z 1 830 % (2023) na 164 % (H1 2026). IPO přineslo 36,7 mld. hrubě, z toho 5,8 mld. jde na splátku dluhu a 8,9 mld. na 2. linku. Pracuji s čistou hotovostí \~25 mld. KRW, ale přesné číslo po IPO jsem v DART neověřil. \[Fakt/Odhad\]

**Kvalita zisku:** Zisk je mladý (první ziskový rok 2026) a závisí na mixu u jednoho zákazníka. Vedle ziskovosti je důležitý pracovní kapitál: při náběhu výroby pro B porostou zásoby a pohledávky, takže FCF bude v 2027 za ziskem zaostávat. Opce a RSU zaměstnanců po IPO mohou přinést mírné ředění. \[Odhad/Názor\]

**Účetní red flags:** Žádné známé. Technologický režim IPO (특례상장) znamená, že firma nemusela splnit standardní kritéria ziskovosti, a KRX u takových firem sleduje plnění plánu. \[Fakt/Názor\]

## Krok 7–8 – management, akcionáři, lock-upy

- **Management:** Zakladatelé jsou inženýři. CEO Park Ki-cheol drží 11,7 %, CTO Kim Kyung-soo 8,4 %, Song 1,2 % a všichni mají 36měsíční lock-up. Zájmy jsou sladěné, ale firma nemá zkušenost s kapitálovým trhem a guidance zatím vychází příliš optimisticky (plán 2026). \[Fakt, dossier; \[Názor\]\]
- **Strategický akcionář:** PHC drží 9,8 %, zbytek pre-IPO tvoří VC fondy. \[Fakt, dossier\]
- **Lock-upy jsou hlavní technické riziko:**

| Datum | Free float po uvolnění | Komentář |
| --- | --- | --- |
| 29. 10. 2026 (IPO) | 31 % | \[Fakt\] |
| 29. 11. 2026 (1M) | 47 % | absorbováno, cena tehdy u dna 11 600 \[Fakt\] |
| **29. 12. 2026 (2M)** | **\~60 %** | zítra. Akcie je od IPO +45 %, takže VC mají silný motiv prodat; pokles 23. 12. (−11,9 %) může být předprodej \[Fakt/Názor\] |
| 29. 1. 2027 (3M) | \~69 % | další vlna \[Fakt\] |
| 2027–2029 | — | 6M a 36M lock-upy insiderů \[Fakt\] |

*Zdroj: dossier (Eugene IPO report, [etoday](https://www.etoday.co.kr/news/view/2641486)).*

- **Retail a regulace:** KRX investment warning 17.–18. 12. ukazuje, že obrat dělá spekulativní retail. Typický vzorec korejských tematických IPO je dvojitý vrchol a pak dlouhý pokles k fundamentu. \[Fakt, [Job-post](https://www.job-post.co.kr/news/articleView.html?idxno=247534); \[Názor\]\]
- **Pokrytí:** Píšou jen domácí brokeři (Shinhan, KIS, Eugene jako IPO manažer), cílové ceny v tisku chybí. Zahraniční institucionálové prakticky nejsou. \[Fakt/Odhad\]

## Krok 9–10 – valuace a scénáře

Vstupy: cena 22 150 KRW, 11,36 mil. akcií, market cap \~252 mld. KRW, čistá hotovost \~25 mld. (odhad). Horizont 2 roky (cíl 12/2028, ocenění na zisk 2028), daň 15 %. \[Odhad, `valuation-v1.py`\]

| Scénář | P | Tržby 2027 / 2028 (mld. KRW) | Marže 2028 | Násobek | Cena 12/2028 | Výnos | p. a. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 🐻 Bear | 35 % | 50 / 55 | 6 % | P/S 1,5× | **9 023 KRW** | −59 % | −36 % |
| ⚖️ Base | 45 % | 85 / 105 | 15 % | P/E 18× | **23 853 KRW** | +8 % | +4 % |
| 🚀 Bull | 20 % | 110 / 150 | 18 % | P/E 22× | **47 967 KRW** | +117 % | +47 % |
| **Vážený** |  |  |  |  | **23 485 KRW** | **+6 %** | **\~3 %** |

- **Bear:** Rampa nové sady pro B se odloží nebo ji B rozdělí mezi více dodavatelů, tržby stagnují kolem 50–55 mld. a marže se vrátí k malému zisku. Trh pak ocení firmu jako malý průmyslový subdodavatel. Pravděpodobnost 35 % je vysoká kvůli závislosti na jednom zákazníkovi a nesplněnému plánu 2026. \[Odhad\]
- **Base:** B naběhne, ale o rok pomaleji, než kreslejí brokeři: 2027 \~85 mld. (pod plánem 96,6), 2028 \~105 mld. P/E 18× je mírně pod IPO peer násobkem 19,5× (Eugene). \[Odhad, dossier\]
- **Bull:** 2027 vyjde podle Shinhanu a KIS (\~110 mld.), Bloom/SpaceX a datacentra rozšíří odběr, 2028 \~150 mld. při 18% marži, P/E 22×. \[Odhad\]

**Kontroly:**

- Plán firmy 2027 (čistý zisk 15,5 mld.) dává při dnešní ceně P/E 16,2×. To není drahé pro růst, ale je to násobek na plán firmy, která svůj první veřejný plán nesplní. \[Odhad, Python\]
- Eugene IPO fair value 21 291 KRW (peer P/E 19,5×) je pod dnešní cenou. Trh tedy už zaplatil víc, než kolik vyšlo v IPO ocenění. \[Fakt, dossier\]

**Požadovaný výnos 18–22 % p. a.** (mikro-cap, KOSDAQ, \~1 zákazník, mladý zisk). Cena, která ho splňuje: **16 900 KRW** při 18 %, **16 300** při 20 %, **15 800** při 22 %. Hranice Buy (+50 % na vážený cíl) je **\~15 700 KRW**. \[Odhad, Python\]

**Závěr:** Rozdělení je extrémně široké (−59 % až +117 %) a vážený výsledek teď neodměňuje riziko. Ideální vstup je pod 16 000 KRW. \[Názor\]

## Krok 11–12 – rizika a katalyzátory

**Rizika (seřazeno podle váhy)**

1. **Jeden zákazník.** B tvoří \~37 % tržeb dnes a podle plánu \~76 % v 2027. Odklad, druhý dodavatel nebo tlak na cenu rozbije tezi. \[Fakt/Odhad, dossier\]
2. **Nesplněný plán 2026.** Výsledky FY 2026 (\~březen 2027) budou nejspíš o 15–20 % pod plánem 55,2 mld. \[Odhad, Python\]
3. **Lock-upy a VC prodeje.** Free float roste na \~60 % (29. 12.) a \~69 % (29. 1.). \[Fakt, dossier\]
4. **Tematická bublina.** Část ceny stojí na zprávě o SpaceX a Bloomu, ne na smlouvě TNEK. Když Bloom zakolísá (výsledky, ocenění AI témat), TNEK spadne víc. \[Názor\]
5. **Exekuce kapacity.** Z \~50 na 171 mld. tržeb znamená novou linku a nábor. Malá firma to většinou nezvládne bez zpoždění. \[Názor\]
6. **Likvidita a FX.** KOSDAQ mikro-cap, široké spready, KRW proti CZK. \[Fakt/Názor\]

**Katalyzátory** (pro `state/calendar.md`)

| Datum | Událost | Co sledovat |
| --- | --- | --- |
| 29. 12. 2026 | 2M lock-up (free float \~60 %) | objem a cena 29.–31. 12. \[Fakt\] |
| 29. 1. 2027 | 3M lock-up (\~69 %) | další vlna nabídky \[Fakt\] |
| \~Feb 2027 | Bloom Energy Q4 2026 | výhled 2027, kapacita, datacentra \[Odhad\] |
| \~březen 2027 | TNEK FY 2026 (DART) | tržby vs. plán 55,2 mld., plán 2027 \[Odhad\] |
| 1H 2027 | první dodávky nové sady pro B | potvrzení rampy \[Fakt, Shinhan\] |
| 2027 | spuštění 2. linky Osong | kapacita nad 50 mld. \[Fakt, dossier\] |

## Krok 13 – pre-mortem

Představ si, že je 12/2028 a TNEK stojí 9 000 KRW. Pravděpodobný příběh: FY 2026 vyšel na 45 mld. místo 55, VC prodali po lock-upech, B v 2027 rozdělil novou zakázku mezi TNEK a Vinatech a SpaceX projekt se zpozdil. Marže spadla na jednociferné hodnoty kvůli fixním nákladům nové linky. Každý krok je samostatně pravděpodobný a scénář nevyžaduje žádnou katastrofu. Proto má bear 35 %. \[Názor\]

## Krok 14 – sizing a pozice v portfoliu

- **Tomáš:** TNEK nedrží. Pozici nekupovat teď. Při ceně pod \~16 000 KRW zvážit vstup do **1–1,5 %** portfolia (malá pozice odpovídá binárnímu riziku: bear −59 %, bull +117 %). Nakupovat po částech, ne najednou. \[Názor\]
- **Michal:** nevhodné. Jeho portfolio je konzervativní (většina ETF) a TNEK je spekulativní mikro-cap s jedním zákazníkem. \[Názor\]
- **Překryv:** TNEK je druhá sázka na téma energie pro AI datacentra. Pokud Tomáš drží jiné tituly z tématu, sečti expozici. \[Názor\]

## Krok 15 – závěr a co by změnilo názor

**Signál:** 🟡 **Sledovat, teď nekupovat.** ⚡ Ke zvážení: koupit pod \~16 000 KRW. \[Názor\]

**Co by názor posunulo nahoru (🟢):**

- FY 2026 nad 50 mld. KRW a potvrzený plán 2027 kolem 100 mld.
- Veřejně potvrzená objednávka nebo rámcová smlouva s B na novou sadu.
- Druhý velký zákazník (jiný výrobce SOFC nebo vodíkových aut).
- Pokles ceny pod 16 000 KRW při nezměněném fundamentu.

**Co by tezi rozbilo (🔴):**

- B ohlásí druhého dodavatele nebo odklad nové sady za 2027.
- FY 2026 pod 40 mld. nebo ztráta ve Q4.
- Plán 2027 snížený pod \~70 mld.

**Refresh:** po výsledcích FY 2026 (\~březen 2027), dříve při zprávě o B nebo pokud cena klesne pod 16 000 KRW.

*Nejsem finanční poradce. Signál je podklad pro rozhodnutí, ne pokyn.*
