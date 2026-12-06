import re, json, random, collections, statistics as st, warnings
import pandas as pd, cmudict
warnings.filterwarnings('ignore')
random.seed(11)
D = cmudict.dict()

def syl(w):
    p = D.get(w.lower())
    if p: return sum(1 for ph in p[0] if ph[-1].isdigit())
    return max(1, len(re.findall(r'[aeiouy]+', w.lower())))

def rinfo(w):
    p = D.get(w.lower())
    if not p: return None
    ph = p[0]; idx = None
    for i in range(len(ph) - 1, -1, -1):
        if ph[i][-1] == '1': idx = i; break
    if idx is None:
        for i in range(len(ph) - 1, -1, -1):
            if ph[i][-1] == '2': idx = i; break
    if idx is None:
        for i in range(len(ph) - 1, -1, -1):
            if ph[i][-1].isdigit(): idx = i; break
    if idx is None: return None
    return ph[idx][:-1], tuple(x.rstrip('012') for x in ph[idx+1:]), (ph[idx-1].rstrip('012') if idx > 0 else '')

def rel(a, b):
    if a == b: return 'idéntica'
    ra, rb = rinfo(a), rinfo(b)
    if not ra or not rb: return None
    if ra[0] == rb[0] and ra[1] == rb[1]: return 'perfecta' if ra[2] != rb[2] else 'idéntica'
    if ra[0] == rb[0]: return 'asonante'
    return None

def words(l): return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", l)

PR = {'yo': {'i', "i'm", "i'll", "i've", "i'd", 'me', 'my', 'mine', 'myself'}, 'tú': {'you', "you're", "you'll", "you've", "you'd", 'your', 'yours'}}

df = pd.read_csv('multi_test.csv')
res = collections.defaultdict(lambda: {'songs': 0, 'lines': [], 'sylpl': [], 'rep': [], 'ttr': [], 'adj': collections.Counter(), 'base': collections.Counter(), 'pron': collections.Counter(), 'words': 0, 'stz4': 0, 'stz': 0})
for g, t in zip(df['Genre'], df['Lyrics']):
    if not isinstance(t, str): continue
    t = re.sub(r'You might also like', '', t)
    raw = [l.strip() for l in t.replace('\r', '').split('\n')]
    blocks = []; cur = []
    for l in raw:
        if re.match(r'^\[.*\]$', l):
            if cur: blocks.append(cur); cur = []
            continue
        if not l:
            if cur: blocks.append(cur); cur = []
        else: cur.append(l)
    if cur: blocks.append(cur)
    lines = [l for b in blocks for l in b]
    if len(lines) < 8: continue
    r = res[g]; r['songs'] += 1; r['lines'].append(len(lines))
    ws = [words(l) for l in lines]
    r['sylpl'].extend(sum(syl(w) for w in x) for x in ws if x)
    toks = [w.lower() for x in ws for w in x]
    r['words'] += len(toks)
    if len(toks) >= 200: r['ttr'].append(len(set(toks[:200])) / 200)
    norm = [re.sub(r'\W+', ' ', l.lower()).strip() for l in lines]
    c = collections.Counter(norm); r['rep'].append(sum(1 for n in norm if c[n] > 1) / len(norm))
    for k, s in PR.items(): r['pron'][k] += sum(1 for w in toks if w in s)
    ends = []
    for b in blocks:
        e = []
        for l in b:
            w = words(l); e.append(w[-1].lower() if w else '')
        ends.append(e); r['stz'] += 1
        if len(b) == 4: r['stz4'] += 1
        for i in range(len(e) - 1):
            if e[i] and e[i+1]: r['adj'][rel(e[i], e[i+1]) or 'ninguna'] += 1
    allend = [x for e in ends for x in e if x]
    if len(allend) >= 6:
        for _ in range(min(20, len(allend))):
            a, b = random.sample(allend, 2)
            r['base'][rel(a, b) or 'ninguna'] += 1

def pc(c):
    t = sum(c.values())
    return {k: round(100 * v / t, 1) for k, v in c.most_common()} if t else {}

out = {}
for g, r in sorted(res.items(), key=lambda x: -x[1]['songs']):
    if r['songs'] < 60: continue
    sp = sorted(r['sylpl'])
    out[g] = {
        'canciones': r['songs'], 'lineas_mediana': st.median(r['lines']),
        'silabas_por_linea_mediana': st.median(r['sylpl']), 'silabas_p25_p75': [sp[len(sp)//4], sp[3*len(sp)//4]],
        'lineas_repetidas_%_mediana': round(100 * st.median(r['rep']), 1),
        'TTR200_mediana': round(st.median(r['ttr']), 3) if r['ttr'] else None,
        'yo_%_palabras': round(100 * r['pron']['yo'] / r['words'], 1), 'tú_%_palabras': round(100 * r['pron']['tú'] / r['words'], 1),
        'estrofas_de_4_lineas_%': round(100 * r['stz4'] / r['stz'], 1),
        'rima_adyacentes_%': pc(r['adj']), 'azar_%': pc(r['base']),
    }
print(json.dumps(out, ensure_ascii=False, indent=1))
