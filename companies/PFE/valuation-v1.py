"""PFE deep dive v1 (26. 12. 2026) - nasobky, scenare k 12/2028 vc. dividend, FCF DCF, reverse DCF,
latka a hranice Buy, citlivosti, RSI (priblizne).
Spusteni: python3 companies/PFE/valuation-v1.py
Vstupy (zdroje v deep-dive-v1.md):
- cena 26,71 USD (close 24. 12. 2026, state/prices.json, GuruFocus 24. 12.)
- akcie ~5,70 mld. (StockAnalysis; Quartr FY25 zredenene 5,713 mld.)
- dluh 30. 9. 2026: kratkodoby 2,674 + splatna cast LTD 2,604 + LTD 59,997 = 65,3 mld. USD;
  hotovost a kratkodobe investice 14,272 mld. (Quartr Q3 2026 balance sheet)
- hruba paka 2,6x (Quartr Q3 call) -> implikovana upr. EBITDA ~25 mld. USD
- guidance 2026: upr. EPS 2,95-3,05 USD; guidance 2027: upr. EPS 2,70-2,90, trzby 58-61 mld. (Quartr 15. 12.)
- odhady 2028: BofA 2,19 USD (konsenzus pred callem 2,43), HSBC 2,66 (pred guidance), klienti HSBC ~2,25
- FCF: 2025 CFO 11,704 - capex 2,629 = 9,1 mld.; 9M 2026 CFO 8,825 - capex 1,542 = 7,3 mld. (Quartr)
- dividenda 1,72 USD/rok (0,43 Q1 2027 potvrzeno), vyplaceno 9M 2026 7,3 mld. USD (Quartr Q3 call)
- peers fwd P/E: BMY ~10x, MRK ~15x, ABBV ~18x, AZN ~20x (2027), JNJ ~23x (247wallst 11. a 21. 12., MarketScreener 18. 12.)
Vse ostatni jsou odhady [Odhad].
"""

P0 = 26.71
SH = 5.70            # mld. akcii
DEBT = 2.674 + 2.604 + 59.997
CASH = 14.272
ND = DEBT - CASH
EBITDA = DEBT / 2.6  # implikovane z hrube paky 2,6x
DPS = 1.72
USDCZK = 22.915

mcap = P0 * SH
ev = mcap + ND
print(f"Mcap {mcap:.1f} mld. USD | hruby dluh {DEBT:.1f} | cisty dluh {ND:.1f} | EV {ev:.1f}")
print(f"Upr. EBITDA (z paky 2,6x) ~{EBITDA:.1f} mld. -> cisty dluh/EBITDA {ND/EBITDA:.1f}x | EV/EBITDA {ev/EBITDA:.1f}x")
for lab, eps in (("2026 guidance stred", 3.00), ("2027 guidance stred", 2.80), ("2027 spodek", 2.70),
                 ("2028 BofA", 2.19), ("2028 konsenzus pred callem", 2.43), ("2028 HSBC (pred guidance)", 2.66)):
    print(f"   P/E {lab}: EPS {eps:.2f} -> {P0/eps:.1f}x | payout dividendy {DPS/eps:.0%}")
print(f"Dividendovy vynos {DPS/P0:.1%} | dividenda celkem ~{DPS*SH:.1f} mld. USD/rok")
fcf25 = 11.704 - 2.629
fcf9m = 8.825 - 1.542
print(f"FCF 2025 {fcf25:.1f} mld. (krytí dividend {fcf25/(DPS*SH):.2f}x) | FCF 9M 2026 {fcf9m:.1f} mld. vs. dividendy 9M 7,3 mld. ({fcf9m/7.3:.2f}x)")
print(f"FCF vynos na mcap: 2025 {fcf25/mcap:.1%}, 9M 2026 anualizovane {fcf9m/0.75/mcap:.1%}")

# ---------------- Scenare: horizont 2 roky, cil k 12/2028 = P/E x upr. EPS 2029E + dividendy 2027-28 -------------
scen = {
    "bear": dict(p=0.25, eps=[2.70, 2.10, 2.00], pe=8.5, dps=[1.72, 1.72],
                 why="LOE hloubeji (Eliquis US + Vyndaqel), MEVPRO/VESPER/SOLIS zklamou, MFN/Medicare v zakone 2027; "
                     "dno se posouva za 2028, trh ceka skrt dividendy -> nasobek jako BMY a nize"),
    "base": dict(p=0.55, eps=[2.80, 2.30, 2.45], pe=11.5, dps=[1.72, 1.72],
                 why="guidance 2027 splnena, dno 2028 ~2,30 (mezi BofA 2,19 a konsenzem 2,43), 2029 navrat k rustu, "
                     "pipeline smiseny (1-2 uspechy), dividenda drzena; nasobek k 11-12x (BofA 12,5x trough)"),
    "bull": dict(p=0.20, eps=[2.90, 2.50, 2.85], pe=13.0, dps=[1.72, 1.76],
                 why="pozitivni MEVPRO-1, SOLIS-1/VESPER-4/5 konkurenceschopne, berobenatide schvalen 2028, "
                     "Elrexfio/Padcev/Nurtec nad plan; trh uveri vysokemu jednocifernemu CAGR -> 13x (klienti HSBC 13-14x trough)"),
}

res = {}
for k, s in scen.items():
    px = s["pe"] * s["eps"][2]
    tot = px + sum(s["dps"])
    r2 = tot / P0 - 1
    res[k] = tot
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    print(f"   EPS 2027/28/29: {s['eps'][0]:.2f} / {s['eps'][1]:.2f} / {s['eps'][2]:.2f} | div. vynos z EPS 2028 payout {s['dps'][1]/s['eps'][1]:.0%}")
    print(f"   cil 12/2028: {s['pe']}x {s['eps'][2]:.2f} = {px:.2f} + dividendy {sum(s['dps']):.2f} = {tot:.2f} USD | "
          f"{r2:+.0%} za 2 roky | {(1+r2)**0.5-1:+.1%} p. a. | cena bez dividend {px/P0-1:+.0%}")

w = sum(scen[k]["p"] * res[k] for k in scen)
wr = w / P0 - 1
print(f"\nVazeny cil vc. dividend {w:.2f} USD | {wr:+.1%} za 2 roky | {(1+wr)**0.5-1:+.1%} p. a.")
for h in (0.09, 0.10, 0.11):
    print(f"   cena pro {h:.0%} p. a.: {w/(1+h)**2:.2f} USD")
print(f"   hranice Buy (+50 % vazene za 2 roky): {w/1.5:.2f} USD | +100 %: {w/2:.2f} USD")
print(f"   Buy (+50 %) jen v bull: {res['bull']/P0-1:+.0%}")
wt = 0.008
print(f"   dopad na portfolio Tomase pri vaze 0,8 %: bear {wt*(res['bear']/P0-1)*100:+.2f} p. b., "
      f"base {wt*(res['base']/P0-1)*100:+.2f} p. b., bull {wt*(res['bull']/P0-1)*100:+.2f} p. b.")

print("\nCitlivost vazeneho vynosu p. a. na nasobky:")
for d in (-1.5, -1.0, 0.0, 1.0, 1.5):
    tot = sum(s["p"] * ((s["pe"] + d) * s["eps"][2] + sum(s["dps"])) for s in scen.values())
    print(f"   nasobky {d:+.1f}x: vazeny {tot:.2f} USD, {(tot/P0)**0.5-1:+.1%} p. a.")
print("Citlivost na pravdepodobnosti (bear/base/bull):")
for pb, pm, pu in ((0.35, 0.50, 0.15), (0.25, 0.55, 0.20), (0.20, 0.50, 0.30), (0.15, 0.50, 0.35)):
    tot = pb * res["bear"] + pm * res["base"] + pu * res["bull"]
    print(f"   {pb:.0%}/{pm:.0%}/{pu:.0%}: {tot:.2f} USD, {(tot/P0)**0.5-1:+.1%} p. a.")
print("Bear se skrtem dividendy o 1/3 od 2028 (1,72 + 1,15):")
alt = scen["bear"]["pe"] * scen["bear"]["eps"][2] + 1.72 + 1.15
tot = 0.25 * alt + 0.55 * res["base"] + 0.20 * res["bull"]
print(f"   bear {alt:.2f} USD ({alt/P0-1:+.0%}), vazeny {tot:.2f} USD, {(tot/P0)**0.5-1:+.1%} p. a.")

# ---------------- FCF DCF (equity, FCFE) a reverse DCF ----------------
# FCFE 2026E ~10 mld. (9M 7,3 + Q4 ~2,7). Konverze upr. zisku na FCF ~55-60 % (restrukturalizace, IPR&D, dane, BD).
def dcf(fcfe_path, g_mid, ke=0.09, g_term=0.01, years_mid=5, verbose=False):
    """Explicitne 2027-2029 (fcfe_path), pak years_mid let rust g_mid, pak Gordon s g_term."""
    pv, f, t = 0.0, 0.0, 0
    for f in fcfe_path:
        t += 1
        pv += f / (1 + ke) ** t
        if verbose:
            print(f"   {2026+t}: FCFE {f:.1f}")
    for _ in range(years_mid):
        t += 1
        f *= 1 + g_mid
        pv += f / (1 + ke) ** t
    tv = f * (1 + g_term) / (ke - g_term)
    pv += tv / (1 + ke) ** t
    return pv / SH

base_path = [9.5, 8.5, 9.5]   # 2027 nizsi EPS, 2028 dno, 2029 navrat [Odhad]
print("\nDCF (FCFE, Ke 9 %, 2030-34 rust 4 % rocne, pak 1 %):")
v = dcf(base_path, 0.04, verbose=True)
print(f"   hodnota {v:.2f} USD ({v/P0-1:+.0%})")
for ke in (0.08, 0.09, 0.10, 0.11):
    print(f"   Ke {ke:.0%}: {dcf(base_path, 0.04, ke=ke):.2f} USD")

def solve(fn, lo, hi):
    for _ in range(100):
        mid = (lo + hi) / 2
        if fn(mid) < P0:
            lo = mid
        else:
            hi = mid
    return mid

for ke in (0.08, 0.09, 0.10, 0.11):
    g = solve(lambda x: dcf(base_path, x, ke=ke), -0.20, 0.30)
    print(f"Reverse DCF (Ke {ke:.0%}): cena 26,71 = rust FCFE {g:+.1%} rocne 2030-34 po dnu 2028, pak 1 %")
# jaka trvala uroven FCFE od 2027 (bez rustu, g = 0) odpovida cene
for ke in (0.09, 0.10):
    lvl = solve(lambda x: dcf([x, x, x], 0.0, ke=ke, g_term=0.0), 1.0, 30.0)
    print(f"Reverse DCF (Ke {ke:.0%}, nulovy rust navzdy): trh potrebuje trvale FCFE ~{lvl:.1f} mld. USD/rok "
          f"(dividenda {DPS*SH:.1f})")

# FCF 2025-26 zatizil cash za BD upfronty (3SBio 1,35 mld. v 2025, Innovent 0,65 mld. v 2026) a restrukturalizace.
# Varianta s "normalizovanym" FCFE o ~2 mld. vyssim [Odhad]:
norm_path = [11.5, 10.5, 11.5]
print("\nDCF s normalizovanym FCFE (11,5 / 10,5 / 11,5 mld.):")
for ke in (0.08, 0.09, 0.10):
    print(f"   Ke {ke:.0%}, rust 4 % 2030-34: {dcf(norm_path, 0.04, ke=ke):.2f} USD")
    g = solve(lambda x: dcf(norm_path, x, ke=ke), -0.20, 0.30)
    print(f"   reverse (Ke {ke:.0%}): potrebny rust FCFE 2030-34 {g:+.1%} rocne")
print(f"Konverze: FCFE 2027E 9,5 mld. / upr. cisty zisk 2027E ~{2.80*SH:.1f} mld. = {9.5/(2.80*SH):.0%}")

# ---------------- RSI 14 (priblizne) ----------------
# closes 13. 11. - 18. 12. (StockAnalysis), 23. 12. 26,45 a 24. 12. 26,71 (dossier); 21.-22. 12. chybi -> priblizne
closes = [28.89, 28.86, 28.47, 28.06, 27.54, 27.40, 27.40, 28.46, 28.46, 28.52, 28.59, 28.27, 28.61, 28.32,
          28.86, 28.92, 28.73, 28.37, 28.05, 27.82, 27.96, 26.59, 25.50, 26.01, 25.79, 26.45, 26.71]
ch = [b - a for a, b in zip(closes, closes[1:])]
gain = sum(max(c, 0) for c in ch[:14]) / 14
loss = sum(max(-c, 0) for c in ch[:14]) / 14
for c in ch[14:]:
    gain = (gain * 13 + max(c, 0)) / 14
    loss = (loss * 13 + max(-c, 0)) / 14
print(f"\nRSI 14 (Wilder, priblizne, chybi 21.-22. 12.): {100 - 100/(1+gain/loss):.0f}")
print(f"Pozice Tomas: 1,867551 ks x {P0} USD x {USDCZK} = {1.867551*P0*USDCZK:,.0f} CZK; P&L v USD {P0/39.86-1:+.1%}")
