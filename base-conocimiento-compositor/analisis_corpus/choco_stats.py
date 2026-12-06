import glob, json, os, re, sys, collections, statistics as st

ROOT = sys.argv[1]
PARTS = sys.argv[2:]
PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
MAJ_PROF = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
MIN_PROF = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
NAMES = {0: 'I', 1: 'bII', 2: 'II', 3: 'bIII', 4: 'III', 5: 'IV', 6: '#IV', 7: 'V', 8: 'bVI', 9: 'VI', 10: 'bVII', 11: 'VII'}

def root_pc(s):
    m = re.match(r'^([A-G])([#b]*)$', s)
    if not m: return None
    v = PC[m.group(1)]
    for c in m.group(2): v += 1 if c == '#' else -1
    return v % 12

def parse(v):
    if v in ('N', 'X', '') or ':' not in v and len(v) > 3: return None
    if ':' in v:
        r, q = v.split(':', 1)
    else:
        r, q = v, 'maj'
    r = r.split('/')[0]
    rp = root_pc(r)
    if rp is None: return None
    q = q.split('/')[0]
    base = re.sub(r'\(.*?\)', '', q)
    if base.startswith('min') or base == 'm': cls = 'min' if base in ('min', 'm', 'min6', 'min7', 'min9', 'min11') or base.startswith('min') else 'min'
    if base == '' or base.startswith('maj') or base == 'M': cls = 'maj'
    if base.startswith('min'): cls = 'min'
    elif base.startswith('dim') or base == 'hdim7': cls = 'dim'
    elif base.startswith('aug'): cls = 'aug'
    elif base.startswith('sus'): cls = 'sus'
    elif base.startswith('maj') or base == '' : cls = 'maj'
    elif re.match(r'^(7|9|11|13)', base): cls = 'maj'  # séptima de dominante: base mayor
    else: cls = 'maj'
    # clase detallada para el reparto de calidades
    if base == 'maj' or base == '' or base == 'maj6' or base == '6': det = 'triada mayor'
    elif base == 'min' or base == 'min6': det = 'triada menor'
    elif base in ('7', '9', '11', '13'): det = 'séptima de dominante'
    elif base in ('maj7', 'maj9'): det = 'maj7'
    elif base in ('min7', 'min9', 'min11'): det = 'min7'
    elif base.startswith('sus'): det = 'suspendido'
    elif base.startswith('dim') or base == 'hdim7': det = 'disminuido'
    elif base.startswith('aug'): det = 'aumentado'
    else: det = 'otro'
    return rp, cls, det

def key_of(chords):
    h = [0.0] * 12
    for rp, cls, det, d in chords: h[rp] += d
    best = None
    for t in range(12):
        for prof, mode in ((MAJ_PROF, 'M'), (MIN_PROF, 'm')):
            # correlación de Pearson simple
            xs = [h[(t + i) % 12] for i in range(12)]
            mx = sum(xs) / 12; mp = sum(prof) / 12
            num = sum((x - mx) * (p - mp) for x, p in zip(xs, prof))
            den = (sum((x - mx) ** 2 for x in xs) * sum((p - mp) ** 2 for p in prof)) ** 0.5
            r = num / den if den else -1
            if best is None or r > best[0]: best = (r, t, mode)
    return best[1], best[2]

def pct(a, b): return round(100 * a / b, 1) if b else 0.0

LOOPS = [('I', 'V', 'vi', 'IV'), ('V', 'vi', 'IV', 'I'), ('vi', 'IV', 'I', 'V'), ('IV', 'I', 'V', 'vi')]
LOOPS2 = [('I', 'vi', 'IV', 'V'), ('vi', 'IV', 'V', 'I'), ('IV', 'V', 'I', 'vi'), ('V', 'I', 'vi', 'IV')]
LOOPS3 = [('I', 'IV', 'V', 'IV'), ('IV', 'V', 'IV', 'I'), ('V', 'IV', 'I', 'IV'), ('IV', 'I', 'IV', 'V')]
LOOPS4 = [('I', 'IV', 'I', 'IV'), ('IV', 'I', 'IV', 'I')]
LOOPS5 = [('vi', 'IV', 'I', 'V'), ('i', 'bVI', 'bIII', 'bVII'), ('i', 'bVII', 'bVI', 'bVII'), ('i', 'iv', 'bVII', 'bIII')]

out = {}
for part in PARTS:
    files = sorted(glob.glob(os.path.join(ROOT, part, '**/*.jams'), recursive=True))
    nsongs = 0; ch_per = []; quals = collections.Counter(); degc = collections.Counter(); mot = collections.Counter()
    voc = []; mode_cnt = collections.Counter(); ng4 = collections.Counter(); ng4s = collections.defaultdict(set)
    songs_loop = collections.Counter(); chrom = 0.0; tot = 0.0; nev = 0; modal_song = collections.Counter()
    for f in files:
        d = json.load(open(f))
        ann = None
        for a in d['annotations']:
            if a['namespace'] in ('chord', 'chord_harte'):
                ann = a; break
        if not ann or len(ann['data']) < 8: continue
        ev = []
        for x in ann['data']:
            p = parse(x['value'])
            if p: ev.append((p[0], p[1], p[2], max(float(x['duration']), 0.0)))
        if len(ev) < 8: continue
        nsongs += 1
        km = None
        for a in d['annotations']:
            if a['namespace'] == 'key_mode' and a['data']:
                dur = collections.Counter()
                for x in a['data']:
                    dur[x['value']] += float(x['duration'] or 0)
                km = dur.most_common(1)[0][0]
        if km:
            m = re.match(r'^([A-G][#b]*)[:\s]*(.*)$', km)
            tonic = root_pc(m.group(1)) if m else None
            mode = 'm' if m and 'min' in m.group(2).lower() else 'M'
            if tonic is None: continue
            have_key = True
        else:
            have_key = False
            tonic = 0; mode = '?'
        mode_cnt[mode] += 1
        seq = []; prev = None
        for rp, cls, det, dur in ev:
            rel = (rp - tonic) % 12
            lab = NAMES[rel]
            if cls in ('min', 'dim'): lab = lab.lower()
            quals[det] += 1; nev += 1
            if have_key: degc[lab] += 1
            tot += dur
            if rel in (1, 3, 6, 8, 10): chrom += dur
            if lab != prev:
                seq.append((lab, rel)); prev = lab
        ch_per.append(len(ev))
        labs = [s for s, r in seq]
        voc.append(len(set(labs)))
        for (a, ra), (b, rb) in zip(seq, seq[1:]):
            mot[(rb - ra) % 12] += 1
        if not have_key:
            continue
        for i in range(len(labs) - 3):
            k = tuple(labs[i:i+4]); ng4[k] += 1; ng4s[k].add(f)
        s4 = set(tuple(labs[i:i+4]) for i in range(len(labs) - 3))
        for name, L in (('I–V–vi–IV (cualquier rotación)', LOOPS), ('I–vi–IV–V (cualquier rotación)', LOOPS2), ('I–IV–V–IV (rotaciones)', LOOPS3), ('I–IV–I–IV / IV–I–IV–I', LOOPS4)):
            if any(l in s4 for l in L): songs_loop[name] += 1
        for lab in set(labs):
            if lab in ('bVII', 'bVI', 'iv', 'bIII'): modal_song[lab] += 1
    totm = sum(mot.values()); tot_d = sum(degc.values())
    out[part] = {
        'canciones': nsongs, 'eventos_de_acorde': nev,
        'acordes_por_cancion_mediana': st.median(ch_per) if ch_per else None,
        'modo_mayor_%': pct(mode_cnt['M'], nsongs),
        'acordes_distintos_mediana': st.median(voc) if voc else None,
        'acordes_distintos_<=4_%': pct(sum(v <= 4 for v in voc), len(voc)),
        'calidad_%': {k: pct(v, nev) for k, v in quals.most_common(8)},
        'grado_%': {k: pct(v, tot_d) for k, v in degc.most_common(14)},
        'tiempo_no_diatonico_%': pct(chrom, tot),
        'movimiento_raiz_%': {str(k): pct(v, totm) for k, v in sorted(mot.items(), key=lambda x: -x[1])[:8]},
        'canciones_con_bucle_%': {k: pct(v, nsongs) for k, v in songs_loop.items()},
        'canciones_con_acorde_%': {k: pct(v, nsongs) for k, v in modal_song.most_common()},
        'tetragramas_top': [(' '.join(k), v, len(ng4s[k])) for k, v in ng4.most_common(8)],
    }
print(json.dumps(out, ensure_ascii=False, indent=1))
