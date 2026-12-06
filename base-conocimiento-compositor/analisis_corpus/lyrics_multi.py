import re, sys, json, random, collections, statistics as st, unicodedata, warnings
import pandas as pd
from pypinyin import pinyin, Style
warnings.filterwarnings('ignore')
random.seed(7)

VOW = 'aeiouáéíóúü'
STRONG = set('aeoáéíóú')
WEAK = set('iuü')
ACC = {'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u', 'ü': 'u'}

def nuclei_es(w):
    out = []; i = 0; n = len(w)
    while i < n:
        if w[i] in VOW:
            j = i + 1
            while j < n and w[j] in VOW:
                v1, v2 = w[j-1], w[j]
                join = (v1 in WEAK and v1 not in 'íú' and True) or (v2 in WEAK and v2 not in 'íú' and v1 in 'aeoáéó')
                if v1 in ('í', 'ú'): join = False
                if v1 in WEAK and v2 in 'íú': join = False if v1 != v2 else join
                if not join: break
                j += 1
            out.append((i, j)); i = j
        else:
            i += 1
    return out

def rhyme_es(word):
    w = word.lower()
    w = re.sub(r'[^a-záéíóúüñ]', '', w)
    if len(w) < 2: return None
    nu = nuclei_es(w)
    if not nu: return None
    stressed = None
    for k, (a, b) in enumerate(nu):
        if any(c in 'áéíóú' for c in w[a:b]): stressed = k; break
    if stressed is None:
        if len(nu) == 1: stressed = 0
        elif w[-1] in 'aeiouns' or w[-1] in VOW: stressed = len(nu) - 2
        else: stressed = len(nu) - 1
    a, b = nu[stressed]
    seg = w[a:b]
    # vocal tónica dentro del núcleo
    pos = a
    for t, c in enumerate(seg):
        if c in 'aeoáéó' or (c in 'íú'): pos = a + t; break
    else:
        pos = a + len(seg) - 1
    tail = w[pos:]
    tail_n = ''.join(ACC.get(c, c) for c in tail)
    vows = [c for c in tail_n if c in 'aeiou']
    # asonante: quitar semivocales i/u junto a otra vocal tras la tónica
    ason = []
    for idx, c in enumerate(tail_n):
        if c in 'aeiou':
            if idx > 0 and c in 'iu' and tail_n[idx-1] in 'aeiou': continue
            if idx + 1 < len(tail_n) and c in 'iu' and tail_n[idx+1] in 'aeiou' and idx > 0: continue
            ason.append(c)
    return tail_n, ''.join(ason)

def cls_es(a, b):
    ra, rb = rhyme_es(a), rhyme_es(b)
    if a.lower() == b.lower(): return 'idéntica'
    if not ra or not rb: return None
    if ra[0] == rb[0]: return 'consonante'
    if ra[1] == rb[1] and ra[1]: return 'asonante'
    return None

def strip_marks(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c))

def key_ar(w):
    w = re.sub(r'[ً-ٰٟـ]', '', w)
    w = re.sub(r'[^ء-ي]', '', w)
    return w[-2:] if len(w) >= 2 else None

def key_zh(line):
    ch = [c for c in line if '一' <= c <= '鿿']
    if not ch: return None
    f = pinyin(ch[-1], style=Style.FINALS, strict=False)
    return f[0][0] if f and f[0][0] else None

def key_gen(w):
    w = ''.join(c for c in w.lower() if c.isalpha())
    return w[-2:] if len(w) >= 2 else None

def cleanlines(text):
    text = re.sub(r'You might also like', '', text)
    text = re.sub(r'\d*Embed\s*$', '', text)
    lines = [l.strip() for l in text.replace('\r', '').split('\n')]
    return lines

def words(l): return re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)?", l, flags=re.UNICODE)

def analyze(texts, lang, endkey, cls, tokenizer='words', ttr_n=200):
    songs = 0; lines_per = []; units = []; rep = []; ttrs = []; stz = collections.Counter()
    adj = collections.Counter(); alt = collections.Counter(); base = collections.Counter()
    in_rhyme = tot_l = 0
    for t in texts:
        if not isinstance(t, str): continue
        raw = cleanlines(t)
        blocks = []; cur = []
        for l in raw:
            if re.match(r'^\[.*\]$', l) or re.match(r'^\(.*\)$', l) and False:
                if cur: blocks.append(cur); cur = []
                continue
            if not l:
                if cur: blocks.append(cur); cur = []
            else: cur.append(l)
        if cur: blocks.append(cur)
        lines = [l for b in blocks for l in b]
        if len(lines) < 8: continue
        songs += 1; lines_per.append(len(lines))
        if tokenizer == 'zh':
            u = [sum(1 for c in l if '一' <= c <= '鿿') for l in lines]
            toks = [c for l in lines for c in l if '一' <= c <= '鿿']
        else:
            u = [len(words(l)) for l in lines]
            toks = [w.lower() for l in lines for w in words(l)]
        units.extend(u)
        if len(toks) >= ttr_n: ttrs.append(len(set(toks[:ttr_n])) / ttr_n)
        norm = [re.sub(r'\W+', ' ', l.lower()).strip() for l in lines]
        c = collections.Counter(norm)
        rep.append(sum(1 for n in norm if c[n] > 1) / len(norm))
        for b in blocks: stz[min(len(b), 12)] += 1
        ends = []
        for b in blocks:
            e = []
            for l in b:
                if tokenizer == 'zh': e.append(l)
                else:
                    ws = words(l); e.append(ws[-1] if ws else '')
            ends.append(e)
        allend = [x for e in ends for x in e if x]
        for e in ends:
            for i in range(len(e) - 1):
                if e[i] and e[i+1]:
                    adj[cls(e[i], e[i+1]) or 'ninguna'] += 1
            for i in range(len(e) - 2):
                if e[i] and e[i+2]:
                    alt[cls(e[i], e[i+2]) or 'ninguna'] += 1
            for i, x in enumerate(e):
                if not x: continue
                tot_l += 1
                if any(j != i and e[j] and (cls(x, e[j]) not in (None, 'idéntica')) for j in range(len(e))): in_rhyme += 1
        if len(allend) >= 6:
            for _ in range(min(20, len(allend))):
                a, b = random.sample(allend, 2)
                base[cls(a, b) or 'ninguna'] += 1
    def p(c):
        t = sum(c.values())
        return {k: round(100 * v / t, 1) for k, v in c.most_common()} if t else {}
    us = sorted(units)
    return {
        'idioma': lang, 'canciones': songs, 'lineas_por_cancion_mediana': st.median(lines_per),
        'unidades_por_linea_mediana': st.median(units), 'unidades_p25_p75': [us[len(us)//4], us[3*len(us)//4]],
        'lineas_repetidas_%_mediana': round(100 * st.median(rep), 1),
        f'TTR_primeras_{ttr_n}_unidades_mediana': round(st.median(ttrs), 3) if ttrs else None,
        'estrofas_por_nº_de_lineas_%': {k: round(100 * v / sum(stz.values()), 1) for k, v in sorted(stz.items()) if v / sum(stz.values()) > 0.02},
        'rima_adyacentes_%': p(adj), 'rima_alternas_%': p(alt), 'azar_misma_cancion_%': p(base),
        'lineas_con_rima_no_identica_en_su_estrofa_%': round(100 * in_rhyme / tot_l, 1) if tot_l else None,
    }

out = {}
es = pd.read_parquet('es_train.parquet')['letra'].tolist()
out['español (YouTube, letras variadas)'] = analyze(es, 'es', None, cls_es)
ar = pd.read_parquet('ar_lyrics.parquet')
def cls_ar(a, b):
    if a == b: return 'idéntica'
    ka, kb = key_ar(a), key_ar(b)
    return 'últimas 2 letras iguales' if ka and ka == kb else None
out['árabe (todos)'] = analyze(ar['lyrics'].tolist(), 'ar', None, cls_ar)
out['árabe (rap)'] = analyze(ar[ar['genre'] == 'rap']['lyrics'].tolist(), 'ar', None, cls_ar)
out['árabe (pop)'] = analyze(ar[ar['genre'] == 'pop']['lyrics'].tolist(), 'ar', None, cls_ar)
zh = pd.read_csv('zh_lyrics.csv')
def cls_zh(a, b):
    ka, kb = key_zh(a), key_zh(b)
    if not ka or not kb: return None
    la = [c for c in a if '一' <= c <= '鿿'][-1]; lb = [c for c in b if '一' <= c <= '鿿'][-1]
    if la == lb: return 'idéntica'
    return 'final de pinyin igual' if ka == kb else None
out['chino (mandarín)'] = analyze(zh['text'].tolist(), 'zh', None, cls_zh, tokenizer='zh', ttr_n=200)
si = pd.read_parquet('si.parquet')
def cls_gen(a, b):
    if a.lower() == b.lower(): return 'idéntica'
    ka, kb = key_gen(a), key_gen(b)
    return 'últimas 2 letras iguales' if ka and ka == kb else None
out['cingalés'] = analyze(si['lyrics'].tolist(), 'si', None, cls_gen)
hi = pd.read_csv('hi_poetry.csv')
out['hindi/urdu (poesía)'] = analyze(hi['content'].tolist(), 'hi', None, cls_gen)
esp = pd.read_csv('es_poetry.csv')
out['español (poesía publicada)'] = analyze(esp['content'].tolist(), 'es', None, cls_es)
print(json.dumps(out, ensure_ascii=False, indent=1))
