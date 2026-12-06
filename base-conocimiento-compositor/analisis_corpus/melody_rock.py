import glob, os, sys, json, collections, statistics as st

D = sys.argv[1]
files = sorted(glob.glob(os.path.join(D, '*.nlt')))
GAP = 0.5  # medio compás de silencio = límite de frase

def pct(a, b): return round(100 * a / b, 1) if b else 0.0

songs = {}
for f in files:
    notes = []
    for line in open(f):
        p = line.split()
        if len(p) < 4: continue
        try:
            notes.append((float(p[1]), int(p[2]), int(p[3])))
        except ValueError:
            continue
    songs[os.path.basename(f)] = notes

all_int = []; after = collections.defaultdict(collections.Counter)
amb = []; lo = []; hi = []; meanp = []
phr_notes = []; phr_meas = []
climax_pos = collections.Counter(); phr_n_for_climax = 0
phr_end_deg = collections.Counter(); phr_start_deg = collections.Counter()
deg = collections.Counter()
pos16 = collections.Counter(); ioi16 = collections.Counter()
second_lower = 0; phr_total = 0
notes_per_measure = []
for name, ns in songs.items():
    if len(ns) < 20: continue
    ps = [n[1] for n in ns]
    amb.append(max(ps) - min(ps)); lo.append(min(ps)); hi.append(max(ps)); meanp.append(st.mean(ps))
    for m, p, d in ns:
        deg[d] += 1
        frac = m - int(m)
        pos16[int(round(frac * 16)) % 16] += 1
    # fases
    phrases = []; cur = [ns[0]]
    for a, b in zip(ns, ns[1:]):
        if b[0] - a[0] > GAP:
            phrases.append(cur); cur = [b]
        else:
            cur.append(b)
            ioi = b[0] - a[0]
            ioi16[round(ioi * 16)] += 1
    phrases.append(cur)
    # intervals dentro de frases
    for ph in phrases:
        ints = [b[1] - a[1] for a, b in zip(ph, ph[1:])]
        all_int.extend(ints)
        for a, b in zip(ints, ints[1:]):
            if abs(a) >= 5:
                k = 'cambia' if b != 0 and (a > 0) != (b > 0) else ('repite' if b == 0 else 'misma')
                after['salto>=5'][k] += 1
            elif 1 <= abs(a) <= 2:
                k = 'cambia' if b != 0 and (a > 0) != (b > 0) else ('repite' if b == 0 else 'misma')
                after['paso'][k] += 1
        if len(ph) >= 4:
            phr_notes.append(len(ph))
            phr_meas.append(ph[-1][0] - ph[0][0])
            pp = [x[1] for x in ph]
            mx = max(pp)
            idx = [i for i, v in enumerate(pp) if v == mx]
            first = idx[0] == 0; last = idx[-1] == len(pp) - 1
            climax_pos['primera nota' if first else ('última nota' if last else 'interior')] += 1
            phr_end_deg[ph[-1][2]] += 1
            phr_start_deg[ph[0][2]] += 1
            h = len(pp) // 2
            if st.mean(pp[h:]) < st.mean(pp[:h]): second_lower += 1
            phr_total += 1
        notes_per_measure.append(len(ph) / max(0.25, (ph[-1][0] - ph[0][0] + 0.125)))

n = len(all_int)
cats = collections.Counter()
for i in all_int:
    a = abs(i)
    if a == 0: cats['repetida'] += 1
    elif a <= 2: cats['grado (1-2 st)'] += 1
    elif a <= 4: cats['tercera (3-4 st)'] += 1
    elif a <= 7: cats['4ª-5ª (5-7 st)'] += 1
    elif a <= 12: cats['salto 8-12 st'] += 1
    else: cats['>octava'] += 1
res = {
    'canciones': len([1 for ns in songs.values() if len(ns) >= 20]),
    'notas': sum(len(v) for v in songs.values()), 'intervalos_dentro_de_frase': n,
    'intervalos_%': {k: pct(v, n) for k, v in cats.most_common()},
    'ascendentes_%_de_los_que_se_mueven': pct(sum(i > 0 for i in all_int), sum(i != 0 for i in all_int)),
    'ambito_mediana_st': st.median(amb), 'ambito_<=octava_%': pct(sum(a <= 12 for a in amb), len(amb)),
    'ambito_<=duodecima_%': pct(sum(a <= 19 for a in amb), len(amb)),
    'nota_mas_grave_mediana_midi': st.median(lo), 'nota_mas_aguda_mediana_midi': st.median(hi),
    'tras_paso': {k: pct(v, sum(after['paso'].values())) for k, v in after['paso'].items()},
    'tras_salto>=5': {k: pct(v, sum(after['salto>=5'].values())) for k, v in after['salto>=5'].items()},
    'frases_(>=4_notas)': phr_total,
    'frase_notas_mediana': st.median(phr_notes), 'frase_compases_mediana': round(st.median(phr_meas), 2),
    'frase_compases_p25_p75': [round(sorted(phr_meas)[len(phr_meas)//4], 2), round(sorted(phr_meas)[3*len(phr_meas)//4], 2)],
    'nota_mas_aguda_de_la_frase_%': {k: pct(v, phr_total) for k, v in climax_pos.most_common()},
    'frase_segunda_mitad_mas_grave_%': pct(second_lower, phr_total),
    'ultima_nota_frase_grado_%': {str(k): pct(v, phr_total) for k, v in phr_end_deg.most_common(8)},
    'primera_nota_frase_grado_%': {str(k): pct(v, phr_total) for k, v in phr_start_deg.most_common(6)},
    'notas_por_grado_%': {str(k): pct(deg[k], sum(deg.values())) for k in sorted(deg)},
    'posicion_en_compas_16avos_%': {str(k): pct(v, sum(pos16.values())) for k, v in sorted(pos16.items())},
    'IOI_en_16avos_%': {str(k): pct(v, sum(ioi16.values())) for k, v in sorted(ioi16.items(), key=lambda x: -x[1])[:8]},
}
print(json.dumps(res, ensure_ascii=False, indent=1))
