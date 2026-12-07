"""Mide sílabas por nota, ritmo y melodía vocal en MIDIs de karaoke (eventos de letra) de Lakh MIDI, por idioma.
Uso: python3 lakh_karaoke_stats.py URL_tar.gz salida.jsonl
No se guarda texto de letras: solo estadísticas por canción."""
import sys, io, re, json, tarfile, urllib.request, collections, multiprocessing as mp
import mido
VOW = re.compile(r'[aeiouyáéíóúüàèìòùâêîôûäöãõåæœø]+', re.I)
LET = re.compile(r'[^\W\d_]')
_det = None
def det():
    global _det
    if _det is None:
        from lingua import Language as L, LanguageDetectorBuilder as B
        _det = (B.from_languages(L.ENGLISH, L.SPANISH, L.PORTUGUESE, L.FRENCH, L.ITALIAN, L.GERMAN, L.DUTCH, L.CATALAN, L.RUSSIAN,
                                 L.SWEDISH, L.POLISH, L.FINNISH, L.DANISH, L.TURKISH, L.INDONESIAN, L.LATIN, L.HUNGARIAN, L.CZECH, L.ROMANIAN).build())
    return _det
def work(item):
    name, data = item
    try:
        mf = mido.MidiFile(file=io.BytesIO(data), clip=True)
    except Exception:
        return None
    tpb = mf.ticks_per_beat
    if not tpb: return None
    lyr = []; onsets = collections.defaultdict(list)
    for ti, tr in enumerate(mf.tracks):
        t = 0
        for m in tr:
            t += m.time
            if m.type == 'lyrics':
                lyr.append((t, m.text))
            elif m.type == 'note_on' and m.velocity > 0 and getattr(m, 'channel', 0) != 9:
                onsets[(ti, m.channel)].append((t, m.note))
    toks = []; nl = []
    for t, s in sorted(lyr, key=lambda x: x[0]):
        if s.startswith('@'): continue
        newline = bool(re.search(r'[\r\n/\\]', s)) or s.startswith(('/', '\\'))
        core = re.sub(r'[\r\n/\\]', '', s)
        if LET.search(core): toks.append((t, core, newline))
        elif newline and toks: toks[-1] = (toks[-1][0], toks[-1][1], True)
    if len(toks) < 40: return None
    ticks = [t for t, _, _ in toks]; tol = max(2, tpb // 8)
    best = None
    for key, ons in onsets.items():
        if len(ons) < len(toks) * 0.6: continue
        ot = sorted(set(x[0] for x in ons))
        import bisect
        hit = 0
        for t in ticks:
            i = bisect.bisect_left(ot, t - tol)
            if i < len(ot) and ot[i] <= t + tol: hit += 1
        if best is None or hit > best[0]: best = (hit, key)
    if not best or best[0] < 0.7 * len(toks): return None
    vg = sum(len(VOW.findall(c)) for _, c, _ in toks) / len(toks)
    text = ''.join(c if c.endswith(' ') else c for _, c, _ in toks)
    text = re.sub(r'\s+', ' ', re.sub(r'-\s*', '', text)).strip()
    if len(text) < 80: return None
    try:
        cv = det().compute_language_confidence_values(text)
        lang, conf = cv[0].language.name, cv[0].value
    except Exception:
        return None
    ons = sorted(onsets[best[1]], key=lambda x: x[0])
    # melodía: una nota (la más aguda) por instante
    mel = {}
    for t, p in ons: mel[t] = max(mel.get(t, 0), p)
    mt = sorted(mel); mp_ = [mel[t] for t in mt]
    import bisect
    kdist = collections.Counter(); posd = collections.Counter(); durd = collections.Counter(); ints = collections.Counter()
    for i, (t, c, nlw) in enumerate(toks):
        t2 = toks[i + 1][0] if i + 1 < len(toks) else t + tpb
        a = bisect.bisect_left(mt, t - tol); b = bisect.bisect_left(mt, t2 - tol)
        k = b - a
        if k < 1: continue
        kdist[min(k, 4)] += 1
        fr = ((mt[a] / tpb) % 1)
        posd['pulso' if fr < .06 or fr > .94 else 'mitad' if abs(fr - .5) < .06 else 'cuarto' if min(abs(fr - .25), abs(fr - .75)) < .06 else 'otro'] += 1
        d = (t2 - mt[a]) / tpb
        durd['≤1/4' if d <= .3 else '1/2' if d <= .6 else '1' if d <= 1.2 else '1,5' if d <= 1.7 else '2' if d <= 2.4 else '>2'] += 1
    for x, y in zip(mp_, mp_[1:]):
        z = abs(y - x)
        ints['rep' if z == 0 else 'grado' if z <= 2 else 'tercera' if z <= 4 else '4-5' if z <= 7 else 'salto8'] += 1
    lines = []; c = 0
    for t, s, nlw in toks:
        c += 1
        if nlw: lines.append(c); c = 0
    if c: lines.append(c)
    return {'f': name.split('/')[-1], 'lang': lang, 'conf': round(conf, 3), 'tpb': tpb, 'ntok': len(toks), 'vg': round(vg, 2),
            'k': dict(kdist), 'pos': dict(posd), 'dur': dict(durd), 'ints': dict(ints), 'range': max(mp_) - min(mp_) if mp_ else 0,
            'lines': lines}
def items(url):
    req = urllib.request.Request(url)
    resp = urllib.request.urlopen(req, timeout=120)
    tf = tarfile.open(fileobj=resp, mode='r|gz')
    n = 0
    for m in tf:
        if not m.isfile() or not m.name.lower().endswith(('.mid', '.midi', '.kar')): continue
        d = tf.extractfile(m).read(); n += 1
        if n % 5000 == 0: print('leídos', n, flush=True)
        if b'\xff\x05' in d: yield (m.name, d)
if __name__ == '__main__':
    url, out = sys.argv[1], sys.argv[2]
    ok = tot = 0
    with open(out, 'w') as fo, mp.Pool(4) as pool:
        for r in pool.imap_unordered(work, items(url), chunksize=4):
            tot += 1
            if r: ok += 1; fo.write(json.dumps(r, ensure_ascii=False) + '\n'); fo.flush()
            if tot % 500 == 0: print('con evento de letra:', tot, 'válidos:', ok, flush=True)
    print('FIN con evento de letra:', tot, 'válidos:', ok, flush=True)
