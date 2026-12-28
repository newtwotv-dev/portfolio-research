"""TNEK deep dive v1 (28. 12. 2026) - scenare.
Cena 22 150 KRW (close 24. 12. 2026, Asiae), 11,36 mil. akcii (Eugene IPO report).
Cista hotovost po IPO neovereno: predpoklad ~25 mld. KRW (IPO 36,7 mld. - splatka dluhu 5,8 mld. - capex), [Odhad].
"""
P0 = 22150
SH = 11.36  # mil. akcii
NC = 25.0   # mld. KRW cista hotovost (odhad)
mcap = P0 * SH / 1000
print(f"mcap {mcap:.1f} mld. KRW | EV ~{mcap-NC:.1f} mld.")
# implikovany 2026E z rustu brokeru
print(f"Shinhan 2027E 109,4 (+143 %) -> 2026E {109.4/2.43:.1f} mld.; OP 17,6 (+217 %) -> 2026E {17.6/3.17:.1f}")
print(f"KIS 2027E 108 (+130,6 %) -> 2026E {108/2.306:.1f} mld.; plan firmy 2026E 55,2; 9M 2026 32,0 -> Q4 pro plan {55.2-32.0:.1f}")
TAX = 0.15
scen = {
    "bear": dict(rev=[50, 55], m=0.06, mode="ps", mult=1.5, nc=20, p=0.35, why="rampa u zakaznika B se odkladá, 2026 i 2027 pod planem, P/S 1,5x"),
    "base": dict(rev=[85, 105], m=0.15, mode="pe", mult=18, nc=30, p=0.45, why="B nabiha s rocnim zpozdenim proti brokerum (2027 85 vs. 108-109), marze 15 %, P/E 18x (IPO peers 19,5x)"),
    "bull": dict(rev=[110, 150], m=0.18, mode="pe", mult=22, nc=40, p=0.20, why="Bloom/SpaceX rampa, 2027 = Shinhan/KIS, 2028 150 mld., P/E 22x"),
}
res = {}
for k, s in scen.items():
    op = s["rev"][1] * s["m"]
    ni = op * (1 - TAX)
    if s["mode"] == "ps":
        eq = s["rev"][1] * s["mult"] + s["nc"]
    else:
        eq = ni * s["mult"] + s["nc"]
    px = eq / SH * 1000
    ret = px / P0 - 1
    res[k] = px
    print(f"{k.upper()} p={s['p']:.0%}: trzby 2027/28 {s['rev']} | OP 2028 {op:.1f} | NI {ni:.1f} | equity {eq:.0f} mld. -> {px:,.0f} KRW | {ret:+.0%} | {(1+ret)**0.5-1:+.1%} p. a. | {s['why']}")
w = sum(scen[k]["p"] * res[k] for k in scen)
print(f"Vazeny {w:,.0f} KRW | {w/P0-1:+.1%} za 2 roky | {(w/P0)**0.5-1:+.1%} p. a.")
for h in (0.18, 0.20, 0.22):
    print(f"   cena pro {h:.0%} p. a.: {w/(1+h)**2:,.0f}")
print(f"   hranice Buy (+50 %): {w/1.5:,.0f} KRW")
print(f"Plan firmy 2027 (trzby 96,6, NI 15,5): P/E pri dnesni cene {mcap/15.5:.1f}x")
