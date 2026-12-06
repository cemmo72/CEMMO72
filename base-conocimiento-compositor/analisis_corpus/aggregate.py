import json, sys, statistics as st, collections

R = json.load(open(sys.argv[1]))
groups = {
    'Alemán (baladas, Erk, Böhme, Fink, Zuccalmaglio, infantiles)': ['ballad40','ballad50','ballad60','ballad70','ballad80','boehme10','boehme20','erk5','erk10','erk20','erk30','fink0','kinder0','zuccal0','folkHaydn'],
    'China (han)': ['han1','han2'],
    'Irlanda (irl)': ['irl'],
    'Luxemburgo (lux)': ['lux'],
    'Checa/Eslovaca (dva)': ['dva0'],
    'Otros Essen (lot, test, variant)': ['lot','test0','test1','testd','teste','variant0'],
    'Escocia (Aird’s Airs)': ['book1','book2','book3','book4','book5','book6'],
}
allrecs = [r for v in R.values() for r in v]

def pct(a, b):
    return round(100 * a / b, 1) if b else 0.0

def summarize(recs, label):
    n = len(recs)
    if not n:
        return None
    amb = [r['ambitus'] for r in recs]
    ints = [i for r in recs for i in r['ints']]
    tot = len(ints)
    ab = [abs(i) for i in ints]
    cats = collections.Counter()
    for a in ab:
        if a == 0: cats['repetida'] += 1
        elif a <= 2: cats['grado (1-2 st)'] += 1
        elif a <= 4: cats['tercera (3-4 st)'] += 1
        elif a <= 7: cats['4ª-5ª (5-7 st)'] += 1
        elif a <= 12: cats['salto 8-12 st'] += 1
        else: cats['>octava'] += 1
    # leap recovery (>=5 semitones): next interval opposite direction and step
    lp = rec_step = rec_opp = rec_any = 0
    for r in recs:
        ii = r['ints']
        for a, b in zip(ii, ii[1:]):
            if abs(a) >= 5:
                lp += 1
                if b != 0 and (a > 0) != (b > 0):
                    rec_opp += 1
                    if abs(b) <= 2: rec_step += 1
    mode = collections.Counter(r['mode'] for r in recs)
    last = collections.Counter(r['last_deg'] for r in recs)
    first = collections.Counter(r['first_deg'] for r in recs)
    ts = collections.Counter(r['ts'] for r in recs)
    deg = collections.Counter()
    for r in recs:
        for k, v in r['deg_hist'].items():
            deg[int(k)] += v
    totd = sum(deg.values())
    forms = collections.Counter(r['form4'] for r in recs if 4 <= len(r['form4']) <= 8)
    cl = [r['climax_pos'] for r in recs]
    return {
        'label': label, 'n_canciones': n, 'n_intervalos': tot,
        'ambitus_mediana': st.median(amb),
        'ambitus_<=octava_%': pct(sum(a <= 12 for a in amb), n),
        'ambitus_<=novena_%': pct(sum(a <= 14 for a in amb), n),
        'intervalos_%': {k: pct(v, tot) for k, v in cats.most_common()},
        'saltos>=5st': lp,
        'tras_salto_cambio_direccion_%': pct(rec_opp, lp),
        'tras_salto_cambio_direccion_por_grado_%': pct(rec_step, lp),
        'modo_%': {k: pct(v, n) for k, v in mode.most_common()},
        'final_en_tonica_%': pct(last[0], n),
        'final_grados_%': {k: pct(v, n) for k, v in last.most_common(5)},
        'inicio_grados_%': {k: pct(v, n) for k, v in first.most_common(5)},
        'compas_%': {k: pct(v, n) for k, v in ts.most_common(5)},
        'grados_nota_%': {k: pct(deg[k], totd) for k in range(12)},
        'clímax_pos_mediana': round(st.median(cl), 2),
        'clímax_unico_%': pct(sum(r['climax_count'] == 1 for r in recs), n),
        'segunda_mitad_mas_grave_%': pct(sum(r['half_diff'] < 0 for r in recs), n),
        'compases_mediana': st.median(r['nbars'] for r in recs),
        'repeticion_compas_media_%': round(100 * st.mean(r['bar_rep'] for r in recs), 1),
        'formas_4c_top': [(k, pct(v, sum(forms.values()))) for k, v in forms.most_common(8)],
    }

out = []
out.append(summarize(allrecs, 'TODO EL CORPUS'))
for label, keys in groups.items():
    recs = [r for k in keys for r in R.get(k, [])]
    s = summarize(recs, label)
    if s: out.append(s)
mj = [r for r in allrecs if r['mode'] == 'major']
mn = [r for r in allrecs if r['mode'] == 'minor']
out.append(summarize(mj, 'SOLO MAYOR'))
out.append(summarize(mn, 'SOLO MENOR'))
print(json.dumps(out, ensure_ascii=False, indent=1))
