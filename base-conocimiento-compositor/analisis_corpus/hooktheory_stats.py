import sys, gzip, json, collections, statistics as st
d = json.load(gzip.open(sys.argv[1]))
def pct(a, b): return round(100 * a / b, 1) if b else 0.0
MAJ = [2,2,1,2,2,2]; MIN = [2,1,2,2,1,2]
QUAL = {(4,3):'maj',(3,4):'min',(4,3,3):'7',(4,3,4):'maj7',(3,4,3):'min7',(3,3):'dim',(4,4):'aug',(2,5):'sus2',(5,2):'sus4',(3,3,3):'dim7',(3,3,4):'m7b5',(4,3,2):'6',(3,4,2):'m6',(4,3,3,4):'9',(4,3,4,3):'maj9',(3,4,3,4):'m9'}
tags = collections.Counter(); songs = set(); artists = set()
ints = collections.Counter(); rngs = []; deg = collections.Counter(); dur = collections.Counter(); pos = collections.Counter(); bpos = collections.Counter()
mode = collections.Counter(); nmel = 0; ctot = cin = 0; ctb = cinb = 0; gaps = collections.Counter(); keys_changes = 0
rdeg = collections.Counter(); rmv = collections.Counter(); qual = collections.Counter(); cdur = collections.Counter(); ndist = []; chperbar = []
grams = collections.Counter(); inv = 0; nch = 0; n_ann = 0; metr = collections.Counter(); nbars = []; nnotes_ann = []
first = collections.Counter(); last = collections.Counter()
for k, v in d.items():
    tags.update(v['tags'])
    if 'MELODY' not in v['tags'] or 'HARMONY' not in v['tags']: continue
    a = v['annotations']
    if not a['melody'] or not a['harmony'] or len(a['keys']) != 1 or len(a['meters']) != 1: continue
    n_ann += 1
    songs.add((v['hooktheory']['artist'], v['hooktheory']['song'])); artists.add(v['hooktheory']['artist'])
    key = a['keys'][0]; tonic = key['tonic_pitch_class']; sdi = key['scale_degree_intervals']
    mode['mayor' if sdi == MAJ else 'menor natural' if sdi == MIN else 'otro modo'] += 1
    m = a['meters'][0]; bpb = m['beats_per_bar']; metr[f"{bpb}/{m['beat_unit']}"] += 1
    mel = sorted(a['melody'], key=lambda n: n['onset'])
    P = [n['pitch_class'] + 12 * n['octave'] for n in mel]
    nmel += len(mel); nnotes_ann.append(len(mel)); rngs.append(max(P) - min(P))
    for x, y in zip(P, P[1:]):
        z = abs(y - x)
        ints['repetida' if z == 0 else 'grado (1-2)' if z <= 2 else 'tercera (3-4)' if z <= 4 else '4ª-5ª (5-7)' if z <= 7 else 'salto ≥8'] += 1
    for n in mel:
        deg[(n['pitch_class'] - tonic) % 12] += 1
        dd = n['offset'] - n['onset']
        dur['≤1/4' if dd <= .26 else '1/2' if dd <= .51 else '1' if dd <= 1.01 else '1,5' if dd <= 1.51 else '2' if dd <= 2.01 else '3-4' if dd <= 4.01 else '>4'] += 1
        fr = n['onset'] % 1
        pos['en el pulso' if fr < .01 else 'mitad (corchea)' if abs(fr - .5) < .01 else 'cuarto (semicorchea)' if min(abs(fr - .25), abs(fr - .75)) < .01 else 'tresillo' if min(abs(fr - 1/3), abs(fr - 2/3)) < .02 else 'otro'] += 1
        if bpb == 4 and m['beat_unit'] == 4: bpos[int(n['onset'] % 4)] += 1
    for x, y in zip(mel, mel[1:]):
        g = y['onset'] - x['offset']
        gaps['sin pausa' if g < .01 else '<1 pulso' if g < 1 else '1-3 pulsos' if g < 4 else '≥4 pulsos (frase nueva)'] += 1
    # armonía
    hs = sorted(a['harmony'], key=lambda c: c['onset'])
    seq = []
    for c in hs:
        pcs = [c['root_pitch_class']]
        for i in c['root_position_intervals']: pcs.append(pcs[-1] + i)
        c['pcs'] = set(x % 12 for x in pcs)
        q = QUAL.get(tuple(c['root_position_intervals']), 'otro')
        rd = (c['root_pitch_class'] - tonic) % 12
        if q != 'otro' or True:
            qual[q] += 1
        rdeg[rd] += 1; nch += 1; cdur[min(round(c['offset'] - c['onset']), 8)] += 1
        if c['inversion']: inv += 1
        if not seq or seq[-1] != rd: seq.append(rd)
    ndist.append(len(set((c['root_pitch_class'], tuple(c['root_position_intervals'])) for c in hs)))
    chperbar.append(len(hs) / max(1, a['num_beats'] / bpb)); nbars.append(a['num_beats'] / bpb)
    first[(hs[0]['root_pitch_class'] - tonic) % 12] += 1; last[(hs[-1]['root_pitch_class'] - tonic) % 12] += 1
    for x, y in zip(hs, hs[1:]): rmv[(y['root_pitch_class'] - x['root_pitch_class']) % 12] += 1
    for i in range(len(seq) - 3): grams[tuple(seq[i:i + 4])] += 1
    for n in mel:
        for c in hs:
            if c['onset'] <= n['onset'] < c['offset']:
                ctot += 1; i = n['pitch_class'] in c['pcs']; cin += i
                if n['onset'] % 1 < .01: ctb += 1; cinb += i
                break
n = sum(ints.values())
names = {0:'I',1:'♭II',2:'II',3:'♭III',4:'III',5:'IV',6:'♯IV',7:'V',8:'♭VI',9:'VI',10:'♭VII',11:'VII'}
out = {'anotaciones_analizadas': n_ann, 'canciones_distintas': len(songs), 'artistas_distintos': len(artists), 'notas_de_melodía': nmel,
 'modo_%': {k: pct(v, n_ann) for k, v in mode.most_common()}, 'compás_%': {k: pct(v, n_ann) for k, v in metr.most_common(4)},
 'compases_por_anotación_mediana': st.median(nbars),
 'intervalos_%': {k: pct(v, n) for k, v in ints.most_common()},
 'ámbito_mediano_st': st.median(rngs), 'ámbito_<=12_%': pct(sum(r <= 12 for r in rngs), len(rngs)), 'ámbito_<=19_%': pct(sum(r <= 19 for r in rngs), len(rngs)),
 'notas_de_melodía_por_anotación_mediana': st.median(nnotes_ann),
 'grado_cromático_de_la_melodía_%': {names[k]: pct(v, nmel) for k, v in sorted(deg.items())},
 'duración_de_nota_(pulsos)_%': {k: pct(v, nmel) for k, v in dur.most_common()},
 'inicio_dentro_del_pulso_%': {k: pct(v, nmel) for k, v in pos.most_common()},
 'inicio_por_pulso_en_4/4_%': {str(k + 1): pct(v, sum(bpos.values())) for k, v in sorted(bpos.items())},
 'pausa_entre_notas_%': {k: pct(v, sum(gaps.values())) for k, v in gaps.most_common()},
 'notas_del_acorde_total_%': pct(cin, ctot), 'notas_del_acorde_en_pulso_%': pct(cinb, ctb),
 'acordes_distintos_por_anotación_mediana': st.median(ndist), 'acordes_por_compás_mediana': round(st.median(chperbar), 2),
 'duración_de_acorde_(pulsos)_%': {str(k): pct(v, nch) for k, v in sorted(cdur.items())},
 'raíz_por_grado_%': {names[k]: pct(v, nch) for k, v in rdeg.most_common(9)},
 'movimiento_de_raíz_(st_asc.)_%': {str(k): pct(v, sum(rmv.values())) for k, v in rmv.most_common(7)},
 'calidad_del_acorde_%': {k: pct(v, nch) for k, v in qual.most_common(10)}, 'con_inversión_%': pct(inv, nch),
 'primer_acorde_%': {names[k]: pct(v, n_ann) for k, v in first.most_common(3)}, 'último_acorde_%': {names[k]: pct(v, n_ann) for k, v in last.most_common(4)},
 'cuatro_acordes_seguidos_más_frecuentes_(grados)_%_de_los_tramos': {'-'.join(names[x] for x in g): pct(c, sum(grams.values())) for g, c in grams.most_common(8)},
 'etiquetas': dict(tags.most_common(12))}
print(json.dumps(out, ensure_ascii=False, indent=1))
