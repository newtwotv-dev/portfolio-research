"""VTS deep dive v1 (14. 12. 2026) - cash flow model, dividendove kryti, scenare.
Spusteni: python3 companies/VTS/valuation-v1.py
Vstupy: Q3 2026 release (SEC 8-K 2. 11. 2026), 10-K FY2025 (PV-10), cena 12,70 USD (close 11. 12. 2026, IR web).
"""
P0 = 12.70
SH = 42.80              # mil. akcii (30. 9. 2026)
ND0 = 190.0             # cisty dluh ~konec 2026 (Q3 189,85; Q4 FCF ~ dividenda Q4 -> zhruba beze zmeny)
DIV = 1.75
BOED = 17000            # produkce 2027-28 (guidance 2027 "flat to modestly higher")
OIL_SH = 0.60
DIFF = 5.0              # WTI - realizace ropy (Q3: 82,56 realizace)
NONOIL_PER_BOE = 10.0   # trzby z plynu a NGL na Boe ne-ropne produkce (dopocet z Q3)
LOE = 11.5              # USD/Boe (Q3 12,42, management ceka navrat nize)
PTAX = 0.09             # produkcni dane jako % trzeb (Q3 4,84 USD/Boe = ~9 %)
GA = 3.0                # USD/Boe
INT_RATE = 0.07
CAPEX = 85.0            # D&C capex/rok (2026 guidance 80-90, 2027 "podobny")
CASH_TAX = 0.0

HEDGE = {  # rok: (swap objem mil. bbl, swap cena, collar objem, floor, cap)
    2027: (1.767748, 68.42, 0.345, 56.30, 66.15),
    2028: (1.739034, 71.63, 0.0, 0, 0),
}

mcap = P0 * SH
ev = mcap + ND0
print(f"mcap {mcap:.0f} mil. USD | EV {ev:.0f} | EV/upr. EBITDA TTM {ev/149.6:.1f}x | div. vynos {DIV/P0:.1%} | dividenda/rok {DIV*SH:.1f} mil.")
oil_bbl = BOED * OIL_SH * 365 / 1e6
boe = BOED * 365 / 1e6
for y, h in HEDGE.items():
    print(f"   zajisteni ropy {y}: {(h[0]+h[2])/oil_bbl:.0%} z ~{oil_bbl:.2f} mil. bbl")
print(f"PV-10 k 31. 12. 2025 (WTI 66,01): 472,7 mil. USD vs. EV {ev:.0f} -> trh plati {ev/472.7:.2f}x PV-10 (bez akvizic 2026 a bez hedge)")


def year(wti, y, nd, divps):
    oil_rev = oil_bbl * (wti - DIFF)
    other = boe * (1 - OIL_SH) * NONOIL_PER_BOE
    rev = oil_rev + other
    sw_v, sw_p, c_v, fl, cap = HEDGE.get(y, (0, 0, 0, 0, 0))
    hedge = sw_v * (sw_p - wti) + c_v * (max(fl - wti, 0) - max(wti - cap, 0))
    ebitda = rev - boe * LOE - rev * PTAX - boe * GA + hedge
    fcf = ebitda - nd * INT_RATE - CAPEX - CASH_TAX
    div = divps * SH
    return rev, hedge, ebitda, fcf, div

scen = {
    "bear": dict(wti=[60, 58, 58], divps=[1.75, 1.00], mult=3.5, p=0.30, why="normalizace ropy (Gavekal: OPEC se rozpada, MS UW), WTI ~58-60, dividenda snizena na 1,00 od 2028"),
    "base": dict(wti=[76, 70, 70], divps=[1.75, 1.75], mult=4.5, p=0.50, why="GS: WTI prumer 2027 ~78, konec 2027 70 -> 2027 76, 2028 70; produkce plocha, dividenda drzena"),
    "bull": dict(wti=[88, 82, 80], divps=[1.75, 1.75], mult=5.0, p=0.20, why="geopoliticka premie (Iran/Hormuz) drzi, SG/UBP; dividenda drzena, oddluzeni"),
}
res = {}
for k, s in scen.items():
    nd = ND0
    divs = 0.0
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    for i, y in enumerate((2027, 2028)):
        rev, hedge, ebitda, fcf, div = year(s["wti"][i], y, nd, s["divps"][i])
        nd = nd - fcf + div
        divs += s["divps"][i]
        print(f"   {y}: WTI {s['wti'][i]} | trzby {rev:.0f} | hedge {hedge:+.0f} | EBITDA {ebitda:.0f} | FCF {fcf:.0f} vs div {div:.0f} (kryti {fcf/div:.0%}) | cisty dluh konec {nd:.0f} ({nd/ebitda:.1f}x)")
    # EBITDA 2029 bez hedge pri WTI 2029
    rev29 = oil_bbl * (s["wti"][2] - DIFF) + boe * (1 - OIL_SH) * NONOIL_PER_BOE
    e29 = rev29 - boe * LOE - rev29 * PTAX - boe * GA + 1.039975 * (67.68 - s["wti"][2])
    eq = s["mult"] * e29 - nd
    px = eq / SH
    tot = px + divs
    ret = tot / P0 - 1
    res[k] = tot
    print(f"   cil 12/2028: {s['mult']}x EBITDA 2029 {e29:.0f} - ND {nd:.0f} = {eq:.0f} -> {px:.2f} USD + div {divs:.2f} = {tot:.2f} USD | {ret:+.0%} | {(1+ret)**0.5-1:+.1%} p. a.")

w = sum(scen[k]["p"] * res[k] for k in scen)
print(f"\nVazeny cil (vc. dividend) {w:.2f} USD | {w/P0-1:+.1%} za 2 roky | {(w/P0)**0.5-1:+.1%} p. a.")
for h in (0.12, 0.14, 0.16):
    print(f"   cena pro {h:.0%} p. a.: {w/(1+h)**2:.2f} USD")
print(f"   hranice Buy (+50 %): {w/1.5:.2f} USD")

# break-even WTI pro kryti dividendy 1,75 z FCF v 2027 a 2028
for y in (2027, 2028):
    lo, hi = 30.0, 120.0
    for _ in range(60):
        m = (lo + hi) / 2
        _, _, _, f, d = year(m, y, ND0, 1.75)
        if f < d:
            lo = m
        else:
            hi = m
    print(f"Break-even WTI pro FCF >= dividenda {y}: ~{m:.0f} USD")
