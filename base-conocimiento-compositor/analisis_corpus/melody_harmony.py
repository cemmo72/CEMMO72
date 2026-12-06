import glob, os, sys, re, json, bisect, collections, statistics as st

CLT, NLT = sys.argv[1], sys.argv[2]
rx = re.compile(r'^([b#]*)([IViv]+)(.*)$')

def tones(sym, root):
    m = rx.match(sym)
    if not m: return None
    num, suf = m.group(2), m.group(3)
    base = suf.split('/')[0]
    minor = num[0].islower()
    third = 3 if minor else 4
    fifth = 7
    ts = {0, third, fifth}
    if 'o' in base or 'h' in base: ts = {0, 3, 6}
    if '+' in base: ts = {0, 4, 8}
    if 's4' in base: ts = {0, 5, 7}
    if any(x in base for x in ('7', '65', '43', '42', '9', '11')) and 'x' not in base:
        ts.add(10)
    if 'x' in base: ts.add(11)
    if base.startswith('9') or 'd9' in base or '9' in base: ts.add(2)
    if '11' in base: ts.add(5)
    if 'b5' in base: ts.discard(7); ts.add(6)
    return {(root + x) % 12 for x in ts}

def load_chords(f):
    ev = []
    for line in open(f):
        p = line.rstrip('\n').split('\t')
        if len(p) < 7: continue
        try:
            t = float(p[1]); sym = p[2]; root = int(p[3])
        except ValueError: continue
        ts = tones(sym, root)
        if ts is None: continue
        ev.append((t, root, ts))
    ev.sort()
    return ev

def load_notes(f):
    ns = []
    for line in open(f):
        p = line.split()
        if len(p) < 4: continue
        try: ns.append((float(p[1]), int(p[2]), int(p[3])))
        except ValueError: pass
    return ns

def pct(a, b): return round(100 * a / b, 1) if b else 0.0

tot = ct = 0
bypos = collections.defaultdict(lambda: [0, 0])
rel = collections.Counter()
phr_end = [0, 0]
nct_step = [0, 0]  # NCT entre pasos
nct_strong = [0, 0]
songs = 0
for nf in sorted(glob.glob(os.path.join(NLT, '*.nlt'))):
    name = os.path.basename(nf).replace('.nlt', '')
    cf = os.path.join(CLT, name + '.clt')
    if not os.path.exists(cf): continue
    ch = load_chords(cf); ns = load_notes(nf)
    if len(ch) < 4 or len(ns) < 20: continue
    songs += 1
    onsets = [c[0] for c in ch]
    prev = None
    for i, (m, pitch, deg) in enumerate(ns):
        k = bisect.bisect_right(onsets, m + 0.01) - 1
        if k < 0: continue
        _, root, ts = ch[k]
        is_ct = deg in ts
        frac = m - int(m)
        pos = int(round(frac * 16)) % 16
        cls = 'tiempo 1' if pos == 0 else ('tiempos 2-4' if pos in (4, 8, 12) else ('corchea débil' if pos in (2, 6, 10, 14) else 'semicorchea'))
        bypos[cls][0] += 1; bypos[cls][1] += is_ct
        tot += 1; ct += is_ct
        rel[(deg - root) % 12] += 1
        # fin de frase
        nxt_gap = (ns[i+1][0] - m) if i + 1 < len(ns) else 99
        if nxt_gap > 0.5:
            phr_end[0] += 1; phr_end[1] += is_ct
        if not is_ct and 0 < i < len(ns) - 1:
            a = ns[i][1] - ns[i-1][1]; b = ns[i+1][1] - ns[i][1]
            nct_step[0] += 1
            if 0 < abs(a) <= 2 and 0 < abs(b) <= 2: nct_step[1] += 1
            nct_strong[0] += 1
            if cls in ('tiempo 1', 'tiempos 2-4'): nct_strong[1] += 1

names = {0: 'raíz', 1: '♭2', 2: '2', 3: '♭3', 4: '3', 5: '4', 6: '♯4/♭5', 7: '5', 8: '♭6', 9: '6', 10: '♭7', 11: '7'}
res = {
    'canciones': songs, 'notas': tot,
    'notas_del_acorde_%': pct(ct, tot),
    'por_posicion_notas_del_acorde_%': {k: [pct(v[1], v[0]), v[0]] for k, v in bypos.items()},
    'ultima_nota_de_frase_en_acorde_%': pct(phr_end[1], phr_end[0]),
    'notas_ajenas_entre_pasos_%': pct(nct_step[1], nct_step[0]),
    'notas_ajenas_en_tiempo_%': pct(nct_strong[1], nct_strong[0]),
    'intervalo_sobre_la_raiz_del_acorde_%': {names[k]: pct(v, tot) for k, v in sorted(rel.items(), key=lambda x: -x[1])},
}
print(json.dumps(res, ensure_ascii=False, indent=1))
