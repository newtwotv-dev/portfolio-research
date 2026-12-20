# Deep dive: Czechoslovak Group (CSG) – 20. 12. 2026 (v2, aktualizace)

_Claude Doc: https://claude.ai/artifact/3GZNFXSouDj3enUNyDPFia · Verze v2 (aktualizace v1 z 20. 11. 2026). Cena pro výpočty **7,77 EUR** (Euronext Amsterdam, close 18. 12. 2026 podle patria.cz, −3,26 %; Praha 188,85 Kč). Váhy z `tools/portfolio.py` k close 18. 12. a kurzům ČNB 18. 12. Výpočty (implikovaný Q4, scénáře, citlivost, reverse DCF): `v2.py` ve scratchpadu běhu, výstup `v2_out.txt`. Analýza je pořád „před guidance 2027 a před koncem lock-upu“._

## Co se změnilo od v1

**1. Spouštěč:** 18. 12. 2026 (~16:00 SEČ) CSG podruhé za pět týdnů snížila výhled FY2026: tržby **pod** pásmem 7,4–7,6 mld. EUR (negativní scénář 6,8 mld., podle firmy ne nový cíl), adj. EBIT marže **18,5–20,0 %** místo ~21 %. Důvod: turecký dodavatel munice zastavil po zemětřesení výrobu (force majeure 8. 12., ~70 % výpadku) a nestačí kapacita výbušnin (zbytek). Dodávky se posouvají do 2027, backlog podle firmy beze změny. Tím nastal bod „Vyvrátí: další revize FY2026“ z v1 a signál šel 19. 12. na 🔴 + ⚡. [Fakt, [ad-hoc-news 18. 12.](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-slashes-2026-outlook-on-turkish-quake-disruption-while-baltic-order-book-swells/70687548), [Newstream](https://www.newstream.cz/zpravy-z-firem/dalsi-rana-pro-strnada-zemetreseni-v-turecku-muze-jeho-zbrojovku-pripravit-o-miliardy)]

**2. Tabulka změn**

| Co | v1 (20. 11. 2026) | v2 (20. 12. 2026) | Změna | Proč |
|---|---|---|---|---|
| Signál | 🟡 Sledovat (držet, nepřikupovat) | 🔴 Teze oslabena + ⚡ ke zvážení redukovat (Tomáš k ~6 %, Michal k 2–3 %) | ⬇️ | Druhá revize FY2026 (bod Vyvrátí), nízká důvěryhodnost výhledů, převážená pozice. Signál změněn už 19. 12., v2 ho potvrzuje |
| Cena | 9,32 EUR | 7,77 EUR (−17 %) | ⬇️ | Revize, vyřazení ze STOXX 600 (close 18. 12.), škrty cílů |
| FY2026 tržby / marže | 7,4–7,6 mld. / ~21 % | pod 7,4 (moje base ~7,1) / 18,5–20 % (base ~19,25 %) | ⬇️ | Turecký dodavatel, výbušniny |
| Implikovaná marže Q4 2026 | ~17 % | **~8–14 %** (base ~11 %) | ⬇️ | Výpočet z 9M (4,761 mld. / EBIT 1,102 mld.) a nového pásma |
| Net debt konec 2026E | 3,6 mld. (JPM) | ~3,95 mld. (base), 3,7–4,2 | ⬇️ | Méně tržeb v Q4 = méně uvolněného NWC [Odhad] |
| Pravděpodobnosti bear/base/bull | 35/45/20 | **40/45/15** | ⬇️ | Druhá revize za 5 týdnů, závislost na subdodavatelích |
| Cíle bear/base/bull | 5,43 / 12,59 / 22,26 EUR | **4,17 / 11,46 / 19,85 EUR** | ⬇️ | Nižší tržby a marže 2027–28, vyšší dluh |
| Vážená hodnota a výnos p. a. | 12,02 EUR, ~21 % p. a. (z 9,32) | **9,80 EUR, ~20 % p. a.** (z 7,77) | = | Nižší cíle vyvážila nižší cena |
| Požadovaný výnos | 14–18 % p. a. | **15–19 % p. a.** | ⬇️ | +1 p. b. za exekuci a dodavatelský řetězec |
| Reverse DCF (trvalá marže, růstová cesta) | ~18,0 % | **~16,9 %** | ⬆️ (pro levnost) | Trh čeká ještě méně |
| Doporučená velikost pozice | Tomáš 6–8 %, Michal 2–3 % | **Tomáš 5–7 %**, Michal 2–3 % | ⬇️ | Nižší conviction, širší rozptyl (σ 69 % vs. 65 %) |
| Konec horizontu | 31. 3. 2028 | 31. 3. 2028 (1,28 roku) | = | Teze se potvrdí výsledky FY2027 |
| Výsledky FY2026 | 25. 3. 2027 | **16. 3. 2027** (Quartr) | 🆕 | [Quartr event](https://web.quartr.com/m/events/796107) |
| Nové objednávky a akvizice | – | Lotyšsko ~160 mil. EUR (JV ZVS, 15. 12.), 49 % Hexest (Estonsko, 51 mil. EUR), JV chloristan Bohumín (~25 mil.); Strnad hledá akvizice ve vesmíru, dronech a kyberu | 🆕 | Backlog drží, alokace kapitálu dál expanzivní |
| Sell-side | JPM 12, DB 14, BofA 13, Patria 22,16 | + MS EW **10**, RBC **10**, Barclays UW **8**, Oddo **14**, Erste **15,6**, Kepler **20**, Jefferies Buy **25** | ⬇️ | Rozptyl cílů 8–25 EUR |

**3. Teze**

- **v1:** Trh oceňuje CSG, jako by letošní ~21% marže byla strop a muniční cyklus měl vrchol za sebou. Při base cestě (marže ~21 % v 2028, uvolnění části NWC) je akcie ~30–35 % pod hodnotou. Edge je ale slabý: cíl managementu 26–28 % je podle mě nereálný, a pokud vyjde Bernsteinův 3letý cyklus, dnešní cena levná není.
- **v2:** Trh oceňuje CSG, jako by **trvalá marže byla ~17 %** a muniční cyklus měl vrchol za sebou. Při base cestě (marže **~20,5 %** v 2028 **po doběhnutí posunutých dodávek a integraci výbušnin**, uvolnění části NWC) je akcie **~45 %** pod hodnotou. Edge je ale slabý: cíl managementu 26–28 % je podle mě nereálný, **výhledům managementu po dvou škrtech za pět týdnů nelze věřit** a pokud vyjde Bernsteinův 3letý cyklus, dnešní cena levná není.
- **Proč:** Cena spadla víc, než se zhoršila moje base, takže potenciál na papíře vzrostl. Zároveň ale vzrostla pravděpodobnost, že base je pořád příliš optimistická. [Názor]

**4. Body „Potvrdí / Vyvrátí“ z v1**

| Bod | Stav | Čísla |
|---|---|---|
| Potvrdí: guidance 2027 s marží ≥21 % a tržbami ≥8,0 mld. | ⏳ | Guidance 2027 nevyšla, 18. 12. jen revize FY2026 |
| Potvrdí: FY2026 marže ≥21 % (Q4 ≥17 %) | ❌ | Výhled 18,5–20 %, implikovaný Q4 ~8–14 % [Výpočet] |
| Potvrdí: NWC ≤35 % tržeb | ⏳ (riziko ❌) | Posun dodávek do 2027 brzdí uvolnění zásob |
| Potvrdí: net debt ≤3,5 mld. | ⏳ (riziko ❌) | Můj odhad ~3,95 mld. (pásmo 3,7–4,2) [Odhad] |
| Potvrdí: FCF 2026 bez půjček a podílů ≥0 | ⏳ (riziko ❌) | 9M −777 mil., Q4 slabší, než se čekalo |
| Potvrdí: Q4 book-to-bill ≥1,0 a backlog M/L ≥6 mld. | ⏳ | Backlog podle firmy beze změny, Lotyšsko ~160 mil. na 3 roky [Fakt] |
| Potvrdí: potvrzená dividenda | ⏳ | Bez rozhodnutí |
| Potvrdí: lock-up bez prodejů | ⏳ | Konec ~18. 1. 2027 [Odhad] |
| Potvrdí: stabilní ceny ER | ⏳ | Read-across RHM CMD (27. 11.): krátký dostřel 2 000–2 500 EUR za ránu vs. dlouhý 5 000–6 000 EUR, mix k dlouhému [Fakt RHM] |
| **Vyvrátí: další revize FY2026** | **✅ nastalo** | 18. 12. 2026 |
| Vyvrátí: guidance 2027 marže <19 % nebo tržby <7,5 mld. | ⏳ | – |
| Vyvrátí: net debt >3,9 mld. / leverage >2,2× | ⏳ (blízko) | Base odhad 3,95 mld. je na hraně |
| Vyvrátí: Q4 book-to-bill <0,8 / backlog M/L <5 mld. | ⏳ | – |
| Vyvrátí: zrušená dividenda, placement Strnada, sektorová daň, nové právní kroky | ⏳ | Nic z toho zatím nenastalo |

**5. Co zůstává stejné**

- Mixová matematika: 26–28 % je nedosažitelných, dokud Land Systems tvoří většinu backlogu (krok 2 v1).
- Hlavní spor je délka muničního cyklu (Bernstein ~3 roky vs. management 10+ let).
- Governance diskont (Strnad ~85 %, CEO i předseda, Hunterbrook, Kratochvíl) a overhang lock-upu.

## Verdikt

**Signál: 🔴 Teze oslabena + ⚡ Ke zvážení: redukovat (Tomáš k ~6 %, Michal k 2–3 %), nevystupovat celou pozicí.** [Názor]

- **Proč ne „vystoupit“:** Za 7,77 EUR vychází vážený výnos ~20 % p. a., tedy těsně nad horní hranicí požadovaných 15–19 %. Reverse DCF implikuje trvalou marži jen ~17 % (pokud tržby v 2027 doženou posunuté dodávky). Na upraveném EV/EBIT 2026E ~7,5× a P/E 2026E ~9× [Odhad] je velká část zklamání v ceně. [Výpočet]
- **Proč redukovat:** Výsledek stojí na pravděpodobnostech, kterým nemám jak věřit. Při 45/40/15 vychází jen ~16 % p. a., při 50/40/10 ~9 % p. a. Druhý škrt za 5 týdnů ukazuje závislost na jednom dodavateli a na výbušninách, tedy na stejném úzkém hrdle, které má vertikální integrace vyřešit až koncem 2027. Pozice je převážená (Tomáš **9,1 %** vs. rámec 5–7 %, Michal **4,2 %** vs. 2–3 %) a obrana dělá u Tomáše **26 %**, nad limitem 25 %. Kolem 18. 1. 2027 končí lock-up Strnada a free float je jen ~15 %. [Názor]
- **Scénáře (horizont 1,28 roku, do 31. 3. 2028):**
    - Bear 40 % → **4,17 EUR** (−46 %)
    - Base 45 % → **11,46 EUR** (+47 %, vč. dividendy 0,25)
    - Bull 15 % → **19,85 EUR** (+155 %)
    - Vážená hodnota **9,80 EUR → +26 % za horizont, ~20 % p. a.**, směrodatná odchylka výnosu 69 %. [Odhad, výpočet v Pythonu]
- **Laťky:** 15 % p. a. splňuje cena pod ~8,20 EUR, 19 % p. a. pod ~7,85 EUR. **Buy (+50 % váženě) by vycházel až pod ~6,50 EUR.** [Výpočet]
- **Načasování (podklad, ne pokyn):** Varianta A je redukovat část převáhy ještě před koncem lock-upu (~18. 1.), protože placement by cenu stlačil. Varianta B je počkat na guidance 2027 a výsledky 16. 3. 2027, kdy se ukáže, kolik dodávek se opravdu přelilo do 2027. Realizovaná ztráta v roce 2026 se obvykle dá započíst proti ziskům z prodeje cenných papírů ve stejném roce. Jestli se to vyplatí ještě do 31. 12., si ověř s daňovým poradcem. [Názor]
- **Co by signál zvrátilo:**
    - 🟢 **zpět na 🟡 / držet plnou pozici:** guidance 2027 s marží **≥20 %** a tržbami **≥8,0 mld.** (posunuté dodávky plus růst), net debt k 31. 12. **≤3,7 mld.**, Q4 book-to-bill ≥1, obnovené dodávky tureckého dodavatele v 1Q27, potvrzená dividenda a lock-up bez prodejů.
    - 🔴 **→ ⚡ vystoupit / redukovat víc (Tomáš k ≤3 %, Michal 0–1 %):** guidance 2027 s marží **pod 18 %** nebo tržbami **pod 7,5 mld.** (tedy bez doběhnutí posunu), net debt **>4,2 mld.**, placement nebo prodej Strnada, zrušená dividenda, další force majeure u dodavatelů, Q4 book-to-bill <0,8, schválená sektorová daň.
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

## Snapshot a kontext (kroky 0–1)

### Krok 0 – snapshot (aktualizováno)

| Metrika | Hodnota | Zdroj |
|---|---|---|
| Sektor / subsektor | beze změny od v1 (M/L munice ~64 % tržeb 9M, Land Systems, Ammo+) [Fakt] | [Quartr 9M call](https://web.quartr.com/m/sources/s56478557092376389809974) |
| HQ, listing, ticker | beze změny od v1. **Od 21. 12. 2026 mimo STOXX Europe 600** (rebalance na close 18. 12.), v PX naopak vyšší váha [Fakt] | [Patria/ČTK](https://www.patria.cz/zpravodajstvi/7434824/csg-vypadne-z-indexu-stoxx-europe-600-pote-co-jeho-hodnota-vyrazne-klesla.html), [kurzy.cz](https://zpravy.kurzy.cz/886325-index-px-ceka-v-patek-historicka-zmena-vig-vyrazne-oslabi-svou-pozici-akcie-csg-ceka-dvoji/) |
| Cena | **7,77 EUR** (Amsterdam, close 18. 12., −3,26 %); Praha 188,85 Kč (−2,5 %). Od IPO (25 EUR) **−69 %** [Fakt, výpočet] | [patria.cz](https://www.patria.cz/akcie/3f6d5a12-8e96-4a87-ae1a-73c5ee339469/csg/online.html), state/prices.json |
| 52W low–high | ~7,63 (intraday 18. 12., Amsterdam) – 35,50 EUR [Fakt] | dossier (Deník 19. 12.) |
| Market cap / EV | 7,77 mld. EUR (1,00 mld. akcií). EV **12,09 mld.** (net debt 4,32 k 30. 9.). Bez podílů (0,73) a půjček subdodavatelům (0,70) **10,66 mld.**, s net debt 2026E 3,95 **10,29 mld.** [Výpočet] | [Quartr 9M](https://web.quartr.com/m/sources/s59505300070) |
| Tržby | TTM 7,02 mld. EUR; **FY2026 pod 7,4 mld.** (negativně 6,8), moje base ~7,1 [Fakt/Odhad] | [ad-hoc-news 18. 12.](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-slashes-2026-outlook-on-turkish-quake-disruption-while-baltic-order-book-swells/70687548) |
| Marže | adj. op. EBIT 9M 23,1 %, **FY2026 výhled 18,5–20,0 %**, implikovaný Q4 ~8–14 %. FCF 9M −777 mil. [Fakt/výpočet] | tamtéž, [Quartr 9M](https://web.quartr.com/m/sources/s56005340727) |
| Valuace | Upravené EV/EBIT 2026E **~7,5×** (EBIT base ~1,37 mld.), P/E 2026E **~9×** (čistý zisk ~0,84 mld. při úrocích ~0,28 mld. a dani 23 %) [Odhad] | výpočet |
| Net debt / EBITDA | 2,4× reported k 30. 9. (4,32 mld.). Konec 2026E ~3,95 mld. při EBITDA ~1,6 mld. ≈ **2,5×**, nad cílem „pod 2,0×“ [Odhad] | [Quartr 9M](https://web.quartr.com/m/sources/s59505300070) |
| Free float / insideři | beze změny od v1 (free float ~15 %, Strnad ~84,8 %, lock-up ~18. 1. 2027 [Odhad]) | [Seznam Zprávy](https://seznamzpravy.cz/clanek/ekonomika-finance-akcie-fondy-csg-otazky-a-odpovedi-k-burzovnimu-debutu-297166) |
| CEO / CFO, IR | beze změny od v1 (Michal Strnad / Zdeněk Jurák, [investors.csg.com](https://investors.csg.com/en)) | |
| Konsenzus | Cíle teď **8–25 EUR**: Barclays UW 8, MS EW 10, RBC SP 10, JPM N 12, BofA U 13, DB Hold 14, Oddo N 14, Erste Buy 15,6, Kepler Buy 20, Jefferies Buy 25 [Fakt] | dossier (Broker views), [ad-hoc-news 18. 12.](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-slashes-2026-outlook-on-turkish-quake-disruption-while-baltic-order-book-swells/70687548) |
| Likvidita, RSI 14 | Likvidita beze změny od v1 (průměrná k free floatu); GS uvádí ADV 18,7 mil. USD (17. 12.). RSI neověřeno, po sérii minim pravděpodobně pod 30 [Fakt/Odhad] | log 2026-12 · GS 17. 12. |

### Krok 1 – zdroj a kontext idey

- **Zdroj:** beze změny od v1 (pozice z IPO roku, nákupka Tomáš 14,42 EUR, Michal 14,91 EUR).
- **Proč je cena tam, kde je (nově od v1):**
    - 20.–25. 11.: škrty cílů (Oddo 14, Kepler 20, Erste 15,6, RBC 10, Barclays 8). Cena kolem 8,5–9,3 EUR. [Fakt]
    - 2. 12.: oznámeno vyřazení ze STOXX Europe 600 (účinné 21. 12.), nucené prodeje pasivních fondů na close 18. 12. [Fakt]
    - 15. 12.: MS OW → EW, cíl 30 → 10 EUR. [Fakt]
    - 18. 12.: druhá revize FY2026 v den indexové rebalance, Praha 188,85 Kč a nové minimum. [Fakt]
- **Trh a výhled:** beze změny od v1, s jedním doplňkem: RHM na CMD (27. 11.) snížil plánovanou kapacitu SMArt 155 z 1,5 na ~1,1 mil. ks a posunul mix na ~90 % dlouhý dostřel, protože si Ukrajina krátký dostřel vyrábí sama. Potvrzuje to tlak na standardní munici a podporuje ER. [Fakt RHM, [Quartr](https://web.quartr.com/m/sources/s89773892409182457341025)]

## Teze a variant perception (krok 2)

**Teze v jedné větě (v2):** Trh oceňuje CSG, jako by trvalá marže byla ~17 % a muniční cyklus měl vrchol za sebou. Při base cestě (marže ~20,5 % v 2028 po doběhnutí posunutých dodávek a integraci výbušnin, uvolnění části NWC) je akcie ~45 % pod hodnotou. Edge je ale slabý: cíl 26–28 % je nereálný, výhledům managementu po dvou škrtech za pět týdnů nelze věřit a při Bernsteinově 3letém cyklu dnešní cena levná není. [Názor]

- **Co si myslí trh (reverse DCF, WACC 10,5 %, daň 23 %, NWC 35 % přírůstku tržeb, čistý capex 1,5 % tržeb, upravené EV 10,29 mld. s net debt 2026E):** při tržbách 7,1 mld. a cestě +12 % (2027, doběhnutí posunu), pak 6 → 2 % a terminálu 1,5 % jde o **trvalou EBIT marži ~16,9 %**. Při nulovém růstu z 7,1 mld. ~20,3 %. Při „Bernsteinově“ cestě (2027–28 růst, 2029–31 −10 % ročně) ~21,4 %. Metodika není 1:1 s v1 (skript v1 nebyl k dispozici), směr ale sedí: trh čeká méně než před měsícem. [Výpočet]
- **Co si myslím já:**
    1. **Mixová matematika platí dál** (beze změny od v1): skupina na 26 % potřebuje M/L munici na ~39 %, při ER „blízko 30 %“ vychází skupina na 20–21,5 %. [Odhad]
    2. **Revize 18. 12. je z velké části posun, ne ztráta poptávky.** Backlog podle firmy beze změny a dodávky jdou do 2027. Proto base počítá s tržbami 2027 ~8,0 mld. (+13 % z ~7,1) a marží 19 %, tedy s doběhnutím části výpadku. [Odhad]
    3. **Ale úzké hrdlo je strukturální až do konce 2027.** ~30 % výpadku tvoří kapacita výbušnin, tedy přesně to, co má vertikální integrace (Walsrode, Gnaschwitz, Lavrio, EURENCO až Q2 2028) teprve vyřešit. Turecký dodavatel ukazuje i koncentraci na jednoho subdodavatele. Proto marže 2027 v base jen 19 %, ne 19,5 % jako ve v1. [Názor]
    4. **Cash:** Slabší Q4 znamená méně uvolněného NWC. Net debt 2026E ~3,95 mld. (v1: 3,6) a leverage ~2,5× místo cíle pod 2,0×. [Odhad]
- **Proč je trh podle mě vedle:** Pořád stejně: diskont je firemní (exekuce, cash, governance), ne sektorový. Nově k němu přibyl technický tlak (vyřazení ze STOXX 600 a konec lock-upu), který s hodnotou nesouvisí, ale může cenu držet dole do konce ledna. [Názor]
- **Edge:** Interpretační a slabý, stejně jako ve v1. Míří proti managementu (marže) i proti trhu (trvalost marže). Proto žádné přikoupení a pozice v rámci 5–7 %. [Názor]

## Byznys model, segmenty a KPI (krok 3)

Beze změny od v1 (segmenty, moat, produkty). Nové body:

- **Objednávky:** 15. 12. Lotyšsko u JV ZVS Holding munice 155 mm a komponenty za ~160 mil. EUR na 3 roky (přes slovenský rámec). [Fakt, [ad-hoc-news 19. 12.](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-chief-strnad-hunts-space-deals-as-quake-hit-supplier-forces-guidance-cut/70689778)]
- **Vertikální integrace:** 10. 12. dohoda o 49 % estonské Hexest Materials (Estonsko 51 %); CSG vloží 51 mil. EUR, Estonsko 53 mil. Závod v Piirsalu, stavba od jara 2027, výroba 2028. 26. 11. JV s Bochemií na chloristan amonný v Bohumíně (~25 mil. EUR). Další kroky k vlastním energetikám, ale s náběhem až 2028. [Fakt, tamtéž, [fxstreet 26. 11.](https://www.fxstreet.cz/zpravodajstvi-211193.html)]
- **Dodavatelský řetězec (nové riziko):** turecký dodavatel munice s force majeure po zemětřesení nese ~70 % výpadku Q4. Jméno ani podíl na nákupech firma neuvádí. [Fakt]
- **KPI:** backlog 18 mld. (30. 9.), book-to-bill Q3 0,6, kapacita 155 mm ~850 tis. → ~1,1 mil. do konce 2027 – beze změny od v1. 18. 12. firma backlog označila za „beze změny“. [Fakt]

## Finance, alokace kapitálu, rozvaha a governance (kroky 4–7)

### Krok 4 – finance

Historie beze změny od v1. Nově:

| FY2026 | Tržby | Adj. EBIT | Marže | Implikovaný Q4 (tržby / marže) |
|---|---|---|---|---|
| Výhled 11. 11. | 7,4–7,6 mld. | ~1,57 mld. | ~21 % | 2,74 mld. / ~17 % |
| Výhled 18. 12. (horní okraj) | 7,4 mld. | 1,48 mld. | 20,0 % | 2,64 mld. / **14,3 %** |
| Moje base | ~7,1 mld. | ~1,37 mld. | ~19,25 % | 2,34 mld. / **11,3 %** |
| Negativní scénář firmy | 6,8 mld. | 1,26 mld. | 18,5 % | 2,04 mld. / **7,7 %** |

[Výpočet z 9M: tržby 4,761 mld., adj. EBIT 1,102 mld., [Quartr 9M](https://web.quartr.com/m/events/729445)]

- Jefferies (18. 12.) modeluje EBIT 2026 1,26–1,36 mld. EUR, ~16 % pod konsenzem, tedy blíž dolní polovině pásma. Moje base 1,37 mld. je na horním okraji Jefferies. [Fakt/Odhad]
- **Přechodné:** posun dodávek z Q4 do 2027 (turecký dodavatel). **Strukturální:** závislost na externích výbušninách do konce 2027, mix k Land Systems a tlak na standardní munici (beze změny od v1). [Názor]
- Q4 s marží ~11 % (base) znamená, že bez tureckých dodávek je zbytek mixu (Land Systems, Ammo+, výprodej standardu) na nízké dvouciferné marži. Pro 2027 je klíčové, jestli se vrátí ER munice s marží ~30 %. [Odhad]

### Krok 5 – alokace kapitálu

Beze změny od v1 (731 mil. do podílů, 700 mil. půjček subdodavatelům, capex ~8,5 % v 2026, dividenda 30–40 % zisku od FY2026 nepotvrzena). Nově:

- Strnad podle Reuters hledá akvizice ve **vesmíru, bezpilotních systémech a kyberbezpečnosti** a uvádí, že CSG má po IPO **přes 3 mld. EUR hotovosti**. Od října přibyly podíly v SatVu (UK) a Atmos Space Cargo (DE) k 9,5 % v MDA Space. [Fakt, [ad-hoc-news 19. 12.](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-chief-strnad-hunts-space-deals-as-quake-hit-supplier-forces-guidance-cut/70689778)]
- **Rozpor:** k 30. 9. vykazovala CSG hotovost 1,19 mld. EUR a nečerpaná část senior facility (3,06 mld., čerpáno ~1,7) je ~1,36 mld., tedy likvidita ~2,5 mld. „Přes 3 mld. hotovosti“ s výkazem nesedí, nejspíš jde o likviditu včetně linek nebo o hrubou částku z IPO. [Fakt/Odhad]
- **Hodnocení:** M&A mimo jádro v roce, kdy firma dvakrát škrtá výhled a pálí cash, je pro minoritu spíš negativní. Zvyšuje riziko, že dividenda ustoupí akvizicím. [Názor]

### Krok 6 – rozvaha

Struktura dluhu beze změny od v1 (30. 9.: úvěry 2,95, dluhopisy 2,47, hotovost 1,19, net debt 4,32 mld., senior facility 3,06 mld. do 2032). **Výhled konec 2026:** v1 počítal s ~3,6 mld. (JPM), v2 base ~3,95 mld. (bear 4,2, bull 3,7) a leverage ~2,5× při EBITDA ~1,6 mld. Cíl firmy „pod 2,0×“ tím pravděpodobně nesplní. Bod Vyvrátí „net debt >3,9 mld.“ je v base na hraně. [Odhad]

### Krok 7 – vlastnictví a governance

Beze změny od v1 (Strnad ~84,8 %, CEO i předseda, Hunterbrook, Kratochvíl, lock-up ~18. 1. 2027 [Odhad, neověřeno v prospektu]). Nově:

- **Komunikace:** druhá revize za pět týdnů. Tentokrát firma výhled snížila sama a dříve než výsledky, což je lepší než 11. 11. (bez varování). Na důvěryhodnosti výhledů to ale nic nemění. [Názor]
- Nákupy insiderů po revizi jsem nenašel. [Fakt/neověřeno]

## Požadovaný výnos a valuace (kroky 8–9)

### Krok 8 – rizikový profil a požadovaný výnos

**Baseline:** beze změny od v1, ~8–8,5 % p. a. (10Y Bund + prémie; GS STOXX 600 ~9 %). [Odhad]

**Rizikové faktory (změny proti v1):**

1. **Muniční cyklus a ceny** – beze změny (+2,5 až +3 p. b.).
2. **Governance a kontrolní akcionář** – beze změny (+2 až +2,5 p. b.).
3. **Páka a pracovní kapitál** – mírně hůř (+1,5 až +2 p. b., uvnitř pásma nahoru): net debt 2026E ~3,95 mld., leverage ~2,5×.
4. **Overhang lock-upu a free float** – beze změny (+0,5 až +1 p. b.), ale blíž: ~4 týdny.
5. **Politika** – beze změny (+0,5 až +1 p. b.).
6. 🆕 **Exekuce a dodavatelský řetězec (+1 p. b.):** dvě revize za pět týdnů, koncentrace na tureckého dodavatele, výbušniny jako úzké hrdlo do konce 2027.
7. **Startovní valuace (snižuje, −1,5 až −2 p. b.)** – beze změny, cena je nižší, ale i zisk.

**Závěr:** Čistá prémie +7 až +10,5 p. b. dává **požadovaný výnos 15–19 % p. a.** (v1: 14–18 %). Spodní hranice platí, pokud guidance 2027 ukáže doběhnutí posunu a lock-up proběhne bez prodejů. [Názor]

**Horizont:** beze změny, do 31. 3. 2028 (1,28 roku). Mezikroky: lock-up ~18. 1. 2027, guidance 2027 (spíš s výsledky 16. 3. 2027) a obnovení tureckých dodávek. [Odhad]

### Krok 9 – valuace

**Multiples vs. peers:** tabulka peers beze změny od v1 (data peers z konce října a 19. 11., neaktualizováno). Při ceně 7,77 EUR a P/E 2026E ~9× [Odhad] je diskont k mediánu core peers (fwd P/E 18,8×) ~50 %, po zohlednění poklesu sektoru od října spíš ~40 %. [Výpočet/Odhad]

**Reverse DCF:** viz krok 2 (trvalá marže ~16,9 % při růstové cestě). [Výpočet]

**Tři scénáře** (cíl = EV/EBIT × EBIT 2028E − net debt 2027E + podíly 0,73 mld., plus dividenda; net debt 2027E = net debt 2026E − FCF 2027 + dividenda) [Odhad, výpočet v Pythonu]

| Scénář | p | Tržby / marže 2027 | Tržby / marže 2028 | ND 2026E → FCF 2027 → ND 2027E | EV/EBIT | Cíl | Výnos (horizont / p. a.) |
|---|---|---|---|---|---|---|---|
| Bear | 40 % | 7,0 mld. / 16 % | 6,8 mld. / 15 % | 4,20 → 0,50 → 3,70 mld. | 7,0× | **4,17 EUR** | −46 % / −39 % |
| Base | 45 % | 8,0 mld. / 19 % | 8,4 mld. / 20,5 % | 3,95 → 0,90 → 3,30 mld. | 8,0× | **11,46 EUR** (11,21 + div 0,25) | +47 % / +35 % |
| Bull | 15 % | 8,6 mld. / 21,5 % | 9,2 mld. / 23,5 % | 3,70 → 1,20 → 2,80 mld. | 10,0× | **19,85 EUR** (19,55 + 0,30) | +155 % / +108 % |

- **Bear:** Turecký dodavatel se nevrátí a výbušniny brzdí i 2027. Posunuté dodávky propadnou nebo se přecení, ceny ER začnou klesat (kapacity RHM a dalších, drony), Ukrajina utlumí nákupy. Dividenda se ruší, lock-up přinese placement, NWC se neuvolní. P/E 2028 ~7× při EPS ~0,61.
- **Base:** Dodávky se v 2027 doženou (tržby ~8,0 mld.), marže 19 % kvůli externím výbušninám a mixu, v 2028 20,5 % s prvními vlastními energetikami. NWC se částečně uvolní, dividenda ~0,25 EUR (30 % zisku 2026), bez re-ratingu (8×). P/E 2028 ~9,5× při EPS ~1,17.
- **Bull:** Rychlé obnovení dodávek, nové SAFE a pobaltské zakázky, ER ceny drží, marže 23,5 % v 2028 (pořád pod 26–28 %), re-rating na 10× (P/E ~13×, pořád pod peers).
- **Vážená hodnota 9,80 EUR → +26 % za 1,28 roku (~20 % p. a.) vs. požadovaných 15–19 % p. a. → těsně nad laťkou, bez rezervy.**
- **Citlivost:**
    - Pravděpodobnosti: 35/45/20 → 10,58 EUR (+27 % p. a.); 45/40/15 → 9,44 EUR (+16 % p. a.); 50/40/10 → 8,65 EUR (+9 % p. a.); 30/50/20 → 10,95 EUR (+31 % p. a.).
    - Násobek base: 7× → 9,73 EUR, 9× → 13,18 EUR.
    - Dopad bear na portfolio: Tomáš −4,2 p. b. při 9,1 % (−2,8 p. b. při 6 %), Michal −1,9 p. b. při 4,2 % (−1,2 p. b. při 2,5 %). [Výpočet]
- **Rozpor se sell-side:** Můj base 11,46 EUR leží mezi MS/RBC (10) a JPM/DB/Oddo (12–14). Jefferies (25) a Kepler (20) jsou nad mým bull/base a počítají zřejmě s cílovou marží managementu. Barclays (8) je blízko dnešní ceny. [Názor]

### Krok 9b – co píšou analytici (research reporty)

**1. Přímé zmínky (nové od v1, nejnovější nahoře; starší viz v1)**

| Datum | Instituce | Rating / cíl | Co říká |
|---|---|---|---|
| 18. 12. 2026 | Jefferies | **Buy, 25 EUR** (potvrzeno) | EBIT 2026 1,26–1,36 mld. EUR, ~16 % pod konsenzem; drží Buy (web: [ad-hoc-news](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-slashes-2026-outlook-on-turkish-quake-disruption-while-baltic-order-book-swells/70687548)) |
| 17. 12. 2026 | GS (Jaisson) | bez ratingu | v koši obrany GSSBDEFE s váhou 3,2 %, ADV 18,7 mil. USD, 36 % tržeb z CEEMEA (log 2026-12 · GS 17. 12.) |
| 15. 12. 2026 | Morgan Stanley (Ross Law) | OW → **EW**, 30 → **10 EUR** ⬇️ | sektor Attractive, důvody zdroj neuvádí (web: [FXstreet.cz](https://www.fxstreet.cz/zpravodajstvi-212028.html)) |
| 11. 12. 2026 | GS | sektor Defense OW | potvrzeno v tabulce sektorů (log 2026-12 · GS 11. 12.) |
| 10. 12. 2026 | Gavekal (Gemehl) | – | po francouzských volbách 2027 možná blokační menšina proti financování Ukrajiny z EU (log 2026-12 · Gavekal 10. 12.) |
| 24.–25. 11. 2026 | RBC / Barclays | SP, 18 → **10** ⬇️ / UW, 19 → **8** ⬇️ | po snížení marže (web: [ad-hoc-news 1. 12.](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-shares-hover-near-52-week-low-as-two-brokers-slash-targets-within-a-week/70572284)) |
| 19.–20. 11. 2026 | Erste / Kepler / Oddo | Buy 26,1 → **15,6** ⬇️ / Buy 30 → **20** ⬇️ / Neutral 25 → **14** ⬇️ | (web: [Erste](https://www.fxstreet.cz/zpravodajstvi-210789.html), [Kepler](https://www.fxstreet.cz/zpravodajstvi-210565.html), [Oddo](https://www.fxstreet.cz/zpravodajstvi-210465.html)) |

**2. Sektor a témata (#eu-defense, #nato-spending, #ukraine)**

- **GS (11. a 17. 12.):** Defense OW a A&D mezi preferovanými cyklikami, koš obrany ale YTD jen ~+5–6 %, tedy zhruba jako STOXX 600 (log 2026-12 · GS 17. 12.).
- **Citi (16. 12.):** v přehledu obrany na 2027 čeká pokles dodávek munice a zpochybňuje i snížené cíle RHM na 2030, preferuje RENK a MTU (themes #eu-defense · Tracker 17. 12.).
- **MS (4.–13. 12.):** HF v Evropě obranu nakupují, RHM OW 1 100 EUR. US rozpočet FY27 spíš 1,0–1,1 bil. USD, z rekonciliace 47 mld. na munici (log 2026-12 · MS 4., 8. a 13. 12.).
- **Gavekal (18. 12.):** veřejné investice eurozóny drží ~3,8 % HDP díky obraně, v Německu výdaje zrychlují (log 2026-12 · Gavekal 18. 12.).
- **Ukrajina:** dvě sváteční pauzy v bojích (31. 12.–2. 1. a 6.–8. 1.), EU úvěr 45 mld. EUR odložen na 2. polovinu ledna, 22. sankční balík schválen (themes #ukraine · 11.–19. 12.).

**3. Konsenzus vs. rozpory a co z toho plyne**

- **Shoda:** Evropské výdaje na obranu rostou (GS, Gavekal, JPM). To podporuje objemy v base.
- **Rozpor 1 – munice:** Citi (pokles dodávek munice) a Bernstein (~3letý cyklus) vs. GS (sektor OW) a managementy (10+ let). **Zpochybňuje** tezi stejně jako ve v1 a podporuje bear 40 %.
- **Rozpor 2 – cíle CSG:** 8 (Barclays) až 25 EUR (Jefferies). Spodní polovina (8–14) je blízko mého base, horní (20–25) stojí na marži managementu. **Potvrzuje** nastavení scénářů.
- **Rozpor 3 – sektor vs. firma:** sektor OW (GS), u CSG převažují Neutral/Sell. Diskont je firemní, re-rating v base nepředpokládám (beze změny od v1).

**4. Z grafů:** K obraně ani CSG žádný nový řádek „Z grafů“ od v1 není. Nepřímo: Gavekal 18. 12. (s. 3) ukazuje náskok non-US trhů od voleb Trumpa, Německo cca 130 (11/2024 = 100), od října ale klesají všechny trhy (log 2026-12 · Gavekal 18. 12.).

## Base rate, rizika a protiargument (kroky 10–11)

### Krok 10 – base rate check

Beze změny od v1. Druhá revize ale potvrzuje vzorec z v1: „první snížení výhledu bývá následováno dalším“. Zlom obvykle přichází až po 2–3 čistých kvartálech, tedy nejdřív s H1 2027. [Názor]

### Krok 11 – rizika podle závažnosti

1. **Objednávky a ceny munice** – beze změny od v1.
2. 🆕 **Dodavatelský řetězec a výbušniny.** Návrat tureckého dodavatele je neznámý, vlastní energetiky přijdou až koncem 2027 a v 2028. Další výpadek by znamenal třetí revizi. [Fakt/Názor]
3. **Cash a rozvaha** – horší než ve v1: net debt 2026E ~3,95 mld., leverage ~2,5×, dividenda nejistá. [Odhad]
4. **Lock-up ~18. 1. 2027** – za 4 týdny, free float ~15 %, mimo STOXX 600 méně indexové poptávky. [Odhad]
5. **Governance a alokace kapitálu** – nově M&A ve vesmíru, dronech a kyberu v době škrtů výhledu. [Fakt/Názor]
6. **Mix a cíl 26–28 %**, **exekuce integrace**, **politika**, **korelace v portfoliu** – beze změny od v1.

**Nejsilnější protiargument proti mé tezi (base +47 %):** Revize nemusí být jen posun. Pokud turecký dodavatel dodávky neobnoví a evropské kapacity výbušnin jsou vyprodané, CSG v 2027 tržby nedožene, marže zůstane kolem 16–17 % a cena 7,77 EUR odpovídá upravenému EV/EBIT ~9× při EBIT ~1,1 mld., což je férově, ne levně. Navíc kontrolní akcionář, který místo uvolnění cash nakupuje vesmírné podíly a za čtyři týdny může prodávat. [Názor]

Opačný argument (pro býky): Backlog 18 mld. je beze změny, posunuté dodávky v 2027 přidají tržby a Q4 2026 je na dně (marže ~11 %). Při ~7,5× EV/EBIT a P/E ~9× stačí normální rok 2027 a akcie se může vrátit k 11–12 EUR. [Názor]

## Conviction, pozice, katalyzátory a monitoring (kroky 12–13)

### Krok 12 – conviction a velikost pozice

- **Conviction: nízká** (beze změny, ale s širším rozptylem: −46 % až +155 %, σ 69 %). [Názor]
- **Tomáš:** rámec **5–7 %** (v1: 6–8 %), současná **9,1 %** (`tools/portfolio.py`, close 18. 12.), tedy **převážená ~1,5×**.
    - Obrana celkem **26 %** (RHM 10,0 + CSG 9,1 + TKMS 4,1 + SMSH 2,6), nad limitem 25 %. [Výpočet]
    - **Doporučení:** ⚡ ke zvážení redukovat k ~6 %, nevystupovat celou pozicí (vážený výnos laťku splňuje). Nepřikupovat. Načasování viz Verdikt (A před lock-upem, B po guidance 2027). [Názor]
- **Michal (63 % ETF):** rámec **2–3 %**, současná **4,2 %**, převážená ~1,7×. Obrana 14 %. U konzervativního portfolia platí přísnější pravidlo: redukovat k 2–3 %. [Názor]
- Nejsem finanční poradce. Tohle je podklad pro Tomášovo rozhodnutí, ne pokyn.

### Krok 13 – katalyzátory a monitoring

| Datum | Událost | Co sledovat |
|---|---|---|
| průběžně | Obnovení dodávek tureckého dodavatele | konec force majeure, objem a termín |
| průběžně | Objednávky M/L munice, SAFE, Pobaltí, Ukrajina | velké zakázky 155 mm, EU úvěr 45 mld. (2. pol. ledna) |
| **~18. 1. 2027** [Odhad] | Konec lock-upu Strnada | placement, prodeje (AFM registr), ověřit datum v prospektu |
| leden – březen 2027 | **Guidance 2027** + dividenda | marže (laťky 18 / 20 %), tržby (7,5 / 8,0 mld.), doběhnutí posunu |
| **16. 3. 2027** | FY2026 ([Quartr](https://web.quartr.com/m/events/796107)) | Q4 marže vs. ~11 %, net debt vs. 3,7 / 3,95 / 4,2, NWC, FCF, Q4 book-to-bill, backlog M/L, dividenda |
| ~květen 2027 | Q1 2027, valná hromada | doběhnutí dodávek, marže |
| září 2027 | Splatnost půjček subdodavatelům (700 mil.) | vrácení vs. prodloužení |
| konec 2027 – 2028 | Vlastní energetiky (Walsrode, Gnaschwitz, Lavrio, EURENCO Q2 2028, Hexest 2028) | skluz = posun marže |
| ~březen 2028 | FY2027 (konec horizontu) | marže 2027 vs. 19 % base, tržby vs. 8,0 mld. |
| průběžně | Kratochvíl, Hunterbrook, NSPA/FMG, sektorová daň, M&A ve vesmíru a dronech | governance, alokace kapitálu |

**Potvrdí tezi (🟢 zpět na 🟡):** guidance 2027 marže **≥20 %** a tržby **≥8,0 mld.** · net debt k 31. 12. 2026 **≤3,7 mld.** · Q4 book-to-bill **≥1,0**, backlog M/L **≥6 mld.** · obnovení tureckých dodávek v 1Q27 · dividenda z FY2026 potvrzena · lock-up bez prodejů · ceny ER stabilní.

**Vyvrátí tezi (⚡ vystoupit / redukovat víc):** guidance 2027 marže **<18 %** nebo tržby **<7,5 mld.** · net debt **>4,2 mld.** · další force majeure nebo třetí revize · Q4 book-to-bill **<0,8** nebo backlog M/L **<5 mld.** · zrušená dividenda · placement nebo prodej Strnada · velká akvizice mimo jádro financovaná dluhem · schválená sektorová daň · nové právní kroky kolem prospektu nebo NSPA.

**KPI pro Tracker:** beze změny od v1, navíc stav tureckého dodavatele, net debt vs. 3,7 / 4,2 mld. a velikost M&A mimo jádro.

## Zdroje (krok 14)

- **v1:** [companies/CSG/deep-dive-v1.md](deep-dive-v1.md) – všechny zdroje z v1 platí dál.
- **Quartr:** [CSG (21954)](https://web.quartr.com/m/companies/21954) · [9M/Q3 2026](https://web.quartr.com/m/events/729445) · [FY2026 event 16. 3. 2027](https://web.quartr.com/m/events/796107) · [RHM CMD 27. 11.](https://web.quartr.com/m/sources/s89773892409182457341025)
- **Revize 18. 12. a reakce:** [ad-hoc-news 18. 12.](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-slashes-2026-outlook-on-turkish-quake-disruption-while-baltic-order-book-swells/70687548) · [ad-hoc-news 19. 12. (Strnad, Lotyšsko, Hexest)](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-chief-strnad-hunts-space-deals-as-quake-hit-supplier-forces-guidance-cut/70689778) · [Newstream](https://www.newstream.cz/zpravy-z-firem/dalsi-rana-pro-strnada-zemetreseni-v-turecku-muze-jeho-zbrojovku-pripravit-o-miliardy) · [Deník N](https://denikn.cz/minuta/2429489) · [expats.cz](https://www.expats.cz/czech-news/article/csg-shares-plunge-more-than-20-percent-as-czech-arms-giant-cuts-margin-outlook)
- **Sell-side (web):** [FXstreet.cz – MS](https://www.fxstreet.cz/zpravodajstvi-212028.html) · [ad-hoc-news 1. 12. – RBC, Barclays](https://www.ad-hoc-news.de/boerse/news/unternehmensnachrichten/csg-shares-hover-near-52-week-low-as-two-brokers-slash-targets-within-a-week/70572284) · [Erste](https://www.fxstreet.cz/zpravodajstvi-210789.html) · [Kepler](https://www.fxstreet.cz/zpravodajstvi-210565.html) · [Oddo](https://www.fxstreet.cz/zpravodajstvi-210465.html)
- **Index a cena:** [Patria/ČTK – STOXX 600](https://www.patria.cz/zpravodajstvi/7434824/csg-vypadne-z-indexu-stoxx-europe-600-pote-co-jeho-hodnota-vyrazne-klesla.html) · [kurzy.cz – PX](https://zpravy.kurzy.cz/886325-index-px-ceka-v-patek-historicka-zmena-vig-vyrazne-oslabi-svou-pozici-akcie-csg-ceka-dvoji/) · [patria.cz – close Amsterdam 18. 12.](https://www.patria.cz/akcie/3f6d5a12-8e96-4a87-ae1a-73c5ee339469/csg/online.html) · [fxstreet 26. 11. – JV Bochemie](https://www.fxstreet.cz/zpravodajstvi-211193.html)
- **Repo:** research/log/2026-12.md (GS 11. a 17. 12., MS 4., 8. a 13. 12., Gavekal 10. a 18. 12.) · research/themes.md (#eu-defense / #ukraine) · companies/CSG/dossier.md · state/calendar.md · `tools/portfolio.py`, `state/prices.json` (close 18. 12.)
- **Neověřeno:** jméno a podíl tureckého dodavatele · termín obnovení dodávek · přesné datum lock-upu (prospekt) · „přes 3 mld. EUR hotovosti“ (Reuters) vs. výkaz · aktuální multiples peers · RSI 14 · nákupy insiderů po revizi.

## Uložení (krok 15)

- Dossier: signál (potvrzen 🔴 + ⚡, nové laťky), historie signálu a Deník změn s odkazem na v2, teze, scénáře 40/45/15 → 4,17 / 11,46 / 19,85 EUR, Potvrdí/Vyvrátí, katalyzátory, broker views.
- `config/universe.yaml`: `last_deep_dive: 2026-12-20`. `state/state.json`: CSG z aktivní položky `refresh_queue` → plánovaný spouštěč na guidance 2027 / FY2026 (16. 3. 2027) a lock-up.
- Claude Doc `Deep dive: CSG (Czechoslovak Group) (CSG) – 20. 12. 2026`.

[Analýza uložena: companies/CSG/deep-dive-v2.md]
