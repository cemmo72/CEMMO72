import glob, json, collections, statistics as st, sys, re, os

D = sys.argv[1]
files = sorted(glob.glob(os.path.join(D, '**/*.str'), recursive=True))
files = [f for f in files if 'stress-format-space' in f] or files

def pos_class(p, ts):
    # p: fraction of measure; ts: '404' or '204'
    beats = 4 if ts == '404' else 2
    x = (p % 1.0) * beats
    r = round(x, 3)
    if abs(r - round(r)) < 0.02:
        b = int(round(r)) % beats
        return 'T%d' % (b + 1)  # tiempo 1..n
    half = r * 2
    if abs(half - round(half)) < 0.02:
        return 'Y%d' % (int(r) + 1)  # "y" (contratiempo) tras el tiempo
    return 'otro'

rows = []
per_song = []
for f in files:
    sy = []
    for line in open(f):
        p = line.split()
        if len(p) < 6: continue
        ts, on, pitch, deg, stress, word = p[0], float(p[1]), int(p[2]), int(p[3]), int(p[4]), p[5]
        sy.append((ts, on, pitch, deg, stress, word))
    per_song.append(len(sy))
    # absolute onset: need measure index; file gives position within measure only -> reconstruct by wrap detection
    meas = 0; prev = None; absu = []
    for (ts, on, pitch, deg, stress, word) in sy:
        if prev is not None and on < prev - 1e-6:
            meas += 1
        prev = on
        absu.append(meas + on)
    for i, (ts, on, pitch, deg, stress, word) in enumerate(sy):
        dur = (absu[i+1] - absu[i]) if i + 1 < len(sy) else None
        pc = pos_class(on, ts)
        prevp = sy[i-1][2] if i > 0 else None
        nextp = sy[i+1][2] if i + 1 < len(sy) else None
        rows.append(dict(ts=ts, pc=pc, stress=stress, pitch=pitch, dur=dur, prev=prevp, nxt=nextp,
                         mono=word.endswith('[1]') and True))

use = [r for r in rows if r['stress'] in (0, 1, 2)]
n = len(use)
def pct(a, b): return round(100 * a / b, 1) if b else 0.0
res = {'canciones': len(files), 'silabas_con_acento_codificado': n,
       'distribucion_acento_%': {str(k): pct(sum(r['stress'] == k for r in use), n) for k in (0, 1, 2)}}

# 4/4 only
u4 = [r for r in use if r['ts'] == '404']
res['silabas_4/4'] = len(u4)
pos = collections.defaultdict(collections.Counter)
for r in u4:
    pos[r['pc']][r['stress']] += 1
tot_pos = {k: sum(v.values()) for k, v in pos.items()}
res['posicion_%_de_todas_las_silabas'] = {k: pct(tot_pos[k], len(u4)) for k in sorted(tot_pos, key=lambda k: -tot_pos[k])}
res['acentuada_(1)_por_posicion_%'] = {k: pct(pos[k][1], tot_pos[k]) for k in sorted(tot_pos, key=lambda k: -tot_pos[k])}
res['atona_(0)_por_posicion_%'] = {k: pct(pos[k][0], tot_pos[k]) for k in sorted(tot_pos, key=lambda k: -tot_pos[k])}
# dónde caen las acentuadas 1
st1 = [r for r in u4 if r['stress'] == 1]
c1 = collections.Counter(r['pc'] for r in st1)
res['donde_caen_las_acentuadas_%'] = {k: pct(v, len(st1)) for k, v in c1.most_common()}
st0 = [r for r in u4 if r['stress'] == 0]
c0 = collections.Counter(r['pc'] for r in st0)
res['donde_caen_las_atonas_%'] = {k: pct(v, len(st0)) for k, v in c0.most_common()}
# acentuada en tiempo (T) vs fuera
ontime = lambda r: r['pc'].startswith('T')
res['acentuadas_en_tiempo_%'] = pct(sum(ontime(r) for r in st1), len(st1))
res['atonas_en_tiempo_%'] = pct(sum(ontime(r) for r in st0), len(st0))
strong = lambda r: r['pc'] in ('T1', 'T3')
res['acentuadas_en_tiempos_1_o_3_%'] = pct(sum(strong(r) for r in st1), len(st1))
res['atonas_en_tiempos_1_o_3_%'] = pct(sum(strong(r) for r in st0), len(st0))
res['acentuadas_en_tiempo_1_%'] = pct(sum(r['pc'] == 'T1' for r in st1), len(st1))
res['atonas_en_tiempo_1_%'] = pct(sum(r['pc'] == 'T1' for r in st0), len(st0))
# duración (en compases) de sílaba acentuada vs átona
def med(xs): return round(st.median(xs), 3) if xs else None
d1 = [r['dur'] for r in use if r['stress'] == 1 and r['dur'] and 0 < r['dur'] < 1]
d0 = [r['dur'] for r in use if r['stress'] == 0 and r['dur'] and 0 < r['dur'] < 1]
res['duracion_mediana_compases'] = {'acentuada': med(d1), 'atona': med(d0)}
res['duracion_media_compases'] = {'acentuada': round(st.mean(d1), 3), 'atona': round(st.mean(d0), 3)}
res['sílaba_larga_>=0.25_compas_%'] = {'acentuada': pct(sum(x >= 0.25 for x in d1), len(d1)), 'atona': pct(sum(x >= 0.25 for x in d0), len(d0))}
# altura relativa a vecinas
def higher(r):
    ps = [x for x in (r['prev'], r['nxt']) if x is not None]
    return all(r['pitch'] > x for x in ps) if ps else None
h1 = [higher(r) for r in use if r['stress'] == 1 and higher(r) is not None]
h0 = [higher(r) for r in use if r['stress'] == 0 and higher(r) is not None]
res['mas_aguda_que_vecinas_%'] = {'acentuada': pct(sum(h1), len(h1)), 'atona': pct(sum(h0), len(h0))}
# mismatch: acentuada en posicion débil (Y*,otro) y átona en T1
res['atonas_en_T1_%_de_las_T1'] = pct(pos['T1'][0], tot_pos['T1'])
res['acentuadas_%_de_las_T1'] = pct(pos['T1'][1], tot_pos['T1'])
res['silabas_por_cancion_mediana'] = st.median(per_song)
print(json.dumps(res, ensure_ascii=False, indent=1))
