"""TKCC (tk accelis) deep dive v1 (26. 12. 2026) - nasobky, normalizovany zisk, scenare k 12/2028 vc. dividend,
reverse DCF (FCFF), latka a hranice Buy, citlivosti, look-through expozice pres TKA.
Spusteni: python3 companies/TKCC/valuation-v1.py
Vstupy (zdroje v deep-dive-v1.md):
- cena 28,98 EUR (Xetra close 23. 12. 2026, state/prices.json; Xetra 24.-25. 12. zavrena)
- akcie 63 523 647 (vyrocni zprava FY 25/26, pozn. 30; Quartr doc 4968669)
- FY 25/26: trzby 12 319, adj. EBITDA 341, D&A 143, adj. EBIT 198, FCF 182 (bez trademark fee 53 a jednoraz. platby
  121 za znacku), splatky jistiny leasingu 85 (financni CF), cisty financni dluh 93 / upraveny 144 (vc. leasingu 280),
  penze 461, nekontrolni podily (trvale) 33, vlastni kapital pripadajici akcionarum po spin-offu ~2 348 (ilustrativne)
- guidance FY 26/27: trzby +6-9 %, adj. EBITDA 330-430; stredne: >4 % CAGR, marze 4-5 %, capex 0,5-1,0 % trzeb,
  NWC ~19 % trzeb, dan ~25 %, dividenda 30-50 % IFRS cisteho zisku od FY 26/27 (vyplata 2028)
- peers (EV/EBITDA): Russel Metals 8,4x (StockAnalysis 23. 12. 2026), Reliance 10,6x 2026E (MarketScreener 22. 10. 2026),
  Jacquet Metals ~6,1x (StockAnalysis, datum neuvedeno), Kloeckner prevzeti Worthington 8,5x pred / 5,5x po synergiich
  (8-K 15. 1. 2026), Berenberg oceni TKCC na ~8x EBITDA (stock3 29. 10. 2026)
- TKA: 622 mil. akcii x 10,74 EUR (state/prices.json), drzi 32,4 mil. ks TKCC (51 %)
- vahy Tomas: TKA 12,5 %, TKMS 4,2 %, TKCC 0,87 % (tools/portfolio.py k 24. 12. 2026)
Vse ostatni jsou odhady [Odhad].
"""

P0 = 28.98
SH = 63.523647          # mil. akcii
SALES25 = 12319.0
EBITDA25 = 341.0
DA25 = 143.0
FCF25 = 182.0
LEASE_PRINCIPAL = 85.0
ND_ADJ = 144.0          # upraveny cisty financni dluh vc. leasingu (9/2026)
PENS = 461.0
MINOR = 33.0
EQUITY = 2348.0
TAX = 0.25

mcap = P0 * SH
ev = mcap + ND_ADJ + MINOR
ev_p = ev + PENS
print(f"Mcap {mcap:,.0f} mil. EUR | EV bez penzi {ev:,.0f} | EV s penzemi {ev_p:,.0f}")
for lab, e in (("FY 25/26 skutecnost", 341), ("FY 26/27 spodek", 330), ("FY 26/27 stred", 380), ("FY 26/27 horni", 430)):
    print(f"   EV/EBITDA {lab} ({e}): {ev/e:.1f}x bez penzi | {ev_p/e:.1f}x s penzemi")
print(f"P/B (vlastni kapital ~{EQUITY:,.0f}): {mcap/EQUITY:.2f}x")
print(f"FCF yield (definice firmy, 182): {FCF25/mcap:.1%} | po splatkach leasingu ({FCF25-LEASE_PRINCIPAL:.0f}): "
      f"{(FCF25-LEASE_PRINCIPAL)/mcap:.1%}")

# ---------------- Normalizovany zisk ----------------
def ni(ebitda, da=150.0, special=30.0, fin=50.0, minor=3.0):
    """IFRS cisty zisk pripadajici akcionarum: (EBITDA - D&A - zvl. polozky - financni naklady) x (1 - dan) - minority."""
    return (ebitda - da - special - fin) * (1 - TAX) - minor

print("\nNormalizovany zisk FY 26/27 (D&A 150, financni naklady ~50 [ABL ~0,5 mld. x ~4,5 % + leasing 14 + penze ~17]):")
for e in (330, 380, 430):
    n_ifrs = ni(e)
    n_adj = ni(e, special=0)
    print(f"   EBITDA {e}: IFRS NI {n_ifrs:.0f} mil. (EPS {n_ifrs/SH:.2f}, P/E {P0/(n_ifrs/SH):.1f}x) | "
          f"bez zvl. polozek {n_adj:.0f} mil. (EPS {n_adj/SH:.2f}, P/E {P0/(n_adj/SH):.1f}x) | "
          f"dividenda 30-50 % = {0.3*n_ifrs/SH:.2f}-{0.5*n_ifrs/SH:.2f} EUR ({0.3*n_ifrs/SH/P0:.1%}-{0.5*n_ifrs/SH/P0:.1%})")
n_fy25_norm = (198 - 50) * (1 - TAX) - 3
print(f"FY 25/26 normalizovane (adj. EBIT 198 - fin. 50, dan 25 %): {n_fy25_norm:.0f} mil. -> EPS {n_fy25_norm/SH:.2f}, "
      f"P/E {P0/(n_fy25_norm/SH):.1f}x (vykazany cisty vysledek -2 mil. vc. trademark fee 53, zvl. polozek 81, "
      f"cash-pool uroku)")

# ---------------- Scenare: horizont 2 roky, cil k 12/2028 ----------------
# cil = EV/EBITDA x adj. EBITDA FY 28/29E (forward k 12/2028) - upr. cisty dluh 9/2028 - minority, + dividenda za FY 26/27
scen = {
    "bear": dict(p=0.25, e=[320, 300, 310], mult=4.5, nd=50, payout=0.30,
                 why="kovy a ocel zlevni (konec windfallu Q2-Q3 25/26, odpisy zasob), Evropa slaba, JV s TKSE prinese "
                     "malo; marze ~2,3 %; WC se uvolni (dluh ~0); nasobek na dno cyklu (Jacquet/Kloeckner historicky)"),
    "base": dict(p=0.50, e=[375, 410, 445], mult=5.5, nd=150, payout=0.40,
                 why="guidance 26/27 kousek pod stredem, pak marze +0,1 p. b. rocne (korporat 89 -> ~65, nabeh USA, JV), "
                     "trzby ~14,4 mld. FY 28/29, marze ~3,1 %; nasobek jako dnes forward (~5,3-5,5x)"),
    "bull": dict(p=0.25, e=[420, 480, 540], mult=7.0, nd=300, payout=0.50,
                 why="horni pulka guidance, restocking v EU (kvoty + clo 50 %, CBAM downstream), M&A v Severni Americe, "
                     "marze ~3,8 % na ceste k 4-5 %; re-rating k Berenbergu (8x) / Kloeckneru (8,5x) jen castecne"),
}
res = {}
for k, s in scen.items():
    ev_t = s["mult"] * s["e"][2]
    eq = ev_t - s["nd"] - MINOR
    px = eq / SH
    div = s["payout"] * ni(s["e"][0]) / SH
    tot = px + div
    res[k] = tot
    r2 = tot / P0 - 1
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    print(f"   EBITDA FY 26/27 / 27/28 / 28/29: {s['e'][0]} / {s['e'][1]} / {s['e'][2]} | EV {s['mult']}x -> {ev_t:,.0f} "
          f"- dluh {s['nd']} - minority {MINOR:.0f} = {eq:,.0f} mil.")
    print(f"   cil 12/2028: {px:.2f} + dividenda FY 26/27 {div:.2f} = {tot:.2f} EUR | {r2:+.0%} za 2 roky | "
          f"{(1+r2)**0.5-1:+.1%} p. a.")

w = sum(scen[k]["p"] * res[k] for k in scen)
wr = w / P0 - 1
print(f"\nVazeny cil vc. dividendy {w:.2f} EUR | {wr:+.1%} za 2 roky | {(1+wr)**0.5-1:+.1%} p. a.")
for h in (0.11, 0.125, 0.14):
    print(f"   cena pro {h:.1%} p. a.: {w/(1+h)**2:.2f} EUR")
print(f"   hranice Buy (+50 % vazene za 2 roky): {w/1.5:.2f} EUR | +100 %: {w/2:.2f} EUR")
var = sum(scen[k]["p"] * (res[k]/P0 - 1 - wr) ** 2 for k in scen)
print(f"   smerodatna odchylka vynosu scenaru: {var**0.5:.0%}")
wt = 0.0087
print(f"   dopad na portfolio Tomase pri vaze 0,87 %: bear {wt*(res['bear']/P0-1)*100:+.2f} p. b., "
      f"base {wt*(res['base']/P0-1)*100:+.2f} p. b., bull {wt*(res['bull']/P0-1)*100:+.2f} p. b.")

print("\nCitlivost vazeneho vynosu p. a. na nasobky (vsechny scenare +/-):")
for d in (-1.0, -0.5, 0.0, 0.5, 1.0):
    tot = 0
    for s in scen.values():
        tot += s["p"] * (((s["mult"] + d) * s["e"][2] - s["nd"] - MINOR) / SH + s["payout"] * ni(s["e"][0]) / SH)
    print(f"   nasobky {d:+.1f}x: vazeny {tot:.2f} EUR, {(tot/P0)**0.5-1:+.1%} p. a.")
print("Citlivost na pravdepodobnosti (bear/base/bull):")
for pb, pm, pu in ((0.35, 0.50, 0.15), (0.30, 0.50, 0.20), (0.25, 0.50, 0.25), (0.20, 0.50, 0.30)):
    tot = pb * res["bear"] + pm * res["base"] + pu * res["bull"]
    print(f"   {pb:.0%}/{pm:.0%}/{pu:.0%}: {tot:.2f} EUR, {(tot/P0)**0.5-1:+.1%} p. a.")
print("Base s penzemi jako dluhem (461 x 0,75 po dani), nasobek 6,5x na EV s penzemi:")
eq = 6.5 * 445 - 150 - MINOR - PENS
print(f"   {eq/SH:.2f} EUR (vs. base {(5.5*445-150-MINOR)/SH:.2f}) -> konzistence: dnes EV s penzemi / EBITDA 26/27 "
      f"stred = {ev_p/380:.1f}x")

# ---------------- Reverse DCF (FCFF) ----------------
# FCFF = EBITDA - dan z EBIT - capex (0,75 % trzeb) - splatky leasingu (~0,7 % trzeb) - zmena NWC (19 % prirustku trzeb)
def dcf(margin, g_mid=0.04, wacc=0.095, g_term=0.02, verbose=False):
    sales = SALES25
    pv, t = 0.0, 0
    m0 = EBITDA25 / SALES25
    fcff = 0.0
    for yr in range(10):
        g = 0.075 if yr == 0 else g_mid
        new = sales * (1 + g)
        m = m0 + (margin - m0) * min(1.0, (yr + 1) / 4)   # dobeh k cilove marzi za 4 roky
        ebitda = new * m
        ebit = ebitda - 0.0122 * new                      # D&A ~1,2 % trzeb (143/12 319)
        fcff = ebitda - TAX * max(ebit, 0) - 0.0075 * new - 0.0069 * new - 0.19 * (new - sales)
        t += 1
        pv += fcff / (1 + wacc) ** t
        if verbose:
            print(f"   rok {t}: trzby {new:,.0f}, marze {m:.2%}, EBITDA {ebitda:,.0f}, FCFF {fcff:,.0f}")
        sales = new
    # terminal: NWC roste s g_term
    tv_fcff = sales * (1 + g_term) * margin * 1.0
    term_ebitda = sales * (1 + g_term) * margin
    term_ebit = term_ebitda - 0.0122 * sales * (1 + g_term)
    term_fcff = term_ebitda - TAX * term_ebit - 0.0144 * sales * (1 + g_term) - 0.19 * sales * g_term
    pv += term_fcff / (wacc - g_term) / (1 + wacc) ** t
    return pv

def solve(fn, target, lo, hi):
    for _ in range(100):
        mid = (lo + hi) / 2
        if fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return mid

print("\nReverse DCF (FCFF, rust trzeb 7,5 % FY 26/27 pak 4 %, terminal 2 %, EV bez penzi):")
for wacc in (0.085, 0.095, 0.105):
    m = solve(lambda x: dcf(x, wacc=wacc), ev, 0.0, 0.08)
    print(f"   WACC {wacc:.1%}: cena 28,98 = trvala adj. EBITDA marze {m:.2%} (EBITDA FY 29/30 ~{m*SALES25*1.075*1.04**3:,.0f} mil.)")
for m in (0.028, 0.031, 0.035, 0.040):
    v = dcf(m)
    print(f"   marze {m:.1%} pri WACC 9,5 %: EV {v:,.0f} -> {(v-ND_ADJ-MINOR)/SH:.2f} EUR/akcii")
for gm, gt in ((0.02, 0.01), (0.0, 0.0)):
    m = solve(lambda x: dcf(x, g_mid=gm, g_term=gt, wacc=0.095), ev, 0.0, 0.08)
    print(f"   varianta bez rustu (rust {gm:.0%} po FY 26/27, terminal {gt:.0%}, WACC 9,5 %): implikovana marze {m:.2%}")
roce = lambda m: (m - 0.0122) * 12319 / 3018
print(f"   ROCE pri marzi 2,8 % / 3,1 % / 3,7 % / 4,5 % (kapital ~3,0 mld., D&A 1,2 % trzeb, trzby FY 25/26): "
      f"{roce(0.028):.1%} / {roce(0.031):.1%} / {roce(0.037):.1%} / {roce(0.045):.1%}")
m_pen = solve(lambda x: dcf(x, wacc=0.095), ev_p, 0.0, 0.08)
print(f"   s penzemi v EV (WACC 9,5 %): implikovana marze {m_pen:.2%}")

# ---------------- Look-through expozice ----------------
tka_mcap = 622 * 10.74
stake = 32.4 * P0
share = stake / tka_mcap
lt = 0.125 * share
print(f"\nTKA mcap {tka_mcap:,.0f} mil. EUR, podil 51 % TKCC = {stake:,.0f} mil. = {share:.1%} mcap TKA")
print(f"Look-through TKCC pres TKA (12,5 %): {lt:.2%} | celkem TKCC prime + neprime: {0.0087+lt:.2%}")
print(f"Rodina thyssenkrupp prime: {12.5+4.2+0.87:.1f} % | po redukci TKA k ~8 %: {8+4.2+0.87:.1f} %")
print(f"Pozice Tomas: 1,75732783 ks x {P0} EUR x 24,47 = {1.75732783*P0*24.47:,.0f} CZK")
