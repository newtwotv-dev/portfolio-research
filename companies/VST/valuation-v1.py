"""VST deep dive v1 (26. 12. 2026) - scenare k 12/2028, reverse DCF na Adj. FCFbG, peers, latka a hranice Buy.
Spusteni: python3 companies/VST/valuation-v1.py
Vstupy (zdroje v deep-dive-v1.md):
- cena 148,74 USD (close 24. 12. 2026, state/prices.json, marketchameleon / gurufocus)
- ~339 mil. akcii k 2. 11. 2026 (Quartr Q3 slides s. 12/19); konec 2026 ~338 mil. po buybacku ~100 mil. USD [Odhad]
- cisty dluh pro forma 22,415 mld. USD pred / 21,105 po marginovych depozitech (Quartr Q3 slides s. 19)
- guidance 2027: Adj. EBITDA 7,7-8,5 mld., Adj. FCFbG 4,3-5,1 mld. (Quartr Q3 slides s. 8)
- Adj. FCFbG/akcii: 2025 10,39, 2026 ~13, 2027 ~14, 2030 potencial ~24 USD (Quartr s. 12; buyback pri 134,61)
- capex 2027: solar+baterie ~250, Helix ~500, ostatni rust ~750 mil. = ~1,5 mld. rustoveho capexu (Quartr s. 27);
  CFO na Q3 callu: po zavazcich (buyback 1 mld., dividendy, ohlasene projekty) zbyva ~2 mld. rocne k alokaci
  -> v modelu rustovy capex ~2 mld. rocne vc. uprate, Permian peakers, Helix a M&A rezervy [Odhad]
- dividendy ~300 mil. USD rocne, buyback >= 1 mld. rocne (Quartr s. 11)
- Beaver Valley PPA (Amazon, 1 872 MW): BMO ~264 mil. USD run-rate EBITDA od 2029 (Investing.com 22. 12. 2026)
Vse ostatni jsou odhady [Odhad].
"""

P0 = 148.74
SH0 = 338.0          # mil. akcii konec 2026 [Odhad]
ND_PRE = 22.415      # mld. USD, pred marginovymi depozity
ND_POST = 21.105
EBITDA27 = 8.1       # stred guidance
FCF27_MID = 4.7      # stred guidance Adj. FCFbG
DIV = 0.30           # mld. USD rocne

mcap = P0 * SH0 / 1000
ev = mcap + ND_PRE
print(f"Mcap {mcap:.1f} mld. USD | EV {ev:.1f} (pred margin. depozity) / {mcap + ND_POST:.1f} (po)")
print(f"EV/EBITDA 2027 (stred 8,1) {ev / EBITDA27:.1f}x | ND/EBITDA {ND_PRE / EBITDA27:.1f}x")
print(f"FCFbG yield 2027 na 14 USD/akcii: {14 / P0:.1%} | na stred guidance 4,7 mld.: {FCF27_MID / mcap:.1%}")
print(f"P/FCFbG 2027 {P0 / 14:.1f}x | div. vynos {DIV / mcap:.1%}")

# ---------------- Peers (forward EV/EBITDA 2027E podle Frontier Macro 14. 11. 2026) ----------------
print("\nImplikovana cena VST pri nasobcich peers (EV/EBITDA 2027E x 8,1 mld. - cisty dluh 22,4):")
for name, mult in (("NRG 7,8x", 7.8), ("TLN 8,3x", 8.3), ("BofA peer 8,6x", 8.6), ("GS 10,0x", 10.0), ("CEG 11,3x", 11.3)):
    px = (mult * EBITDA27 - ND_PRE) * 1000 / SH0
    print(f"   {name}: {px:.0f} USD ({px / P0 - 1:+.0%})")

# ---------------- Scenare (cil 12/2028 = Adj. FCFbG/akcii 2029E / FCF yield + dividendy 2027-28) ----------------
# FCFbG celkem v mld. USD 2027, 2028, 2029 (vc. premie Beaver Valley PPA v 2029); rustovy capex; buyback = zbytek
# (base: buyback ~2,4-3,7 mld. rocne, management mluvi o ~1 mld. + ~2 mld. volne alokace)
scen = {
    "bear": dict(p=0.25, fcf=[4.30, 4.30, 4.40], gcap=[1.8, 1.5, 1.2], y=0.13,
                 why="Hinojosa: moratorium siri nez nove projekty, AWS/Comanche Peak zpozden, ERCOT forwardy 2028 pod 40, "
                     "PJM politicky tlak na kapacitni ceny, AI capex brzdi; plati jen podepsane smlouvy (Meta, AWS, Amazon BV)"),
    "base": dict(p=0.50, fcf=[4.70, 5.15, 5.80], gcap=[2.0, 2.0, 1.8], y=0.095,
                 why="guidance 2027 stred, nabeh Meta/AWS/Permian peakers/Cogentrix, BV PPA +0,2 mld. od 2029, "
                     "Texas jen 'vyssi latka', forwardy beze zmeny; trh drzi dnesni FCF yield ~9,5 %"),
    "bull": dict(p=0.25, fcf=[4.90, 5.70, 6.60], gcap=[2.0, 2.2, 2.0], y=0.075,
                 why="dalsi PPA (Comanche Peak 2. cast, uprate, plyn v ERCOT), ERCOT forwardy se zotavi, PJM 2030/31 bez stropu vys, "
                     "re-rating k GS (7 % FCF yield) / blize CEG"),
}


def run(s, verbose=False):
    """Iterace: buyback za prumernou cenu mezi P0 a cilem scenare."""
    target = P0
    for _ in range(40):
        sh = SH0
        dps = 0.0
        rows = []
        px_bb = (P0 + target) / 2
        for i, y in enumerate((2027, 2028, 2029)):
            fcf = s["fcf"][i]
            bb = max(fcf - DIV - s["gcap"][i], 0.0)       # mld. USD
            sh_end = sh - bb * 1000 / px_bb
            sh_avg = (sh + sh_end) / 2
            fps = fcf * 1000 / sh_avg
            if y <= 2028:
                dps += DIV * 1000 / sh_avg
            rows.append((y, fcf, bb, sh_avg, fps))
            sh = sh_end
        fps29 = rows[-1][4]
        new_t = fps29 / s["y"] + dps
        if abs(new_t - target) < 0.01:
            break
        target = new_t
    if verbose:
        for y, fcf, bb, sha, fps in rows:
            print(f"   {y}: FCFbG {fcf:.2f} mld. | buyback {bb:.2f} mld. | akcie {sha:.0f} mil. | FCFbG/akcii {fps:.2f}")
    return target, rows, dps


res = {}
for k, s in scen.items():
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    t, rows, dps = run(s, verbose=True)
    r2 = t / P0 - 1
    res[k] = t
    print(f"   cil 12/2028: FCFbG/akcii 2029E {rows[-1][4]:.2f} / yield {s['y']:.1%} + dividendy {dps:.2f} = {t:.0f} USD"
          f" | {r2:+.0%} za 2 roky | {(1 + r2) ** 0.5 - 1:+.1%} p. a.")

w = sum(scen[k]["p"] * res[k] for k in scen)
print(f"\nVazeny cil 12/2028 {w:.0f} USD | {w / P0 - 1:+.1%} za 2 roky | {(w / P0) ** 0.5 - 1:+.1%} p. a.")
for h in (0.11, 0.125, 0.14):
    print(f"   cena pro laťku {h:.1%} p. a.: {w / (1 + h) ** 2:.0f} USD")
print(f"   hranice Buy (+50 % vazene za 2 roky): {w / 1.5:.0f} USD")
for who, wt in (("Michal 3,7 %", 0.037),):
    print(f"   dopad na portfolio ({who}): bear {wt * (res['bear'] / P0 - 1) * 100:+.2f} p. b., "
          f"base {wt * (res['base'] / P0 - 1) * 100:+.2f} p. b., bull {wt * (res['bull'] / P0 - 1) * 100:+.2f} p. b.")

# srovnani s managementem: 2030 potencial 24 USD/akcii (buyback pri 134,61)
print("\nKontrola proti managementu: interpolace 14 (2027) -> 24 (2030) dava 2029 ~"
      f"{14 * (24 / 14) ** (2 / 3):.1f} USD/akcii; base vyse ~{run(scen['base'])[1][-1][4]:.1f}")

print("\nCitlivost vazeneho cile na FCF yieldy (bear/base/bull +-1 p. b.):")
for d in (-0.01, 0.0, 0.01, 0.02):
    tot = 0.0
    for k, s in scen.items():
        s2 = dict(s, y=s["y"] + d)
        tot += s["p"] * run(s2)[0]
    print(f"   yieldy {scen['bear']['y'] + d:.1%}/{scen['base']['y'] + d:.1%}/{scen['bull']['y'] + d:.1%}: "
          f"vazeny {tot:.0f} USD, {(tot / P0) ** 0.5 - 1:+.1%} p. a.")

print("\nCitlivost na pravdepodobnosti:")
for pb, pm, pu in ((0.35, 0.45, 0.20), (0.30, 0.50, 0.20), (0.25, 0.50, 0.25), (0.20, 0.50, 0.30)):
    tot = pb * res["bear"] + pm * res["base"] + pu * res["bull"]
    print(f"   {pb:.0%}/{pm:.0%}/{pu:.0%}: {tot:.0f} USD, {(tot / P0) ** 0.5 - 1:+.1%} p. a.")

# ---------------- Reverse DCF na Adj. FCFbG/akcii ----------------
# FCFbG/akcii 2027 = 14 USD; rust g v letech 2028-2032, pak terminal 2,5 %; diskont = naklad vlastniho kapitalu.
# Zjednoduseni: FCFbG je PRED rustovym capexem, takze rust z nej nese i rustovy capex (konzervativni pro byky).
def value(g, r, f0=14.0, g_term=0.025, n=5):
    pv, f = 0.0, f0
    for t in range(1, n + 2):          # 2027 .. 2032 (2027 = rok 1 od dnesni ceny ~ konec 2026)
        if t > 1:
            f *= 1 + g
        pv += f / (1 + r) ** t
    tv = f * (1 + g_term) / (r - g_term)
    return pv + tv / (1 + r) ** (n + 1)


def solve(fn, lo, hi, target=P0):
    for _ in range(100):
        mid = (lo + hi) / 2
        if fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return mid


print("\nReverse DCF (FCFbG/akcii 2027 = 14 USD, terminal 2,5 %):")
for r in (0.10, 0.11, 0.12, 0.13):
    g = solve(lambda x: value(x, r), -0.30, 0.40)
    print(f"   naklad kapitalu {r:.0%}: cena 148,74 implikuje rust FCFbG/akcii {g:+.1%} rocne 2028-2032")
print("   management: 14 -> 24 USD 2027-2030 = {:+.1%} rocne".format((24 / 14) ** (1 / 3) - 1))
for r in (0.11, 0.12):
    v_mgmt = value((24 / 14) ** (1 / 3) - 1, r, n=3)
    print(f"   hodnota pri managementove ceste (19,7 % do 2030, pak 2,5 %) a {r:.0%}: {v_mgmt:.0f} USD")
for r in (0.11, 0.12):
    v_half = value(0.09, r)
    print(f"   hodnota pri polovicnim rustu (9 % 2028-32, pak 2,5 %) a {r:.0%}: {v_half:.0f} USD")

# ---------------- Kontrolni DCF na FCF PO rustovem capexu (base) ----------------
# FCFbG base 2027-29 (4,70 / 5,15 / 5,80), 2030 6,2 (nabeh AWS, uprate od 2031 mimo), 2031-32 +3 %, pak 2,5 %.
# Rustovy capex 2,0 / 2,0 / 1,8 / 1,5 / 1,0 / 0,8, terminal 0,7 mld. Buyback povazuji za hodnotove neutralni
# (pocet akcii drzim na ~331 mil.), takze jde o hodnotu firmy na akcii dnes. [Odhad]
fcfbg = [4.70, 5.15, 5.80, 6.20, 6.39, 6.58]
gcap = [2.0, 2.0, 1.8, 1.5, 1.0, 0.8]
SH_DCF = 331.0
print("\nKontrolni DCF (FCF po rustovem capexu, base, akcie 331 mil.):")
for r in (0.10, 0.11, 0.12, 0.13):
    pv = sum((f - g) / (1 + r) ** (t + 1) for t, (f, g) in enumerate(zip(fcfbg, gcap)))
    term = (fcfbg[-1] * 1.025 - 0.7) / (r - 0.025)
    pv += term / (1 + r) ** len(fcfbg)
    print(f"   naklad kapitalu {r:.0%}: {pv * 1000 / SH_DCF:.0f} USD/akcii ({pv * 1000 / SH_DCF / P0 - 1:+.0%})")

# ---------------- Pomocne vypocty pro kroky 3, 4, 5 ----------------
pjm_26 = 4047 + 2048 + 2091 + 990 + 212 + 2233 + 1262      # MW 2026/27 (Quartr s. 21)
print(f"\nPJM kapacita: 2026/27 {pjm_26} MW x 329,17 = {pjm_26 * 329.17 * 365 / 1e9:.2f} mld. USD/rok;"
      f" 2029/30 12 529 MW x 337,83 = {12529 * 337.83 * 365 / 1e9:.2f} mld. USD/rok")
for y, e, f in ((2023, 4093, 2444), (2024, 5643, 2875), (2025, 5912, 3592), ("2026E", 7300, 4500), ("2027E", 8100, 4700)):
    print(f"   konverze FCFbG/EBITDA {y}: {f / e:.0%}")
print(f"Cogentrix: EBITDA 2027 ~{4.0 / 6.8:.2f} mld.; kdyby se k 4,0 mld. pricetl prevzaty dluh 1,7 mld.: {(4.0 + 1.7) / (4.0 / 6.8):.1f}x")
print(f"Likvidita: 20denni prumer 4,737 mil. ks x {P0} = {4.737 * P0 / 1000:.2f} mld. USD/den = {4.737e6 / (SH0 * 1e6):.2%} akcii denne")
print(f"Michal: P&L {P0 / 127.50 - 1:+.1%} v USD; od 52W low 110,89 {P0 / 110.89 - 1:+.0%}, od high 182,56 {P0 / 182.56 - 1:+.0%}")
print(f"Lock-up Q-Generation 5 mil. akcii = {5 / SH0:.1%} akcii, {5e6 / 4.737e6:.1f} dne prumerneho objemu")
print(f"Konsenzus PT 192,75-198 vs cena: {192.75 / P0 - 1:+.0%} az {198 / P0 - 1:+.0%}")
