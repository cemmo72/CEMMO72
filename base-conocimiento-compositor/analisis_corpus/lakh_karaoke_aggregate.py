import sys, json, collections, statistics as st
def pct(a, b): return round(100 * a / b, 1) if b else 0.0
rows = [json.loads(l) for l in open(sys.argv[1])]
MINCONF = 0.9; MAXVG = 1.3
by = collections.defaultdict(list)
dropped = collections.Counter()
for r in rows:
    if r['conf'] < MINCONF: dropped['idioma incierto'] += 1; continue
    if r['vg'] > MAXVG: dropped['eventos de palabra entera, no de sílaba'] += 1; continue
    by[r['lang']].append(r)
out = {'canciones_leídas': len(rows), 'descartadas': dict(dropped), 'idiomas': {}}
for lang, rs in sorted(by.items(), key=lambda x: -len(x[1])):
    if len(rs) < 20: continue
    K = collections.Counter(); P = collections.Counter(); D = collections.Counter(); I = collections.Counter(); lens = []; rng = []; per_song = []
    for r in rs:
        for k, v in r['k'].items(): K[int(k)] += v
        for k, v in r['pos'].items(): P[k] += v
        for k, v in r['dur'].items(): D[k] += v
        for k, v in r['ints'].items(): I[k] += v
        lens += [x for x in r['lines'] if 2 <= x <= 40]; rng.append(r['range'])
        n = sum(r['k'].values())
        if n: per_song.append(sum(int(k) * v for k, v in r['k'].items()) / n)
    n = sum(K.values()); ni = sum(I.values())
    out['idiomas'][lang] = {'canciones': len(rs), 'sílabas': n,
      'notas_por_sílaba_(4+ cuenta 4)': round(sum(k * v for k, v in K.items()) / n, 3),
      'notas_por_sílaba_por_canción_mediana': round(st.median(per_song), 3),
      'sílabas_con_1_2_3_4+_notas_%': {str(k): pct(v, n) for k, v in sorted(K.items())},
      'sílabas_por_verso_mediana': st.median(lens) if lens else None, 'sílabas_por_verso_p25_p75': [sorted(lens)[len(lens)//4], sorted(lens)[3*len(lens)//4]] if lens else None,
      'inicio_en_el_pulso_%': {k: pct(v, sum(P.values())) for k, v in P.most_common()},
      'duración_hasta_la_siguiente_sílaba_(pulsos)_%': {k: pct(v, sum(D.values())) for k, v in D.most_common()},
      'intervalos_%': {k: pct(v, ni) for k, v in I.most_common()}, 'ámbito_mediano_st': st.median(rng)}
print(json.dumps(out, ensure_ascii=False, indent=1))
