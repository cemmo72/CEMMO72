import sys, gzip, json, collections, statistics as st
simple = json.load(gzip.open(sys.argv[1])); raw = json.load(gzip.open(sys.argv[2]))
def pct(a, b): return round(100 * a / b, 1) if b else 0.0
sec = {}
for v in raw.values():
    s = v['json_api']['section']
    s = {'Chorus': 'Estribillo', 'Verse': 'Estrofa', 'Pre-Chorus': 'Pre-estribillo', 'Bridge': 'Puente', 'Intro': 'Intro', 'Outro': 'Outro'}.get(s)
    if s: sec[v['hash']] = (s, v['json_api']['artist'].lower(), v['json_api']['song'].lower())
def feat(a):
    mel = sorted(a['melody'], key=lambda n: n['onset'])
    if len(mel) < 6 or not a['harmony']: return None
    bpb = a['meters'][0]['beats_per_bar']; nb = a['num_beats']
    P = [n['pitch_class'] + 12 * n['octave'] for n in mel]
    hs = sorted(a['harmony'], key=lambda c: c['onset']); tonic = a['keys'][0]['tonic_pitch_class']
    ints = [abs(y - x) for x, y in zip(P, P[1:])]
    return {'mean_pitch': st.mean(P), 'range': max(P) - min(P), 'dens': len(mel) / nb, 'dur': st.mean(n['offset'] - n['onset'] for n in mel),
            'rep': sum(i == 0 for i in ints) / len(ints), 'leap': sum(i >= 5 for i in ints) / len(ints),
            'onbeat': sum((n['onset'] % 1) < .01 for n in mel) / len(mel), 'chords_bar': len(hs) / (nb / bpb), 'bars': nb / bpb,
            'nchords': len(set((c['root_pitch_class'], tuple(c['root_position_intervals'])) for c in hs)),
            'first_I': (hs[0]['root_pitch_class'] - tonic) % 12 == 0, 'last_I': (hs[-1]['root_pitch_class'] - tonic) % 12 == 0, 'last_V': (hs[-1]['root_pitch_class'] - tonic) % 12 == 7,
            'max_pitch': max(P), 'min_pitch': min(P)}
by = collections.defaultdict(list); songs = collections.defaultdict(lambda: collections.defaultdict(list))
for k, v in simple.items():
    h = v['hooktheory']['id']
    if h not in sec or 'MELODY' not in v['tags'] or 'HARMONY' not in v['tags']: continue
    a = v['annotations']
    if len(a['keys']) != 1 or len(a['meters']) != 1 or not a['melody']: continue
    f = feat(a)
    if not f: continue
    s, ar, so = sec[h]
    by[s].append(f); songs[(ar, so)][s].append(f)
out = {'por_sección': {}, 'pares_en_la_misma_canción': {}}
for s, fs in sorted(by.items(), key=lambda x: -len(x[1])):
    out['por_sección'][s] = {'n': len(fs), 'compases_mediana': st.median(f['bars'] for f in fs), 'notas_por_pulso_media': round(st.mean(f['dens'] for f in fs), 3),
        'altura_media_(semitonos)_': round(st.mean(f['mean_pitch'] for f in fs), 2), 'ámbito_mediano_st': st.median(f['range'] for f in fs),
        'repetición_de_nota_%': round(100 * st.mean(f['rep'] for f in fs), 1), 'saltos_≥5_st_%': round(100 * st.mean(f['leap'] for f in fs), 1),
        'inicio_en_pulso_%': round(100 * st.mean(f['onbeat'] for f in fs), 1), 'acordes_por_compás_media': round(st.mean(f['chords_bar'] for f in fs), 2),
        'acordes_distintos_mediana': st.median(f['nchords'] for f in fs), 'empieza_en_I_%': pct(sum(f['first_I'] for f in fs), len(fs)),
        'termina_en_I_%': pct(sum(f['last_I'] for f in fs), len(fs)), 'termina_en_V_%': pct(sum(f['last_V'] for f in fs), len(fs))}
def pair(a, b):
    n = hi = dens = rng = rep = ch = 0; diffs = []; rd = []; dd = []
    for key, d in songs.items():
        if a in d and b in d:
            x = st.mean(f['mean_pitch'] for f in d[a]); y = st.mean(f['mean_pitch'] for f in d[b])
            dx = st.mean(f['dens'] for f in d[a]); dy = st.mean(f['dens'] for f in d[b])
            rx = st.mean(f['range'] for f in d[a]); ry = st.mean(f['range'] for f in d[b])
            n += 1; hi += y > x; dens += dy > dx; rng += ry > rx
            ch += st.mean(f['chords_bar'] for f in d[b]) > st.mean(f['chords_bar'] for f in d[a])
            diffs.append(y - x); rd.append(ry - rx); dd.append(dy - dx)
    return {'canciones_con_ambas': n, f'{b}_más_agudo_que_{a}_%': pct(hi, n), 'diferencia_media_de_altura_st': round(st.mean(diffs), 2), 'diferencia_mediana_de_altura_st': round(st.median(diffs), 2),
            f'{b}_con_más_notas_por_pulso_%': pct(dens, n), f'{b}_con_más_ámbito_%': pct(rng, n), f'{b}_con_más_acordes_por_compás_%': pct(ch, n), 'diferencia_mediana_de_ámbito_st': st.median(rd)}
out['pares_en_la_misma_canción']['Estrofa → Estribillo'] = pair('Estrofa', 'Estribillo')
out['pares_en_la_misma_canción']['Estrofa → Pre-estribillo'] = pair('Estrofa', 'Pre-estribillo')
out['pares_en_la_misma_canción']['Estrofa → Puente'] = pair('Estrofa', 'Puente')
out['pares_en_la_misma_canción']['Estribillo → Puente'] = pair('Estribillo', 'Puente')
print(json.dumps(out, ensure_ascii=False, indent=1))
