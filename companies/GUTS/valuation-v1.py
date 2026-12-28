"""GUTS (Fractyl Health) deep dive v1 (28. 12. 2026) - snapshot, cash runway a covenant, EV dnes,
pravdepodobnostni strom (12M data REMAIN-1 x financovani x FDA/launch) s explicitnim redenim,
agregace do bear/base/bull, vazeny vynos vs. pozadovany, hranice Buy, citlivosti, reverse check
(jakou pravdepodobnost bullu trh cenou implikuje) a dopad na Tomasovo portfolio.
Spusteni: python3 companies/GUTS/valuation-v1.py   (bez sitovych volani)

Vstupy (zdroje v deep-dive-v1.md):
- cena 0,6892 USD (close 24. 12. 2026, massive.com; state/prices.json ma jeste 0,6807 = close 23. 12.)
- 13 264 987 akcii (10-Q 3Q26, po reverse splitu 1:12 z 2. 10. 2026)
- hotovost 31,515 mil. USD k 30. 9. 2026 (+4,255 mil. restricted, nedostupna), 9M provozni cash burn 54,086 mil.
- 2023 Notes: fair value 29,647 mil., jistina 30 mil. + PIK (6 % uroku kapitalizovano do 9/2024),
  exit fee 6 % z 45 mil. + PIK, urok max(prime + 5,5 %; 13,25 %), splatky 1,5 %/mes. od 30. 9. 2027,
  splatnost 7. 9. 2028, covenant min. likvidita 10 mil. USD, zajisteno temer vsemi aktivy vc. IP
- warranty Tranche B 1 762 250 ks @ 12,60 USD (do 3. 10. 2030), opce 1 581 090 ks (vesmes hluboko OTM)
- guidance: runway do 2Q27, provozni burn ~8 mil./q do konce 2Q27, severance ~2 mil. ve 4Q26,
  De Novo podani koncem 4Q26 (kompletni balik s 12M daty v 1Q27), FDA koncem 2027, launch zacatkem 2028
- Investor day 9/2026: 1 600-3 000 vykonu 2028, 5 000-10 000 v 2029, ASP 10-30 tis. USD, break-even pri
  2 750 vykonech/q pri 10 tis. USD, hruba marze ~80 %
- Apollo Endosurgery -> Boston Scientific (11/2022): 615 mil. USD pri trzbach 2022 ~76 mil. (~8x)
Vse ostatni jsou odhady [Odhad].
"""

P0 = 0.6892          # USD, close 24. 12. 2026
S0 = 13.265          # mil. akcii
CASH_3Q = 31.515     # mil. USD
BURN_9M = 54.086
NOTES_FV = 29.647
PIK = 1.9            # mil. USD, odhad kapitalizovaneho PIK (6 % p. a. z 30 mil. cca 9/2023-9/2024) [Odhad]
PRINCIPAL = 30.0 + PIK
EXIT_FEE = 0.06 * (45.0 + PIK)
DEBT_CLAIM = PRINCIPAL + EXIT_FEE
COVENANT = 10.0
H = 2.0              # horizont v letech (do 12/2028)

mcap = P0 * S0
print("=== Snapshot ===")
print(f"Market cap {mcap:.2f} mil. USD ({S0:.3f} mil. akcii x {P0} USD)")
print(f"Dluh: jistina vc. PIK ~{PRINCIPAL:.1f} + exit fee ~{EXIT_FEE:.1f} = narok veritele ~{DEBT_CLAIM:.1f} mil. USD "
      f"(fair value v 10-Q {NOTES_FV:.1f})")

# ---------------- Runway a covenant ----------------
q4_burn = 14.5       # 3Q26 ~16 mil. (9M 54,1 - 1H 38,1), restrukturalizace od 11/2026, severance ~2 mil. [Odhad]
q1_burn = 11.0       # 1Q27E: dobeh studie, nizsi headcount [Odhad]
q2_burn = 9.0        # 2Q27E: k ~8 mil. do konce 2Q27 (guidance) [Odhad]
Q1_26_CFO = 22.477   # 1Q26 provozni cash flow (Quartr)
q2q3 = BURN_9M - Q1_26_CFO   # 2Q+3Q26 dohromady; management: 3Q26 "tesne pod 16 mil."
q3_burn = q2q3 / 2
cash_4q = CASH_3Q - q4_burn
cash_1q = cash_4q - q1_burn
cash_2q = cash_1q - q2_burn
print("\n=== Runway a covenant (min. likvidita 10 mil. USD) ===")
print(f"2Q+3Q26 provozni burn {q2q3:.1f} mil., tj. ~{q3_burn:.1f} mil. za kvartal (9M {BURN_9M} - 1Q {Q1_26_CFO})")
print(f"Hotovost 12/2026E {cash_4q:.1f} | 3/2027E {cash_1q:.1f} | 6/2027E {cash_2q:.1f} mil. USD")
weeks_to_cov = (cash_4q - COVENANT) / q1_burn * 13
print(f"Pod covenant 10 mil. zhruba po {weeks_to_cov:.0f} tydnech 2027, tj. ~{'unor-brezen' if weeks_to_cov < 11 else 'brezen'} 2027 "
      f"-> financovani nebo waiver nejspis PRED/okolo 12M dat (posledni randomizace 2/2026 -> 52. tyden ~2/2027)")
ev_now_30_9 = mcap + DEBT_CLAIM - CASH_3Q
ev_now_12 = mcap + DEBT_CLAIM - cash_4q
print(f"EV dnes: {ev_now_30_9:.1f} mil. (hotovost 30. 9.) / {ev_now_12:.1f} mil. USD (hotovost 12/2026E)")

need_opex = q1_burn + q2_burn + 2 * 8.5 + 4 * 12.0 + 2 * 10.0   # 1Q27 .. 2Q29 (launch 2028, break-even 5-8 q po launchi)
gp_offset = 6.0 + 12.0                                            # hruby zisk z prvnich trzeb 2028-1H29 (base) [Odhad]
need_total = need_opex - gp_offset - cash_4q
print(f"Potreba penez 1/2027 - break-even (~2029): provoz ~{need_opex - gp_offset:.0f} mil. - hotovost {cash_4q:.0f} = "
      f"~{need_total:.0f} mil.; pri splaceni dluhu (splatnost 9/2028) dalsich ~{DEBT_CLAIM:.0f} -> ~{need_total + DEBT_CLAIM:.0f} mil. USD "
      f"= {need_total / mcap:.0f}-{(need_total + DEBT_CLAIM) / mcap:.0f}x dnesni market cap")

# ---------------- Mechanika redeni ----------------


def financed_path(m1, r1, w1, ev_2028, r2, m2, netcash_2028, strike_mult=1.25, label=""):
    """Cena za dnesni akcii k 12/2028.
    m1  - pre-money 1. emise (mil. USD), r1 - objem 1. emise, w1 - warrant coverage (1,0 = 1 warrant na akcii), strike = 1,25x cena emise
    m2  - pre-money 2. emise (pocita s ITM warranty), r2 - objem 2. emise
    ev_2028 - EV k 12/2028, netcash_2028 - cista hotovost k 12/2028 po splaceni/refinancovani dluhu (bez vynosu z warrantu)
    """
    p1 = m1 / S0
    n1 = r1 / p1
    wn = w1 * n1
    strike = strike_mult * p1
    # prvni odhad: warranty ITM?
    for itm in (True, False):
        sh_pre2 = S0 + n1 + (wn if itm else 0.0)
        p2 = m2 / sh_pre2
        n2 = r2 / p2
        sh_tot = sh_pre2 + n2
        w_cash = wn * strike if itm else 0.0
        price = (ev_2028 + netcash_2028 + w_cash) / sh_tot
        if (price > strike) == itm:
            break
    if label:
        print(f"   {label}: emise 1 {r1:.0f} mil. @ {p1:.2f} USD (+{n1:.1f} mil. akcii, warranty {wn:.1f} mil. @ {strike:.2f}, "
              f"{'ITM' if itm else 'OTM'}) | emise 2 {r2:.0f} mil. @ {p2:.2f} (+{n2:.1f} mil.) | akcii celkem {sh_tot:.0f} mil. "
              f"({sh_tot / S0:.1f}x dnes) | EV {ev_2028:.0f} + cash {netcash_2028 + w_cash:.0f} -> {price:.2f} USD")
    return price


BASE = dict(p_data=0.85, p_fin=0.68, p_strat=0.10, p_fda=0.70, p_launch=0.50, m1=8.0, r1=30.0, w1=1.0,
            bull_rev29=55.0, bull_mult=4.0, slow_rev29=18.0, slow_mult=3.0, strat_ev=45.0)


def tree(a, verbose=False):
    p_pos = a["p_data"]
    p_fail_fin = 1 - a["p_fin"] - a["p_strat"]
    # koncove hodnoty (USD za dnesni akcii k 12/2028)
    v_d = 0.02    # 12M co-primary nesplnen / nejasny: wind-down, hotovost < narok zajisteneho veritele, zbytkova opce [Odhad]
    v_c = 0.03    # data OK, ale financovani se nesezene: restrukturalizace / Ch. 11 / prodej pod kontrolou veritele [Odhad]
    cash_at_deal = 5.0
    v_a = max(a["strat_ev"] - DEBT_CLAIM + cash_at_deal, 0) / (S0 + 0.3)   # prodej / partner v nouzi; +ITM opce
    if verbose:
        print(f"   strategicky prodej: EV {a['strat_ev']:.0f} - dluh {DEBT_CLAIM:.0f} + cash {cash_at_deal:.0f} -> {v_a:.2f} USD")
    v_bull = financed_path(a["m1"], a["r1"], a["w1"], a["bull_rev29"] * a["bull_mult"], 70.0, 150.0, 25.0,
                           label="bull (De Novo do 1H28, uhrady OK, dobry launch)" if verbose else "")
    v_slow = financed_path(a["m1"], a["r1"], a["w1"], a["slow_rev29"] * a["slow_mult"], 60.0, 50.0, 10.0,
                           label="pomaly launch (autorizace, ale slabe uhrady / adopce)" if verbose else "")
    v_delay = financed_path(a["m1"], a["r1"], a["w1"], 30.0, 25.0, 20.0, 0.0,
                            label="FDA zdrzeni (dalsi data / PMA), bez autorizace do 12/2028" if verbose else "")
    p_fin = p_pos * a["p_fin"]
    nodes = {
        "D: 12M data neprojdou": (1 - p_pos, v_d),
        "C: data OK, financovani selze": (p_pos * p_fail_fin, v_c),
        "A: strategicky prodej / partner v nouzi": (p_pos * a["p_strat"], v_a),
        "B1: financovano, De Novo + dobry launch": (p_fin * a["p_fda"] * a["p_launch"], v_bull),
        "B2: financovano, De Novo + pomaly launch": (p_fin * a["p_fda"] * (1 - a["p_launch"]), v_slow),
        "B3: financovano, FDA zdrzeni": (p_fin * (1 - a["p_fda"]), v_delay),
    }
    w = sum(p * v for p, v in nodes.values())
    assert abs(sum(p for p, _ in nodes.values()) - 1) < 1e-9
    return w, nodes


print("\n=== Pravdepodobnostni strom (base predpoklady) ===")
w, nodes = tree(BASE, verbose=True)
for k, (p, v) in nodes.items():
    print(f"   {k:45s} P {p:5.1%}  hodnota {v:5.2f} USD ({v / P0 - 1:+5.0%})  prispevek {p * v:.3f}")


def pa(x, h=H):
    return (x / P0) ** (1 / h) - 1 if x > 0 else -1.0


print(f"Vazena hodnota {w:.2f} USD = {w / P0 - 1:+.0%} za {H:.0f} roky = {pa(w):+.1%} p. a.")

# agregace do tri scenaru
groups = {"bear": ["D: 12M data neprojdou", "C: data OK, financovani selze", "B3: financovano, FDA zdrzeni"],
          "base": ["B2: financovano, De Novo + pomaly launch", "A: strategicky prodej / partner v nouzi"],
          "bull": ["B1: financovano, De Novo + dobry launch"]}
print("\n=== Tri scenare (agregace stromu, cil k 12/2028) ===")
for g, ks in groups.items():
    p = sum(nodes[k][0] for k in ks)
    v = sum(nodes[k][0] * nodes[k][1] for k in ks) / p
    print(f"   {g:5s}: P {p:5.1%}  cil {v:.2f} USD  ({v / P0 - 1:+.0%} za 2 roky, {pa(v):+.0%} p. a.)")

# laťka a hranice Buy
print("\n=== Pozadovany vynos a hranice Buy ===")
for r in (0.30, 0.35, 0.40):
    print(f"   lat'ka {r:.0%} p. a. -> potreba {(1 + r) ** H - 1:+.0%} za 2 roky -> cena pod {w / (1 + r) ** H:.2f} USD")
print(f"   hranice Buy (+50 % vazene za horizont): {w / 1.5:.2f} USD (dnes {P0}, tj. {w / 1.5 / P0 - 1:+.0%})")
print(f"   +100 % vazene: {w / 2:.2f} USD")

# reverse check: jakou P(B1) trh implikuje, kdyz ostatni vetve drzim v pomeru
print("\n=== Reverse check: jakou pravdepodobnost bullu cena implikuje ===")
rest = {k: v for k, v in nodes.items() if not k.startswith("B1")}
p_rest = sum(p for p, _ in rest.values())
v_rest = sum(p * v for p, v in rest.values()) / p_rest
v_b1 = nodes["B1: financovano, De Novo + dobry launch"][1]
p_impl = (P0 - v_rest) / (v_b1 - v_rest)
print(f"   cena {P0} implikuje P(bull) {p_impl:.1%} (muj odhad {nodes['B1: financovano, De Novo + dobry launch'][0]:.1%}); "
      f"ostatni vetve prumerne {v_rest:.2f} USD")

# citlivosti
print("\n=== Citlivosti (vazena hodnota, vynos p. a.) ===")


def sens(name, **kw):
    a = dict(BASE)
    a.update(kw)
    ww, _ = tree(a)
    print(f"   {name:55s} {ww:.2f} USD ({ww / P0 - 1:+.0%}, {pa(ww):+.1%} p. a.)")
    return ww


sens("P(12M data OK) 0,75", p_data=0.75)
sens("P(12M data OK) 0,92", p_data=0.92)
sens("P(financovani) 0,55, strateg. 0,08", p_fin=0.55, p_strat=0.08)
sens("P(financovani) 0,78, strateg. 0,12", p_fin=0.78, p_strat=0.12)
sens("pre-money 1. emise 5 mil. (emise pred daty, hluboky diskont)", m1=5.0)
sens("pre-money 1. emise 15 mil. (emise po dobrych datech)", m1=15.0)
sens("pre-money 1. emise 25 mil. (rally po datech)", m1=25.0)
sens("warrant coverage 0,5", w1=0.5)
sens("P(De Novo do 12/2028) 0,55", p_fda=0.55)
sens("P(dobry launch | autorizace) 0,35", p_launch=0.35)
sens("P(dobry launch | autorizace) 0,65", p_launch=0.65)
sens("bull: trzby 2029 80 mil., 5x (management stred)", bull_rev29=80.0, bull_mult=5.0)
sens("bull: trzby 2029 40 mil., 3x", bull_rev29=40.0, bull_mult=3.0)
sens("strategicky prodej za EV 80 mil.", strat_ev=80.0)
opt = sens("optimisticka kombinace (0,92 / 0,78 / M1 15 / launch 0,65)", p_data=0.92, p_fin=0.78, p_strat=0.12, m1=15.0, p_launch=0.65)
pes = sens("pesimisticka kombinace (0,75 / 0,55 / M1 5 / launch 0,35)", p_data=0.75, p_fin=0.55, p_strat=0.08, m1=5.0, p_launch=0.35)
print(f"   -> optimisticka kombinace dava {pa(opt):+.0%} p. a. ({'nad' if pa(opt) > 0.30 else 'pod'} spodni lat'kou 30 %), "
      f"pesimisticka {pa(pes):+.0%} p. a.")

# rozptyl
import math
mu = w
var = sum(p * (v - mu) ** 2 for p, v in nodes.values())
print(f"\nSmerodatna odchylka hodnoty {math.sqrt(var):.2f} USD = {math.sqrt(var) / P0:.0%} dnesni ceny; "
      f"P(ztrata > 50 %) = {sum(p for p, v in nodes.values() if v < 0.5 * P0):.0%}; "
      f"P(vic nez 2x) = {sum(p for p, v in nodes.values() if v > 2 * P0):.0%}")

# ---------------- Portfolio ----------------
QTY = 3.67107195
USDCZK = 22.915      # CNB 23. 12. 2026 (state/prices.json)
TOTAL_T = 143637     # CZK, tools/portfolio.py k 24. 12. 2026 (GUTS tam s 0,6807)
val = QTY * P0 * USDCZK
wgt = val / TOTAL_T
print("\n=== Tomasovo portfolio ===")
print(f"Pozice {QTY:.3f} ks x {P0} USD = {val:.0f} CZK = {wgt:.3%} portfolia (tools/portfolio.py pri 0,6807: 57 CZK, 0,04 %)")
gv = {}
for g, ks in groups.items():
    p = sum(nodes[k][0] for k in ks)
    gv[g] = sum(nodes[k][0] * nodes[k][1] for k in ks) / p
    print(f"   {g}: dopad na portfolio {wgt * (gv[g] / P0 - 1) * 100:+.3f} p. b.")
for target in (0.0025, 0.005):
    print(f"   pri vaze {target:.2%}: bear {target * (gv['bear'] / P0 - 1) * 100:+.2f} p. b., "
          f"bull {target * (gv['bull'] / P0 - 1) * 100:+.2f} p. b.")
