"""COIN deep dive v1 (26. 12. 2026) - scenare k 12/2028, citlivost na krypto a sazby, reverse DCF, latka a hranice Buy.
Spusteni: python3 companies/COIN/valuation-v1.py
Vstupy (zdroje v deep-dive-v1.md):
- cena 101,72 USD (close 24. 12. 2026, state/prices.json); USD/CZK 22,915
- akcie 264,756 mil. (A 223,722 + B 41,034) k 30. 9. 2026 (Quartr 10-Q / slides s. 38)
- hotovost 8,604 mld. USD, dluh (jistina) 6,0 mld., splatnosti 2028-2032 (Quartr slides s. 25, 10-Q s. 45)
- krypto drzene jako investice 2,22 mld. k 30. 9.; 50% pohyb cen = 1,1 mld. (Quartr); dnes odhad ~1,4 mld. [Odhad]
  (18 000 BTC x 49 043 USD = 0,88 mld. + ETH a dalsi; BTC 26. 12. podle Cryptonomist/Binance)
- 9M 2026: transakcni 755,8 + 599,2 + 590,2; S&S 583,5 + 555,1 + 570,2; ostatni 73,6 + 65,8 + 55,1 mil. (Quartr slides s. 30)
- Q4 2026 outlook: S&S 550-630 mil., transakcni ~165 mil. do 25. 10., upravene naklady 1 007-1 157 mil. (Quartr s. 27)
- upravene naklady 2025 4 282 mil., FY26 guidance 4 150-4 300 mil. (Quartr s. 28); SBC ~240 mil./Q
- transakcni naklady ~16-17 % cistych trzeb (Quartr s. 19, 23); amortizace nehmotnych aktiv 2027 ~142 mil. (10-Q s. 22)
- konsenzus: trzby 2026 5,15 mld., 2027 6,40 mld.; EPS 2027 ~2,49, 2028 4,03 (24/7 Wall St. 18. 12., Yahoo/24/7 14. 12.)
Vse ostatni jsou odhady [Odhad].
"""

P0 = 101.72
SH0 = 264.756         # mil. akcii
CASH, DEBT = 8.604, 6.0
CRYPTO = 1.4          # mld. USD, odhad dnesni hodnoty krypto investic
FX = 22.915

mcap = P0 * SH0 / 1000
netcash = CASH - DEBT
ev = mcap - netcash - CRYPTO
rev26 = (755.8 + 599.2 + 590.2 + 620) + (583.5 + 555.1 + 570.2 + 575) + (73.6 + 65.8 + 55.1 + 55)
rev26 /= 1000
ttm = (982.7 + 694.5 + 104.0 + 755.8 + 583.5 + 73.6 + 599.2 + 555.1 + 65.8 + 590.2 + 570.2 + 55.1) / 1000
adj_ebitda_ttm = (565.9 + 303.3 + 207.8 + 332.9) / 1000
print(f"Mcap {mcap:.2f} mld. USD | cista hotovost {netcash:.2f} | krypto ~{CRYPTO:.1f} | EV {ev:.2f} mld.")
print(f"Trzby TTM (Q4 25-Q3 26) {ttm:.2f} mld. | 2026E {rev26:.2f} mld. (Q4E: transakcni 620, S&S 575, ostatni 55)")
print(f"EV/trzby TTM {ev / ttm:.1f}x | EV/trzby 2026E {ev / rev26:.1f}x | Mcap/trzby 2026E {mcap / rev26:.1f}x")
print(f"Upravena EBITDA TTM {adj_ebitda_ttm:.2f} mld. -> EV/adj. EBITDA TTM {ev / adj_ebitda_ttm:.1f}x;"
      f" po odecteni SBC (~0,95 mld.) {ev / (adj_ebitda_ttm - 0.95):.0f}x")
print(f"Konsenzus EPS 2027 2,49 -> P/E {P0 / 2.49:.0f}x | EPS 2028 4,03 -> P/E {P0 / 4.03:.0f}x")
print(f"Michal: P&L {P0 / 166.21 - 1:+.1%} v USD | pozice 0,12578467 ks = {0.12578467 * P0 * FX:.0f} CZK")
print(f"Likvidita: 7,62 mil. ks (22. 12.) x {P0} = {7.617 * P0 / 1000:.2f} mld. USD/den = {7.617 / SH0:.2%} akcii")

# ---------------- Model zisku ----------------
TXE = 0.16       # transakcni naklady jako % cistych trzeb
AMORT = 0.14     # amortizace nehmotnych aktiv
INT = 0.08       # urokove naklady (0% konvertibilky + senior notes)
TAX = 0.23


def pnl(t, ss, oth, adjexp, sh):
    rev = t + ss + oth
    net = t + ss
    txe = TXE * net
    ebit = rev - txe - adjexp - AMORT
    ni = (ebit - INT) * (1 - TAX)
    sbc = 0.24 * adjexp        # SBC ~23-24 % upravenych nakladu (Q3 233/975)
    adj_ebitda = rev - txe - adjexp + sbc + 0.12
    return dict(rev=rev, ebit=ebit, ni=ni, eps=ni * 1000 / sh, adj_ebitda=adj_ebitda)


# scenare: roky 2027, 2028, 2029 -> (transakcni, S&S, ostatni, upravene naklady) v mld. USD
scen = {
    "bear": dict(p=0.30, sh=262, cash_crypto=3.0, evs=2.5, pe=None,
                 yrs=[(1.90, 2.05, 0.20, 3.75), (2.10, 1.95, 0.18, 3.65), (2.40, 2.00, 0.18, 3.70)],
                 why="BTC 30-45 tis. cely 2027 (MS bear 25-31 tis.), spor o postkvantovy soft fork, objemy -20 % (KBW), "
                     "Fed zacne snizovat koncem 2027, tlak na USDC odmeny (OCC case-by-case); EV/trzby 2,5x = dno 2022-23"),
    "base": dict(p=0.50, sh=258, cash_crypto=4.0, evs=4.0, pe=40,
                 yrs=[(2.45, 2.30, 0.21, 3.95), (3.10, 2.45, 0.22, 4.15), (3.50, 2.55, 0.23, 4.30)],
                 why="BTC 65-80 tis. koncem 2027, ~90 tis. po halvingu 2028; Q4 run-rate transakci drzi, rostou predikcni trhy "
                     "a derivaty; USDC mirne roste, sazby od 2028 dolu; nasobek EV/trzby ~dnesni (4,0x), P/E 40x fwd"),
    "bull": dict(p=0.20, sh=255, cash_crypto=6.0, evs=6.0, pe=35,
                 yrs=[(3.40, 2.60, 0.23, 4.35), (5.20, 2.95, 0.25, 4.80), (5.60, 3.10, 0.26, 5.00)],
                 why="postkvantovy BIP dohodnut 2027, navrat toku do ETF, BTC nove ATH >125 tis. v 2028 (halvingovy cyklus), "
                     "CLARITY/agentni regulace jasno; transakcni 2028 nad 2024 (4,0 mld.), pod 2021 (6,8 mld.)"),
}

res = {}
for k, s in scen.items():
    print(f"\n{k.upper()} (p={s['p']:.0%}): {s['why']}")
    for y, row in zip((2027, 2028, 2029), s["yrs"]):
        r = pnl(*row, s["sh"])
        print(f"   {y}: trzby {r['rev']:.2f} mld. | upr. EBITDA {r['adj_ebitda']:.2f} | EBIT {r['ebit']:.2f} | EPS {r['eps']:.2f}")
    r29 = pnl(*s["yrs"][2], s["sh"])
    px_evs = (s["evs"] * r29["rev"] + s["cash_crypto"]) * 1000 / s["sh"]
    if s["pe"]:
        px_pe = s["pe"] * r29["eps"] + s["cash_crypto"] * 1000 / s["sh"]
        t = (px_evs + px_pe) / 2
        print(f"   cil 12/2028: EV/trzby 2029E {s['evs']}x -> {px_evs:.0f} USD | P/E {s['pe']}x EPS 2029E -> {px_pe:.0f} USD"
              f" | prumer {t:.0f} USD")
    else:
        t = px_evs
        print(f"   cil 12/2028: EV/trzby 2029E {s['evs']}x + hotovost/krypto {s['cash_crypto']} mld. -> {t:.0f} USD"
              f" (P/E nema smysl, EPS ~{r29['eps']:.2f})")
    print(f"   implikovana EV/upr. EBITDA 2029E: {(t * s['sh'] / 1000 - s['cash_crypto']) / r29['adj_ebitda']:.1f}x")
    r2 = t / P0 - 1
    res[k] = t
    print(f"   vynos {r2:+.0%} za 2 roky | {(1 + r2) ** 0.5 - 1:+.1%} p. a.")

w = sum(scen[k]["p"] * res[k] for k in scen)
print(f"\nVazeny cil 12/2028 {w:.0f} USD | {w / P0 - 1:+.1%} za 2 roky | {(w / P0) ** 0.5 - 1:+.1%} p. a.")
for h in (0.14, 0.16, 0.18):
    print(f"   cena pro latku {h:.0%} p. a.: {w / (1 + h) ** 2:.0f} USD")
print(f"   hranice Buy (+50 % vazene za 2 roky): {w / 1.5:.0f} USD | +100 %: {w / 2:.0f} USD")
for who, wt in (("Michal 1,8 %", 0.018), ("Michal po redukci 1,0 %", 0.010)):
    print(f"   dopad na portfolio ({who}): " + ", ".join(
        f"{k} {wt * (res[k] / P0 - 1) * 100:+.2f} p. b." for k in scen))

print("\nCitlivost na pravdepodobnosti:")
for pb, pm, pu in ((0.40, 0.45, 0.15), (0.35, 0.45, 0.20), (0.30, 0.50, 0.20), (0.25, 0.50, 0.25), (0.20, 0.50, 0.30)):
    tot = pb * res["bear"] + pm * res["base"] + pu * res["bull"]
    print(f"   {pb:.0%}/{pm:.0%}/{pu:.0%}: {tot:.0f} USD, {(tot / P0) ** 0.5 - 1:+.1%} p. a.")

print("\nCitlivost na nasobky (EV/trzby bear/base/bull +-1x, P/E +-5x):")
for d_evs, d_pe in ((-1.0, -5), (0, 0), (1.0, 5)):
    tot = 0.0
    for k, s in scen.items():
        r29 = pnl(*s["yrs"][2], s["sh"])
        a = ((max(s["evs"] + d_evs, 1.5)) * r29["rev"] + s["cash_crypto"]) * 1000 / s["sh"]
        if s["pe"]:
            b = (s["pe"] + d_pe) * r29["eps"] + s["cash_crypto"] * 1000 / s["sh"]
            a = (a + b) / 2
        tot += s["p"] * a
    print(f"   EV/S {d_evs:+.0f}x, P/E {d_pe:+d}x: vazeny {tot:.0f} USD, {(tot / P0) ** 0.5 - 1:+.1%} p. a.")

# ---------------- Citlivost zisku na krypto a sazby (base 2027) ----------------
print("\nCitlivost EPS 2027 (base) na transakcni trzby a sazby:")
b27 = scen["base"]["yrs"][0]
for chg in (-0.30, -0.20, -0.10, 0.10, 0.20, 0.30):
    r = pnl(b27[0] * (1 + chg), b27[1], b27[2], b27[3], 258)
    print(f"   transakcni {chg:+.0%} ({b27[0] * (1 + chg):.2f} mld.): EPS {r['eps']:.2f}"
          f" (base {pnl(*b27, 258)['eps']:.2f})")
# stablecoin trzby Q3 307 mil./Q pri Fed funds ~3,9 % (pred zarijovym a prosincovym hikem ~3,75-4,0 %) [Odhad]
per_pp = 307 * 4 / 3.9
print(f"   stablecoin trzby ~{per_pp:.0f} mil. USD rocne na 1 p. b. sazby -> +-25 bp = +-{per_pp / 4:.0f} mil.,"
      f" EPS +-{per_pp / 4 * (1 - TAX) / 258:.2f} USD")
print("   KBW (22. 12.): -20 % aktivity v digitalnich aktivech = -37 % EBITDA 2027 (provozni paka)")

# ---------------- Reverse DCF ----------------
# Owner earnings = upraveny cisty zisk (po SBC). Trzby 2026E rostou g v letech 2027-2031, marze roste linearne
# z ~3 % (2026E upr. zisk ~0,15 mld. / 5,1) na zralou marzi m v 2030, pak terminal 4 %. Pricist hotovost+krypto 4,0 mld.
def equity_value(g, r, m=0.20, g_term=0.04, rev0=rev26, cash=netcash + CRYPTO):
    pv, rev = 0.0, rev0
    margins = [0.06, 0.11, 0.16, m, m]
    for t in range(1, 6):
        rev *= 1 + g
        pv += rev * margins[t - 1] / (1 + r) ** t
    tv = rev * m * (1 + g_term) / (r - g_term)
    return pv + tv / (1 + r) ** 5 + cash


def solve(fn, lo, hi, target):
    for _ in range(100):
        mid = (lo + hi) / 2
        if fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return mid


print("\nReverse DCF (upr. cisty zisk po SBC, zrala marze 20 % od 2030, terminal 4 %):")
for r in (0.12, 0.14, 0.16, 0.18):
    g = solve(lambda x: equity_value(x, r), -0.2, 0.6, mcap)
    rev31 = rev26 * (1 + g) ** 5
    print(f"   naklad kapitalu {r:.0%}: trh implikuje rust trzeb {g:+.1%} rocne 2027-31 -> trzby 2031 {rev31:.1f} mld. USD")
for m in (0.15, 0.25):
    g = solve(lambda x: equity_value(x, 0.16, m=m), -0.2, 0.6, mcap)
    print(f"   pri zrale marzi {m:.0%} a 16 %: rust {g:+.1%} rocne -> trzby 2031 {rev26 * (1 + g) ** 5:.1f} mld.")
print("   srovnani: trzby 2021 7,84 / 2024 6,56 / 2025 7,18 mld. USD (Quartr); adj. cisty zisk 2025 1,16 mld. = 16 % trzeb")

# jednoducha kontrola: jaky EPS 2030 trh implicitne chce pri 16 % a P/E 20-25x
for pe in (20, 25):
    print(f"   cena 101,72 x 1,16^4 / {pe}x -> potrebny EPS 2030 ~{P0 * 1.16 ** 4 / pe:.1f} USD")

# ---------------- Peers ----------------
print("\nPeers (fwd P/E) a implikovana cena COIN na EPS 2027 konsenzu 2,49 / base 2027:")
base27 = pnl(*scen["base"]["yrs"][0], 258)["eps"]
for name, pe in (("CME 23,7x", 23.7), ("HOOD 25,0x", 25.0), ("IBKR 26,5x", 26.5), ("COIN 5Y prumer 28x", 28.0)):
    print(f"   {name}: {pe * 2.49:.0f} USD na konsenzus | {pe * base27:.0f} USD na muj base 2027 (EPS {base27:.2f})")
print(f"Konsenzus PT 160-180 USD vs cena: {160 / P0 - 1:+.0%} az {179.59 / P0 - 1:+.0%}")
