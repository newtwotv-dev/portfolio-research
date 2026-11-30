# IOVA valuace v1 – 30. 11. 2026
# Horizont ~2 roky (cíl k 11/2028: po finálních datech IOV-LUN-202, podání sBLA v NSCLC a nejspíš
# po rozhodnutí FDA o zrychleném schválení; FY2027 a Q3 2028 známé).
# Metoda: rNPV / DCF po indikacích (tržby × pravděpodobnost úspěchu). Cíl k 11/2028 = 50 % DCF
# (čistá hotovost 2028 + DCF FCF 2029+ při 11,5 %) + 50 % EV/tržby 2029E (násobek podle scénáře:
# bear 2,5× ~ Immunocore bez růstu, base 4,5× ~ dnešní EV/tržby 2027 konsenzu, bull 6,0×).
# Kontroly: rNPV dnes, reverse DCF, citlivosti.
# Vstupy (zdroje v deep-dive-v1.md, krok 14):
#  - cena 7,12 USD (close 27. 11. 2026, state/prices.json)
#  - akcie 462,655 mil. k 27. 10. 2026 (10-Q titulní strana); RSU 10,26 mil.; opce 17,00 mil.;
#    preferované akcie A+B 2,03 mil. as-converted (10-Q, s. 16 a 44)
#  - hotovost a investice 382,3 mil. USD k 30. 9. 2026, bez finančního dluhu (10-Q)
#  - guidance FY2026 410–420 mil. USD, 9M tržby 292,2 mil., hrubá marže Q3 ~60 % (bez D&A)
#  - 9M 2026: R&D 170,7 mil., SG&A 116,8 mil., D&A 27,5 mil., SBC 34,8 mil., capex 16,8 mil.
#  - zdražení Amtagvi +9 % a Proleukinu +7 % od 1. 1. 2027
# Všechny výstupy jsou [Odhad], pokud není uvedeno jinak. Částky v mil. USD.

price = 7.12
sh_basic = 462.655
rsu, opts, pref = 10.26, 17.00, 2.03
sh_dil = sh_basic + rsu + pref + 0.5 * opts      # opce zhruba z poloviny v penězích (treasury, hrubě)
cash_q3 = 382.3

print("=== Snapshot ===")
mcap = price * sh_basic
mcap_dil = price * sh_dil
print(f"Mcap (základní akcie) {mcap:.0f} mil. | plně zředěně ({sh_dil:.1f} mil. ks) {mcap_dil:.0f} mil.")
ev, ev_dil = mcap - cash_q3, mcap_dil - cash_q3
print(f"EV {ev:.0f} mil. (zředěně {ev_dil:.0f}) | EV/tržby 2026E (415) {ev/415:.1f}x | EV/tržby 2027 konsenzus (596) {ev/596:.1f}x")
ttm = 86.711 + 292.212
print(f"Tržby TTM {ttm:.1f} mil. → EV/TTM {ev/ttm:.1f}x | P/B {mcap/812.7:.1f}x (VK 812,7 mil.)")
print(f"Q3 hrubá marže bez D&A {(121.469-48.028)/121.469:.1%} | implikovaný Q4 z guidance {410-292.2:.0f}–{420-292.2:.0f} mil.")
# implikovaný počet pacientů (cena 515 tis. USD při schválení 2/2024, zdražení mezitím neznám přesně)
for px in (0.515, 0.56):
    print(f"  Amtagvi Q3 101,6 mil. / {px*1000:.0f} tis. USD = ~{101.6/px:.0f} infuzí za kvartál")
# Immunocore (Kimmtrak) jako peer: TTM tržby, net cash
imcr_rev = 104.478 + 106.677 + 115.927 + 102.222
imcr_ev = 1514.8 - (901.3 - 394.75)
print(f"Peer IMCR: tržby TTM {imcr_rev:.0f}, EV {imcr_ev:.0f} → EV/TTM {imcr_ev/imcr_rev:.1f}x (bez růstu)")

# Q4 2026 odhad → hotovost na konci 2026
q4_rev, q4_gm = 123.0, 0.61
q4_ebit = q4_rev * q4_gm - 50 - 40 - 9.5
q4_cash = q4_ebit + 9.5 + 12 - 6 - 5 + 3
cash26 = cash_q3 + q4_cash
print(f"Q4 2026E: EBIT {q4_ebit:.0f}, cash flow {q4_cash:.0f} → hotovost 31. 12. 2026 ~{cash26:.0f} mil.")
runway_burn_9m = 137.4 / 0.75
print(f"Kontrola runway: 9M provozní burn 137,4 → ročně {runway_burn_9m:.0f}; hotovost vystačí {cash_q3/runway_burn_9m:.1f} roku při nulovém zlepšení")

# ---------------- Model ----------------
Y0 = 2027
N = 2045 - Y0 + 1
years = list(range(Y0, Y0 + N))

def curve(vals, start, grow=0.02, peak_hold_until=None, decline_from=None, decline=-0.08):
    """vals: tržby od roku `start`; pak růst `grow` do decline_from, poté pokles `decline`."""
    out = []
    last = 0.0
    for y in years:
        i = y - start
        if i < 0:
            v = 0.0
        elif i < len(vals):
            v = vals[i]
        else:
            v = last * (1 + (decline if (decline_from and y >= decline_from) else grow))
        if decline_from and y >= decline_from and i < len(vals):
            v = last * (1 + decline)
        out.append(v)
        last = v
    return out

def scale(c, k):
    return [x * k for x in c]

SC = {
    'bear': dict(
        p=0.30, mult=2.5,
        mel_us=curve([530, 570, 600, 620, 630], 2027, grow=0.01, decline_from=2035),
        mel_ex=scale(curve([10, 30, 55, 80, 100, 110], 2027, decline_from=2035), 0.5),
        fl_mel=(curve([40, 150, 280, 380, 450], 2030, decline_from=2038), 0.35),      # launch o rok později
        nsclc=(curve([15, 110, 220, 300, 350, 370], 2031, decline_from=2040), 0.20),   # FDA chce randomizaci → +3 roky
        posit=(curve([60, 180, 300, 380, 420], 2031, decline_from=2040), 0.25),
        optil=(curve([150, 350, 550, 700, 800], 2033, decline_from=2041), 0.10),
        sarc=(curve([40, 100, 160, 200, 220], 2030, decline_from=2040), 0.35),
        gm=[0.62, 0.64, 0.66], dev=[150, 150, 130, 110, 90, 80], emission=(100, 4.5)),   # RCT v NSCLC drží R&D, pak škrty
    'base': dict(
        p=0.50, mult=4.5,
        mel_us=curve([575, 680, 760, 820, 860, 880], 2027, grow=0.02, decline_from=2037),
        mel_ex=curve([10, 30, 55, 80, 100, 110], 2027, decline_from=2037),
        fl_mel=(curve([40, 150, 280, 380, 450], 2029, decline_from=2039), 0.50),
        nsclc=(curve([15, 110, 220, 300, 350, 370], 2028, decline_from=2039), 0.70),   # schválení H2 2028 s rizikem (potvrzující studie musí běžet)
        posit=(curve([60, 180, 300, 380, 420], 2030, decline_from=2040), 0.45),
        optil=(curve([150, 350, 550, 700, 800], 2032, decline_from=2041), 0.20),
        sarc=(curve([40, 100, 160, 200, 220], 2030, decline_from=2040), 0.45),
        gm=[0.64, 0.67, 0.70], dev=[155, 160, 160, 150, 135, 120, 110, 100], emission=None),
    'bull': dict(
        p=0.20, mult=6.0,
        mel_us=curve([615, 750, 870, 960, 1030, 1080], 2027, grow=0.02, decline_from=2038),
        mel_ex=scale(curve([10, 30, 55, 80, 100, 110], 2027, decline_from=2038), 1.5),
        fl_mel=(curve([40, 150, 280, 380, 450], 2029, decline_from=2040), 0.65),
        nsclc=(scale(curve([15, 110, 220, 300, 350, 370], 2028, decline_from=2040), 1.4), 1.00),
        posit=(curve([60, 180, 300, 380, 420], 2030, decline_from=2041), 0.75),
        optil=(curve([150, 350, 550, 700, 800], 2032, decline_from=2042), 0.30),
        sarc=(curve([40, 100, 160, 200, 220], 2030, decline_from=2041), 0.60),
        gm=[0.66, 0.69, 0.72], dev=[160, 170, 170, 165, 155, 145, 140, 130], emission=None),
}
PIPE = ('fl_mel', 'nsclc', 'posit', 'optil', 'sarc')

def build(s, pos_mult=1.0, mel_k=1.0, pipe_on=True):
    rows = []
    NOL = 1800.0                 # odhad využitelných ztrát (akumulovaná ztráta 2,92 mld.; část omezená §382)
    prev_rev = 415.0
    for i, y in enumerate(years):
        mel = (s['mel_us'][i] + s['mel_ex'][i]) * mel_k
        pipe = sum(s[k][0][i] * min(1.0, s[k][1] * pos_mult) for k in PIPE) if pipe_on else 0.0
        rev = mel + pipe
        gm = s['gm'][min(i, 2)]
        # R&D = jádro platformy (60, +2 %/r) + vývojové programy (scénářově); 2026E R&D ~219 mil.
        # Bez pipeline (reverse DCF „jen melanom“) zůstává jen TILVANCE-301 jako potvrzující studie (40/r do 2029).
        if pipe_on:
            dev = s['dev'][i] if i < len(s['dev']) else s['dev'][-1]
        else:
            dev = 40.0 if y <= 2029 else 0.0
        rd = 60 * 1.02 ** i + dev
        # SG&A: komerční základ melanomu 165 (+2 %/r) + 20 % z tržeb pipeline a ex-US (launch náklady)
        sga = 165 * (1.02 ** i) + 0.20 * (pipe + s['mel_ex'][i] * mel_k)
        da = 38.0
        ebit = rev * gm - rd - sga - da
        taxable_used = min(max(ebit, 0), max(NOL, 0))
        NOL -= taxable_used
        tax = 0.21 * (max(ebit, 0) - taxable_used)
        capex = max(20.0, 0.04 * rev)
        dwc = 0.15 * (rev - prev_rev)
        fcf_val = ebit - tax + da - capex - dwc            # SBC se nepřičítá (ekonomický náklad)
        fcf_cash = fcf_val + 48.0                          # pro hotovost: SBC je nepeněžní (ředění v akciích)
        rows.append(dict(y=y, rev=rev, mel=mel, pipe=pipe, ebit=ebit, fcf_val=fcf_val, fcf_cash=fcf_cash))
        prev_rev = rev
    return rows

def dcf_from(rows, start_year, r, g=-0.03):
    pv = 0.0
    sel = [x for x in rows if x['y'] >= start_year]
    for t, x in enumerate(sel, start=1):
        pv += x['fcf_val'] / (1 + r) ** t
    tv = sel[-1]['fcf_val'] * (1 + g) / (r - g) / (1 + r) ** len(sel)
    return pv + tv, tv / (pv + tv) if pv + tv else 0

R = 0.115
H = 2.0
print(f"\n=== Scénáře (cíl 11/2028 = ½ DCF 2029+ při {R:.1%}, terminál −3 % + ½ EV/tržby 2029E; + hotovost 2028) ===")
ws = 0
for k, s in SC.items():
    rows = build(s)
    cash28 = cash26 + sum(x['fcf_cash'] for x in rows if x['y'] <= 2028) + 0.035 * cash26 * 2
    sh28 = sh_dil * 1.02 ** 2
    if s['emission']:
        amt, px = s['emission']
        cash28 += amt
        sh28 += amt / px
    v28, tvs = dcf_from(rows, 2029, R)
    r29 = [x for x in rows if x['y'] == 2029][0]['rev']
    t_dcf = (v28 + cash28) / sh28
    t_mult = (s['mult'] * r29 + cash28) / sh28
    tgt = 0.5 * t_dcf + 0.5 * t_mult
    s['tgt'] = tgt; s['rows'] = rows; s['sh28'] = sh28; s['cash28'] = cash28; s['t_dcf'] = t_dcf; s['t_mult'] = t_mult
    ws += s['p'] * tgt
    r = {x['y']: x for x in rows}
    ev_tgt = tgt * sh28 - cash28
    min_cash = min(cash26 + sum(x['fcf_cash'] for x in rows if x['y'] <= yy) for yy in (2027, 2028))
    print(f"{k} (p={s['p']:.0%}): tržby 27/28/29/30 {r[2027]['rev']:.0f}/{r[2028]['rev']:.0f}/{r[2029]['rev']:.0f}/{r[2030]['rev']:.0f} "
          f"(z toho pipeline 2030 {r[2030]['pipe']:.0f}), EBIT 27/28/29 {r[2027]['ebit']:.0f}/{r[2028]['ebit']:.0f}/{r[2029]['ebit']:.0f}")
    print(f"   hotovost 2028 {cash28:.0f} (min. bez emise {min_cash:.0f}), akcie {sh28:.0f} mil., DCF 2029+ {v28:.0f} (TV {tvs:.0%}) "
          f"→ DCF {t_dcf:.2f} / EV/tržby {s['mult']}× {t_mult:.2f} → cíl {tgt:.2f} USD ({tgt/price-1:+.0%}, p. a. {(tgt/price)**(1/H)-1:+.1%}) "
          f"| EV/tržby 2029 v cíli {ev_tgt/r[2029]['rev']:.1f}x")
ret = ws / price - 1
print(f"Vážený cíl {ws:.2f} USD → {ret:+.1%} za {H:.0f} r., {(1+ret)**(1/H)-1:+.1%} p. a.")
for H2 in (1.5, 2.5):
    print(f"  p. a. při H = {H2}: {(1+ret)**(1/H2)-1:+.1%}")
for probs in ((0.40, 0.45, 0.15), (0.20, 0.50, 0.30), (0.25, 0.50, 0.25), (0.35, 0.50, 0.15)):
    w = sum(p * SC[n]['tgt'] for p, n in zip(probs, ('bear', 'base', 'bull')))
    print(f"  citlivost P {probs}: vážený cíl {w:.2f} USD, {(w/price)**(1/H)-1:+.1%} p. a.")
print(f"Cena pro +50 % k váženému cíli (hranice Buy): {ws/1.5:.2f} USD")
for rr in (0.17, 0.20, 0.22):
    print(f"Cena, při které vážený výnos = {rr:.0%} p. a.: {ws/(1+rr)**H:.2f} USD")
rets = [s['tgt'] / price - 1 for s in SC.values()]
mu = sum(s['p'] * x for s, x in zip(SC.values(), rets))
sd = sum(s['p'] * (x - mu) ** 2 for s, x in zip(SC.values(), rets)) ** 0.5
print(f"Směrodatná odchylka výnosu za horizont: {sd:.0%}")

print("\n=== Citlivost cíle na diskontní sazbu (10,5 / 11,5 / 12,5 %) ===")
for k, s in SC.items():
    out = []
    for rr in (0.105, 0.115, 0.125):
        v, _ = dcf_from(s['rows'], 2029, rr)
        out.append(f"{0.5*(v + s['cash28'])/s['sh28'] + 0.5*s['t_mult']:.2f}")
    print(f"{k}: " + " / ".join(out) + " USD")

print("\nNepodmíněné pravděpodobnosti úspěchu (Σ p_scénáře × PoS ve scénáři):")
for k in PIPE:
    print(f"  {k}: {sum(SC[n]['p'] * SC[n][k][1] for n in SC):.0%}  (bear/base/bull {SC['bear'][k][1]:.0%}/{SC['base'][k][1]:.0%}/{SC['bull'][k][1]:.0%})")

# ---------------- rNPV dnes ----------------
print("\n=== rNPV dnes (hotovost 2026E + DCF FCF 2027+, akcie plně zředěně, emise hodnotově neutrální) ===")
def today_value(s, r=R, **kw):
    rows = build(s, **kw)
    v, tvs = dcf_from(rows, 2027, r)
    return (v + cash26) / sh_dil, tvs
wt = {}
for rr in (0.105, 0.115, 0.125):
    wt[rr] = sum(s['p'] * today_value(s, rr)[0] for s in SC.values())
for k, s in SC.items():
    v, tvs = today_value(s)
    print(f"{k}: {v:.2f} USD (TV {tvs:.0%})")
print("Vážená rNPV: " + " / ".join(f"{wt[rr]:.2f}" for rr in wt) + " USD při 10,5 / 11,5 / 12,5 %")
# rozklad hodnoty v base: melanom vs pipeline
b = SC['base']
v_mel, _ = today_value(b, pipe_on=False)
v_all, _ = today_value(b)
print(f"Base: jen melanom {v_mel:.2f} USD/akcii, pipeline přidává {v_all - v_mel:.2f} USD (rizikově vážená, po odečtení vývojového R&D)")
print("   příspěvky níže jsou hrubé (tržby × PoS, bez nákladů na vývoj; vývojové R&D je společné):")
for k in PIPE:
    s2 = dict(b); s2[k] = (b[k][0], 0.0)
    v_wo, _ = today_value(s2)
    print(f"   příspěvek {k}: {v_all - v_wo:+.2f} USD/akcii (PoS {b[k][1]:.0%})")

# ---------------- Reverse DCF ----------------
print("\n=== Reverse DCF (cena 7,12 USD) ===")
def solve(fn, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        if fn(mid) > price: hi = mid
        else: lo = mid
    return mid
for rr in (0.105, 0.115, 0.125):
    k_mel = solve(lambda k: today_value(b, rr, mel_k=k, pipe_on=False)[0], 0.3, 3.0)
    peak = max(x for x in b['mel_us']) * k_mel
    k_pos = solve(lambda m: today_value(b, rr, pos_mult=m)[0], 0.0, 3.0)
    print(f"  r {rr:.1%}: jen melanom → cena implikuje {k_mel:.2f}× base křivky (vrchol US melanomu ~{peak:.0f} mil. USD); "
          f"s base melanomem cena implikuje {k_pos:.2f}× base pravděpodobností pipeline")

# ---------------- Dopad na portfolio ----------------
print("\n=== Dopad scénářů na portfolio (váhy tools/portfolio.py 27. 11.) ===")
for who, w in (("Tomáš", 0.053), ("Michal", 0.020)):
    print(f"{who}: váha {w:.1%} → bear {w*(SC['bear']['tgt']/price-1)*100:+.1f} p. b., "
          f"bull {w*(SC['bull']['tgt']/price-1)*100:+.1f} p. b. portfolia")
