import glob, os, re, sys, json, collections, statistics as st
import cmudict

LY, ML = sys.argv[1], sys.argv[2]
D = cmudict.dict()

def pct(a, b): return round(100 * a / b, 1) if b else 0.0

# ---------- melismas ----------
singles = melis = notes_in = 0
lens = collections.Counter()
songs_mel = 0
for f in sorted(glob.glob(os.path.join(ML, '**/*.*'), recursive=True)):
    if '__MACOSX' in f or os.path.isdir(f): continue
    txt = open(f, errors='ignore').read()
    txt = re.sub(r'%.*', '', txt)
    txt = re.sub(r'\[[^\]]*\]', ' ', txt)
    txt = re.sub(r'R\*\d+', ' ', txt)
    depth = 0; cur = 0; s = m = ni = 0
    for ch in txt:
        if ch == '(':
            depth = 1; cur = 0
        elif ch == ')':
            if depth:
                m += 1; ni += cur; lens[cur] += 1
            depth = 0
        elif ch.isdigit() and ch in '1234567':
            if depth: cur += 1
            else: s += 1
    if s + m < 20: continue
    songs_mel += 1
    singles += s; melis += m; notes_in += ni

syll = singles + melis
notes = singles + notes_in
mel_res = {
    'canciones': songs_mel, 'silabas': syll, 'notas': notes,
    'notas_por_silaba': round(notes / syll, 3),
    'silabas_melismaticas_%': pct(melis, syll),
    'notas_en_melismas_%_de_las_notas': pct(notes_in, notes),
    'notas_por_melisma_media': round(notes_in / melis, 2) if melis else None,
    'longitud_melisma_%': {str(k): pct(v, melis) for k, v in sorted(lens.items()) if k <= 6},
}

# ---------- letras ----------
def syl_count(w):
    p = D.get(w.lower())
    if p:
        return sum(1 for ph in p[0] if ph[-1].isdigit())
    return max(1, len(re.findall(r'[aeiouy]+', w.lower())))

def rhyme_info(w):
    p = D.get(w.lower())
    if not p: return None
    ph = p[0]
    idx = None
    for i in range(len(ph) - 1, -1, -1):
        if ph[i][-1] in '1': idx = i; break
    if idx is None:
        for i in range(len(ph) - 1, -1, -1):
            if ph[i][-1] in '2': idx = i; break
    if idx is None:
        for i in range(len(ph) - 1, -1, -1):
            if ph[i][-1].isdigit(): idx = i; break
    if idx is None: return None
    vowel = ph[idx][:-1]
    coda = tuple(x.rstrip('012') for x in ph[idx+1:])
    onset = ph[idx-1].rstrip('012') if idx > 0 else ''
    return vowel, coda, onset

def rel(a, b):
    ra, rb = rhyme_info(a), rhyme_info(b)
    if a == b: return 'idéntica'
    if not ra or not rb: return None
    if ra[0] == rb[0] and ra[1] == rb[1]:
        return 'perfecta' if ra[2] != rb[2] else 'idéntica'
    if ra[0] == rb[0]: return 'asonante'
    if ra[1] == rb[1] and ra[1]: return 'consonante'
    return None

pron = {
    'yo (I, me, my...)': {'i', "i'm", "i'll", "i've", "i'd", 'me', 'my', 'mine', 'myself'},
    'tú (you...)': {'you', "you're", "you'll", "you've", "you'd", 'your', 'yours', 'yourself'},
    'nosotros (we, us, our)': {'we', "we're", "we'll", "we've", 'us', 'our', 'ours'},
    'él/ella (he, she...)': {'he', "he's", 'him', 'his', 'she', "she's", 'her', 'hers'},
    'ellos (they...)': {'they', "they're", 'them', 'their', 'theirs'},
}
files = sorted(glob.glob(os.path.join(LY, '**/*.txt'), recursive=True))
tot_words = 0
pc = collections.Counter()
line_syl = []; line_words = []
lines_per_song = []; ttr = []; rep_lines = []; distinct_ratio = []
stanza_len = collections.Counter()
scheme4 = collections.Counter()
pair_rel = {'adyacentes': collections.Counter(), 'alternas': collections.Counter()}
lines_with_rhyme = lines_total_r = 0
end_identical_lines = 0
songs = 0
first_pron_songs = collections.Counter()
for f in files:
    raw = open(f, errors='ignore').read().replace('\r', '')
    raw = re.sub(r'\[[^\]]*\]', '', raw)
    blocks = [b for b in re.split(r'\n\s*\n', raw) if b.strip()]
    lines = []
    for b in blocks:
        ls = [l.strip() for l in b.split('\n') if l.strip()]
        stanza_len[len(ls)] += 1
        lines.extend(ls)
        toks = [[w for w in re.findall(r"[A-Za-z']+", l)] for l in ls]
        endw = [t[-1].lower().strip("'") if t else '' for t in toks]
        # esquemas de 4 líneas
        if len(ls) == 4 and all(endw):
            letters = {}; sch = ''
            for i, w in enumerate(endw):
                lab = None
                for j in range(i):
                    r = rel(w, endw[j])
                    if r in ('perfecta', 'idéntica'):
                        lab = sch[j]; break
                if lab is None:
                    lab = 'ABCD'[len(set(sch))]
                sch += lab
            scheme4[sch] += 1
        for i in range(len(ls) - 1):
            if endw[i] and endw[i+1]:
                r = rel(endw[i], endw[i+1]); pair_rel['adyacentes'][r or 'ninguna'] += 1
        for i in range(len(ls) - 2):
            if endw[i] and endw[i+2]:
                r = rel(endw[i], endw[i+2]); pair_rel['alternas'][r or 'ninguna'] += 1
        for i in range(len(ls)):
            if not endw[i]: continue
            lines_total_r += 1
            if any(rel(endw[i], endw[j]) in ('perfecta', 'idéntica') for j in range(len(ls)) if j != i and endw[j]):
                lines_with_rhyme += 1
    if len(lines) < 8: continue
    songs += 1
    lines_per_song.append(len(lines))
    words = []
    for l in lines:
        ws = re.findall(r"[A-Za-z']+", l)
        words.extend(w.lower() for w in ws)
        line_words.append(len(ws)); line_syl.append(sum(syl_count(w) for w in ws))
    ttr.append(len(set(words)) / len(words))
    norm = [re.sub(r"[^a-z' ]", '', l.lower()).strip() for l in lines]
    c = collections.Counter(norm)
    rep_lines.append(sum(1 for n in norm if c[n] > 1) / len(norm))
    distinct_ratio.append(len(c) / len(norm))
    tot_words += len(words)
    best = None; bc = -1
    for k, setw in pron.items():
        n = sum(1 for w in words if w in setw); pc[k] += n
        if n > bc: bc = n; best = k
    first_pron_songs[best] += 1

line_syl_sorted = sorted(line_syl)
ly_res = {
    'canciones': songs, 'lineas': len(line_syl), 'palabras': tot_words,
    'lineas_por_cancion_mediana': st.median(lines_per_song),
    'palabras_por_linea_mediana': st.median(line_words),
    'silabas_por_linea_mediana': st.median(line_syl),
    'silabas_por_linea_p25_p75': [line_syl_sorted[len(line_syl_sorted)//4], line_syl_sorted[3*len(line_syl_sorted)//4]],
    'silabas_por_linea_%': {str(k): pct(v, len(line_syl)) for k, v in sorted(collections.Counter(line_syl).items()) if 3 <= k <= 12},
    'estrofas_por_numero_de_lineas_%': {str(k): pct(v, sum(stanza_len.values())) for k, v in stanza_len.most_common(7)},
    'TTR_mediana(palabras_distintas/totales)': round(st.median(ttr), 3),
    'lineas_repetidas_%_mediana': round(100 * st.median(rep_lines), 1),
    'lineas_distintas/lineas_mediana': round(st.median(distinct_ratio), 3),
    'pronombres_%_de_las_palabras': {k: pct(v, tot_words) for k, v in pc.most_common()},
    'pronombre_mas_frecuente_por_cancion_%': {k: pct(v, songs) for k, v in first_pron_songs.most_common()},
    'esquema_estrofas_de_4_lineas_%': {k: pct(v, sum(scheme4.values())) for k, v in scheme4.most_common(10)},
    'n_estrofas_4_lineas': sum(scheme4.values()),
    'rima_final_entre_lineas_adyacentes_%': {k: pct(v, sum(pair_rel['adyacentes'].values())) for k, v in pair_rel['adyacentes'].most_common()},
    'rima_final_entre_lineas_alternas_%': {k: pct(v, sum(pair_rel['alternas'].values())) for k, v in pair_rel['alternas'].most_common()},
    'lineas_con_rima_perfecta_en_su_estrofa_%': pct(lines_with_rhyme, lines_total_r),
}
print(json.dumps({'melismas': mel_res, 'letras': ly_res}, ensure_ascii=False, indent=1))
