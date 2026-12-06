import re, json, collections, statistics as st, warnings
import pandas as pd
warnings.filterwarnings('ignore')

def pct(a, b): return round(100 * a / b, 1) if b else 0.0
out = {}

# ---------------- PANTUN (malayo/indonesio) ----------------
def syl_ms(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    w = w.replace('ng', 'N').replace('ny', 'Y').replace('sy', 'S').replace('kh', 'K').replace('gh', 'G')
    n = len(re.findall(r'[aeiou]+', w))
    # diptongos ai, au, oi cuentan como una sílaba; otras secuencias de vocales se parten
    groups = re.findall(r'[aeiou]+', w)
    n = 0
    for g in groups:
        if len(g) == 1: n += 1
        elif g in ('ai', 'au', 'oi'): n += 1
        else: n += len(g)
    return max(n, 1)

def line_syl(l): return sum(syl_ms(w) for w in re.findall(r"[A-Za-z]+", l))

def rkey(l):
    w = re.findall(r"[A-Za-z]+", l)
    if not w: return None
    s = re.sub(r'ng', 'N', w[-1].lower()); s = re.sub(r'ny', 'Y', s)
    m = re.search(r'[aeiou][^aeiou]*$', s)
    return m.group(0) if m else s[-2:]

def key2(l):
    w = re.findall(r"[A-Za-z]+", l)
    return w[-1].lower()[-2:] if w and len(w[-1]) >= 2 else None

def scheme(keys):
    mp = {}; s = ''
    for k in keys:
        if k is None: s += '?'; continue
        if k not in mp: mp[k] = 'abcd'[len(mp)] if len(mp) < 4 else 'z'
        s += mp[k]
    return s

def pantun_stats(rows, name):
    n = 0; sy = []; sch = collections.Counter(); sch2 = collections.Counter(); per_pos = collections.defaultdict(list)
    for L in rows:
        if len(L) != 4 or any(not isinstance(x, str) or not x.strip() for x in L): continue
        n += 1
        s = [line_syl(l) for l in L]; sy.extend(s)
        for i, v in enumerate(s): per_pos[i].append(v)
        sch[scheme([rkey(l) for l in L])] += 1
        sch2[scheme([key2(l) for l in L])] += 1
    sys_ = sorted(sy)
    return {'pantun': n, 'silabas_por_verso_mediana': st.median(sy), 'p25_p75': [sys_[len(sys_)//4], sys_[3*len(sys_)//4]],
            'silabas_%': {str(k): pct(v, len(sy)) for k, v in sorted(collections.Counter(sy).items()) if 5 <= k <= 14},
            'esquema_rima_%(ultima_silaba)': {k: pct(v, n) for k, v in sch.most_common(6)},
            'esquema_rima_%(dos_ultimas_letras)': {k: pct(v, n) for k, v in sch2.most_common(6)}}
pm = pd.read_csv('pantun_m.csv'); out['pantun (maercaestro, 2.998)'] = pantun_stats(pm[['Line_1', 'Line_2', 'Line_3', 'Line_4']].values.tolist(), 'm')
pn = pd.read_csv('pantun_n.csv'); out['pantun (antonheryanto, 100)'] = pantun_stats(pn[['Line 1', 'Line 2', 'Line 3', 'Line 4']].values.tolist(), 'n')
pl = [json.loads(l) for l in open('pantun_l.jsonl')]
out['pantun (LorthGyu, etiqueta propia)'] = {'n': len(pl), 'esquemas_etiquetados': dict(collections.Counter(x['rhyme_scheme'] for x in pl).most_common(5)), 'lineas_por_pantun': dict(collections.Counter(len(x['lines']) for x in pl).most_common(4))}

# ---------------- GACELAS ----------------
h = [json.loads(l) for l in open('hafez.jsonl')]
cnt = collections.Counter(x['ghazal_id'] for x in h)
vals = sorted(cnt.values())
out['Hafez'] = {'gacelas': len(cnt), 'beyts_total': len(h), 'beyts_por_gacela_mediana': st.median(vals), 'p25_p75': [vals[len(vals)//4], vals[3*len(vals)//4]], 'min_max': [vals[0], vals[-1]]}
rk = json.load(open('rekhta_ghazals.json'))
couplets = []; muradaf = 0; tot = 0; radlen = collections.Counter(); matla_same = 0; matla_tot = 0
for poet, d in rk.items():
    for url, g in d.items():
        t = g.get('en-rm') or g.get('en')
        if not isinstance(t, str): continue
        lines = [l.strip() for l in t.split('\n') if l.strip()]
        if len(lines) < 4: continue
        nc = len(lines) // 2
        couplets.append(nc); tot += 1
        seconds = [re.findall(r"[^\W\d_]+", l.lower()) for l in lines[1::2]]
        seconds = [s for s in seconds if s]
        if len(seconds) < 3: continue
        best = 0
        for k in (1, 2, 3):
            ends = [tuple(s[-k:]) for s in seconds if len(s) >= k]
            if ends:
                c = collections.Counter(ends).most_common(1)[0]
                if c[1] / len(seconds) >= 0.8: best = k
        if best: muradaf += 1; radlen[best] += 1
        a = re.findall(r"[^\W\d_]+", lines[0].lower()); b = re.findall(r"[^\W\d_]+", lines[1].lower())
        if best and a and b:
            matla_tot += 1
            if tuple(a[-best:]) == tuple(b[-best:]): matla_same += 1
cs = sorted(couplets)
out['Rekhta (gacelas urdu)'] = {'gacelas': tot, 'beyts_por_gacela_mediana': st.median(cs), 'p25_p75': [cs[len(cs)//4], cs[3*len(cs)//4]],
                                 'con_>=5_beyts_%': pct(sum(c >= 5 for c in cs), len(cs)), 'con_>=7_beyts_%': pct(sum(c >= 7 for c in cs), len(cs)),
                                 'con_radif_(>=80%_de_las_segundas_líneas)_%': pct(muradaf, tot),
                                 'longitud_del_radif_en_palabras_%': {str(k): pct(v, muradaf) for k, v in sorted(radlen.items())},
                                 'matla_con_mismo_radif_en_las_dos_líneas_%': pct(matla_same, matla_tot)}

# ---------------- ITALIANO ----------------
V = 'aeiouàèéìíòóùú'
STRONG = set('aeoàèéòó')
def nuclei_it(w):
    w = w.lower()
    w = re.sub(r'(?<=[cg])i(?=[aou])', '', w); w = re.sub(r'(?<=sc)i(?=[aou])', '', w); w = re.sub(r'(?<=gl)i(?=[aeou])', '', w)
    w = re.sub(r'qu(?=[aeio])', 'q', w); w = re.sub(r'gu(?=[aeio])', 'g', w)
    n = 0; i = 0
    while i < len(w):
        if w[i] in V:
            j = i + 1
            while j < len(w) and w[j] in V:
                a, b = w[j-1], w[j]
                strong_a = a in STRONG or a in 'íú'; strong_b = b in STRONG or b in 'íú'
                join = (not strong_a) or (not strong_b)
                if a in 'íú' or b in 'íú': join = False
                if not join: break
                j += 1
            n += 1; i = j
        else: i += 1
    return n

def line_it(line):
    line = line.replace('’', "'")
    ws = re.findall(r"[a-zA-Zàèéìíòóùú']+", line)
    ws = [w for w in ws if re.search(r'[aeiouàèéìíòóùú]', w.lower())]
    if not ws: return None
    total = 0
    prev_end_v = False
    for w in ws:
        wl = w.lower()
        parts = wl.split("'")
        # elisión con apóstrofo: l'amor -> 'l' no suma sílaba
        for k, p in enumerate(parts):
            if not p: continue
            n = nuclei_it(p)
            if k < len(parts) - 1 and n == 1 and len(p) <= 2: n = 0
            total += n
        start_v = wl[0] in V or (wl[0] == 'h' and len(wl) > 1 and wl[1] in V)
        end_v = wl[-1] in V
        if prev_end_v and start_v and total > 0: total -= 1  # sinalefe
        prev_end_v = end_v
    last = ws[-1].lower()
    if last[-1] in 'àèéìíòóùú' or (nuclei_it(last) == 1 and last[-1] in 'àèéìíòóùú'): total += 1  # tronca
    return total

def it_stats(lines):
    c = collections.Counter(l for l in (line_it(x) for x in lines) if l)
    t = sum(c.values())
    return {'versos': t, 'distribución_%': {str(k): pct(v, t) for k, v in sorted(c.items(), key=lambda x: -x[1])[:8]}}
dante = [l.strip() for l in open('dante.txt', encoding='utf-8') if l.strip() and len(l.strip()) > 15]
out['Italiano: Dante (validación del método)'] = it_stats(dante)
poems = json.load(open('it_poems.json'))
by = collections.defaultdict(list); allines = []
for p in poems:
    y = p.get('year')
    try: y = int(re.findall(r'\d{4}', str(y))[0])
    except Exception: y = None
    lines = [l.strip() for l in str(p.get('text', '')).split('\n') if l.strip()]
    lines = [l for l in lines if len(l) > 12][:60]
    allines.extend(lines)
    era = 'sin año' if y is None else ('antes de 1700' if y < 1700 else ('1700-1849' if y < 1850 else ('1850-1899' if y < 1900 else '1900 en adelante')))
    by[era].extend(lines)
out['Italiano: Wikisource (todo)'] = it_stats(allines)
for era, ls in by.items(): out['Italiano: Wikisource ' + era] = it_stats(ls)
out['Italiano: nº de poemas'] = len(poems)

# ---------------- TELUGU (cine) ----------------
te = pd.read_csv('te_songs.csv')
lines_per = []; wpl = []; rep = []; years = collections.Counter()
for t in te['English Lyrics'].dropna().astype(str):
    ls = [l.strip() for l in t.split('\n') if l.strip()]
    if len(ls) < 8: continue
    lines_per.append(len(ls)); wpl.extend(len(re.findall(r"\w+", l)) for l in ls)
    norm = [re.sub(r'\W+', ' ', l.lower()) for l in ls]; c = collections.Counter(norm)
    rep.append(sum(1 for n in norm if c[n] > 1) / len(norm))
w2 = sorted(wpl)
out['Telugu cine (letra romanizada)'] = {'canciones': len(lines_per), 'lineas_mediana': st.median(lines_per), 'palabras_por_linea_mediana': st.median(wpl), 'p25_p75': [w2[len(w2)//4], w2[3*len(w2)//4]], 'lineas_repetidas_%_mediana': round(100*st.median(rep),1)}
print(json.dumps(out, ensure_ascii=False, indent=1))
