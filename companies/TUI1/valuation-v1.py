"""TUI1 deep dive v1 (28. 12. 2026) - EPS model, scenare.
Spusteni: python3 companies/TUI1/valuation-v1.py
Vstupy: Quartr FY 2026 (event 691155): upr. EBIT 1 279 mil., upr. EPS 1,19, 507,43 mil. akcii,
cisty dluh IFRS 16 1 569 mil.; guidance FY27 EBIT 1,3-1,5 mld., ciste uroky 300-320 mil.
Cena 7,23 EUR (Xetra close 23. 12. 2026, aktiencheck).
"""
P0 = 7.23
SH = 507.431
ND = 1569.0
mcap = P0 * SH
print(f"mcap {mcap:,.0f} mil. EUR | EV (IFRS 16) {mcap+ND:,.0f} | EV/upr. EBIT FY26 {(mcap+ND)/1279:.1f}x | P/E upr. FY26 {P0/1.19:.1f}x")

# kalibrace prevodu EBIT -> upr. EPS na FY26 (dan + minority)
ni26 = 1.19 * SH
conv = ni26 / (1279 - 250)
print(f"Kalibrace: upr. cisty zisk FY26 {ni26:.0f} mil. = {conv:.3f} x (EBIT - uroky ~250)")

def eps(ebit, interest):
    return (ebit - interest) * conv / SH

print(f"Konsenzus FY27 EPS 1,24 odpovida EBIT ~{1.24*SH/conv+310:.0f} mil. pri urocich 310")

scen = {
    "bear": dict(ebit=[1200, 1150], intr=[320, 320], pe=5.0, div=[0.18, 0.15], p=0.30,
                 why="palivo a geopolitika (leto 2027 zajisteno jen z 51 %), slaby GD&A, Check24, slabsi UK spotrebitel"),
    "base": dict(ebit=[1380, 1480], intr=[310, 300], pe=7.0, div=[0.18, 0.20], p=0.45,
                 why="dolni pulka guidance FY27 (= konsenzus EPS 1,24), uspory 300 mil. do FY29, rust lodi a hotelu"),
    "bull": dict(ebit=[1500, 1650], intr=[300, 290], pe=8.5, div=[0.18, 0.24], p=0.25,
                 why="horni konec guidance, levnejsi palivo (GS: Brent 76 dlouhodobe), GD&A zpet k ~200 mil., re-rating"),
}
res = {}
for k, s in scen.items():
    e = [eps(b, i) for b, i in zip(s["ebit"], s["intr"])]
    px = s["pe"] * e[1]
    tot = px + sum(s["div"])
    ret = tot / P0 - 1
    res[k] = tot
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    print(f"   EBIT FY27/FY28 {s['ebit']} | EPS {e[0]:.2f} / {e[1]:.2f} | P/E {s['pe']}x -> {px:.2f} + div {sum(s['div']):.2f} = {tot:.2f} EUR | {ret:+.0%} | {(1+ret)**0.5-1:+.1%} p. a.")

w = sum(scen[k]["p"] * res[k] for k in scen)
print(f"\nVazeny cil {w:.2f} EUR | {w/P0-1:+.1%} za 2 roky | {(w/P0)**0.5-1:+.1%} p. a.")
for h in (0.12, 0.13, 0.14):
    print(f"   cena pro {h:.0%} p. a.: {w/(1+h)**2:.2f} EUR")
print(f"   hranice Buy (+50 %): {w/1.5:.2f} EUR")
print(f"Konvertibilni dluhopis 409 mil. EUR = {409/mcap:.0%} market capu (mozne redeni)")
