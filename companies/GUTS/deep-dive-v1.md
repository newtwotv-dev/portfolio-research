# Deep dive: Fractyl Health (GUTS) – v1 – 28. 12. 2026

## Verdikt

- **Signál:** 🟡 Sledovat → ⚡ **Ke zvážení: vystoupit** (nízká priorita, pozice 0,04 %). Přikupovat ne. Kdo chce pozici nechat jako loterijní lístek do 12M dat, nic tím neriskuje. Pro portfolio jsou obě cesty ekonomicky bezvýznamné (bear −0,04 p. b., bull +0,06 p. b.). Michal nedrží, rámec 0 %. [Názor, Python]
- **Teze v jedné větě:** Druhý co-primary endpoint za 12 měsíců je podle mě nízká laťka. Hodnotu pro dnešního akcionáře ale neurčí data, nýbrž cena první emise. Hotovost klesne pod covenant 10 mil. USD zhruba v únoru až březnu 2027, tedy **před 12M daty nebo souběžně s nimi**. Firma potřebuje ~70–105 mil. USD, to je 8–11× dnešní market cap. Výnos pozitivních dat tak z velké části spolkne nová emise. **Využitelnou variant perception jsem nenašel.** Cena implikuje pravděpodobnost bullu ~28 %, já mu dávám ~20 %. [Názor/Odhad, Python]
- **Scénáře (horizont 2 roky, cíl k 12/2028, pravděpodobnostní strom s explicitním ředěním):** bear **0,09 USD** (−87 %, 51 %) · base **0,66 USD** (−4 %, 29 %) · bull **1,71 USD** (+148 %, 20 %). **Vážený cíl 0,58 USD = −16 % za 2 roky, −8 % p. a.** [Odhad, Python]
- **Požadovaný výnos 30–40 % p. a.** (krok 8). Vážený výnos je hluboko pod pásmem. **Hranice Buy (+50 % váženě) je 0,39 USD**, tedy 44 % pod dnešní cenou. Laťku 30 / 35 / 40 % p. a. splňuje cena pod **0,34 / 0,32 / 0,30 USD**. Pozor: hranice platí jen při dnešních předpokladech. Pokud cena spadne kvůli ředicí emisi, strom se přepočítá a hranice se posune dolů. [Odhad, Python]
- **Co rozhodne:** za jakou cenu a s jakými warranty proběhne první emise (pre-money 5 vs. 25 mil. USD posune vážený výnos z −22 % na +35 % p. a.), dále waiver covenantu, reverse split a Nasdaq do **9. 3. 2027**, 12M topline REMAIN-1 (1Q27, odhadem březen), RAPID on-ramp (~15. 1. 2027) a výsledky Q4 **3. 3. 2027**.
- **Refresh:** po 12M datech nebo po oznámení financování, podle toho, co přijde dřív, nejpozději **4. 3. 2027** (po výsledcích Q4).

_Verze v1, předchozí verze neexistuje. Deep dive z fronty (`deep_dive_queue`). Cena pro výpočty **0,6892 USD** (close 24. 12. 2026, [Massive](https://massive.com/quote/guts.md), +1,25 % proti 0,6807 z 23. 12. v `state/prices.json`). Kurz USD/CZK 22,915 (ČNB 23. 12.). Váhy z `tools/portfolio.py` k 24. 12. Výpočty v `companies/GUTS/valuation-v1.py`. Poslední výsledky 3Q26 (12. 11. 2026), další Q4 2026 3. 3. 2027._

## Krok 0 – snapshot

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | Health Care Equipment (GICS). Medtech: Revita DMR, jednorázový endoskopický zákrok (hydrotermální ablace sliznice dvanáctníku) pro udržení váhy po vysazení GLP-1. Regulačně zdravotnický prostředek (De Novo, Breakthrough Device), ne lék [Fakt] | [Quartr](https://web.quartr.com/m/companies/16403), [10-Q s. 11](https://web.quartr.com/m/sources/s73107545175) |
| HQ, listing, ticker | Burlington, Massachusetts. Nasdaq Global Market **GUTS**, listing jen podmíněně (Hearings Panel, lhůta 9. 3. 2027) [Fakt] | [proxy 8/2026](https://web.quartr.com/m/sources/s64096504463), [SEC 8-K 4. 12.](https://www.sec.gov/Archives/edgar/data/1572616/000119312526488409/guts-20261130.htm) |
| Cena, 52W low–high | **0,6892 USD** (close 24. 12., +1,25 %), 52W **0,57–29,16 USD** (upraveno o split 1:12). Od 52W maxima −98 % [Fakt] | [Massive](https://massive.com/quote/guts.md) |
| Market cap / EV | **9,14 mil. USD** (13,265 mil. akcií). EV **12,3 mil.** při hotovosti k 30. 9. a **26,8 mil. USD** při mém odhadu hotovosti k 12/2026 (17 mil.). Nárok věřitele ~34,7 mil. (jistina vč. PIK ~31,9 + exit fee ~2,8) [Fakt/Odhad, Python] | [10-Q s. 7](https://web.quartr.com/m/sources/s84391963314), [10-Q s. 18](https://web.quartr.com/m/sources/s75383041218) |
| Free float / insideři | Exekutiva a board **6,6 %** akcií (8,4 % vč. opcí, k 31. 7. 2026). Mithril (A. Royan / P. Thiel) 4,1 %, M28 Capital (ředitel M. Elia) 1,2 %. Externí: Nantahala **6,91 %** (13G/A 13. 11., v 7/2026 ještě 9,99 %), Catalio Capital **5,6 %** (13G 13. 10.). Free float odhadem ~80 % [Fakt/Odhad] | [proxy s. 25](https://web.quartr.com/m/sources/s64096504463), [blarkad](https://blarkad.com/ticker/GUTS/ownership) |
| Tržby, marže | Tržby 0 (předkomerční). 3Q26 opex 18,6 mil., provozní ztráta 18,6 mil., čistá ztráta 14,2 mil. (vč. +25,7 mil. nehotovostního přecenění warrantů), adj. EBITDA −16,0 mil. Gross / EBIT / FCF / net margin n/a [Fakt] | [Quartr financials](https://web.quartr.com/m/documents/3992204), [Quartr Q3](https://web.quartr.com/m/events/729202) |
| Net debt / EBITDA | n/a (EBITDA záporná). Hotovost 31,5 mil. (30. 9.) vs. 2023 Notes fair value 29,6 mil., k tomu leasingové závazky 29,9 mil. Vlastní kapitál −13,2 mil. USD [Fakt] | [10-Q s. 7](https://web.quartr.com/m/sources/s84391963314) |
| CEO | Harith Rajagopalan (spoluzakladatel, od 30. 10. 2026 i President). CFO Lara Smith Weber [Fakt] | [10-Q s. 24](https://web.quartr.com/m/sources/s54381069056) |
| IR | [ir.fractyl.com](https://ir.fractyl.com/) | – |
| Konsenzus | Canaccord Buy **40 USD** (13. 11.), H.C. Wainwright Buy **24 USD** (13. 11., potvrzeno 7. 12., PoS 60 %), Craig-Hallum Buy **5 USD** (10/2026), Morgan Stanley Equal-Weight **4 USD** (19. 10.). Rozpětí cílů je 10×. Agregátor StockAnalysis (10/2026) uvádí „Strong Buy“ a průměr 53 USD, data jsou ale zjevně zastaralá [Fakt] | [Benzinga](https://kr.benzinga.com/quote/GUTS/price-targets), [Streetwise 9. 12.](https://www.streetwisereports.com/article/2026/12/09/drug-developer-reports-9-3-weight-loss-at-year-three-pursues-further-funding.html), [MedCity](https://medcitynews.com/2026/10/fractyl-healths-revita-meets-six-month-trial-goal-but-shares-fall-63/), [StockAnalysis](https://stockanalysis.com/stocks/guts/) |
| Denní likvidita | Průměrný objem **~265 tis. akcií** (~0,18 mil. USD, ~2 % market capu denně). 24. 12. jen 70 tis. Proti listopadu (~1,9 mil. akcií) obrat výrazně spadl. Vůči velikosti firmy **průměrná** [Fakt/Odhad] | [Massive](https://massive.com/quote/guts.md), dossier |
| Short interest | 737 tis. akcií (~5,6 % akcií), 2,8 dne na pokrytí (15. 12.) [Fakt] | [Massive](https://massive.com/quote/guts.md) |
| RSI 14 / beta | RSI **nedohledáno** (chybí souvislá řada closů za prosinec). Beta 2,42 [Fakt] | [StockAnalysis](https://stockanalysis.com/stocks/guts/) |

## Krok 1 – zdroj a kontext idey

- **Zdroj:** stávající pozice Tomáše na Trading 212 (3,671 ks po splitu). Nákupní cena není známá, podle Tomáše cca −90 %. Do repa přišla z Quartr watchlistu (onboarding 18. 11. 2026). [Fakt, `portfolio.yaml`, dossier]
- **Proč je cena tam, kde je:**
    1. **29. 1. 2026, Midpoint kohorta (n=45):** 6M regain 4,5 vs. 7,5 % (p=0,07 jednostranně), jedno odlehlé centrum. [Fakt, [Quartr](https://web.quartr.com/m/events/549091)] Následoval pád akcie a downgrade MS z Overweight na Equal-Weight (cíl 96 → 24 USD po splitu). [Fakt, [Benzinga](https://kr.benzinga.com/quote/GUTS/price-targets)] Třídní žaloba Lorne v. Fractyl pokrývá období 13. 1. 2025 – 29. 1. 2026 a tvrdí, že provozní problémy center zkreslily data. [Fakt, [10-Q s. 21](https://web.quartr.com/m/sources/s61281477252)]
    2. **Červenec–září 2026:** akcie kolem 0,47–0,80 USD před splitem (5,6–9,6 USD po přepočtu). 24. 9. schválen reverse split 1:12, účinný 2. 10. [Fakt, [financialcontent](https://www.financialcontent.com/quote/NQ:GUTS/historical), [10-Q s. 25](https://web.quartr.com/m/sources/s54381069056)]
    3. **16. 10. 2026, 6M pivotní data:** endpoint splněn (p=0,0023), ale placebo-adjustovaný efekt byl pod očekáváním. Close 15. 10. 4,16 USD → 16. 10. **1,55 USD** (−63 %). Craig-Hallum snížil cíl 48 → 5, Canaccord 96 → 39, MS 24 → 4 USD. [Fakt, [financialcontent](https://www.financialcontent.com/quote/NQ:GUTS/historical), [Benzinga](https://kr.benzinga.com/quote/GUTS/price-targets)]
    4. **22. 10. – 12. 11.:** restrukturalizace (−45 % lidí, konec Rejuvy), going concern, varování před porušením covenantu, bid pod 1 USD od 27. 10. [Fakt, [10-Q s. 13](https://web.quartr.com/m/sources/s50527819839)]
    5. **Prosinec:** podmíněná výjimka Nasdaqu do 9. 3. 2027 a nové výzvy k MVLS a MVPHS. K tomu tax-loss selling (MS PB 11. 12., log 2026-12 · MS sales 11. 12.). Cena 0,68–0,78 USD. [Fakt, dossier]
- **Trh firmy:** podle managementu ~29–30 mil. Američanů na GLP-1, 65 % vysadí do roka (~1 mil. měsíčně), ~4 mil. ročně vysadí po úbytku ≥ 15 % váhy. Management uvádí TAM 40–120 mld. USD při 10–30 tis. USD za zákrok. [Názor managementu, [Quartr investor day 9/2026](https://web.quartr.com/m/events/737697), [Q3](https://web.quartr.com/m/sources/s232976443705245588061)] Medicare GLP-1 Bridge má do konce 2027 dosáhnout 4–5 mil. lidí (CEO). [Fakt/Názor, [transcript](https://web.quartr.com/m/sources/s82646788826812468830856)]
- **Výhled:** Hlavní konkurencí Revity nejsou jiné přístroje, ale **levná udržovací farmakoterapie**. List price Wegovy, Ozempic a Rybelsus klesá od 1. 1. 2027 na 675 USD měsíčně, self-pay perorální Wegovy pill a Foundayo stojí 149 USD měsíčně (log 2026-12 · HSBC 10. 12.). HSBC čeká generický semaglutid mimo US v 2027 a cenovou konkurenci v US od 2029 (themes.md #glp1 11. 12.). Čím levnější pilulka na udržení, tím menší ochota platit 10–30 tis. USD za jednorázový zákrok s efektem ~3 p. b. váhy. [Fakt/Názor]

## Krok 2 – teze (variant perception)

**Co si myslí trh:** Akcie za 0,69 USD a EV 12–27 mil. USD říká: Revita sice studii splnila, ale efekt je skromný a firma bez peněz bude buď extrémně ředit, nebo skončí u věřitele. Sell-side je rozpolcený: MS Equal-Weight s cílem 4 USD proti Canaccordu Buy 40 USD. [Fakt/Názor]

**Co si myslím já:**
1. **12M co-primary endpoint je podle mě nízká laťka.** Měří podíl pacientů s Revitou, kteří po roce udrží ≥ 5 % úbytku váhy. Management uvádí jako požadavek FDA, aby to splnila aspoň polovina pacientů. [Fakt, [Quartr 1/2026](https://web.quartr.com/m/sources/s273625991534379424650)] Midpoint kohorta měla po roce responder rate 73 % (mITT) [Fakt, [Quartr 7/2026](https://web.quartr.com/m/sources/s356229530119310641686)]. Post hoc aplikace metody na 26. týden pivotní studie dala 97,2 %. [Fakt, [Quartr 10/2026](https://web.quartr.com/m/sources/s247550344715476721572)] Při průměrném úbytku 18,3 % v run-inu by pacient musel nabrat přes ~13 p. b., aby endpoint nesplnil. Šanci na splnění odhaduji na **~85 %**. [Odhad]
2. **Jenže to pro dnešního akcionáře skoro nerozhoduje.** Hotovost odhaduji na ~17 mil. ke konci 2026 a ~6 mil. ke konci 1Q27. Pod covenant 10 mil. se dostane zhruba v **únoru až březnu 2027**. Poslední randomizace proběhla v 2/2026, takže 52. týden vychází na ~2/2027 a topline spíš na konec 1Q27. [Fakt/Odhad, Python, [10-Q s. 11](https://web.quartr.com/m/sources/s73107545175)] Firma tedy musí sehnat peníze nebo waiver **před daty nebo souběžně s nimi**, tedy při market capu ~9 mil. Do break-even potřebuje ~70 mil. USD, se splacením dluhu (splatnost 9/2028) ~105 mil., tj. 8–11× market cap. [Odhad, Python]
3. **Baby shelf a Nasdaq zužují možnosti.** ATM s Jefferies firma ukončila 6. 4. 2026. [Fakt, [10-Q s. 22](https://web.quartr.com/m/sources/s65737030168)] S float pod 75 mil. USD smí přes S-3 prodat jen ~1/3 floatu ročně, tedy ~3 mil. USD. [Odhad, pravidlo SEC I.B.6 z mé znalosti] Realistické cesty jsou PIPE nebo registered direct s warranty, nebo partner. Pokud se nepodaří dostat bid nad 1 USD, k tomu přibude delisting. [Názor]

**Kde je trh vedle (a kde ne):** Trh možná přeceňuje riziko 12M dat. Podceňuje ale, že hodnotu dobrých dat dostane hlavně nová emise. Reverse check v Pythonu: dnešní cena implikuje pravděpodobnost bullu **~28 %**, já mu dávám **~20 %**. Trh je tedy spíš optimističtější než já, ne pesimističtější. [Odhad, Python]

**Závěr: využitelnou variant perception jsem nenašel.** Vlastně ji má jen ten, kdo věří, že první emise přijde až po dobrých datech a za výrazně vyšší cenu (pre-money ≥ 25 mil. USD, ~2,7× dnes). To je ale sázka na načasování, které firma podle 10-Q sama nemá pod kontrolou. Podle frameworku by analýza měla skončit kroky 11 a 13. GUTS je ale držená pozice (tier A) a valuace je právě důkaz, že edge chybí. Kroky 3–10 a 12 proto doplňuji, aby bylo vidět proč. [Názor]

## Krok 3 – byznys model

**Co firma dělá:** Revita je ambulantní endoskopický zákrok. Katétr hydrotermálně ablatuje sliznici dvanáctníku a ta se obnoví. Podle firmy se tím „resetuje“ signalizace živin ze střeva, což podporuje udržení váhy po vysazení GLP-1. Má FDA Breakthrough Device designaci a CE značku v EU a UK. [Fakt, [10-Q s. 11](https://web.quartr.com/m/sources/s73107545175), [Quartr investor day](https://web.quartr.com/m/sources/s68318252134)]

**Jak má vydělávat (plán managementu, 9/2026):** prodej jednorázových katétrů centrům, hrubá marže ~80 %. Rok 1: 30–50 akreditovaných bariatrických center, za 3 roky 100–200 center po 250–500 výkonech ročně. 2028: 1 600–3 000 výkonů, 2029: 5 000–10 000. Break-even při 2 750 výkonech za kvartál a ASP 10 tis. USD (≈ 110 mil. USD tržeb ročně). Cena má být 11–33 tis. USD za zákrok, cash break-even 5–8 kvartálů po launchi. [Fakt – plán managementu, [Quartr](https://web.quartr.com/m/sources/s350639780391440038868), [Quartr](https://web.quartr.com/m/sources/s50592861902), [Quartr](https://web.quartr.com/m/sources/s364436951817715147312)] [Názor] Plán je postavený před 6M daty a před restrukturalizací. Moje base počítá ve 2029 s 18 mil. USD tržeb, bull s 55 mil.

**Pipeline s pravděpodobnostmi (biotech/medtech metrika):**

| Program | Fáze | Stav | Moje PoS |
|---|---|---|---|
| Revita – udržení váhy po GLP-1 | pivotní REMAIN-1 (n=308 mITT), 6M splněno | De Novo podání koncem 4Q26, kompletní balík s 12M daty v 1Q27, FDA koncem 2027 | 12M endpoint ~85 %, De Novo do 12/2028 podmíněně 70 %, celkem ~60 % (shodně s HCW) [Odhad] |
| Revita – diabetes 2. typu (REVITALIZE-1) | pozastaveno od 1/2025 | jen sledování pacientů | ~0 v modelu |
| Rejuva (AAV genová terapie pankreatu) | interní vývoj ukončen 10/2026 | hledá se kupec / partner | 0 v modelu (opce) |

[Fakt: stav, [10-Q s. 11](https://web.quartr.com/m/sources/s73107545175), [10-Q s. 24](https://web.quartr.com/m/sources/s54381069056)]

**Klinický profil (co bude FDA a plátce zajímat):**
- 6M pivotní: regain **5,1 vs. 8,2 %** (rozdíl 3,06 p. b., 95% CI 1,10–5,02), udrženo 80 vs. 67 % úbytku. 32 vs. 18 % pacientů váhu udrželo nebo dál hubli. Při ablaci ≥ 20 cm 3,8 vs. 8,2 % (post hoc). [Fakt, [Quartr](https://web.quartr.com/m/sources/s75977582757), [Quartr](https://web.quartr.com/m/sources/s50931965001), [Quartr](https://web.quartr.com/m/sources/s285386940420562086207)]
- Sham udržel 67 % úbytku za 6 měsíců, což je na rameno bez léku hodně. Studie měla centrálně řízené dietní poradenství a 21 % sham pacientů se vrátilo k lékům proti obezitě (Revita 6 %). [Fakt, [Quartr](https://web.quartr.com/m/sources/s65454645986)] [Názor] Malý absolutní rozdíl je spíš důsledek silné kontroly než slabé Revity. Pro plátce ale rozhoduje absolutní rozdíl: u člověka se 100 kg, který zhubl 18 kg, je to po 6 měsících ~3 kg.
- 12M Midpoint (n=45): 7,8 vs. 13,0 % regainu, deskriptivně. [Fakt, [Quartr](https://web.quartr.com/m/sources/s81438569734)]
- Bezpečnost: žádné SAE spojené se zařízením do 26. týdne v topline. Analytik Evercore se ale ptal na jednoho pacienta s GI krvácením, které DSMB vyhodnotila jako „možná související“. Management to připisuje dvěma souběžným NSAID. [Fakt, [Quartr](https://web.quartr.com/m/sources/s206660411910691595918), [transcript](https://web.quartr.com/m/sources/s53021606280570793018786)]
- Registr v Německu (7. 12.): 10 pacientů po 3 letech −9,3 % váhy, HbA1c −1,6 b. Bez kontroly, jedno centrum. [Fakt, [Streetwise](https://www.streetwisereports.com/article/2026/12/09/drug-developer-reports-9-3-weight-loss-at-year-three-pursues-further-funding.html)]

**Úhrady:**
- CPT kategorie III 1122T od 1. 1. 2027. [Fakt, [Quartr](https://web.quartr.com/m/sources/s289769381983731363898)] [Názor] Kódy kategorie III jsou sledovací, národní sazbu nemají a plátce hradí podle vlastního uvážení. Samotný kód tedy úhradu nezajišťuje.
- **RAPID** (CMS/FDA, návrh 11. 8. 2026, připomínky do 13. 10.): pathway je primárně pro zařízení ve fázi IDE pre-submission. Fractyl už pivotní IDE dokončil, takže potřebuje přechodný „on-ramp“, o kterém CMS teprve uvažuje. NCD by mohla přijít 60 dní po autorizaci Class II. CMS ji ale může vydat i jako Coverage with Evidence Development. [Fakt, [Cooley 8. 10.](https://www.cooley.com/news/insight/2026/2026-10-08-cms-seeks-comments-on-rapid-medicare-pathway-for-breakthrough-devices)] Management zmiňuje přes 160 připomínek, skoro všechny pro on-ramp. [Fakt, [Quartr](https://web.quartr.com/m/sources/s355990420166896731662)]

**Moat:** [Názor] Patenty, náskok v klinických datech (jediná randomizovaná sham-kontrolovaná pivotní studie v této indikaci, o které vím) a Breakthrough designace. Komerční validace žádná. Proti stojí levnější alternativy (udržovací dávky GLP-1, pilulky za 149 USD) a fakt, že zákrok vyžaduje endoskopistu a sedaci.

**Produkt a recenze:** Nezávislé recenze lékařů ani pacientů jsem nedohledal. Firma má vlastní průzkum ochoty pacientů (opakování zákroku každé 2–3 roky), ten ale není nezávislý. [Fakt: nedohledáno; [Quartr](https://web.quartr.com/m/sources/s195428516295178180261)]

## Krok 4 – finance

| Kvartál | Opex (mil. USD) | z toho R&D | Čistý výsledek | Provozní CF | Hotovost konec | Akcie (mil., po splitu) |
|---|---|---|---|---|---|---|
| 2Q25 | 26,1 | 21,2 | −27,9 | −46,3 (1H) | 22,3 | ~4,2 |
| 3Q25 | 22,7 | 17,5 | −45,6 | −69,0 (9M) | 77,7 | ~11,0 |
| 4Q25 | 23,3 | 16,5 | −43,7 | – | 81,5 | 12,78 |
| 1Q26 | 20,8 | 15,6 | +9,2 (warranty) | −22,5 | 63,2 | 13,22 |
| 2Q26 | 19,1 | 13,8 | −25,5 | ~−15,6 | 47,1 | 13,22 |
| 3Q26 | 18,6 | 12,5 | −14,2 (warranty +25,7) | ~−16,0 | 31,5 | 13,26 |

Zdroj: [Quartr get_financials](https://web.quartr.com/m/documents/3992204) ([Q2 2026](https://web.quartr.com/m/documents/3688744), [Q1 2026](https://web.quartr.com/m/documents/3317615), [Q4 2025](https://web.quartr.com/m/documents/3159796), [Q3 2025](https://web.quartr.com/m/documents/2267247), [Q2 2025](https://web.quartr.com/m/documents/2074153)). Počty akcií před splitem jsem vydělil 12. Čtvrtletní CF za 2Q a 3Q26 je odhad rozdělením 9M −54,1 mil. [Fakt/Odhad]

- **Kvalita výsledku:** Čistá ztráta je kvůli přecenění warrantů silně zkreslená. 9M26: +29,1 mil. zisk z warrantů, −2,3 mil. z přecenění dluhu. [Fakt, [Quartr](https://web.quartr.com/m/sources/s82827241589)] Relevantní je jen cash burn: 9M26 54,1 mil. (9M25 69,0). [Fakt, [10-Q s. 10](https://web.quartr.com/m/sources/s75110430179)]
- **Co je přechodné:** zisk z warrantů, severance ~2 mil. ve 4Q26, náklady studie (končí s 12M daty). **Strukturální:** personál 18,3 mil. za 9M (~43 % R&D), leasing kanceláří a laboratoří ~5,8 mil. ročně do 2030+ a úroky ~4,3 mil. ročně. [Fakt, [10-Q s. 24](https://web.quartr.com/m/sources/s70617752588), [10-Q s. 21](https://web.quartr.com/m/sources/s61281477252)]
- **Ředění:** počet akcií vzrostl za 15 měsíců z ~4,2 na 13,26 mil. (**3,2×**): emise 8/2025 (Ladenburg, 12,60 USD s warranty Tranche A a B), emise 9/2025 (čistě 56,4 mil.), ATM (6,8 mil. za průměrně 18,36 USD) a výkon Tranche A (23 mil.). [Fakt, [10-Q s. 10](https://web.quartr.com/m/sources/s75110430179), [s. 19](https://web.quartr.com/m/sources/s59675553462), [s. 22](https://web.quartr.com/m/sources/s65737030168)] SBC 7,4 mil. za 9M26 (vs. 4,8). [Fakt]
- **Výhled:** burn ~8 mil. za kvartál do konce 2Q27. [Fakt, [transcript](https://web.quartr.com/m/sources/s56907491498603079629557)] Moje cesta: 4Q26 ~14,5 → 1Q27 ~11 → 2Q27 ~9 mil. [Odhad, Python]

## Krok 5 – alokace kapitálu

- Žádné dividendy ani buybacky. Veškerý kapitál jde do Revity. [Fakt]
- **Restrukturalizace 10/2026:** −45 % lidí, Rejuva ukončena a na prodej. Restrukturalizace byla nutná, ale přišla pozdě: v 9M26 šlo do Rejuvy ještě 5,6 mil. USD. [Fakt, [10-Q s. 24](https://web.quartr.com/m/sources/s70617752588); Názor]
- **Board:** nový nezávislý ředitel Michael Wartell (od 2. 11.) má podle 8-K **40 tis. USD měsíčně** mimo standardní politiku odměn a v 10-Q je popsán jako specialista na „složité situace“. [Fakt, [Massive](https://massive.com/quote/guts.md), [secwatch](https://secwatch.observer/ticker/GUTS), [10-Q s. 24](https://web.quartr.com/m/sources/s54381069056)] [Názor] To ukazuje spíš na přípravu restrukturalizace nebo strategických alternativ než na běžné posílení boardu.
- **Odchod spoluzakladatele** J. Caplana: severance ~515 tis. USD plus konzultace za 250 USD/h. [Fakt, [secwatch](https://secwatch.observer/ticker/GUTS)]
- **M&A:** žádné. Rejuvu je případně možné prodat. Hodnotu nemodeluji, protože program je interně ukončený a jde o raný AAV. [Názor]
- **Hodnocení:** [Názor] Management v 2025 získal kapitál za 12,60–18 USD (po splitu), dnes je cena 0,69. Prostředky šly do studie, která byla úspěšná, ale komerčně skromná, a do Rejuvy, která skončila. Track record alokace je slabý.

## Krok 6 – rozvaha

| Položka 30. 9. 2026 | mil. USD |
|---|---|
| Hotovost a ekvivalenty | 31,5 (+ restricted 4,3) |
| Celková aktiva | 65,9 |
| 2023 Notes (fair value) | 29,6 (z toho 0,4 krátkodobě) |
| Leasingové závazky | 29,9 (budoucí platby 47,8) |
| Warrant liabilities (nehotovostní) | 7,3 |
| Vlastní kapitál | **−13,2** |

Zdroj: [10-Q s. 7](https://web.quartr.com/m/sources/s84391963314), [s. 21](https://web.quartr.com/m/sources/s61281477252). [Fakt]

- **2023 Notes:** původně úvěrový rámec 45 mil., čerpáno 30 mil. Úrok max(prime + 5,5 %; 13,25 %). Splátky 1,5 % jistiny měsíčně od 30. 9. 2027, zůstatek, úroky a exit fee 6 % ze 45 mil. + PIK se splácí **7. 9. 2028**. Úvěr je zajištěn téměř všemi aktivy **včetně IP**. Covenant min. likvidity 10 mil. USD, k 30. 9. splněn. Věřitele 10-Q nejmenuje. [Fakt, [10-Q s. 18](https://web.quartr.com/m/sources/s75383041218)] Nárok věřitele odhaduji na ~34,7 mil. [Odhad, Python]
- **Going concern:** hotovost nestačí na 12 měsíců. Bez financování nemusí firma covenant udržet do konce 1Q27. [Fakt, [10-Q s. 13](https://web.quartr.com/m/sources/s50527819839)]
- **Pořadí nároků:** při nesplnění covenantu může zajištěný věřitel zesplatnit úvěr. Hotovost (~6–17 mil. v 1Q27) je pod jeho nárokem (~35 mil.), takže akcionáři by při likvidaci nedostali nic. K tomu nároky pronajímatele z leasingu. [Odhad/Názor] **Proto bear ~0.**
- **Warranty:** Tranche B 1,76 mil. ks za 12,60 USD (do 3. 10. 2030), hluboko OTM. Warranty z let 2023 (konvertibilky a Notes) mají proměnlivý počet akcií. Jejich realizační cena se může snížit na cenu příští emise, takže hrozí další skryté ředění. [Fakt, [10-Q s. 19](https://web.quartr.com/m/sources/s43294672713), [s. 24](https://web.quartr.com/m/sources/s70617752588)] Opce 1,58 mil. ks. [Fakt]
- **Kapitálové nástroje:** S-3 shelf 300 mil. (účinný 3/2025), ATM ukončen 6. 4. 2026. Autorizováno 300 mil. akcií, dnes vydáno 13,3 mil., takže prostor na ředění je velký. [Fakt, [10-Q s. 22](https://web.quartr.com/m/sources/s65737030168)]

## Krok 7 – vlastnická struktura a governance

- **Velcí akcionáři:** Nantahala Capital: 9,99 % k 31. 3. 2026 (13,4 mil. akcií před splitem + 2,76 mil. přes warranty s 9,99% blockerem). Podle 13G/A z 13. 11. má 6,91 % (938 982 akcií po splitu), tedy **snížil**. [Fakt, [SEC 13G/A](https://www.sec.gov/Archives/edgar/data/0001572616/000110465926062679/primary_doc.xml), [proxy](https://web.quartr.com/m/sources/s64096504463), [blarkad](https://blarkad.com/ticker/GUTS/ownership)] Catalio Capital 5,6 % (13G 13. 10.). Mithril (investiční výbor A. Royan a P. Thiel, Royan je ředitel) 4,1 %. M28 Capital (ředitel M. Elia) 1,2 %. [Fakt, tamtéž]
- **Insideři:** CEO 1,64 % vč. opcí (vlastních akcií ~1,14 mil. před splitem, ~0,7 %). Exekutiva a board celkem 6,6 % akcií. [Fakt, [proxy](https://web.quartr.com/m/sources/s64096504463)] Za poslední rok 6 nákupů insiderů, žádné prodeje (ředitel W. Bradley ~90 tis. USD, CEO ~20 tis. v 12/2025). Form 4 z 2026 jsem nenašel. [Fakt, dossier; nedohledáno]
- **Spřízněné strany a odměny:** Wartell 40 tis. USD měsíčně, severance Caplana. [Fakt, krok 5]
- **Právní:** Lorne v. Fractyl (SDNY, podáno 21. 8. 2026, 10b-5, údajné provozní problémy center v REMAIN-1). Rezerva není vytvořena. [Fakt, [10-Q s. 21–22](https://web.quartr.com/m/sources/s61281477252)]
- **Auditor:** v podkladech jsem nedohledal (10-K 2025 nečten). Změna auditora není známa. [Fakt: nedohledáno]
- **Hodnocení:** [Názor] Governance je průměrná. Insideři mají málo vlastních akcií, takže jejich zájem je hlavně v opcích, a ty jsou dnes bezcenné. Hedgeové fondy (Nantahala) pozici zmenšují. Komunikace managementu je hodně „prodejní“ (TAM 40–120 mld., „LASIK pro obezitu“) a dvakrát za rok ji trh tvrdě potrestal.

## Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** pasivní US akcie ~8–9 % p. a., US 10Y ~5 % (`state/prices.json`, log 2026-11 · Alpine 23. 11.). [Fakt/Odhad]

**Rizikové faktory GUTS:**
1. **Přežití a financování (zvyšuje, +12 až +16 p. b.).** Going concern, covenant do konce 1Q27, potřeba 8–11× market capu, ATM ukončen, baby shelf. Zajištěný věřitel stojí před akcionáři. [Fakt/Odhad]
2. **Regulatorní binárnost (zvyšuje, +4 až +6 p. b.).** De Novo bez předchozího setkání s FDA po datech. Riziko požadavku na PMA nebo další studii a reautorizace MDUFA v 9/2027. Za mírnějším faktorem stojí Breakthrough designace a sham kontrola. [Fakt, [transcript](https://web.quartr.com/m/sources/s80244628966336999067402); Odhad]
3. **Listing a likvidita (zvyšuje, +3 až +5 p. b.).** Lhůta 9. 3. 2027, MVLS a MVPHS do 1. 6. 2027. Vlastní kapitál je záporný, takže ani přechod na Capital Market není jednoduchý. OTC by zhoršilo přístup ke kapitálu. [Fakt, [8-K](https://www.sec.gov/Archives/edgar/data/1572616/000119312526488409/guts-20261130.htm)]
4. **Komerční riziko a úhrady (zvyšuje, +3 až +4 p. b.).** Skromný absolutní efekt, kód kategorie III, nejistý RAPID on-ramp a levné GLP-1 pilulky. [Fakt/Názor]
5. **Management a právní riziko (zvyšuje, +1 až +2 p. b.).** Dva velké propady na datech, třídní žaloba, slabý track record alokace. [Fakt/Názor]

Proti tomu nestojí nic, co by prémii snižovalo. Hotovost, tržby, partnera ani silného insidera firma nemá. [Názor]

**Požadovaný výnos: 30–40 % p. a.** Proti AQST (25–35 %, binární PDUFA bez tržeb) je GUTS rizikovější, protože k regulatornímu riziku přidává riziko solventnosti a listingu. Proti IOVA (17–22 %) je to úplně jiná kategorie. Spodní hranice platí, pokud firma sežene financování bez hlubokého diskontu a 12M data vyjdou. Horní hranice platí do té doby. [Názor]

**Horizont: ~2 roky (do 12/2028).** Do té doby přijde 12M data (1Q27), financování (1H27), rozhodnutí FDA (podle firmy koncem 2027) a první 2–4 kvartály launche (2028). Dřív se teze nepotvrdí. Většina rozptylu se ale rozhodne už v 1H27. [Odhad]

## Krok 9 – valuace

**Proč ne násobky:** firma nemá tržby ani EBITDA a P/B je záporné. Srovnání jsem udělal přes EV a transakce. [Názor]

| Srovnání | Ocenění | Zdroj |
|---|---|---|
| **GUTS dnes** | EV 12–27 mil. USD, market cap 9,1 mil. | Python |
| Apollo Endosurgery → Boston Scientific (11/2022) | **615 mil. USD**, 10 USD za akcii (+67 %), tržby 2022 ~76 mil. → **~8× tržby**. Endobariatrie (ESG, balóny) s komerčním byznysem | [MedTech Dive](https://www.medtechdive.com/news/boston-scientific-BSX-acquire-apollo-endosurgery/637495/) |
| Sell-side cíle | 4 (MS) – 40 USD (Canaccord), HCW 24 USD při PoS 60 % | [Benzinga](https://kr.benzinga.com/quote/GUTS/price-targets) |

[Fakt] **Čtení:** Apollo ukazuje, že velký medtech za endobariatrii s tržbami zaplatí ~8× tržby. Moje bull ocenění na 4× tržeb 2029 je tedy spíš konzervativní. Problém GUTS není ve stropu ocenění, ale v cestě k němu. [Názor]

**Reverse check místo reverse DCF:** EV 12–27 mil. USD je méně, než stojí rok provozu a splacení dluhu. Při mých hodnotách ostatních větví stromu cena **0,69 USD implikuje pravděpodobnost bullu ~28 %**. Můj odhad je ~20 %. [Odhad, Python]

**Pravděpodobnostní strom (cíl k 12/2028, USD za dnešní akcii, ředění modelováno explicitně):**

| Větev | P | Co se stane | Hodnota | Výnos |
|---|---|---|---|---|
| D | 15 % | 12M co-primary neprojde nebo vyjde nejasně → wind-down, hotovost < nárok věřitele | 0,02 | −97 % |
| C | 19 % | data OK, financování se nesežene → restrukturalizace / Ch. 11 / prodej pod kontrolou věřitele | 0,03 | −96 % |
| A | 9 % | data OK, prodej nebo partner v nouzi: EV 45 mil. − dluh 35 + hotovost 5 | 1,13 | +64 % |
| B1 | 20 % | data OK, emise 30 mil. za 0,60 USD se 100% warranty, De Novo do 1H28, úhrady OK, dobrý launch (tržby 2029 55 mil. × 4), druhá emise 70 mil. za 1,33 USD. Akcií celkem 165 mil. (12,5× dnes) | 1,71 | +148 % |
| B2 | 20 % | dtto, autorizace, ale pomalý launch / slabé úhrady (tržby 2029 18 mil. × 3), druhá emise 60 mil. za 0,79 USD | 0,46 | −33 % |
| B3 | 17 % | dtto, FDA chce další data / PMA, bez autorizace do 12/2028, druhá emise 25 mil. za 0,32 USD | 0,21 | −69 % |

Předpoklady: P(12M OK) 85 %, P(financování | OK) 68 %, P(strategie) 10 %, P(De Novo do 12/2028 | financováno) 70 %, P(dobrý launch | autorizace) 50 %, pre-money první emise 8 mil. USD. [Odhad, Python]

**Tři scénáře (agregace stromu):**

| Scénář | P | Větve | Cíl 12/2028 | Výnos 2 roky / p. a. |
|---|---|---|---|---|
| Bear | 51 % | D + C + B3 | **0,09 USD** | −87 % / −64 % |
| Base | 29 % | B2 + A | **0,66 USD** | −4 % / −2 % |
| Bull | 20 % | B1 | **1,71 USD** | +148 % / +57 % |
| **Vážený** | | | **0,58 USD** | **−16 % / −8,3 %** |

[Odhad, Python] Směrodatná odchylka ~93 % ceny. P(ztráta > 50 %) = 51 %, P(víc než 2×) = 20 %.

**Srovnání s požadovaným výnosem:** vážený výnos **−8 % p. a.** vs. požadovaných **30–40 %**. Hranice Buy (+50 % váženě) = **0,39 USD**. Pro laťku 30 / 35 / 40 % p. a. vychází **0,34 / 0,32 / 0,30 USD**. [Odhad, Python]

**Citlivost (vážený výnos p. a.):** [Odhad, Python]
- P(12M OK) 75 % → −14 % · 92 % → −5 %.
- P(financování) 55 % → −17 % · 78 % → −2 %.
- **Pre-money první emise 5 mil. → −22 % · 15 mil. → +14 % · 25 mil. → +35 %.** To je jediná proměnná, která sama o sobě dostane výnos k laťce.
- Bull s tržbami 80 mil. a 5× (střed plánu managementu) → +8 %. Bull 40 mil. a 3× → −19 %.
- Strategický prodej za EV 80 mil. → +8 %.
- Optimistická kombinace (0,92 / 0,78 / pre-money 15 / launch 0,65) → **+36 % p. a.** Pesimistická (0,75 / 0,55 / 5 / 0,35) → **−37 % p. a.**
- **Čtení:** I při optimistické kombinaci se výnos jen dotkne pásma 30–40 %. Při realistických předpokladech vychází záporně. Výsledek nejvíc závisí na ceně a načasování emise, mnohem míň na samotných datech.

**Mimo model:** prodej Rejuvy, výsledek třídní žaloby (rezerva žádná), převzetí za prémii před emisí. Kupec ale nemá důvod platit akcionářům, když může počkat na restrukturalizaci, ve které rozhoduje věřitel. [Názor]

## Krok 9b – co píšou analytici

**1. Přímé zmínky (nejnovější nahoře).** V `research/log/` (11–12/2026) ani v `house-views.md` není žádný report, který by Fractyl jmenoval. GUTS se v logu objevuje jen v našich řádcích „Relevance pro portfolio“ přes témata. Přímé zmínky pocházejí z webu a dossieru:

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 7. 12. 2026 | H.C. Wainwright (J. Pantginis) | Buy, 24 USD (potvrzeno) | Registr je povzbudivý, ale malý a bez kontroly. Ocenění stojí jen na Revitě s PoS 60 %. Rizika: financování, ředění, delisting. Klíčová jsou 12M data [Názor autora; web: [Streetwise](https://www.streetwisereports.com/article/2026/12/09/drug-developer-reports-9-3-weight-loss-at-year-three-pursues-further-funding.html)] |
| 13. 11. 2026 | H.C. Wainwright | Buy, **8 → 24 USD** ⬆️ | po Q3 [Fakt; web: [Benzinga](https://kr.benzinga.com/quote/GUTS/price-targets)] |
| 13. 11. 2026 | Canaccord Genuity | Buy, **39 → 40 USD** ⬆️ | po Q3 [Fakt; tamtéž] |
| 12. 11. 2026 | Canaccord, Evercore, BofA, Craig-Hallum, Ladenburg | – | Otázky na callu: Medicare populace, délka ablace, Class II vs. SAE, label, náklady launche, SG&A. **Přímo na financování ani delisting se nikdo neptal** (Craig-Hallum jen na náklady launche), otázku na financování položili akcionáři [Fakt, [transcript](https://web.quartr.com/m/sources/s84659384994951235085984)] |
| 20. 10. 2026 | Canaccord Genuity | Buy, **96 → 39 USD** ⬇️ | po 6M datech [Fakt; [Benzinga](https://kr.benzinga.com/quote/GUTS/price-targets)] |
| 19. 10. 2026 | Morgan Stanley | Equal-Weight, **24 → 4 USD** ⬇️ | po 6M datech [Fakt; tamtéž] |
| 10/2026 | Craig-Hallum | Buy, **48 → 5 USD** ⬇️ | placebo-adjustovaný efekt pod očekáváním [Fakt; [MedCity](https://medcitynews.com/2026/10/fractyl-healths-revita-meets-six-month-trial-goal-but-shares-fall-63/)] |
| 30. 1. 2026 | Morgan Stanley | Overweight → Equal-Weight ⬇️, 96 → 24 USD | po Midpoint datech [Fakt; [Benzinga](https://kr.benzinga.com/quote/GUTS/price-targets)] |

Pozn.: cíle u Benzingy jsou zřejmě přepočtené o split 1:12. [Odhad]

**2. Sektor a témata (`themes`: biotech-funding, fda, glp1):**
- **Financování biotechu:** HSBC ho vidí jako „zotavující se a zrychlující“, i navzdory sazbám (log 2026-12 · HSBC 10. 12.). MS sales tvrdí opak: vyšší sazby začínají tlačit na financování v klinické i komerční fázi (log 2026-11 · MS sales 21. 11.). Gavekal navrhuje short biotech / long pharma (log 2026-11 · Gavekal 20. 11.). [Fakt/Názor autorů]
- **Sentiment a pozice:** US biotech positioning je v 68. percentilu (log 2026-12 · GS 7. 12.). MS PB vidí HF jako kupce biotechu, ale retail tax-loss selling do konce prosince tlačí na loňské ztrátové tituly (log 2026-12 · MS sales 11. 12.). Small cap Health Care je na fwd P/E 23,4× proti 4letému mediánu 37,9× (log 2026-12 · MS 4. 12., Data Pack). [Fakt]
- **FDA:** autorizace PDUFA vyprší 30. 9. 2027 a průzkum je rozdělený na stabilitu FDA, 44 vs. 34 % (log 2026-12 · TD Cowen 10. 12.). TD Washington vidí reformy CMS a nejistotu FDA jako konkrétnější hrozbu než legislativu (log 2026-12 · TD 11. 12.). Pro zařízení platí obdobně MDUFA, podle mé znalosti také do 9/2027 (neověřeno). [Fakt/Odhad]
- **GLP-1:** HSBC je medvědí na hodnotu trhu obezity: generika mimo US v 2027, US útes 2032, cenová konkurence od 2029. Od 1. 1. 2027 list price 675 USD a pilulky za 149 USD měsíčně (log 2026-12 · HSBC 10. 12.). HSBC client feedback zmiňuje slabší růst předpisů perorálního přípravku Lilly (log 2026-12 · HSBC 11. 12.). Foundayo schválen i v Japonsku (themes.md #glp1 26. 12. · Hawkeye 24. 12.). [Fakt/Názor autorů]
- **Sazby:** GUTS je v logu opakovaně v koši long-duration titulů citlivých na jestřábí Fed a term premium (log 2026-12 · SG 9. 12. Edwards, Robeco, SG 2027 Outlook). Gave doporučuje hotovost před rizikovými tituly (log 2026-12 · Gavekal). [Názor autorů]

**3. Konsenzus vs. rozpory:**
- **Rozpor 1 (sell-side, 10× rozpětí):** Canaccord 40 a HCW 24 USD stojí proti MS 4 a Craig-Hallum 5 USD. Býci počítají s PoS a hodnotou trhu, medvědi s financováním a skromným efektem. Můj vážený cíl 0,58 USD je pod všemi. Rozdíl je hlavně v tom, že explicitně modeluji ředění 10–12× a riziko solventnosti. [Fakt/Názor]
- **Rozpor 2 (financování):** HSBC (zotavení) proti MS sales a Gavekal (tlak). Pro GUTS je to podle mě skoro jedno. Při market capu 9 mil. a záporném vlastním kapitálu ho obecné zotavení trhu financování nezachrání, rozhodnou data a cena emise. [Názor]
- **Rozpor 3 (GLP-1 a Revita):** levnější GLP-1 rozšíří bázi lidí, kteří vysadí. Zároveň ale zlevní konkurenci v podobě udržovací pilulky (log 2026-12 · HSBC 10. 12., náš řádek Relevance). Management tvrdí, že silnější léky potřebu „off-rampu“ zvětšují. [Fakt, [transcript](https://web.quartr.com/m/sources/s90914369905620650859433); Názor]
- **Co z toho plyne:** Rozpory potvrzují tezi z kroku 2: o hodnotě akcie rozhoduje financování, ne velikost trhu. Nový argument proti: analytici na callu financování vůbec neřešili, takže býčí cíle ho pravděpodobně nemodelují. [Názor]

**4. Z grafů:** k GUTS ani endobariatrii nic. MS Data Pack (4. 12.): small cap HC −38 % pod 4letým mediánem P/E (viz výše). [Fakt]

## Krok 10 – base rate check

- **Endobariatrická a metabolická zařízení:** Většina skončila komerčně špatně. EnteroMedics/ReShape (vBloc, Lap-Band) prošla opakovanými reverse splity. Obalon (žaludeční balón) skončil reverse mergerem. GI Dynamics (EndoBarrier, také dvanáctník) měl problémy s bezpečností v US pivotní studii. Výjimkou je Apollo Endosurgery, které uspělo a v 2022/23 ho koupil Boston Scientific za ~8× tržby. [Názor, příklady z mé znalosti bez ověřených čísel; Apollo [MedTech Dive](https://www.medtechdive.com/news/boston-scientific-BSX-acquire-apollo-endosurgery/637495/)] Base rate komerčního úspěchu nového endoskopického zákroku na obezitu je podle mě nízká, odhadem 1 ze 4–5. [Názor]
- **Microcap s going concern, záporným vlastním kapitálem a Nasdaq panelem:** typický průběh je ředicí emise s warranty, další reverse split a pokles, i když firma přežije. Dnešní akcionáři zřídka vydělají i při pozitivních datech, protože hodnotu sebere nová emise. [Názor] Fractyl sám je příklad: emise 2025 za 12,60–18 USD, dnes 0,69 USD.
- **Úspěšná pivotní data a cena:** 6M data splnila endpoint a akcie přesto spadla o 63 %. Trh tu neoceňuje, zda je efekt „statisticky významný“, ale zda je „komerčně dostatečný“. To se 12M daty nezmění, pokud se rozdíl výrazně nezvětší. [Fakt/Názor]
- **Závěr:** Precedenty mluví proti dnešním akcionářům, a to i v příznivé větvi. Proto bear 51 %. [Názor]

## Krok 11 – rizika a nejsilnější protiargument

1. **Solventnost a covenant (nejvyšší):** hotovost pod 10 mil. odhadem v 2–3/2027 a zajištěný věřitel s nárokem ~35 mil. Bez dohody hrozí zesplatnění a akcie ~0. [Fakt/Odhad]
2. **Ředicí financování:** realisticky emise s plnými warranty při pre-money 5–15 mil. USD, tedy 3–6× víc akcií a další ředění při druhé emisi. Nejhorší varianta je emise před daty. [Odhad, Python]
3. **Delisting:** bid ≥ 1 USD 10 dní do 9. 3. 2027 vyžaduje cca +45 % nebo reverse split. Na split je potřeba hlasování akcionářů a proxy zhruba v lednu. MVLS ≥ 50 mil. a MVPHS ≥ 15 mil. do 1. 6. 2027 jsou při 9 mil. daleko. Přechod na Capital Market vyžaduje vlastní kapitál ≥ 2,5 mil. (dnes −13 mil., podle mé znalosti pravidel) nebo MVLS ≥ 35 mil. [Fakt, [8-K](https://www.sec.gov/Archives/edgar/data/1572616/000119312526488409/guts-20261130.htm); Odhad]
4. **12M data:** nízká laťka (krok 2), ale pokud se rozdíl proti shamu po roce nezvětší (Midpoint 7,8 vs. 13,0), komerční příběh se nezlepší. [Odhad]
5. **FDA:** De Novo bez meetingu po datech, GI krvácení u jednoho pacienta, riziko Class III / PMA. HCW počítá s PoS 60 %. [Fakt/Názor]
6. **Úhrady:** kód kategorie III bez sazby. RAPID on-ramp pro zařízení po IDE zatím neexistuje, CMS ho teprve zvažuje a může dát jen CED. [Fakt, [Cooley](https://www.cooley.com/news/insight/2026/2026-10-08-cms-seeks-comments-on-rapid-medicare-pathway-for-breakthrough-devices)]
7. **Konkurence GLP-1:** pilulky za 149 USD měsíčně a generika od 2027 mimo US. Levná udržovací farmakoterapie je pro plátce jednodušší cesta. [Fakt/Názor]
8. **Právní:** třídní žaloba Lorne. [Fakt]
9. **Skryté ředění:** warranty z let 2023 s proměnlivou cenou, SBC, evergreen 5 % ročně v plánu 2024. [Fakt, [10-Q s. 23](https://web.quartr.com/m/sources/s46693128080)]

**Nejsilnější protiargument (proti mému negativnímu pohledu):** Revita je jediná sham-kontrolovaná pivotní data v obrovské a rostoucí nepokryté indikaci, s Breakthrough designací a CE značkou. 12M endpoint bude nejspíš splněn. Pokud vyjde dřív, než firma musí emitovat, a rozdíl proti shamu se zvětší (dose-response při ablaci ≥ 20 cm), může akcie vystřelit na 2–3násobek a emise proběhne za pre-money 25+ mil. Pak vážený výnos vychází +35 % p. a. a dnešní cena by byla Buy. Pro velký medtech je navíc ~30–50 mil. USD za platformu s pivotními daty drobné. [Názor, Python]

## Krok 12 – conviction a velikost pozice

- **Conviction: nízká.** Rozptyl −97 % až +148 % (směrodatná odchylka ~93 % ceny), žádná variant perception a vážený výnos −8 % p. a. hluboko pod laťkou 30–40 %. [Názor, Python]
- **Tomáš:** rámec **0–0,25 %** (jen loterijní opce, nikdy ne investice). Dnes **0,04 %** (58 CZK; `tools/portfolio.py` k 24. 12. při 0,6807: 57 CZK), tedy v rámci. Dopad na celé portfolio: bear −0,04 p. b., base ~0, bull +0,06 p. b. [Python]
    - ⚡ **Ke zvážení: vystoupit** (nízká priorita) [Názor]. Důvod: vážený výnos záporný, bear 51 %. Pozice nemá ani opční hodnotu, která by bylo na portfoliu vidět, a uvolní pozornost Trackeru (tier A s denní kontrolou kvůli 58 Kč). Prodat má smysl hlavně do síly (např. při rally nad ~1 USD kvůli reverse splitu nebo datům), ne nutně hned. Daňový efekt je při této velikosti zanedbatelný, detaily ať si Tomáš případně ověří s poradcem.
    - **Alternativa, která je také v pořádku:** nechat pozici do 12M dat jako lístek. Jen nikdy nepřikupovat nad hranicí Buy **0,39 USD**, a i pod ní až po vyjasnění financování (emise za známou cenu, waiver covenantu).
    - Spekulativní biotech v portfoliu (AQST 12,8 % + IOVA 4,8 % + GUTS 0,04 % ≈ **17,6 %**, `tools/portfolio.py` 24. 12.) je už tak vysoký. Pro navýšení GUTS tam není místo. [Názor]
- **Michal:** nedrží, rámec **0 %**. Riziko solventnosti do konzervativního portfolia nepatří. [Názor]
- **Hranice pro rozhodování:** nad 0,39 USD nepřikupovat. Pod 0,39 USD přikoupit jen do 0,25 % a jen po oznámení financování, které přepočítá strom. Při 🔴 spouštěčích (viz krok 13) vystoupit hned, pokud bude čím. [Názor, Python]
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

## Krok 13 – katalyzátory a monitoring

| Datum | Událost | Na co se dívat |
|---|---|---|
| do 31. 12. 2026 | Zahájení De Novo podání (modulárně) | potvrzení podání (PR / 8-K), plný balík až s 12M daty v 1Q27 |
| 1. 1. 2027 | CPT 1122T platí | jen kód, sazba žádná |
| ~1/2027 (odhad) | **Proxy (PRE 14A) na reverse split**, nutný k splnění bid ≥ 1 USD do 9. 3. | poměr, datum hlasování. Split musí být účinný zhruba do ~23. 2., aby stihl 10 seancí [Odhad] |
| ~15. 1. 2027 | CMS RAPID: finální podoba a on-ramp pro zařízení po IDE | on-ramp ano/ne, CED vs. plná NCD |
| **2–3/2027 (odhad)** | **Hotovost pod covenantem 10 mil.** | emise (cena, warranty, objem), waiver / amendment úvěru, prodej Rejuvy |
| 3. 3. 2027 | [Výsledky Q4 2026](https://web.quartr.com/m/events/763805) | hotovost 12/2026 (můj odhad ~17 mil.), burn 4Q, stav covenantu a De Novo |
| do 9. 3. 2027 | Nasdaq Panel: bid ≥ 1 USD 10 seancí | jinak delisting na OTC |
| 1Q 2027 (odhad březen) | **12M topline REMAIN-1** | co-primary responder ≥ 5 %, rozdíl regainu vs. sham po roce (Midpoint 7,8 vs. 13,0), bezpečnost |
| 1. 6. 2027 | MVLS ≥ 50 mil. a MVPHS ≥ 15 mil. (nebo equity standard / přechod na Capital Market) | po emisi kladný vlastní kapitál? |
| 30. 9. 2027 | Začátek splátek Notes (1,5 % měsíčně), vypršení PDUFA/MDUFA | refinancování dluhu |
| konec 2027 | Rozhodnutí FDA o De Novo (plán) | Class II, label (≥ 15 % úbytek? jakýkoli GLP-1?) |
| 7. 9. 2028 | Splatnost 2023 Notes | – |

**Potvrdí (posune bull):**
- Financování **≥ 30 mil. USD za pre-money ≥ 15 mil.** (≥ ~1,1 USD na dnešní akcii) nebo partner či licence s upfrontem, a zároveň waiver covenantu.
- 12M: co-primary splněn **a** rozdíl regainu proti shamu ≥ 5 p. b. (Midpoint 5,2 p. b.) bez nových SAE.
- RAPID on-ramp pro zařízení po IDE potvrzen a Revita zařazena.
- Splnění bid ≥ 1 USD do 9. 3. a plán na MVLS / equity standard.

**Vyvrátí (🔴, bear):**
- Emise za pre-money < 8 mil. (< 0,60 USD na dnešní akcii) s plnými warranty nebo emise před daty.
- Porušení covenantu bez waiveru, zesplatnění úvěru, Chapter 11.
- Delisting rozhodnutím Panelu.
- 12M co-primary nesplněn nebo rozdíl proti shamu < 3 p. b.
- FDA chce další studii nebo PMA.
- **Definitivní rozbití teze:** zesplatnění úvěru nebo Chapter 11. Pak equity ~0.

**KPI pro Tracker:** hotovost a burn (vs. covenant 10 mil.), počet akcií a warranty (včetně resetu cen warrantů z 2023), podmínky emise (pre-money, coverage, strike), bid vs. 1 USD a datum proxy, 12M responder rate a rozdíl regainu vs. sham, stav De Novo, RAPID / CMS, 13G/13D fondů (Nantahala, Catalio), Form 4 insiderů.

**Co by signál zvrátilo:** 🟡 Sledovat (zpět z ⚡ vystoupit): financování za pre-money ≥ 15 mil. nebo partner s upfrontem. Strom by pak dal ~+14 % p. a. a víc, pořád pod laťkou. 🟢 Teze posílena: financování ≥ 25 mil. pre-money spolu se silnými 12M daty (vážený výnos ~+35 % p. a., u laťky). 🔴 Teze oslabena: kterýkoli bod „Vyvrátí“. [Názor, Python]

## Krok 14 – zdroje

- **Quartr – firma a události:** [firma](https://web.quartr.com/m/companies/16403) · [Q3 2026 event + summary](https://web.quartr.com/m/events/729202) · [transcript Q&A Q3](https://web.quartr.com/m/sources/s56299715612716943824274) (CFO financování), [CEO De Novo](https://web.quartr.com/m/sources/s80244628966336999067402), [kompletní balík 1Q27](https://web.quartr.com/m/sources/s86980408783590925986435), [SAE](https://web.quartr.com/m/sources/s53021606280570793018786), [Medicare Bridge](https://web.quartr.com/m/sources/s82646788826812468830856), [silnější léky](https://web.quartr.com/m/sources/s90914369905620650859433), [burn 8 mil.](https://web.quartr.com/m/sources/s56907491498603079629557), [otázka na financování](https://web.quartr.com/m/sources/s84659384994951235085984) · [study update 6M 16. 10.](https://web.quartr.com/m/events/774177) · [Midpoint 1Y 7/2026](https://web.quartr.com/m/events/709323) · [Midpoint 6M 1/2026](https://web.quartr.com/m/events/549091) · [investor day 1. 9. 2026](https://web.quartr.com/m/events/737697) · [Q4 2026 (3. 3. 2027)](https://web.quartr.com/m/events/763805)
- **Quartr – 10-Q 3Q26** ([dokument](https://web.quartr.com/m/documents/3992204)): [rozvaha s. 7](https://web.quartr.com/m/sources/s84391963314), [VK s. 9](https://web.quartr.com/m/sources/s57122565146), [CF s. 10](https://web.quartr.com/m/sources/s75110430179), [byznys s. 11](https://web.quartr.com/m/sources/s73107545175), [going concern s. 13](https://web.quartr.com/m/sources/s50527819839), [split s. 14](https://web.quartr.com/m/sources/s60921194552), [Notes s. 17](https://web.quartr.com/m/sources/s75383041218), [warranty s. 18–20](https://web.quartr.com/m/sources/s43294672713), [leasing a žaloba s. 20–21](https://web.quartr.com/m/sources/s61281477252), [akcie, ATM s. 21](https://web.quartr.com/m/sources/s65737030168), [SBC s. 22](https://web.quartr.com/m/sources/s46693128080), [ředění, segment s. 23](https://web.quartr.com/m/sources/s70617752588), [subsequent events s. 24](https://web.quartr.com/m/sources/s54381069056) · Quartr financials Q2 2025 – Q3 2026 (odkazy v kroku 4)
- **Quartr – proxy 8/2026:** [vlastnická tabulka](https://web.quartr.com/m/sources/s64096504463)
- **SEC:** [8-K 4. 12. 2026 (Nasdaq)](https://www.sec.gov/Archives/edgar/data/1572616/000119312526488409/guts-20261130.htm) · [13G/A Nantahala (5/2026)](https://www.sec.gov/Archives/edgar/data/0001572616/000110465926062679/primary_doc.xml) · [10-Q 3Q26](https://www.sec.gov/Archives/edgar/data/0001572616/000119312526458318/guts-20260930.htm)
- **Web:** [Massive (close 24. 12., objem, short interest, 8-K Wartell)](https://massive.com/quote/guts.md) · [StockAnalysis](https://stockanalysis.com/stocks/guts/) · [financialcontent (historie 7–10/2026)](https://www.financialcontent.com/quote/NQ:GUTS/historical) · [Benzinga (cíle)](https://kr.benzinga.com/quote/GUTS/price-targets) · [Streetwise 9. 12. (HCW, registr)](https://www.streetwisereports.com/article/2026/12/09/drug-developer-reports-9-3-weight-loss-at-year-three-pursues-further-funding.html) · [MedCity News (6M)](https://medcitynews.com/2026/10/fractyl-healths-revita-meets-six-month-trial-goal-but-shares-fall-63/) · [secwatch (8-K)](https://secwatch.observer/ticker/GUTS) · [blarkad (13G)](https://blarkad.com/ticker/GUTS/ownership) · [merlintrader (přehled 12/2026)](https://www.merlintrader.com/fractyl-health-guts-stock-hub/) · [IR 22. 10.](https://ir.fractyl.com/news-releases/news-release-details/fractyl-health-sharpens-focus-revita-following-positive-pivotal) · [Cooley 8. 10. (RAPID)](https://www.cooley.com/news/insight/2026/2026-10-08-cms-seeks-comments-on-rapid-medicare-pathway-for-breakthrough-devices) · [MedTech Dive (Apollo/BSX)](https://www.medtechdive.com/news/boston-scientific-BSX-acquire-apollo-endosurgery/637495/)
- **Research log a repo:** log 2026-11 (MS sales 21. 11., Gavekal 20. 11., GS 18. 11. 2027 Outlook, MS 13F, JPM GEO) · log 2026-12 (MS 4. 12. Data Pack, GS 7. 12. Vol Monitor, Gavekal, SG Edwards, HSBC 10., 11. a 15. 12., TD Cowen 10. 12., TD 11. 12., MS sales 11. 12., GS 11. 12. Kickstart, Robeco, SG 2027 Outlook, Alpine) · `research/themes.md` (#glp1, #biotech-funding / #fda) · `research/house-views.md` (bez zmínky GUTS) · `companies/GUTS/dossier.md` · `companies/IOVA/deep-dive-v1.md`, `companies/AQST/deep-dive-v1.md` (laťky) · `state/prices.json` · `tools/portfolio.py` (24. 12.)
- **Výpočty:** `companies/GUTS/valuation-v1.py`
- **Nedohledáno / nejisté:** RSI 14. Aktuální close 24. 12. je jen z Massive (eoddata se nepodařilo načíst), nezávisle neověřen. PIK a exit fee jsou odhad (přesný zůstatek jistiny 10-Q neuvádí). Hotovost 12/2026 a burn 1Q27 jsou moje odhady. Datum 12M topline (management říká jen 1Q27). Jestli firma už De Novo podání zahájila (PR jsem nenašel). Form 4 insiderů z 2026 a auditor (10-K nečten). Pravidla baby shelf, Capital Market (equity 2,5 mil.) a MDUFA jsou z mé znalosti, ne z odkazu. Base rate endobariatrie bez ověřených čísel. Pravděpodobnosti a pre-money emise jsou čistě moje odhady a výsledek na pre-money reaguje nejcitlivěji.

## Krok 15 – uložení

- `companies/GUTS/deep-dive-v1.md` (tento soubor), `companies/GUTS/valuation-v1.py`.
- Dossier aktualizován (signál a historie, teze, scénáře, KPI, katalyzátory, Potvrdí/Vyvrátí, Deník změn, odkaz na v1).
- Claude Doc, `deep_dive_queue`, `last_deep_dive` v `universe.yaml`, `state.json` a `calendar.md` řeší hlavní běh.

[Analýza uložena: companies/GUTS/deep-dive-v1.md]
