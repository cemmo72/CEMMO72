import re, glob, json, collections, statistics as st, os, sys

D = sys.argv[1]
files = sorted(glob.glob(os.path.join(D, '*.clt')))
rx = re.compile(r'^([b#]*)([IViv]+)')
NAMES_MAJ = {0:'I',1:'bII',2:'II',3:'bIII',4:'III',5:'IV',6:'#IV',7:'V',8:'bVI',9:'VI',10:'bVII',11:'VII'}

def load(f):
    ev = []
    for line in open(f):
        p = line.rstrip('\n').split('\t')
        if len(p) < 7:
            continue
        try:
            t = float(p[1]); sym = p[2]; root = int(p[3])
        except ValueError:
            continue
        m = rx.match(sym)
        if not m:
            continue
        minor = m.group(2)[0].islower()
        ev.append((t, root, 'm' if minor else 'M', sym))
    return ev

def label(root, q):
    base = NAMES_MAJ[root]
    return base.lower() if q == 'm' else base

songs = {}
for f in files:
    b = os.path.basename(f).replace('.clt', '')
    ana = b.rsplit('_', 1)[1]
    song = b.rsplit('_', 1)[0]
    songs.setdefault(ana, {})[song] = load(f)

out = {}
for ana, S in songs.items():
    chord_count = collections.Counter()
    chord_dur = collections.Counter()
    motion = collections.Counter()
    ng3 = collections.Counter(); ng4 = collections.Counter(); ng2 = collections.Counter()
    ng3_songs = collections.defaultdict(set); ng4_songs = collections.defaultdict(set)
    durs = []
    vocab = []
    chrom_time = 0.0; total_time = 0.0
    modal_songs = collections.Counter()
    mode_cnt = collections.Counter()
    n_ev = 0
    for song, ev in S.items():
        if len(ev) < 4: continue
        # mode by most frequent tonic chord quality
        tq = collections.Counter(q for t, r, q, s in ev if r == 0)
        mode = 'm' if tq['m'] > tq['M'] else 'M'
        mode_cnt[mode] += 1
        seq = []
        prev = None
        for i, (t, r, q, s) in enumerate(ev):
            lab = label(r, q)
            dur = (ev[i+1][0] - t) if i + 1 < len(ev) else None
            chord_count[lab] += 1
            if dur is not None and 0 < dur < 16:
                chord_dur[lab] += dur; total_time += dur
                durs.append(round(dur, 3))
                if r in (1, 3, 6, 8, 10):
                    chrom_time += dur
            n_ev += 1
            if lab != prev:
                seq.append((lab, r))
                prev = lab
        labs = [s for s, r in seq]
        vocab.append(len(set(labs)))
        for (a, ra), (b2, rb) in zip(seq, seq[1:]):
            motion[(rb - ra) % 12] += 1
        for i in range(len(labs) - 1):
            ng2[tuple(labs[i:i+2])] += 1
        for i in range(len(labs) - 2):
            k = tuple(labs[i:i+3]); ng3[k] += 1; ng3_songs[k].add(song)
        for i in range(len(labs) - 3):
            k = tuple(labs[i:i+4]); ng4[k] += 1; ng4_songs[k].add(song)
        for lab in set(labs):
            if lab in ('bVII', 'bVI', 'iv', 'bIII', 'bII'):
                modal_songs[lab] += 1
    nsongs = sum(mode_cnt.values())
    tot = sum(chord_count.values())
    totmot = sum(motion.values())
    dcounter = collections.Counter(durs)
    totd = len(durs)
    def pct(a, b): return round(100 * a / b, 1)
    out[ana] = {
        'canciones': nsongs, 'acordes_eventos': tot, 'modo_mayor_%': pct(mode_cnt['M'], nsongs),
        'acordes_distintos_mediana': st.median(vocab), 'acordes_distintos_<=4_%': pct(sum(v <= 4 for v in vocab), len(vocab)),
        'acordes_distintos_<=6_%': pct(sum(v <= 6 for v in vocab), len(vocab)),
        'frecuencia_acorde_%': {k: pct(v, tot) for k, v in chord_count.most_common(14)},
        'tiempo_cromatico_%': pct(chrom_time, total_time),
        'movimiento_raiz_%': {str(k): pct(v, totmot) for k, v in sorted(motion.items(), key=lambda x: -x[1])},
        'dur_acorde_compases_%': {str(k): pct(v, totd) for k, v in dcounter.most_common(8)},
        'dur_mediana_compases': st.median(durs),
        'bigramas_%': [(' '.join(k), pct(v, sum(ng2.values()))) for k, v in ng2.most_common(10)],
        'trigramas': [(' '.join(k), v, len(ng3_songs[k])) for k, v in ng3.most_common(12)],
        'tetragramas': [(' '.join(k), v, len(ng4_songs[k])) for k, v in ng4.most_common(12)],
        'canciones_con_acorde_%': {k: pct(v, nsongs) for k, v in modal_songs.most_common()},
    }
print(json.dumps(out, ensure_ascii=False, indent=1))
