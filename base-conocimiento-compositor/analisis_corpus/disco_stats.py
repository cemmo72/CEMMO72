import glob, os, re, sys, json, collections, statistics as st

ROOT = sys.argv[1]
files = sorted(glob.glob(os.path.join(ROOT, 'tei/*/per-sonnet/*.xml')))
rx_l = re.compile(r'<l\b([^>]*)>')
rx_met = re.compile(r'met="([+\-]*)"')
rx_rh = re.compile(r'rhyme="([^"]*)"')
rx_en = re.compile(r'enjamb="')

def pct(a, b): return round(100 * a / b, 1) if b else 0.0

def classify(met):
    pos = {i + 1 for i, c in enumerate(met) if c == '+'}
    if 10 not in pos: return 'sin acento en 10.ª'
    has = lambda *a: all(x in pos for x in a)
    if has(2, 6): return 'heroico (2-6-10)'
    if has(3, 6): return 'melódico (3-6-10)'
    if has(4, 8): return 'sáfico (4-8-10)'
    if has(1, 6): return 'enfático (1-6-10)'
    if has(6): return 'con acento en 6.ª (otro)'
    if has(4): return 'con acento en 4.ª (otro)'
    return 'otro'

per = collections.defaultdict(lambda: {'n': 0, 'lines': 0, 'len': collections.Counter(), 'cls11': collections.Counter(),
                                       'schemes': collections.Counter(), 'quat': collections.Counter(), 'terc': collections.Counter(),
                                       'enj': 0, 'sylls': []})
for f in files:
    per_name = f.split('/tei/')[1].split('/')[0]
    t = open(f, encoding='utf-8').read()
    ls = rx_l.findall(t)
    mets = []; rhs = []
    for a in ls:
        m = rx_met.search(a); r = rx_rh.search(a)
        if not m: continue
        mets.append(m.group(1)); rhs.append(r.group(1) if r else '')
        if rx_en.search(a): per[per_name]['enj'] += 1
    if len(mets) != 14: continue
    d = per[per_name]
    d['n'] += 1; d['lines'] += 14
    for m in mets:
        d['len'][len(m)] += 1
        if len(m) == 11: d['cls11'][classify(m)] += 1
    if all(rhs):
        # normalizar esquema
        mp = {}; out = ''
        for r in rhs:
            if r not in mp: mp[r] = 'abcdefgh'[len(mp)] if len(mp) < 8 else 'z'
            out += mp[r]
        d['schemes'][out] += 1
        d['quat'][out[:8]] += 1
        d['terc'][out[8:]] += 1

tot = collections.Counter(); tot_cls = collections.Counter(); tot_len = collections.Counter(); tot_sch = collections.Counter()
tot_q = collections.Counter(); tot_t = collections.Counter(); N = L = E = 0
for k, d in per.items():
    N += d['n']; L += d['lines']; E += d['enj']
    tot_len.update(d['len']); tot_cls.update(d['cls11']); tot_sch.update(d['schemes']); tot_q.update(d['quat']); tot_t.update(d['terc'])
res = {'sonetos_con_14_versos': N, 'versos': L,
       'versos_por_periodo': {k: [d['n'], d['lines']] for k, d in per.items()},
       'silabas_metricas_por_verso_%': {str(k): pct(v, L) for k, v in sorted(tot_len.items(), key=lambda x: -x[1])[:6]},
       'versos_11_sílabas_%': pct(tot_len[11], L),
       'tipo_de_acentuacion_en_endecasilabos_%': {k: pct(v, sum(tot_cls.values())) for k, v in tot_cls.most_common()},
       'enjambement_%_de_los_versos': pct(E, L),
       'cuartetos_%': {k: pct(v, sum(tot_q.values())) for k, v in tot_q.most_common(6)},
       'tercetos_%': {k: pct(v, sum(tot_t.values())) for k, v in tot_t.most_common(8)},
       'esquema_completo_%': {k: pct(v, sum(tot_sch.values())) for k, v in tot_sch.most_common(6)}}
res['por_periodo'] = {}
for k, d in per.items():
    res['por_periodo'][k] = {
        'sonetos': d['n'],
        'endecasilabos_%': pct(d['len'][11], d['lines']),
        'cuarteto_abba_abba_%': pct(d['quat']['abbaabba'], sum(d['quat'].values())),
        'cuarteto_abab_abab_%': pct(d['quat']['abababab'], sum(d['quat'].values())),
        'terceto_cdc_dcd_%': pct(d['terc']['cdcdcd'], sum(d['terc'].values())),
        'terceto_cde_cde_%': pct(d['terc']['cdecde'], sum(d['terc'].values())),
        'enjambement_%': pct(d['enj'], d['lines'])}
print(json.dumps(res, ensure_ascii=False, indent=1))
