# NU valuace v2 – 14. 12. 2026 (navazuje na valuation-v1.py z 26. 11. 2026)
# Spouštěč: Investor Day 8. 12. 2026 (cíle 2031 přes cyklus, buyback 2 mld. USD do konce 2027).
# Horizont beze změny: cíl k 11/2028 na forward zisk 2029E (P/E), kontrola přes P/B vs. ROE.
# Změny proti v1: cena 12,62 (close 11. 12., state/prices.json), počet akcií snížený o buybacky
# (scénářově), pravděpodobnosti 20/55/25, kontrola proti „management case“ 2031 a Itaú BBA.
# Vstupy beze změny z v1: vlastní kapitál Q3 2026 14,345 mld. USD (Quartr slide 32), zisk po
# kvartálech (Quartr), goodwill + nehmotná aktiva YE2025 (20-F), 4,84 mld. akcií (StockAnalysis).
# Všechny výstupy jsou [Odhad], pokud není uvedeno jinak.

price = 12.62            # close 11. 12. 2026 (state/prices.json; MarketBeat 11. 12.: ~12,62, předchozí close 12,23)
price_v1 = 12.36         # close 25. 11. 2026 (v1)
shares = 4.84            # mld. akcií (StockAnalysis; nejisté, zda už odráží celý 1. buyback – 78,6 mil. ks podle Yahoo 12. 12.)
equity_q3 = 14.345       # mld. USD, Q3 2026
gw_int = 0.4094 + 0.6017
tbv = equity_q3 - gw_int
ni_q = {'Q4 25': 0.8948, 'Q1 26': 0.8714, 'Q2 26': 1.0611, 'Q3 26': 1.0916}
ni_ttm = sum(ni_q.values())
mcap = price * shares

print("=== Snapshot (12,62 USD) ===")
print(f"Mcap {mcap:.1f} mld. USD | P/E TTM {mcap/ni_ttm:.1f}x | P/B {mcap/equity_q3:.2f}x | P/TBV {mcap/tbv:.2f}x")
cons = {'2026 adj': 0.93, '2027': 1.18, '2028': 1.51}
for k, v in cons.items():
    print(f"  P/E konsenzus {k}: {price/v:.1f}x")
print(f"Buyback 2 mld. USD = {2.0/mcap:.1%} market capu; při ceně 12,62 = {2.0/price*1000:.0f} mil. akcií ({2.0/price/shares:.1%})")

# ---------- RSI 14 (Wilder) – closy v1 + doplněné closy z git historie state/prices.json ----------
# Chybí 2. 12. a 7. 12. (nedohledány), 3. a 4. 12. jsou vnitrodenní kotace → nízká jistota.
closes = [14.73, 14.56, 14.51, 15.09, 15.05, 14.73, 15.16, 12.59, 12.40, 11.97, 12.05, 11.61,
          11.62, 11.61, 11.99, 11.74, 12.03, 12.36, 12.08, 12.32, 11.83, 13.22, 12.68, 12.33,
          12.08, 11.82, 11.27, 11.80, 12.36 / 1.042, 12.36,
          12.92, 12.90, 12.90, 12.30, 11.98, 12.01, 13.03, 12.23, 12.62]
ch = [b - a for a, b in zip(closes[:-1], closes[1:])]
g = [max(c, 0) for c in ch]; l = [max(-c, 0) for c in ch]
ag = sum(g[:14]) / 14; al = sum(l[:14]) / 14
for i in range(14, len(ch)):
    ag = (ag * 13 + g[i]) / 14; al = (al * 13 + l[i]) / 14
print(f"RSI14 (Wilder, do 11. 12., s mezerami): {100 - 100/(1 + ag/al):.1f}")

# ---------- Reverse excess-return (residual income) – stejný model jako v1 ----------
def ri_value(roe_T, ke, gT=0.05, roe0=0.30, g0=0.25, n=10, bv0=equity_q3, sh=shares):
    bv = bv0; val = bv0
    for t in range(1, n + 1):
        roe = roe0 + (roe_T - roe0) * (t - 1) / (n - 1)
        gr = g0 + (gT - g0) * (t - 1) / (n - 1)
        val += (roe - ke) * bv / (1 + ke) ** t
        bv *= 1 + gr
    tv = (roe_T - ke) * bv / (ke - gT) / (1 + ke) ** n
    return (val + tv) / sh

def solve_roe(ke, p=price, **kw):
    lo, hi = 0.0, 0.8
    for _ in range(100):
        mid = (lo + hi) / 2
        if ri_value(mid, ke, **kw) > p: hi = mid
        else: lo = mid
    return mid

print("\n=== Reverse excess-return: trvalé ROE implikované cenou ===")
for ke in (0.12, 0.13, 0.14, 0.15):
    print(f"  ke {ke:.0%}: ROE_T {solve_roe(ke):.1%} při 12,62 (v1 při 12,36: {solve_roe(ke, p=price_v1):.1%})")
# Varianta „kapitálově disciplinovaná“: buybacky drží růst knihy níž (18 % → 5 %), ROE začíná na 32 %
for ke in (0.13, 0.14):
    print(f"  buyback varianta (kniha 18 % → 5 %, ROE0 32 %), ke {ke:.0%}: ROE_T {solve_roe(ke, g0=0.18, roe0=0.32):.1%}")
print(f"  ilustrace: ROE 40 % trvale (cíl 2031), kniha 18 % → 5 %, ke 14 % → {ri_value(0.40, 0.14, g0=0.18, roe0=0.32):.2f} USD")
print(f"  ilustrace: ROE 30 % trvale, kniha 18 % → 5 %, ke 14 % → {ri_value(0.30, 0.14, g0=0.18, roe0=0.32):.2f} USD")
print(f"  ilustrace: ROE 22 % (Itaú), ke 14 % → {ri_value(0.22, 0.14):.2f} USD")

# ---------- Justified P/B (Gordon): P/B = (ROE − g) / (ke − g) ----------
print("\n=== Justified P/B (ROE − g)/(ke − g) vs. dnešní P/B ===")
for roe in (0.25, 0.30, 0.40):
    row = []
    for g_ in (0.06, 0.08):
        for ke in (0.13, 0.15):
            row.append(f"g {g_:.0%} ke {ke:.0%}: {(roe-g_)/(ke-g_):.1f}x")
    print(f"  ROE {roe:.0%}: " + " | ".join(row))
print(f"  dnešní P/B {mcap/equity_q3:.2f}x, P/TBV {mcap/tbv:.2f}x")

# ---------- Kontrola proti Investor Day („management case“) ----------
# Itaú BBA (Seu Dinheiro / Brazil Journal 9. 12.): cíle implikují zisk 2031 ~10,8 mld. USD,
# o 32 % nad jejich odhadem (→ ~8,2 mld.), Itaú BBA 2026E 4,2 mld.
ni26 = sum(list(ni_q.values())[1:]) + 1.05   # 9M 2026 + Q4E 1,05 mld. (jako v1)
print(f"\n=== Kontrola 2031 (zisk 2026E {ni26:.2f} mld.) ===")
for name, ni31 in (('management case (Itaú BBA výpočet)', 10.8), ('Itaú BBA vlastní', 10.8 / 1.32)):
    cagr = (ni31 / ni26) ** (1 / 5) - 1
    sh30 = shares * 1.005 ** 4 - 3.0 / 16   # ~3 mld. buybacků do 2030 za ~16 USD
    for pe, ke in ((10, 0.15), (12, 0.15), (12, 0.17)):
        v30 = ni31 / sh30 * pe            # cena koncem 2030 na forward zisk 2031
        v0 = v30 / (1 + ke) ** 4
        print(f"  {name}: zisk 2031 {ni31:.1f} mld. (CAGR 26–31 {cagr:.1%}), P/E {pe}x, ke {ke:.0%} → dnešní hodnota {v0:.2f} USD")

# ---------- Scénáře ----------
H = 1.96   # 14. 12. 2026 → 11/2028
base_sh = shares * 1.005 ** 2   # SBC ředění ~0,5 %/rok
sc = {
    # zisk 2027/28/29 (mld. USD), forward P/E v 11/2028, buybacky do 11/2028 (mld. USD) a průměrná cena
    'bear': dict(p=0.20, ni=(3.8, 4.1, 4.6), pe=8.5, bb=1.0, bb_px=10.0),
    'base': dict(p=0.55, ni=(4.9, 5.9, 7.0), pe=12.0, bb=2.0, bb_px=14.0),
    'bull': dict(p=0.25, ni=(5.4, 6.9, 8.6), pe=15.0, bb=3.0, bb_px=18.0),
}
print(f"\n=== Scénáře (H = {H} r., zisk 2026E {ni26:.2f} mld., akcie před buybacky {base_sh:.3f} mld.) ===")
ws = 0
for k, s in sc.items():
    n27, n28, n29 = s['ni']
    sh28 = base_sh - s['bb'] / s['bb_px']
    eps29 = n29 / sh28
    tgt = eps29 * s['pe']
    s['t'] = tgt; s['sh'] = sh28
    bv26 = equity_q3 + 1.05
    bv27 = bv26 + n27 - s['bb'] * 0.6; bv28 = bv27 + n28 - s['bb'] * 0.4
    roe28 = n28 / ((bv27 + bv28) / 2)
    pb = tgt * sh28 / bv28
    cagr = (n29 / ni26) ** (1 / 3) - 1
    ws += s['p'] * tgt
    print(f"{k} ({s['p']:.0%}): zisk 27/28/29 {n27}/{n28}/{n29} (CAGR {cagr:.0%}) | akcie 11/28 {sh28:.3f} "
          f"(buyback {s['bb']} mld. za ~{s['bb_px']}) | EPS29 {eps29:.2f} × {s['pe']}x = {tgt:.2f} USD "
          f"({tgt/price-1:+.0%}, p. a. {(tgt/price)**(1/H)-1:+.1%}) | ROE 28 {roe28:.0%}, P/B v cíli {pb:.1f}x")
ret = ws / price - 1
print(f"Vážený cíl {ws:.2f} USD → {ret:+.1%} za {H} r., {(1+ret)**(1/H)-1:+.1%} p. a.")

# Rozklad změny proti v1 (17,10 USD, 25/50/25)
v1 = {'bear': 7.96, 'base': 17.10, 'bull': 26.26}
w_v1p_v2t = 0.25 * sc['bear']['t'] + 0.50 * sc['base']['t'] + 0.25 * sc['bull']['t']
print(f"  efekt buybacků (cíle v2, váhy v1 25/50/25): {w_v1p_v2t:.2f} USD vs. v1 17,10")
print(f"  efekt vah (20/55/25): {ws:.2f} USD")

def wtd(pb, pm, pu):
    return pb * sc['bear']['t'] + pm * sc['base']['t'] + pu * sc['bull']['t']
for probs in ((0.25, 0.50, 0.25), (0.15, 0.55, 0.30), (0.30, 0.50, 0.20), (0.20, 0.50, 0.30)):
    w = wtd(*probs)
    print(f"  citlivost P {probs}: vážený cíl {w:.2f} USD, {(w/price)**(1/H)-1:+.1%} p. a.")
print(f"Cena pro +50 % k váženému cíli (hranice Buy): {ws/1.5:.2f} USD")
for r in (0.14, 0.16, 0.17):
    print(f"Cena, při které vážený výnos = {r:.0%} p. a.: {ws/(1+r)**H:.2f} USD")
for H2 in (1.5, 3.0):
    print(f"  p. a. při H = {H2} (stejný cíl): {(1+ret)**(1/H2)-1:+.1%}")

# ---------- Citlivost na BRL (beze změny metodiky v1) ----------
for fx in (-0.10, +0.05):
    print(f"BRL {fx:+.0%} vůči USD → zisk v USD ≈ {0.8*fx:+.1%} (base cíl ≈ {sc['base']['t']*(1+0.8*fx):.2f} USD)")

# ---------- Dopad na portfolio ----------
for who, w in (('Tomáš', 0.058), ('Michal', 0.036)):
    print(f"{who} (váha {w:.1%}): bear ubere ~{w*(sc['bear']['t']/price-1)*-100:.1f} pb, base přidá ~{w*(sc['base']['t']/price-1)*100:.1f} pb portfolia")
