# BABA valuace v1 – 1. 12. 2026
# Horizont ~2 roky (cíl k 12/2028: po FY2028, kdy má cloud znovu zrychlit k 50 %+, T-Head čipy ve velkém,
# kladný cash flow ve 2H 2028 podle vedení, quick commerce zisková do FY2029).
# Metoda: SOTP k 12/2028 na metrikách FY2030E (duben 2029 – březen 2030 ≈ NTM v cíli)
#   e-commerce skupina (Taobao/Tmall + quick commerce) EV/adj. EBITA, mezinárodní obchod + wholesale EV/tržby,
#   AI Cloud & Compute EV/adj. EBITA, AI Labs & Apps (kapitalizovaná ztráta / opce), ostatní (Amap, Health, Cainiao…) EV/tržby,
#   minus kapitalizované SBC a nealokované náklady, plus Ant (33 %), ostatní strategické investice (s haircutem),
#   plus čistá hotovost na konci 2028 (po FCF a dividendách), minus menšiny.
# Kontroly: P/E na konsenzu FY28, reverse SOTP (kolik cena implikuje za cloud), citlivosti (FX, pravděpodobnosti).
# Vstupy (zdroje v deep-dive-v1.md, krok 14):
#  - cena 88,16 USD (close 30. 11. 2026, state/prices.json), ADS = 8 akcií
#  - akcie: 18 671 mil. k 30. 6. 2026 (Quartr FQ1) + 710 mil. placing (26. 8., 112,70 HKD) − 17,95 mil. buyback (FQ2)
#  - FQ2 FY27 (Quartr 6-K): čistá hotovost 220,7 mld. CNY, likvidní 487,9 mld., hotovost+ST 360,2, equity sec. 67,1 + 403,2,
#    equity-method 192,6, NCI 56,1, mezzanine 7,6; H1 FY27: cloud 109,4 mld. (EBITA 14,5), e-com EBITA 78,6,
#    AI Labs tržby 7,8 / EBITA −24,4, ostatní tržby 56,5 / EBITA −6,6, FCF −79,1, SBC (nepeněžní) 5,8
#  - guidance: cloud příští rok +30–45 %, CY2028 50 %+, kladný cash flow 2H 2028, cíl 2030 100 mld. USD ext. cloudu, marže 20 %+
#  - Ant: ocenění 78,5 mld. USD (buyback 2023) až ~103 mld. USD (sekundár 2025, Sacra); podíl Alibaby 33 %
#  - konsenzus non-GAAP EPS FY28 61,08 CNY/ADS (Yahoo 28. 11.), FY27 44,35 / FY28 62,15 (TIKR 10/2026)
# Všechny výstupy jsou [Odhad], pokud není uvedeno jinak. Částky v mld. CNY, pokud není uvedeno jinak.

price = 88.16
FX_NOW = 6.70            # USD/CNY (Fed H.10 30. 9. 2026: 6,7045)
FX_T = 6.60              # USD/CNY v cíli (GS 4Q27 6,60; SG/MS podobně, log 2026-11)
sh_basic = 18.671 + 0.710 - 0.01795          # mld. kmenových akcií
sh_dil = sh_basic * 1.012                    # + RSU/opce v penězích (~1,2 %); konvertibilky vedeny jako dluh
ads_now = sh_dil / 8
net_cash = 220.7
liquid = 487.9
strat_inv_book = 67.081 + 403.249 - (liquid - 192.143 - 168.017)   # ne-treasury equity securities
nci = 56.1 + 7.6
dps_usd = 1.05

mcap_usd = price * ads_now
mcap = mcap_usd * FX_NOW
print("=== Snapshot ===")
print(f"Akcie {sh_basic:.3f} mld. (zředěně {sh_dil:.3f}) = {ads_now:.3f} mld. ADS | Mcap {mcap_usd:.0f} mld. USD = {mcap:.0f} mld. CNY")
ev = mcap - net_cash + nci
print(f"EV (mcap − čistá hotovost + menšiny) {ev:.0f} mld. CNY = {ev/FX_NOW:.0f} mld. USD")
print(f"Strategické investice mimo treasury (účetně) {strat_inv_book:.0f} mld. CNY = {strat_inv_book/FX_NOW:.0f} mld. USD; equity-method 192,6 (vč. Ant)")
rev_ttm = 271.519 + 268.953 + 243.380 + 284.843
print(f"Tržby TTM {rev_ttm:.0f} mld. CNY → EV/tržby {ev/rev_ttm:.2f}x")
ebitda_h1 = 85.198
print(f"Adj. EBITDA H1 FY27 {ebitda_h1:.1f} → anualizováno {2*ebitda_h1:.0f}; EV/adj. EBITDA ~{ev/(2*ebitda_h1):.1f}x")
for lab, e in (("FY27 konsenzus (TIKR 10/26)", 44.35), ("FY28 konsenzus (Yahoo 28. 11.)", 61.08), ("FY28 (TIKR 10/26)", 62.15)):
    print(f"  P/E {lab}: {price*FX_NOW/e:.1f}x (EPS {e} CNY/ADS)")
print(f"Dividendová výnosnost {dps_usd/price:.1%}")
print(f"Čistá hotovost na ADS {net_cash/FX_NOW/ads_now:.1f} USD; likvidní prostředky na ADS {liquid/FX_NOW/ads_now:.1f} USD")

# ---------------- Provozní model ----------------
CLOUD27 = 109.41 + 66 + 70          # FY27E: H1 skutečnost + odhad Q3 66, Q4 70
ECOM27 = 78.6 + 50 + 35             # FY27E adj. EBITA e-commerce skupiny (Q3 = 11.11, Q4 slabší)
INTL27 = (53.484 + 28.166) * 2      # mezinárodní e-commerce + wholesale, run-rate tržeb
OTH27 = 56.5 * 2

SC = {
    'bear': dict(p=0.30,
        cloud_g=(0.22, 0.20, 0.15), cloud_m=0.10, cloud_x=8.0,       # BIS/Entity List škrtí compute, T-Head se zpozdí
        ecom=(150, 140), ecom_x=6.0,                                  # (FY28, FY30) EBITA: CMR eroduje, QC dál ztrátová
        intl_x=0.25, labs=-40, labs_x=5.0, oth_x=0.4,
        ant_usd=12.0, inv_hc=0.60, disc=0.25,                         # disc = holdingová/geopolitická sleva na hrubou hodnotu
        fcf=(-60, -140, -60), div=17,                                 # FCF 2H FY27, FY28, Apr–Dec 2028
        nonop=6),
    'base': dict(p=0.50,
        cloud_g=(0.35, 0.40, 0.30), cloud_m=0.16, cloud_x=13.0,       # střed guidance 30–45 %, CY2028 návrat k ~40–50 %
        ecom=(172, 185), ecom_x=7.0,                                  # QC zisková FY29, CMR plochá
        intl_x=0.5, labs=-25, labs_x=5.0, oth_x=0.8,
        ant_usd=20.0, inv_hc=0.40, disc=0.20,
        fcf=(-60, -90, -30), div=17,
        nonop=10),
    'bull': dict(p=0.20,
        cloud_g=(0.45, 0.52, 0.38), cloud_m=0.19, cloud_x=15.0,       # horní hranice, cíl 2030 na dosah
        ecom=(182, 210), ecom_x=8.5,
        intl_x=0.8, labs=0, labs_x=5.0, oth_x=1.2,
        ant_usd=28.0, inv_hc=0.25, disc=0.15,
        fcf=(-55, -60, -5), div=17,
        nonop=14),
}
SBC_UNALLOC = 12 + 3     # nepeněžní SBC (~11,7/r) + nealokované náklady (~1,6/r, zaokrouhleno nahoru) → kapitalizace 8×
H = 25 / 12              # 1. 12. 2026 → 31. 12. 2028

def model(s, fx=FX_T, cloud_x=None, ecom_x=None, disc=None):
    g = s['cloud_g']
    c28 = CLOUD27 * (1 + g[0]); c29 = c28 * (1 + g[1]); c30 = c29 * (1 + g[2])
    cloud_ebita30 = c30 * s['cloud_m']
    v_cloud = cloud_ebita30 * (cloud_x or s['cloud_x'])
    v_ecom = s['ecom'][1] * (ecom_x or s['ecom_x'])
    v_intl = INTL27 * 1.05 ** 3 * s['intl_x']
    v_labs = s['labs'] * s['labs_x'] if s['labs'] < 0 else 40.0   # bull: opce Qwen app/agenti ~40 mld.
    v_oth = OTH27 * 1.04 ** 3 * s['oth_x']
    v_corp = -SBC_UNALLOC * 8
    v_ant = s['ant_usd'] * fx
    v_inv = strat_inv_book * (1 - s['inv_hc'])
    nc28 = net_cash + sum(s['fcf']) - s['div'] * H
    sh28 = sh_dil * 1.005 ** 2           # SBC ředění mínus malé buybacky
    gross = v_cloud + v_ecom + v_intl + v_labs + v_oth + v_corp + v_ant + v_inv
    v_disc = -gross * (s['disc'] if disc is None else disc)
    eq = gross + v_disc + nc28 - nci
    tgt = eq / (sh28 / 8) / fx
    # non-GAAP čistý zisk FY30E pro kontrolu P/E
    ni30 = (s['ecom'][1] + cloud_ebita30 + s['labs'] - 8 - 3 + s['nonop']) * 0.80 + 0.33 * 45 * 0.9
    eps30 = ni30 / (sh28 / 8)
    # FY28E pro srovnání s konsenzem
    labs28 = s['labs'] - 15 if s['labs'] < 0 else -20
    ni28 = (s['ecom'][0] + c28 * (s['cloud_m'] - 0.02) + labs28 - 10 - 3 + s['nonop']) * 0.80 + 0.33 * 40 * 0.9
    eps28 = ni28 / (sh28 / 8)
    parts = dict(cloud=v_cloud, ecom=v_ecom, intl=v_intl, labs=v_labs, oth=v_oth, corp=v_corp, ant=v_ant, inv=v_inv,
                 disc=v_disc, nc28=nc28, nci=-nci)
    return dict(tgt=tgt, parts=parts, c=(c28, c29, c30), ce30=cloud_ebita30, eps30=eps30, eps28=eps28, sh28=sh28)

print(f"\n=== Scénáře (SOTP k 12/2028 na FY2030E, FX {FX_T}) ===")
print(f"Výchozí FY27E: cloud {CLOUD27:.0f} mld., e-com EBITA {ECOM27:.0f} mld., mezinárodní+wholesale tržby {INTL27:.0f}, ostatní {OTH27:.0f}")
ws = 0
for k, s in SC.items():
    r = model(s)
    s['r'] = r
    ws += s['p'] * r['tgt']
    p = r['parts']
    tot = sum(p.values())
    print(f"{k} (p={s['p']:.0%}): cloud FY28/29/30 {r['c'][0]:.0f}/{r['c'][1]:.0f}/{r['c'][2]:.0f} mld. "
          f"(= {r['c'][2]/FX_T:.0f} mld. USD), EBITA FY30 {r['ce30']:.0f} × {s['cloud_x']}")
    print("   SOTP mld. CNY: " + ", ".join(f"{n} {v:+.0f}" for n, v in p.items()) + f" = {tot:.0f} ({tot/FX_T:.0f} mld. USD)")
    print(f"   podíl cloudu na hodnotě {p['cloud']/tot:.0%} | čistá hotovost 12/2028 {p['nc28']:.0f} mld. CNY")
    tr = r['tgt'] / price - 1
    tr_div = (r['tgt'] + dps_usd * H) / price - 1
    print(f"   → cíl {r['tgt']:.1f} USD ({tr:+.0%}; s dividendami {tr_div:+.0%}, p. a. {(1+tr_div)**(1/H)-1:+.1%}) "
          f"| non-GAAP EPS FY28E {r['eps28']:.1f} CNY/ADS, FY30E {r['eps30']:.1f} → P/E FY30 v cíli {r['tgt']*FX_T/r['eps30']:.1f}x")
ret = ws / price - 1
ret_div = (ws + dps_usd * H) / price - 1
pa = (1 + ret_div) ** (1 / H) - 1
print(f"Vážený cíl {ws:.1f} USD → {ret:+.1%} za {H:.2f} r. (s dividendami {ret_div:+.1%}), {pa:+.1%} p. a.")
print(f"Cena pro +50 % k váženému cíli (hranice Buy, bez dividend): {ws/1.5:.1f} USD")
for rr in (0.14, 0.155, 0.17):
    print(f"Cena, při které vážený výnos (vč. dividend) = {rr:.1%} p. a.: {(ws + dps_usd*H)/(1+rr)**H:.1f} USD")
for px in (80.0, 95.0):
    print(f"  při nákupní ceně {px:.0f} USD: vážený výnos {((ws + dps_usd*H)/px)**(1/H)-1:+.1%} p. a. ({ws/px-1:+.0%} bez dividend)")
rets = [s['r']['tgt'] / price - 1 for s in SC.values()]
mu = sum(s['p'] * x for s, x in zip(SC.values(), rets))
sd = sum(s['p'] * (x - mu) ** 2 for s, x in zip(SC.values(), rets)) ** 0.5
print(f"Směrodatná odchylka výnosu za horizont: {sd:.0%}")

print("\n=== Citlivost ===")
for probs in ((0.40, 0.45, 0.15), (0.35, 0.50, 0.15), (0.25, 0.50, 0.25), (0.20, 0.50, 0.30)):
    w = sum(p * SC[n]['r']['tgt'] for p, n in zip(probs, ('bear', 'base', 'bull')))
    print(f"  P {probs}: vážený cíl {w:.1f} USD, {((w + dps_usd*H)/price)**(1/H)-1:+.1%} p. a.")
for fx in (6.40, 6.90, 7.20):
    w = sum(s['p'] * model(s, fx=fx)['tgt'] for s in SC.values())
    print(f"  FX USD/CNY {fx}: vážený cíl {w:.1f} USD")
for cx in (11.0, 13.0, 17.0):
    print(f"  base s cloudem {cx}× EBITA: {model(SC['base'], cloud_x=cx)['tgt']:.1f} USD")
for ex in (5.5, 9.0):
    print(f"  base s e-commerce {ex}× EBITA: {model(SC['base'], ecom_x=ex)['tgt']:.1f} USD")
for dd in (0.0, 0.30):
    print(f"  base s holdingovou slevou {dd:.0%}: {model(SC['base'], disc=dd)['tgt']:.1f} USD")

# ---------------- Reverse SOTP dnes ----------------
print("\n=== Reverse SOTP (dnešní cena, FY27E/FY28E metriky, base násobky mimo cloud) ===")
b = SC['base']
v_ecom_now = 172 * b['ecom_x']                     # FY28E e-com EBITA mezi FY27E 164 a base FY28 175
v_rest = (INTL27 * b['intl_x'] + OTH27 * b['oth_x'] - 45 * b['labs_x'] - SBC_UNALLOC * 8
          + b['ant_usd'] * FX_NOW + strat_inv_book * (1 - b['inv_hc']) + net_cash - nci)
implied_cloud = mcap - v_ecom_now - v_rest
c28 = CLOUD27 * 1.35
# varianta se slevou 20 % na hrubou hodnotu (mimo hotovost a menšiny): mcap = 0,8 × (ecom + cloud + ostatní hrubě) + hotovost − menšiny
gross_rest = v_rest - net_cash + nci
ic_disc = (mcap - net_cash + nci) / (1 - b['disc']) - v_ecom_now - gross_rest
print(f"Se slevou {b['disc']:.0%}: implikovaný cloud {ic_disc/FX_NOW:.0f} mld. USD ({ic_disc/CLOUD27:.2f}× tržby FY27E)")
print(f"Mcap {mcap:.0f} = e-commerce {v_ecom_now:.0f} + zbytek (Ant, investice, hotovost, AI Labs −45×5, ostatní…) {v_rest:.0f} "
      f"+ implikovaný cloud {implied_cloud:.0f} mld. CNY ({implied_cloud/FX_NOW:.0f} mld. USD)")
print(f"Implikovaný cloud = {implied_cloud/CLOUD27:.2f}× tržby FY27E, {implied_cloud/c28:.2f}× FY28E (base), "
      f"{implied_cloud/(c28*0.15):.1f}× EBITA FY28E při marži 15 %")
for alt_ecom_x in (5.5, 9.0):
    ic = mcap - 172 * alt_ecom_x - v_rest
    print(f"  při e-commerce {alt_ecom_x}× EBITA: implikovaný cloud {ic/FX_NOW:.0f} mld. USD ({ic/CLOUD27:.2f}× tržby FY27E)")
# Bez investic a Ant (kdyby je trh ignoroval úplně)
ic2 = mcap - v_ecom_now - (v_rest - b['ant_usd'] * FX_NOW - strat_inv_book * (1 - b['inv_hc']))
print(f"  kdyby trh Ant a investice ignoroval: implikovaný cloud {ic2/FX_NOW:.0f} mld. USD ({ic2/CLOUD27:.2f}× tržby FY27E)")

print("\n=== Kontrola proti konsenzu ===")
print(f"Model base non-GAAP EPS FY28E {SC['base']['r']['eps28']:.1f} CNY/ADS vs. konsenzus 61,08 (Yahoo 28. 11.) / 62,15 (TIKR 10/26)")
for pe in (10, 12, 14):
    print(f"  P/E {pe}× na konsenzus FY28 61,08 → {61.08*pe/FX_T:.0f} USD")

# ---------------- Dopad na portfolio ----------------
print("\n=== Dopad scénářů na portfolio (váha tools/portfolio.py 30. 11.) ===")
w = 0.045
print(f"Tomáš: váha {w:.1%} → bear {w*(SC['bear']['r']['tgt']/price-1)*100:+.1f} p. b., base {w*(SC['base']['r']['tgt']/price-1)*100:+.1f} p. b., "
      f"bull {w*(SC['bull']['r']['tgt']/price-1)*100:+.1f} p. b. portfolia")
for nw in (0.06, 0.07):
    print(f"  při váze {nw:.0%}: bear {nw*(SC['bear']['r']['tgt']/price-1)*100:+.1f} p. b., bull {nw*(SC['bull']['r']['tgt']/price-1)*100:+.1f} p. b.")
