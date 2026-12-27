"""INTR deep dive v1 (27. 12. 2026) - snapshot, reverse Gordon / residual income, P/E x ROE, P/TBV,
scenare k 12/2028 (book value roll-forward x exit P/B, prepocet na USD), vazeny vynos, latka a hranice Buy,
srovnani s NU a dopad na Tomasovo portfolio.
Spusteni: python3 companies/INTR/valuation-v1.py   (bez sitovych volani)

Vstupy (zdroje v deep-dive-v1.md):
- cena 4,07 USD (close 24. 12. 2026, state/prices.json)
- 441,32 mil. akcii (Quartr get_financials, FY2025 totalSharesOutstanding; 20-F: 325,77 mil. A + 115,72 mil. B)
- USD/BRL 5,6476 (close 23. 12. 2026, Canal Rural); CDI 13,65 %, Selic 13,75 % (Copom 9. 12. 2026)
- 3Q26 (Quartr earnings release): vlastni kapital pripadajici akcionarum 11,045 mld. BRL, nehmotna aktiva 2,177 mld.,
  cisty zisk 3Q26 425 mil. (9M26 395+421+425 = 1 241 mil.), ROE 15,8 %, pozice 58,1 mld., CET1 12,2 %,
  prebytecny kapital v holdingu 2,1-2,6 mld. BRL
- dividenda 0,1131 USD/akcii (ex 20. 2. 2026) ~ payout ~20 % zisku 2025 [Odhad]
- plan "Rule of 50" (Investor Day 11. 5. 2026): rust cistych vynosu + ROE >= ~50 % rocne do 2029, ROE 2029 ~28 % (26-30 %),
  v blizkem horizontu +2-3 p. b. ROE z 15,5 % (1Q26)
- Genial (13. 11. 2026): Buy, cil 36 BRL za BDR, ROE 2027E 18,1 %, ke 17,35 %, g 11 % (justified P/BV)
- NU (deep-dive-v2 / prices 24. 12.): cena 13,41 USD, ROE 32 %, P/B ~4,3x, fwd P/E ~10,7x (na 12,62 USD)
Vse ostatni jsou odhady [Odhad].
"""

P0 = 4.07            # USD
SH0 = 441.32         # mil. akcii
FX0 = 5.6476         # BRL za USD
EQ_3Q = 11.045       # mld. BRL, equity attributable 30. 9. 2026
INTANG = 2.177       # mld. BRL
NI_9M = 1.241        # mld. BRL
NI_4Q_E = 0.440      # mld. BRL, 4Q26E (sezonne vyssi naklady, Desenrola, inflace) [Odhad]
DIV_USD = 0.1131     # USD/akcii posledni rocni dividenda
DIL = 0.005          # rocni redeni (RSU) [Odhad]

mcap_usd = P0 * SH0 / 1000
mcap_brl = mcap_usd * FX0
bvps_brl = EQ_3Q * 1000 / SH0
tbvps_brl = (EQ_3Q - INTANG) * 1000 / SH0
ni26 = NI_9M + NI_4Q_E
eq26 = EQ_3Q + NI_4Q_E               # konec 2026 (dividenda se plati v 1Q) [Odhad]
print("=== Snapshot ===")
print(f"Mcap {mcap_usd:.2f} mld. USD = {mcap_brl:.2f} mld. BRL | BVPS {bvps_brl:.2f} BRL = {bvps_brl / FX0:.2f} USD | "
      f"TBVPS {tbvps_brl:.2f} BRL = {tbvps_brl / FX0:.2f} USD")
print(f"P/B {mcap_brl / EQ_3Q:.2f}x | P/TBV {mcap_brl / (EQ_3Q - INTANG):.2f}x | "
      f"P/E 2026E {mcap_brl / ni26:.1f}x (zisk 2026E {ni26:.2f} mld. BRL = 9M + 4Q {NI_4Q_E})")
print(f"Div. vynos {DIV_USD / P0:.1%} | P/B / ROE = {mcap_brl / EQ_3Q / 0.158:.2f} (NU: {4.26 / 0.32:.2f})")
print(f"Rule of 50 3Q26: rust cistych vynosu 25,7 % + ROE 15,8 % = {25.7 + 15.8:.1f} % (2Q26: 31,7 + 16,3 = 48,0 %)")

# ---------------- Reverse Gordon: jake trvale ROE implikuje dnesni P/B ----------------
pb0 = mcap_brl / EQ_3Q
print("\n=== Reverse Gordon (P/B = (ROE - g) / (ke - g)), ke a g v BRL ===")
for ke in (0.15, 0.16, 0.1735, 0.19, 0.20):
    for g in (0.08, 0.11):
        roe_impl = g + pb0 * (ke - g)
        print(f"   ke {ke:.2%}, g {g:.0%}: implikovane trvale ROE {roe_impl:.1%}")
print("   (management: ROE 2029 ~28 %; Genial: udrzitelne 18 %)")
for roe in (0.16, 0.18, 0.20, 0.22, 0.25, 0.28):
    jpb = (roe - 0.11) / (0.1735 - 0.11)
    print(f"   justified P/B pri ROE {roe:.0%} (ke 17,35 %, g 11 %): {jpb:.2f}x -> {jpb * bvps_brl / FX0:.2f} USD dnes")

# ---------------- Reverse residual income (10 let fade, pak terminal) ----------------
def ri_value(roe_start, roe_t, ke, g_bv_start=0.17, g_bv_end=0.08, years=10, g_term=0.06, bv0=None):
    """Hodnota na akcii v BRL: BV0 + PV(residual income). ROE linearne z roe_start na roe_t, rust knihy linearne."""
    bv = bv0 if bv0 is not None else eq26 * 1000 / SH0
    val = bv
    for t in range(1, years + 1):
        roe = roe_start + (roe_t - roe_start) * t / years
        g = g_bv_start + (g_bv_end - g_bv_start) * t / years
        ri = (roe - ke) * bv
        val += ri / (1 + ke) ** t
        bv *= 1 + g
    ri_t = (roe_t - ke) * bv
    val += ri_t / (ke - g_term) / (1 + ke) ** years
    return val


def implied_roe_t(ke, price_brl):
    lo, hi = 0.0, 0.6
    for _ in range(60):
        mid = (lo + hi) / 2
        if ri_value(0.16, mid, ke) > price_brl:
            hi = mid
        else:
            lo = mid
    return mid


print("\n=== Reverse residual income (ROE ze 16 % linearne na ROE_T za 10 let, kniha +17 % -> +8 %, terminal 6 %) ===")
price_brl = P0 * FX0
for ke in (0.16, 0.1735, 0.19, 0.21):
    print(f"   ke {ke:.2%}: dnesni cena implikuje ROE_T {implied_roe_t(ke, price_brl):.1%}")
for roe_t in (0.16, 0.20, 0.24, 0.28):
    v = ri_value(0.16, roe_t, 0.1735)
    print(f"   ROE_T {roe_t:.0%} pri ke 17,35 %: {v:.1f} BRL = {v / FX0:.2f} USD ({v / FX0 / P0 - 1:+.0%})")

# ---------------- Scenare k 12/2028 ----------------
# ROE na prumerny vlastni kapital 2027, 2028 a forward 2029; payout z predchoziho roku; exit P/B na BV konec 2028;
# USD/BRL konec 2028. Dividendy prepocitane pri prumeru FX0 a FX scenare.
scen = {
    "bear": dict(p=0.30, roe=[0.135, 0.125, 0.125], payout=0.15, pb=0.55, fx=6.40,
                 why="Selic 13,75 % cely 2027 a fiskalni stres, BRL 6,4, cost of risk > 7 % (privatni payroll, karty), "
                     "ROE zaseknute ~12-13 %, Rule of 50 opusten; ocenen jako drobna brazilska banka 0,55x book (dno 2022)"),
    "base": dict(p=0.50, roe=[0.170, 0.185, 0.200], payout=0.20, pb=1.10, fx=5.80,
                 why="uvery +20-25 %, cost of risk ~6 %, efficiency k ~38 %, Selic dolu az 2H27 (12,75 % konec 2027); "
                     "ROE 2029 20 % = vyrazne pod planem 28 %; exit 1,1x book (~5x fwd P/E), BRL mirne slabsi"),
    "bull": dict(p=0.20, roe=[0.185, 0.215, 0.245], payout=0.25, pb=1.60, fx=5.25,
                 why="Rule of 50 zhruba plnen (ROE 2029 ~25 %, spodek pasma 26-30 % nedosazen), Selic 12-12,5 % 2027, "
                     "BRL 5,25 (GS/SG/MS), re-rating k 1,6x book (~6x fwd P/E; v 1H26 u maxima ~2x book, odhad)"),
}

T_YEARS = 2.0


def run(s, verbose=False):
    eq = eq26
    sh = SH0
    ni_prev = ni26
    div_ps_usd = 0.0
    rows = []
    for i, yr in enumerate((2027, 2028)):
        div = s["payout"] * ni_prev            # vyplaceno v 1Q z loňského zisku
        # ROE na prumerny kapital: ni = roe * (eq + eq_end)/2, eq_end = eq + ni - div
        roe = s["roe"][i]
        ni = roe * (2 * eq - div) / (2 - roe)
        eq_end = eq + ni - div
        sh_end = sh * (1 + DIL)
        fx_mid = FX0 + (s["fx"] - FX0) * (i + 0.5) / 2
        div_ps_usd += div * 1000 / sh / fx_mid
        rows.append((yr, roe, ni, div, eq_end, ni * 1000 / ((sh + sh_end) / 2)))
        eq, sh, ni_prev = eq_end, sh_end, ni
    bvps_end = eq * 1000 / sh
    roe29 = s["roe"][2]
    ni29 = roe29 * eq * 1.08                  # hruby odhad prumerneho kapitalu 2029
    target_brl = s["pb"] * bvps_end
    target_usd = target_brl / s["fx"]
    fwd_pe = s["pb"] * eq / ni29
    if verbose:
        for yr, roe, ni, div, eqe, eps in rows:
            print(f"   {yr}: ROE {roe:.1%} | zisk {ni:.2f} mld. BRL | dividenda {div:.2f} | kapital konec {eqe:.2f} | EPS {eps:.2f} BRL")
        print(f"   BVPS 12/2028 {bvps_end:.2f} BRL x P/B {s['pb']:.2f} = {target_brl:.1f} BRL / USD/BRL {s['fx']:.2f} = "
              f"{target_usd:.2f} USD + dividendy {div_ps_usd:.2f} USD | implik. fwd P/E 2029 {fwd_pe:.1f}x")
    return target_usd + div_ps_usd, rows, bvps_end


res = {}
print("\n=== Scenare (cil 12/2028) ===")
for k, s in scen.items():
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    t, rows, bv = run(s, verbose=True)
    res[k] = t
    r = t / P0 - 1
    print(f"   CIL {t:.2f} USD | {r:+.0%} za 2 roky | {(1 + r) ** (1 / T_YEARS) - 1:+.1%} p. a.")

w = sum(scen[k]["p"] * res[k] for k in scen)
wr = w / P0 - 1
print(f"\nVazeny cil 12/2028 {w:.2f} USD | {wr:+.1%} za 2 roky | {(1 + wr) ** (1 / T_YEARS) - 1:+.1%} p. a.")
for h in (0.16, 0.18, 0.20):
    print(f"   cena pro latku {h:.0%} p. a.: {w / (1 + h) ** T_YEARS:.2f} USD")
print(f"   hranice Buy (+50 % vazene za 2 roky): {w / 1.5:.2f} USD")

print("\nCitlivost na pravdepodobnosti:")
for pb_, pm, pu in ((0.40, 0.45, 0.15), (0.35, 0.50, 0.15), (0.30, 0.50, 0.20), (0.25, 0.50, 0.25)):
    tot = pb_ * res["bear"] + pm * res["base"] + pu * res["bull"]
    print(f"   {pb_:.0%}/{pm:.0%}/{pu:.0%}: {tot:.2f} USD, {(tot / P0) ** (1 / T_YEARS) - 1:+.1%} p. a.")

print("\nCitlivost: exit P/B -0,2x ve vsech scenarich / USD/BRL +0,5 ve vsech scenarich / ROE -2 p. b.:")
for label, mod in (("P/B -0,2x", dict(pb=-0.2)), ("BRL +0,5 slabsi", dict(fx=0.5)), ("ROE -2 p. b.", dict(roe=-0.02)),
                   ("vse najednou", dict(pb=-0.2, fx=0.5, roe=-0.02))):
    tot = 0.0
    for k, s in scen.items():
        s2 = dict(s)
        if "pb" in mod:
            s2["pb"] = max(s["pb"] + mod["pb"], 0.3)
        if "fx" in mod:
            s2["fx"] = s["fx"] + mod["fx"]
        if "roe" in mod:
            s2["roe"] = [x + mod["roe"] for x in s["roe"]]
        tot += s["p"] * run(s2)[0]
    print(f"   {label}: vazeny {tot:.2f} USD, {(tot / P0) ** (1 / T_YEARS) - 1:+.1%} p. a.")

print("\nStatic check: base zisk 2027E vs. konsenzus (fwd P/E 4,9x pri 4,00 USD, iocharts 18. 12.):")
cons_ni27 = 4.00 * SH0 / 1000 * FX0 / 4.9
print(f"   konsenzus implikuje zisk ~{cons_ni27:.2f} mld. BRL; base 2027 {run(scen['base'])[1][0][2]:.2f} mld. BRL")

# ---------------- Srovnani s NU ----------------
print("\n=== Srovnani s NU (ceny 24. 12.) ===")
print(f"   INTR: P/B {pb0:.2f}x, ROE 15,8 %, P/E 2026E {mcap_brl / ni26:.1f}x | NU: P/B ~4,3x, ROE 32 %, fwd P/E 2027 ~11x")
print(f"   Kolik USD trzni hodnoty na 1 p. b. ROE na 1 USD knihy: INTR {pb0 / 15.8:.3f}, NU {4.26 / 32:.3f}")

# ---------------- Dopad na Tomasovo portfolio ----------------
print("\n=== Dopad na Tomasovo portfolio (vaha z tools/portfolio.py 24. 12.) ===")
for wt in (0.004, 0.010, 0.015):
    print(f"   vaha {wt:.1%}: bear {wt * (res['bear'] / P0 - 1) * 100:+.2f} p. b., base {wt * (res['base'] / P0 - 1) * 100:+.2f} p. b., "
          f"bull {wt * (res['bull'] / P0 - 1) * 100:+.2f} p. b.")
print("   Brazilsky blok (NU 6,1 % + INTR) pri INTR 1,5 %: 7,6 % portfolia")
