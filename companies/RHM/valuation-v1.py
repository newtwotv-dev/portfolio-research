# RHM valuace v1 – 29. 11. 2026
# Horizont ~2 roky (cíl k 11/2028, po výsledcích FY2027 a H1 2028), ocenění forward P/E na EPS 2029E
# + přijaté dividendy. Kontrola: DCF (operating FCF = provozní výsledek × cash conversion podle definice RHM,
# tj. po úrocích a daních), reverse DCF a citlivosti.
# Vstupy (zdroje v deep-dive-v1.md, krok 14):
#  - cena 791,10 EUR (Xetra close 27. 11. 2026, state/prices.json)
#  - akcie 46,67 mil. (StockAnalysis), Quartr diluted FY2025 46,66 mil.
#  - Quartr Q3 2026 výkaz: 9M op. result 1 339 mil., EBIT 1 179, úroky 108, daň 27 %, NCI 115 z 786 (14,6 %)
#    net financial position −2 901 mil., penze 264 mil., NCI v rozvaze 828 mil.
#  - guidance 2026 ~13,2 mld. / ~18,5 %; cíle 2030 33–37 mld. / ~20 % / cash conversion >50 % (CMD 27. 11.)
#  - dividenda 35–40 % čistého zisku před PPA, FY2025 DPS 11,50 EUR
# Všechny výstupy jsou [Odhad], pokud není uvedeno jinak.

price = 791.10
shares = 46.67            # mil.
mcap = price * shares / 1000   # mld. EUR
nfd = 2.901               # net financial debt 30. 9. 2026
pens = 0.264
nci_book = 0.828
TAX = 0.275
NCI = 0.146               # podíl menšin na zisku z pokračujících činností (9M 2026)
PPA = 0.15                # mld. EUR ročně (Q3 +55 mil. PPA v úpravě)

def eps(sales, margin, interest, tax=TAX, nci=NCI, ppa=PPA, pre_ppa=False):
    op = sales * margin
    ebt = op - interest - (0 if pre_ppa else ppa)
    ni = ebt * (1 - tax) * (1 - nci)
    return ni / shares * 1000, op, ni

print("=== Snapshot ===")
ev_book = mcap + nfd + pens + nci_book
nci_mkt = mcap * NCI / (1 - NCI)
ev_mkt = mcap + nfd + pens + nci_mkt
print(f"Mcap {mcap:.2f} mld. | EV (NCI účetně) {ev_book:.1f} | EV (NCI tržně implikované ~{nci_mkt:.1f}) {ev_mkt:.1f}")
op26 = 13.2 * 0.185
print(f"Op. result 2026E (guidance) {op26:.2f} mld. → EV/op 2026E {ev_book/op26:.1f}x (účetní NCI) / {ev_mkt/op26:.1f}x (tržní NCI); EV/tržby 2026E {ev_book/13.2:.2f}x")
# kalibrace: 9M continuing diluted EPS 14,40 při op. result 1,339 → EPS na 1 mld. op. result
print(f"Kalibrace 9M: {14.40/1.339:.2f} EUR EPS na 1 mld. provozního výsledku")
e26, _, ni26 = eps(13.2, 0.185, 0.17)
e26p, _, _ = eps(13.2, 0.185, 0.17, pre_ppa=True)
print(f"EPS 2026E (reported, pokrač. činnosti) {e26:.1f} EUR, před PPA {e26p:.1f} → P/E 2026E {price/e26:.1f}x / {price/e26p:.1f}x")
for lab, c in (("aktiencheck 26. 11.", (33.35, 47.98, 65.79)), ("MarketScreener 13. 11.", (31.04, 46.31, None))):
    s = " | ".join(f"P/E {y} {price/v:.1f}x" for y, v in zip((2026, 2027, 2028), c) if v)
    print(f"  konsenzus {lab}: {s}")
e30, op30, ni30 = eps(35.0, 0.20, 0.25)
print(f"Cíle 2030 (35 mld., 20 %): op. {op30:.1f} mld., EPS ~{e30:.0f} EUR → P/E 2030 při dnešní ceně {price/e30:.1f}x; "
      f"FCF yield při 50% konverzi {op30*0.5/mcap:.1%} z mcap")
fcf_naive = 35.0 * 0.20 * 0.50
print(f"Pozn.: analytik na CMD (Oxcap) mluvil o dvouciferném FCF yieldu na cílech – vychází {fcf_naive/mcap:.1%} (před menšinami)")

# ---------------- Scénáře ----------------
H = 2.0
sc = {
    'bear': dict(p=0.25, sales=(15.2, 17.5, 19.5, 21.0), m=(0.175, 0.170, 0.165, 0.160), intr=(0.30, 0.33, 0.35, 0.35),
                 pe=11.0, conv=(0.20, 0.30, 0.35, 0.40), post=(-0.04, -0.04, -0.03, 0.0, 0.0), m_t=0.15, conv_t=0.60),
    'base': dict(p=0.50, sales=(16.8, 21.3, 26.0, 31.0), m=(0.185, 0.190, 0.195, 0.195), intr=(0.22, 0.22, 0.22, 0.22),
                 pe=16.0, conv=(0.35, 0.40, 0.45, 0.50), post=(0.10, 0.07, 0.05, 0.03, 0.02), m_t=0.185, conv_t=0.65),
    'bull': dict(p=0.25, sales=(17.8, 23.5, 29.0, 35.0), m=(0.190, 0.195, 0.200, 0.200), intr=(0.18, 0.18, 0.18, 0.18),
                 pe=19.0, conv=(0.45, 0.50, 0.55, 0.55), post=(0.10, 0.08, 0.06, 0.04, 0.02), m_t=0.20, conv_t=0.70),
}
years = (2027, 2028, 2029, 2030)
print(f"\n=== Scénáře (H = {H} r., cíl 11/2028 = P/E × EPS 2029E + dividendy z FY2026 a FY2027) ===")
ws = 0
for k, s in sc.items():
    e = {}; epp = {}
    for i, y in enumerate(years):
        e[y], op, ni = eps(s['sales'][i], s['m'][i], s['intr'][i])
        epp[y], _, _ = eps(s['sales'][i], s['m'][i], s['intr'][i], pre_ppa=True)
    dps26 = max(11.5, 0.375 * e26p)               # vyplaceno 5/2027
    dps27 = 0.375 * epp[2027]                     # vyplaceno 5/2028
    tgt_px = e[2029] * s['pe']
    tgt = tgt_px + dps26 + dps27
    s['tgt'] = tgt
    ws += s['p'] * tgt
    cagr = (s['sales'][3] / 13.2) ** 0.25 - 1
    print(f"{k} (p={s['p']:.0%}): tržby 27–30 {s['sales']} (CAGR 26–30 {cagr:.0%}), marže {tuple(f'{x:.1%}' for x in s['m'])}")
    print(f"   EPS 27/28/29/30 {e[2027]:.1f}/{e[2028]:.1f}/{e[2029]:.1f}/{e[2030]:.1f} | P/E {s['pe']}x × EPS29 = {tgt_px:.0f} "
          f"+ div {dps26:.1f}+{dps27:.1f} = {tgt:.0f} EUR ({tgt/price-1:+.0%}, p. a. {(tgt/price)**(1/H)-1:+.1%}) | "
          f"implikované P/E 2027 dnes {price/e[2027]:.1f}x")
ret = ws / price - 1
print(f"Vážený cíl {ws:.0f} EUR → {ret:+.1%} za {H} r., {(1+ret)**(1/H)-1:+.1%} p. a.")
for H2 in (1.5, 2.5):
    print(f"  p. a. při H = {H2}: {(1+ret)**(1/H2)-1:+.1%}")
for probs in ((0.30, 0.50, 0.20), (0.20, 0.50, 0.30), (0.35, 0.45, 0.20), (0.15, 0.55, 0.30)):
    w = probs[0]*sc['bear']['tgt'] + probs[1]*sc['base']['tgt'] + probs[2]*sc['bull']['tgt']
    print(f"  citlivost P {probs}: vážený cíl {w:.0f} EUR, {(w/price)**(1/H)-1:+.1%} p. a.")
for pe in (14, 18):
    b = sc['base']; e29, _, _ = eps(b['sales'][2], b['m'][2], b['intr'][2])
    print(f"  base s P/E {pe}x: {e29*pe + (b['tgt'] - e29*b['pe']):.0f} EUR")
print(f"Cena pro +50 % k váženému cíli (hranice Buy): {ws/1.5:.0f} EUR")
for r in (0.11, 0.12, 0.13):
    print(f"Cena, při které vážený výnos = {r:.0%} p. a.: {ws/(1+r)**H:.0f} EUR")
import statistics
rets = [s['tgt']/price - 1 for s in sc.values()]
mu = sum(s['p']*r for s, r in zip(sc.values(), rets))
sd = sum(s['p']*(r-mu)**2 for s, r in zip(sc.values(), rets)) ** 0.5
print(f"Směrodatná odchylka výnosu za horizont: {sd:.0%}")

# ---------------- DCF (operating FCF ~ po úrocích a daních → equity DCF) ----------------
Q4FCF = 1.45   # mld. EUR, net financial debt −2,90 → ≤ −1,45 mld. k 31. 12. 2026 (CFO na CMD)

def dcf(s, ke, g_t=0.02, years_out=True):
    sales = list(s['sales']); m = list(s['m']); conv = list(s['conv'])
    # 2031–2035
    sl = sales[-1]
    for gr in s['post']:
        sl *= 1 + gr; sales.append(sl); m.append(s['m_t'])
    n_post = len(s['post'])
    for j in range(n_post):
        conv.append(conv[3] + (s['conv_t'] - conv[3]) * (j + 1) / n_post)
    pv = 0
    for t, (sa, mm, cc) in enumerate(zip(sales, m, conv), start=1):
        fcf = sa * mm * cc
        pv += fcf / (1 + ke) ** t
    tv_fcf = sales[-1] * (1 + g_t) * m[-1] * s['conv_t']
    tv = tv_fcf / (ke - g_t) / (1 + ke) ** len(sales)
    q4 = Q4FCF / (1 + ke) ** 0.1          # Q4 2026: CFO čeká aspoň polovinu net financial debt splacenou
    eq = (pv + tv + q4) * (1 - NCI)
    return eq / shares * 1000, tv / (pv + tv)

print("\n=== DCF (equity, operating FCF dle definice RHM, NCI 14,6 %, start 2027, terminál 2 %) ===")
for k, s in sc.items():
    out = []
    for ke in (0.095, 0.105, 0.115):
        v, tvs = dcf(s, ke)
        out.append(f"ke {ke:.1%}: {v:.0f} EUR (TV {tvs:.0%})")
    print(f"{k}: " + " | ".join(out))

# ---------------- Reverse DCF ----------------
def scaled(target30, margin, conv_scale=1.0):
    b = sc['base']
    base30 = b['sales'][3]
    f = (target30 / 13.2) ** 0.25
    sales = tuple(13.2 * f ** (i + 1) for i in range(4))
    return dict(sales=sales, m=(margin,) * 4, conv=tuple(c * conv_scale for c in b['conv']), post=b['post'],
                m_t=margin, conv_t=b['conv_t'])

def solve(ke, margin, post=None):
    lo, hi = 10.0, 60.0
    for _ in range(80):
        mid = (lo + hi) / 2
        s = scaled(mid, margin)
        if post is not None: s['post'] = post
        v, _ = dcf(s, ke)
        if v > price: hi = mid
        else: lo = mid
    return mid

for ke in (0.095, 0.105, 0.115):
    w = sum(s['p'] * dcf(s, ke)[0] for s in sc.values())
    print(f"  vážený DCF při ke {ke:.1%}: {w:.0f} EUR")

print("\n=== Reverse DCF: jaké tržby 2030 implikuje cena 791 EUR ===")
for ke in (0.095, 0.105, 0.115):
    print(f"  ke {ke:.1%}: marže 19,5 % → tržby 2030 {solve(ke, 0.195):.1f} mld. | marže 18 % → {solve(ke, 0.18):.1f} mld. | "
          f"marže 19,5 % + po 2030 pokles −4 %/r 3 roky (Bernstein/SRH) → {solve(ke, 0.195, post=(-0.04,-0.04,-0.04,0.0,0.0)):.1f} mld.")
# a naopak: co dávají cíle managementu
for ke in (0.095, 0.105, 0.115):
    v, _ = dcf(scaled(35.0, 0.20), ke)
    v2, _ = dcf(dict(scaled(35.0, 0.20), post=(-0.04,-0.04,-0.04,0.0,0.0)), ke)
    print(f"  ke {ke:.1%}: cíle 35 mld. / 20 % → {v:.0f} EUR; totéž s poklesem po 2030 → {v2:.0f} EUR")

# ---------------- Dopad na portfolio ----------------
print("\n=== Dopad scénářů na portfolio (váhy tools/portfolio.py 27. 11.) ===")
for who, w in (("Tomáš", 0.099), ("Michal", 0.103)):
    print(f"{who}: váha {w:.1%} → bear {w*(sc['bear']['tgt']/price-1)*100:+.1f} p. b., bull {w*(sc['bull']['tgt']/price-1)*100:+.1f} p. b. portfolia")
