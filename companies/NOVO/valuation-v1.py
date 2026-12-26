"""NOVO deep dive v1 (26. 12. 2026) - scenare k 12/2028, DCF, reverse DCF, latka a hranice Buy.
Spusteni: python3 companies/NOVO/valuation-v1.py
Vstupy (zdroje v deep-dive-v1.md):
- cena 273,95 DKK (close Kodan 23. 12. 2026, state/prices.json, tradedesk.dk)
- akcie 4,465 mld. vc. 63,58 mil. vlastnich = ~4,401 mld. v obehu (oznameni buybacku 23. 12. 2026)
- cisty dluh 79,7 mld. DKK bez leasingu (30. 9. 2026, Quartr Q3)
- 9M 2026 upr. trzby 227,7 mld., upr. EBIT 98,0 mld. (Quartr Q3); guidance FY -2 az +2 % CER
- dividendy vyplacene za 9M 2026 51,9 mld. DKK (~11,7 DKK/akcii), buyback 2026 do 15 mld.
- dan 21-23 %, cisty financni naklad ~1,6 mld. (guidance 2026)
Vse ostatni jsou odhady [Odhad].
"""

P0 = 273.95
SH0 = 4.401          # mld. akcii v obehu (12/2026)
ND0 = 79.7           # mld. DKK
TAX = 0.22
FIN = 2.0            # cisty financni naklad mld./rok (2026 guidance 1,6; vyssi dluh)
BUYBACK = 0.010      # roční pokles poctu akcii (buyback ~12-15 mld. DKK pri ~280 DKK ~ 1-1,2 %)
DPS_2026 = 11.7      # DKK (51,9 mld. / ~4,43 mld. akcii za 9M 2026)

S26 = 302.0          # upr. trzby 2026E: 9M 227,7 + Q4 ~74-75 [Odhad]
E26 = 126.0          # upr. EBIT 2026E: 9M 98,0 + Q4 ~28 [Odhad]

mcap = P0 * SH0
ev = mcap + ND0
eps26 = (E26 - FIN) * (1 - TAX) / (SH0 * 1.005)
print(f"Mcap {mcap:,.0f} mld. DKK | EV {ev:,.0f} | upr. EBIT marze 2026E {E26/S26:.1%} | upr. EPS 2026E ~{eps26:.2f} DKK")
print(f"P/E 2026E {P0/eps26:.1f}x | EV/upr. EBIT 2026E {ev/E26:.1f}x | div. vynos {DPS_2026/P0:.1%}")
for name, eps in (("konsenzus 2027 (HSBC 20,69 je o 7 % pod)", 20.69 / 0.93), ("HSBC 2027e", 20.69), ("HSBC 2028e", 21.66)):
    print(f"   P/E na {name}: EPS {eps:.2f} -> {P0/eps:.1f}x")

# ---------------- Scenare (horizont 2 roky, cil k 12/2028 = P/E x EPS 2029E + dividendy 2027-28) -------------
scen = {
    "bear": dict(p=0.30, g=[-0.07, -0.02, 0.00], m=[0.37, 0.36, 0.36], pe=9.5, payout=0.50,
                 why="guidance 2027 kolem -5 az -8 % CER (list 675 USD + IRA MFP 274 USD + LOE IO/Cina), Glemway pomaly, Lilly bere podil (Foundayo, retatrutid), eroze US cen > 35 %"),
    "base": dict(p=0.50, g=[-0.01, 0.04, 0.05], m=[0.40, 0.405, 0.41], pe=12.5, payout=0.50,
                 why="2027 zhruba ploche (pill + Bridge + Glemway vs. ceny a LOE), 2028-29 navrat k ~5 % (stredne jednociferny CAGR do 2030), marze ~40 %"),
    "bull": dict(p=0.20, g=[0.04, 0.09, 0.09], m=[0.42, 0.43, 0.43], pe=15.5, payout=0.50,
                 why="Glemway a Wegovy pill rychle, IO objemy, REDEFINE 3 OK, multiple se zotavi k sektoru (~15x)"),
}

def dps_for(k, s, eps):
    """Zjednoduseni: base/bull drzi aspon dividendu 2026 (progresivni politika), bear = payout x EPS."""
    return s["payout"] * eps if k == "bear" else max(DPS_2026, s["payout"] * eps)


res = {}
for k, s in scen.items():
    sales, sh = S26, SH0
    divs = 0.0
    rows = []
    for i, y in enumerate((2027, 2028, 2029)):
        sales *= 1 + s["g"][i]
        sh *= 1 - BUYBACK
        ebit = sales * s["m"][i]
        ni = (ebit - FIN) * (1 - TAX)
        eps = ni / sh
        if y <= 2028:
            divs += dps_for(k, s, eps)
        rows.append((y, sales, ebit, eps))
    eps29 = rows[-1][3]
    px = s["pe"] * eps29
    tot = px + divs
    r2 = tot / P0 - 1
    res[k] = tot
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    for y, sa, eb, ep in rows:
        print(f"   {y}: trzby {sa:.0f} | upr. EBIT {eb:.0f} ({eb/sa:.0%}) | EPS {ep:.2f}")
    print(f"   cil 12/2028: {s['pe']}x EPS 2029E {eps29:.2f} = {px:.0f} + dividendy {divs:.1f} = {tot:.0f} DKK | {r2:+.0%} za 2 roky | {(1+r2)**0.5-1:+.1%} p. a.")

w = sum(scen[k]["p"] * res[k] for k in scen)
print(f"\nVazeny cil (vc. dividend) {w:.0f} DKK | {w/P0-1:+.1%} za 2 roky | {(w/P0)**0.5-1:+.1%} p. a.")
for h in (0.10, 0.11, 0.12):
    print(f"   cena pro {h:.0%} p. a.: {w/(1+h)**2:.0f} DKK")
print(f"   hranice Buy (+50 % vazene za 2 roky): {w/1.5:.0f} DKK")
print(f"   dopad na portfolio Tomase pri vaze 1,9 %: bear {0.019*(res['bear']/P0-1)*100:+.2f} p. b., bull {0.019*(res['bull']/P0-1)*100:+.2f} p. b.")

# citlivost: base multiple
print("\nCitlivost vazeneho vynosu p. a. na nasobky (bear/base/bull):")
for d in (-2.0, -1.0, 0.0, 1.0):
    tot = 0.0
    for k, s in scen.items():
        sales, sh = S26, SH0
        divs = 0.0
        for i, y in enumerate((2027, 2028, 2029)):
            sales *= 1 + s["g"][i]
            sh *= 1 - BUYBACK
            eps = (sales * s["m"][i] - FIN) * (1 - TAX) / sh
            if y <= 2028:
                divs += dps_for(k, s, eps)
        tot += s["p"] * ((s["pe"] + d) * eps + divs)
    print(f"   nasobky {d:+.0f}x ({scen['bear']['pe']+d}/{scen['base']['pe']+d}/{scen['bull']['pe']+d}): vazeny {tot:.0f} DKK, {(tot/P0)**0.5-1:+.1%} p. a.")

# ---------------- DCF (base) a reverse DCF ----------------
def dcf(g_path, m_path, wacc=0.085, g_term=0.01, m_term=0.34, verbose=False):
    """FCF = upr. EBIT x (1 - dan) + odpisy - capex. 2027-2035 explicitne, pak Gordon."""
    sales = S26
    pv = 0.0
    capex = [45, 40, 34, 33, 32, 30, 28, 28, 28]   # 2026 ~50 (guidance); vystavba kapacit dobiha [Odhad]
    da = [25, 27, 28, 29, 29, 29, 28, 28, 28]
    fcf = 0.0
    for i in range(9):
        sales *= 1 + g_path[i]
        ebit = sales * m_path[i]
        fcf = ebit * (1 - TAX) + da[i] - capex[i]
        pv += fcf / (1 + wacc) ** (i + 1)
        if verbose:
            print(f"   {2027+i}: trzby {sales:.0f} | EBIT {ebit:.0f} ({m_path[i]:.0%}) | FCF {fcf:.0f}")
    term_fcf = sales * (1 + g_term) * m_term * (1 - TAX) - 2.0  # capex ~ odpisy + maly rust
    tv = term_fcf / (wacc - g_term)
    pv += tv / (1 + wacc) ** 9
    eq = pv - ND0 - 15.0   # 15 mld. = leasingy a ostatni dluhove polozky [Odhad]
    return eq / SH0

# base: navrat k rustu, US LOE semaglutidu 2031-32 (BofA 2031, HSBC 2032), cast nahradi nove produkty
g_base = [-0.01, 0.04, 0.05, 0.04, 0.02, -0.06, -0.04, 0.01, 0.02]
m_base = [0.40, 0.405, 0.41, 0.41, 0.40, 0.36, 0.34, 0.34, 0.34]
print("\nDCF base (WACC 8,5 %, terminal g 1 %, terminal EBIT marze 34 %):")
v = dcf(g_base, m_base, verbose=True)
print(f"   hodnota na akcii {v:.0f} DKK ({v/P0-1:+.0%} vs. cena)")
for wacc in (0.075, 0.085, 0.095, 0.11):
    print(f"   WACC {wacc:.1%}: {dcf(g_base, m_base, wacc=wacc):.0f} DKK")

# reverse DCF 1: jaky konstantni rust trzeb 2027-2031 (pak stejny LOE profil) ospravedlni cenu pri base marzich
def solve(fn, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        if fn(mid) < P0:
            lo = mid
        else:
            hi = mid
    return mid

for wacc in (0.085, 0.095, 0.11):
    g = solve(lambda x: dcf([x] * 5 + g_base[5:], m_base, wacc=wacc), -0.15, 0.20)
    print(f"Reverse DCF (WACC {wacc:.1%}): cena 273,95 = rust trzeb {g:+.1%} rocne 2027-31 pri marzi ~40 %, pak LOE profil")
# reverse DCF 2: jakou marzi trh ceka, kdyz trzby jdou podle base
for wacc in (0.085, 0.11):
    mm = solve(lambda x: dcf(g_base, [x] * 9, wacc=wacc, m_term=x * 0.85), 0.10, 0.60)
    print(f"Reverse DCF (WACC {wacc:.1%}): pri base trzbach cena implikuje EBIT marzi ~{mm:.0%} (terminal {mm*0.85:.0%})")
