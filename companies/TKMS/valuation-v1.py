"""TKMS deep dive v1 (14. 12. 2026) - valuace, scenare, reverse DCF.
Spusteni: python3 companies/TKMS/valuation-v1.py
Vstupy: Quartr FY 25/26 (event 401365), guidance FY 26/27, cena 86,00 EUR (Xetra close 11. 12. 2026).
"""

P0 = 86.00                 # EUR, close 11. 12. 2026
SH = 63.523647             # mil. akcii (Quartr)
NFP = 1347.0               # mil. EUR, net financial position 30. 9. 2026 vc. penzi (Quartr)
PENS = 344.0
DIV_FY26 = 0.70
TAX = 0.30
ADJ_GAP = 0.05             # rozdil adj. EBIT vs. reportovany EBIT (spin-off naklady apod.)
FIN_INC = 25.0             # mil. EUR financni vynos z hotovosti / rok

mcap = P0 * SH
ev = mcap - NFP
print(f"Market cap {mcap:,.0f} mil. EUR | EV (po odecteni NFP vc. penzi) {ev:,.0f} | EV bez odecteni zaloh {mcap+PENS:,.0f}")

# FY 25/26 a guidance FY 26/27
rev25, ebit25, eps25 = 2697, 176, 1.67
g_lo, g_hi = 1.02 * rev25, 1.05 * rev25
print(f"Guidance FY26/27 trzby {g_lo:,.0f}-{g_hi:,.0f}, adj. EBIT pri 7,0 % {0.07*g_lo:.0f}-{0.07*g_hi:.0f}")
print(f"Trailing: P/E {P0/eps25:.1f}x | EV/adj.EBIT {ev/ebit25:.1f}x")


def eps_from(rev, m):
    ebit = rev * m
    ni = (ebit * (1 - ADJ_GAP) + FIN_INC) * (1 - TAX)
    return ebit, ni / SH

scen = {
    # trzby FY26/27, 27/28, 28/29 (mil. EUR), adj. EBIT marze, EV/EBIT exit, NFP konec 2028, pravdepodobnost
    "bear": dict(rev=[2750, 2950, 3150], m=[0.068, 0.066, 0.065], mult=11.0, nfp=1250, p=0.25,
                 why="Kanada/Indie odklad nebo ztrata, overrun na starych ponorkach, sektorovy de-rating na uroven HII/Fincantieri"),
    "base": dict(rev=[2800, 3150, 3500], m=[0.072, 0.078, 0.083], mult=16.0, nfp=1550, p=0.50,
                 why="guidance splnena, F128 a Wismar zvednou rust na ~11 % od FY27/28, legacy dobihaji, Kanada podepsana 2027 s pozdejsi konverzi"),
    "bull": dict(rev=[2830, 3300, 3850], m=[0.074, 0.085, 0.093], mult=19.0, nfp=1800, p=0.25,
                 why="Kanada + Indie + F127 do CMD, materialove balicky s vyssi marzi, Atlas zbrane, CMD zvedne cile"),
}
DIVS = {"bear": 0.70 + 0.80, "base": 0.70 + 0.95, "bull": 0.70 + 1.05}  # vyplacene do 12/2028 (FY25/26 + FY26/27)

YEARS = 2.0
res = {}
for k, s in scen.items():
    rows = [eps_from(r, m) for r, m in zip(s["rev"], s["m"])]
    ebit29, eps29 = rows[-1]
    ev_t = ebit29 * s["mult"]
    eq = ev_t + s["nfp"]
    px = eq / SH
    tot = px + DIVS[k]
    ret = tot / P0 - 1
    pa = (1 + ret) ** (1 / YEARS) - 1
    pe_impl = px / eps29
    res[k] = (tot, ret, pa)
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    for (r, m), (e, eps) in zip(zip(s["rev"], s["m"]), rows):
        print(f"   trzby {r:,} | marze {m:.1%} | adj. EBIT {e:.0f} | EPS {eps:.2f}")
    print(f"   cil 12/2028: EV {ev_t:,.0f} + NFP {s['nfp']:,} = {eq:,.0f} -> {px:.1f} EUR (impl. P/E na EPS FY28/29 {pe_impl:.1f}x) + div {DIVS[k]:.2f} = {tot:.1f} EUR | {ret:+.1%} | {pa:+.1%} p. a.")

w = sum(scen[k]["p"] * res[k][0] for k in scen)
wret = w / P0 - 1
wpa = (1 + wret) ** (1 / YEARS) - 1
print(f"\nVazeny cil {w:.1f} EUR | {wret:+.1%} za 2 roky | {wpa:+.1%} p. a.")
for hurdle in (0.10, 0.11, 0.12, 0.13, 0.14):
    print(f"   cena, pri ktere vazeny vynos = {hurdle:.0%} p. a.: {w/(1+hurdle)**YEARS:.1f} EUR")
print(f"   hranice Buy (+50 % vazene): {w/1.5:.1f} EUR")

# Reverse DCF: jaky rust trzeb do FY32/33 cena implikuje?
WACC, TG, CONV = 0.09, 0.03, 0.85


def value(cagr, margin_end=0.09):
    rev, m = 2800.0, 0.072
    pv = 0.0
    for t in range(1, 8):  # FY26/27 .. FY32/33
        if t > 1:
            rev *= 1 + cagr
        m = 0.072 + (margin_end - 0.072) * min(1, (t - 1) / 5)
        fcf = rev * m * (1 - TAX) * CONV
        pv += fcf / (1 + WACC) ** t
    tv = rev * m * (1 - TAX) * CONV * (1 + TG) / (WACC - TG)
    pv += tv / (1 + WACC) ** 7
    return (pv + NFP) / SH

print("\nReverse DCF (WACC 9 %, g 3 %, konverze NOPAT->FCF 85 %, start FY26/27 2,8 mld.):")
for me in (0.08, 0.09, 0.10):
    lo, hi = 0.0, 0.40
    for _ in range(60):
        mid = (lo + hi) / 2
        if value(mid, me) < P0:
            lo = mid
        else:
            hi = mid
    rev_end = 2800 * (1 + mid) ** 6
    print(f"   cilova marze {me:.0%}: implikovany CAGR trzeb FY27->FY33 {mid:.1%} (trzby FY32/33 ~{rev_end/1000:.2f} mld.)")
for c in (0.05, 0.08, 0.10):
    print(f"   DCF pri CAGR {c:.0%} a marzi 9 %: {value(c, 0.09):.1f} EUR")

# Look-through expozice Tomase na TKMS pres TKA (TKA v2: TKMS = ~43 % market capu TKA)
w_tkms, w_tka, share = 0.041, 0.123, 0.43
print(f"\nExpozice Tomas: primo {w_tkms:.1%} + pres TKA {w_tka*share:.1%} = {w_tkms + w_tka*share:.1%}")
print(f"   po redukci TKA k ~8 % (TKA v2): {w_tkms + 0.08*share:.1%}")
