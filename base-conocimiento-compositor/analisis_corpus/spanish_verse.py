import re, json, zipfile, collections, statistics as st, glob, sys

VOW = 'aeiouáéíóúü'
WEAK = set('iuü')

def nuclei(w):
    out = []; i = 0; n = len(w)
    while i < n:
        if w[i] in VOW:
            j = i + 1
            while j < n and w[j] in VOW:
                v1, v2 = w[j-1], w[j]
                join = (v1 in 'iuü') or (v2 in 'iuü' and v1 in 'aeoáéó')
                if v1 in 'íú' or v2 in 'íú': join = False
                if not join: break
                j += 1
            out.append((i, j)); i = j
        else: i += 1
    return out

def info(word):
    w = re.sub(r'[^a-záéíóúüñ]', '', word.lower())
    if not w: return None
    nu = nuclei(w)
    if not nu: return None
    st_ = None
    for k, (a, b) in enumerate(nu):
        if any(c in 'áéíóú' for c in w[a:b]): st_ = k; break
    if st_ is None:
        if len(nu) == 1: st_ = 0
        elif w[-1] in VOW or w[-1] in 'ns': st_ = len(nu) - 2
        else: st_ = len(nu) - 1
    return w, nu, st_

def rhyme_keys(word):
    r = info(word)
    if not r: return None
    w, nu, k = r
    a, b = nu[k]
    seg = w[a:b]; pos = a + len(seg) - 1
    for t, c in enumerate(seg):
        if c in 'aeoáéóíú': pos = a + t; break
    tail = ''.join({'á': 'a', 'é': 'e', 'í': 'i', 'ó': 'o', 'ú': 'u', 'ü': 'u'}.get(c, c) for c in w[pos:])
    ason = []
    for idx, c in enumerate(tail):
        if c in 'aeiou':
            if idx > 0 and c in 'iu' and tail[idx-1] in 'aeiou': continue
            if idx + 1 < len(tail) and c in 'iu' and tail[idx+1] in 'aeiou' and idx > 0: continue
            ason.append(c)
    return tail, ''.join(ason)

def metric_syl(line):
    ws = re.findall(r"[A-Za-záéíóúüñÁÉÍÓÚÜÑ]+", line)
    ws = [w for w in ws if info(w)]
    if not ws: return None
    total = 0; prev_end_v = False
    for w in ws:
        w2, nu, k = info(w)
        total += len(nu)
        start_v = w2[0] in VOW or (w2[0] == 'h' and len(w2) > 1 and w2[1] in VOW)
        end_v = w2[-1] in VOW or w2[-1] == 'y'
        if prev_end_v and start_v: total -= 1
        prev_end_v = end_v
    last = info(ws[-1]); _, nu, k = last
    pos_from_end = len(nu) - 1 - k
    if pos_from_end == 0: total += 1
    elif pos_from_end >= 2: total -= 1
    return total

def rel(a, b):
    ka, kb = rhyme_keys(a), rhyme_keys(b)
    if a.lower() == b.lower(): return 'idéntica'
    if not ka or not kb: return None
    if ka[0] == kb[0]: return 'consonante'
    if ka[1] == kb[1] and ka[1]: return 'asonante'
    return None

def pct(a, b): return round(100 * a / b, 1) if b else 0.0

def endword(l):
    w = re.findall(r"[A-Za-záéíóúüñÁÉÍÓÚÜÑ]+", l)
    return w[-1] if w else ''
