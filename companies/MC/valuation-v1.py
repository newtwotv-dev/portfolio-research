# LVMH (MC) valuace v1 – 6. 12. 2026
# Horizont ~2 roky (cíl k 31. 12. 2028: po FY2027 a H1 2028 je vidět, jestli se F&LG/LV vrátily k růstu,
# jak dopadly francouzské volby (duben/květen 2027) a zda čínská klientela stabilizovala – GS čeká zlepšení ve 2H27).
# Metoda: (1) provozní model 2026E–2029E po scénářích → EPS 2029E (NTM v cíli) × cílové P/E,
#         (2) DCF (FCFF) jako kontrola, (3) reverse DCF: jaký růst / marži implikuje dnešní cena,
#         (4) citlivosti, dopad na portfolio.
# Vstupy (zdroje v deep-dive-v1.md, krok 14):
#  - cena 396,65 EUR (close 4. 12. 2026, Zonebourse / ideal-investisseur), 52W 375,65–654,30
#  - akcie ~494 mil. (mcap 196 mld. EUR Zonebourse; vážený počet H1 2026 494,6 mil., Quartr)
#  - FY2025 (Quartr): tržby 80 807, PRO 17 755 (22,0 %), čistý zisk skupiny 10 878, EPS 21,86, FCF 11 333 mil. EUR,
#    dividenda 13 EUR/akcii, efektivní daň ~33 % (Quartr 0,328)
#  - H1 2026 (Quartr): tržby 38 644, PRO 8 691 (22,5 %), čistý zisk skupiny 5 697, FCF 4 100,
#    čistý finanční dluh 8 245, menšiny v kapitálu 1 599, závazky na odkup menšin 6 416 (hlavně put Diagea na 34 % Moët Hennessy)
#  - 9M 2026 (Quartr): tržby 57 148 (9M 2025 58 090), Q3 org. +1 %, buybacky 2,3 mld. EUR za 9M
#  - H2 2026: FX ubere marži ~70 bp (CFO, Q3 call); prodej DFS a Marc Jacobs → perimetr cca −2 % (Q3 2026)
#  - konsenzus P/E 18,2x 2026e a 16,9x 2027e (Zonebourse 4. 12.) → EPS cca 21,8 / 23,5
# Všechny výstupy jsou [Odhad], pokud není uvedeno jinak. Částky v mil. EUR, pokud není uvedeno jinak.

price = 396.65
shares0 = 494.0            # mil. akcií dnes
H = 2.07                   # 6. 12. 2026 → 31. 12. 2028 (roky)
net_debt = 8245.0          # čistý finanční dluh 30. 6. 2026 (bez leasingů)
mi_commit = 6416.0         # závazky na odkup menšin (put Diagea na MH)
mi_equity = 1599.0
leases = 13509 + 2752      # IFRS 16 závazky (jen informativně; FCF LVMH je po splátkách leasingů)

mcap = price * shares0
ev = mcap + net_debt + mi_commit + mi_equity
print("=== Snapshot ===")
print(f"Mcap {mcap/1000:.1f} mld. EUR | EV (vč. čistého dluhu, závazků k menšinám) {ev/1000:.1f} mld. EUR | leasingy navíc {leases/1000:.1f} mld.")
rev25, pro25, ni25, fcf25, eps25 = 80807, 17755, 10878, 11333, 21.86
ebitda25 = 21957   # Quartr EBITDA FY2025
print(f"P/E FY2025 {price/eps25:.1f}x | EV/tržby 2025 {ev/rev25:.2f}x | EV/EBITDA 2025 {ev/ebitda25:.1f}x | EV/PRO 2025 {ev/pro25:.1f}x")
print(f"FCF yield (FCF 2025 / mcap) {fcf25/mcap:.1%} | dividendový výnos (13 EUR) {13/price:.1%}")
print(f"Čistý dluh / EBITDA 2025 {net_debt/ebitda25:.2f}x (bez leasingů), s leasingy {(net_debt+leases)/ebitda25:.2f}x")
for lab, pe in (("2026e", 18.2), ("2027e", 16.9)):
    print(f"  konsenzus {lab}: P/E {pe}x → implikovaný EPS {price/pe:.2f} EUR")

# ---------------- 2026E (společný základ) ----------------
q4_25 = 80807 - 58090                       # Q4 2025 tržby
q4_26 = q4_25 * (1 + 0.00 + 0.02 - 0.025)    # org. ~0 %, FX +2 %, perimetr −2,5 %
rev26 = 57148 + q4_26
h2_rev26 = rev26 - 38644
pro26 = 8691 + h2_rev26 * 0.200              # H2 marže ~20,0 % (H2 2025 21,3 % − FX 70 bp − slabší F&LG)
ni26 = 5697 + (h2_rev26 * 0.200 - 300 - 250) * (1 - 0.31) - 250
eps26 = ni26 / 494.5
print(f"\n=== 2026E === tržby {rev26/1000:.1f} mld. (Q4 {q4_26/1000:.1f}), PRO {pro26/1000:.2f} mld. ({pro26/rev26:.1%}), "
      f"čistý zisk {ni26/1000:.2f} mld., EPS {eps26:.2f} (konsenzus ~21,8)")

# ---------------- Scénáře 2027–2029 ----------------
SC = {
    'bear': dict(p=0.30,
        org=(-0.02, 0.01, 0.02), fx=(-0.01, 0.0, 0.0), perim=(-0.01, 0, 0),
        margin=(0.195, 0.190, 0.190), tax=(0.31, 0.31, 0.31),   # francouzská přirážka trvalá, marže zpět k úrovni ~2016–17
        pe=14.0, buyback=1500, div=(13, 12, 12)),                # P/E jako minima 2008/2011/2016 (Berenberg: riziko návratu k násobkům před 2017)
    'base': dict(p=0.50,
        org=(0.03, 0.05, 0.05), fx=(0.0, 0.0, 0.0), perim=(-0.01, 0, 0),
        margin=(0.215, 0.225, 0.230), tax=(0.29, 0.28, 0.28),   # FX tailwind 2027, F&LG zpět k růstu, přirážka nižší (PLF 2027) a pak končí
        pe=18.0, buyback=2500, div=(13, 13.5, 14)),
    'bull': dict(p=0.20,
        org=(0.05, 0.08, 0.07), fx=(0.01, 0.0, 0.0), perim=(-0.01, 0, 0),
        margin=(0.225, 0.240, 0.245), tax=(0.28, 0.27, 0.27),   # Čína zpět, Dior/LV obnova, operační páka, marže k ~24–25 % (2023: provozní 26,2 %, Quartr)
        pe=23.0, buyback=3000, div=(13.5, 14.5, 16)),
}
FIN_OTHER = 800   # čisté finanční náklady (vč. úroků z leasingů) + ostatní provozní položky, mil. EUR/rok
MINOR = 0.055     # podíl menšin na čistém zisku (~3 % 2025, H1 2026 5,3 %; Diageo 34 % v MH)

def model(s, pe=None, margin_shift=0.0):
    rev, sh = rev26, shares0
    out = []
    for i in range(3):
        rev = rev * (1 + s['org'][i] + s['fx'][i] + s['perim'][i])
        pro = rev * (s['margin'][i] + margin_shift)
        ni = (pro - FIN_OTHER) * (1 - s['tax'][i]) * (1 - MINOR)
        sh = sh - s['buyback'] / (price * (1.0 + 0.1 * i))   # odkupy za rostoucí cenu (zjednodušeně)
        out.append(dict(rev=rev, pro=pro, ni=ni, eps=ni / sh, sh=sh))
    tgt = out[2]['eps'] * (pe or s['pe'])        # cíl 12/2028 = P/E × EPS 2029E (NTM)
    divs = s['div'][0] + s['div'][1]   # finální 2026 (IV/27) + záloha XII/27 + finální 2027 (IV/28) + záloha XII/28 ≈ 2 roční dividendy
    return dict(y=out, tgt=tgt, divs=divs)

print("\n=== Scénáře (cíl 12/2028 = P/E × EPS 2029E) ===")
ws, wd = 0.0, 0.0
for k, s in SC.items():
    r = model(s); s['r'] = r
    ws += s['p'] * r['tgt']; wd += s['p'] * r['divs']
    y = r['y']
    tr = r['tgt'] / price - 1
    trd = (r['tgt'] + r['divs']) / price - 1
    print(f"{k} (p={s['p']:.0%}): tržby 27/28/29 {y[0]['rev']/1000:.1f}/{y[1]['rev']/1000:.1f}/{y[2]['rev']/1000:.1f} mld., "
          f"PRO 2029 {y[2]['pro']/1000:.1f} mld. ({s['margin'][2]:.1%}), EPS 27/28/29 {y[0]['eps']:.2f}/{y[1]['eps']:.2f}/{y[2]['eps']:.2f}, "
          f"akcie 2029 {y[2]['sh']:.0f} mil.")
    print(f"   → P/E {s['pe']}x → cíl {r['tgt']:.0f} EUR ({tr:+.0%}; s dividendami {r['divs']:.0f} EUR {trd:+.0%}, p. a. {(1+trd)**(1/H)-1:+.1%})")
ret = ws / price - 1
retd = (ws + wd) / price - 1
pa = (1 + retd) ** (1 / H) - 1
print(f"Vážený cíl {ws:.0f} EUR → {ret:+.1%} bez dividend, {retd:+.1%} s dividendami za {H:.2f} r. = {pa:+.1%} p. a.")
print(f"Cena pro +50 % k váženému cíli (hranice Buy, bez dividend): {ws/1.5:.0f} EUR")
for rr in (0.09, 0.10, 0.11):
    print(f"Cena, při které vážený výnos (vč. dividend) = {rr:.0%} p. a.: {(ws + wd)/(1+rr)**H:.0f} EUR")
for px in (350.0, 450.0):
    print(f"  při ceně {px:.0f} EUR: vážený výnos {((ws + wd)/px)**(1/H)-1:+.1%} p. a. ({ws/px-1:+.0%} bez dividend)")
rets = [s['r']['tgt'] / price - 1 for s in SC.values()]
mu = sum(s['p'] * x for s, x in zip(SC.values(), rets))
sd = sum(s['p'] * (x - mu) ** 2 for s, x in zip(SC.values(), rets)) ** 0.5
print(f"Směrodatná odchylka výnosu za horizont: {sd:.0%}")

print("\n=== Citlivost ===")
for probs in ((0.40, 0.45, 0.15), (0.35, 0.50, 0.15), (0.25, 0.50, 0.25), (0.20, 0.55, 0.25)):
    w = sum(p * SC[n]['r']['tgt'] for p, n in zip(probs, ('bear', 'base', 'bull')))
    d = sum(p * SC[n]['r']['divs'] for p, n in zip(probs, ('bear', 'base', 'bull')))
    print(f"  P {probs}: vážený cíl {w:.0f} EUR, {((w + d)/price)**(1/H)-1:+.1%} p. a.")
for pe in (16.0, 17.0, 19.0, 21.0):
    print(f"  base s P/E {pe}x: {model(SC['base'], pe=pe)['tgt']:.0f} EUR")
for ms in (-0.01, +0.01):
    print(f"  base s marží {ms*100:+.0f} p. b.: {model(SC['base'], margin_shift=ms)['tgt']:.0f} EUR")
for pe in (12.0, 16.0):
    print(f"  bear s P/E {pe}x: {model(SC['bear'], pe=pe)['tgt']:.0f} EUR")

# ---------------- DCF (FCFF) ----------------
print("\n=== DCF (FCFF, base provozní trajektorie, explicitně 2027–2035) ===")
def dcf(g_path, m_path, wacc, g_term, tax=0.28, conv=0.90, start=rev26):
    """FCFF = PRO × (1 − daň) × konverze (capex nad odpisy, zásoby; LVMH FCF/NOPAT ~0,9 v 2025)."""
    rev, pv = start, 0.0
    for t, (g, m) in enumerate(zip(g_path, m_path), start=1):
        rev *= (1 + g)
        fcf = rev * m * (1 - tax) * conv
        pv += fcf / (1 + wacc) ** t
    tv = fcf * (1 + g_term) / (wacc - g_term) / (1 + wacc) ** len(g_path)
    return pv + tv, tv / (pv + tv)
g_base = [0.02, 0.05, 0.05, 0.05, 0.05, 0.045, 0.04, 0.04, 0.035]
m_base = [0.215, 0.225, 0.23, 0.23, 0.23, 0.23, 0.23, 0.23, 0.23]
for wacc in (0.075, 0.085, 0.095):
    v, tvs = dcf(g_base, m_base, wacc, 0.03)
    eq = v - net_debt - mi_commit - mi_equity
    print(f"  WACC {wacc:.1%}, g 3 %: EV {v/1000:.0f} mld., vlastní kapitál {eq/1000:.0f} mld. = {eq/shares0:.0f} EUR/akcii (TV {tvs:.0%} hodnoty)"
          f" → posunuto k 12/2028 (× (1+WACC)^H − dividendy 26): {eq/shares0*(1+wacc)**H-26:.0f} EUR")
g_bear = [-0.03, 0.01, 0.02, 0.03, 0.03, 0.03, 0.03, 0.03, 0.03]
m_bear = [0.195, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19]
v, _ = dcf(g_bear, m_bear, 0.085, 0.025, tax=0.31)
print(f"  bear trajektorie (WACC 8,5 %, g 2,5 %, daň 31 %): {(v - net_debt - mi_commit - mi_equity)/shares0:.0f} EUR/akcii")

# ---------------- Reverse DCF ----------------
print("\n=== Reverse DCF (dnešní EV, WACC 8,5 %, g_term 3 %, daň 28 %, konverze 0,9) ===")
def solve_growth(margin, wacc=0.085, g_term=0.03, tax=0.28):
    lo, hi = -0.10, 0.20
    for _ in range(80):
        mid = (lo + hi) / 2
        v, _ = dcf([mid] * 9, [margin] * 9, wacc, g_term, tax=tax)
        lo, hi = (mid, hi) if v < ev else (lo, mid)
    return mid
def solve_margin(g, wacc=0.085, g_term=0.03, tax=0.28):
    lo, hi = 0.05, 0.40
    for _ in range(80):
        mid = (lo + hi) / 2
        v, _ = dcf([g] * 9, [mid] * 9, wacc, g_term, tax=tax)
        lo, hi = (mid, hi) if v < ev else (lo, mid)
    return mid
for m in (0.19, 0.21, 0.23):
    print(f"  při marži PRO {m:.0%}: cena implikuje růst tržeb {solve_growth(m):+.1%} ročně 2027–2035")
for g in (0.0, 0.03):
    print(f"  při růstu {g:.0%} ročně: cena implikuje marži PRO {solve_margin(g):.1%}")
for wacc in (0.075, 0.095):
    print(f"  WACC {wacc:.1%}, marže 21 %: implikovaný růst {solve_growth(0.21, wacc=wacc):+.1%}")
print(f"  pro srovnání: tržby 2017→2025 {(80807/42636)**(1/8)-1:+.1%} ročně reportovaně (Quartr, vč. akvizice Tiffany), PRO marže 2025 22,0 %, provozní marže 2023 26,2 % (Quartr)")

# ---------------- Dopad na portfolio ----------------
print("\n=== Dopad scénářů na portfolio Tomáše (váha 3,5 %, tools/portfolio.py 4. 12.) ===")
w = 0.035
for k, s in SC.items():
    print(f"  {k}: {w*(s['r']['tgt']/price-1)*100:+.1f} p. b. portfolia (bez dividend)")
for nw in (0.05,):
    print(f"  při váze {nw:.0%}: bear {nw*(SC['bear']['r']['tgt']/price-1)*100:+.1f} p. b., base {nw*(SC['base']['r']['tgt']/price-1)*100:+.1f} p. b., bull {nw*(SC['bull']['r']['tgt']/price-1)*100:+.1f} p. b.")
