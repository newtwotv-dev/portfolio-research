"""SMSH deep dive v1 (14. 12. 2026) - valuace a scenare.
Spusteni: python3 companies/SMSH/valuation-v1.py
Cena 17,67 ILS (TheMarker 14. 12. 2026 17:23), 52,07 mil. akcii, USD/ILS 3,32 (z kurzu CNB 11. 12.: 22,647 / 6,814).
Hotovost 57 + vklady 27,8 = 84,8 mil. USD, bez bankovniho dluhu (IsraelDefense 26. 11.).
"""
P0 = 17.67
SH = 52.07
FX = 22.647 / 6.814  # ILS za USD
CASH = 84.8
TAX = 0.18          # odhad efektivni dane (izraelske zvyhodneni + US dcera)
FIN = 3.0           # mil. USD financni vynos / rok

mcap_usd = P0 * SH / FX
ev = mcap_usd - CASH
print(f"USD/ILS {FX:.3f} | mcap {P0*SH:,.0f} mil. ILS = {mcap_usd:,.0f} mil. USD | EV {ev:,.0f} mil. USD")

# FY2026 odhad: H1 16,3 + Q3 17,7 + Q4 implicitne z vyhledu 52-54
q4 = (52 + 54) / 2 - 16.3 - 17.7
print(f"Implikovane Q4 2026: {q4:.1f} mil. USD (vyhled 52-54)")
rev26 = 53.0
# adj. EBIT 2026 odhad: H1 ~0,5 (Q2 0,24 + Q1 ~0,3), Q3 adj. EBITDA 5,8 - D&A ~0,5, Q4 19 x 55 % - opex ~5,2
ebit26 = 0.5 + (5.8 - 0.5) + (q4 * 0.55 - 5.2)
ni26 = (ebit26 + FIN) * (1 - TAX)
print(f"FY26E adj. EBIT ~{ebit26:.1f} | adj. NI ~{ni26:.1f} | EV/trzby {ev/rev26:.1f}x | EV/EBIT {ev/ebit26:.1f}x | P/E {mcap_usd/ni26:.1f}x")

scen = {
    # trzby 2027, 2028 | hruba marze | opex 2027, 2028 | EV/EBIT exit | hotovost konec 2028 | p
    "bear": dict(rev=[42, 46], gm=0.50, opex=[22, 23], mult=None, evs=1.5, cash=80, p=0.30,
                 why="valecna premie mizi, IDIQ jen symbolicky, nove zakazky ~40-45 mil./rok, marze zpet k 50 %"),
    "base": dict(rev=[62, 72], gm=0.55, opex=[21, 23], mult=15.0, evs=None, cash=100, p=0.45,
                 why="IDIQ cerpan ~15-20 mil./rok, Evropa a Izrael stabilne, marze 55 %, opex roste ~10 %/rok"),
    "bull": dict(rev=[80, 105], gm=0.57, opex=[23, 27], mult=17.0, evs=None, cash=120, p=0.25,
                 why="IDIQ ve velkem (C-UAS standard pechoty), dalsi zeme NATO, HOPPER, Nasdaq listing"),
}
YEARS = 2.0
res = {}
for k, s in scen.items():
    ebits = [r * s["gm"] - o for r, o in zip(s["rev"], s["opex"])]
    nis = [(e + FIN) * (1 - TAX) for e in ebits]
    if s["mult"]:
        ev_t = ebits[-1] * s["mult"]
    else:
        ev_t = s["rev"][-1] * s["evs"]
    eq = ev_t + s["cash"]
    px_ils = eq / SH * FX
    ret = px_ils / P0 - 1
    pa = (1 + ret) ** (1 / YEARS) - 1
    res[k] = px_ils
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    for y, r, e, n in zip((2027, 2028), s["rev"], ebits, nis):
        print(f"   {y}: trzby {r} | EBIT {e:.1f} ({e/r:.0%}) | NI {n:.1f} | EPS {n/SH:.3f} USD")
    print(f"   cil 12/2028: EV {ev_t:.0f} + cash {s['cash']} = {eq:.0f} mil. USD -> {px_ils:.2f} ILS | {ret:+.0%} | {pa:+.1%} p. a. | impl. P/E 2028 {eq/nis[-1]:.1f}x")

w = sum(scen[k]["p"] * res[k] for k in scen)
wret = w / P0 - 1
print(f"\nVazeny cil {w:.2f} ILS | {wret:+.1%} za 2 roky | {(1+wret)**0.5-1:+.1%} p. a.")
for h in (0.15, 0.18, 0.20):
    print(f"   cena pro {h:.0%} p. a.: {w/(1+h)**YEARS:.2f} ILS")
print(f"   hranice Buy (+50 % vazene): {w/1.5:.2f} ILS")

# citlivost na FX (GS 3,35 vs ING 3,05)
for fx in (3.05, 3.35):
    print(f"   vazeny cil pri USD/ILS {fx}: {w/FX*fx:.2f} ILS")

# kolik IDIQ musi byt vycerpano v base? (trzby 2027-28 = 134; bez IDIQ predpoklad ~ 2x 50)
print("\nBase trzby 2027+2028 = 134 mil.; pri ~50 mil./rok mimo IDIQ to znamena IDIQ ~34 mil. za 2 roky (23 % stropu 150).")
