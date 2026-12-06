import csv, glob, os, json, re, collections, statistics as st
import cmudict
D = cmudict.dict()
BASE = '/tmp/claude-0/s/750678634598/scratchpad/dl2/csd/CSD'

def pct(a, b): return round(100 * a / b, 1) if b else 0.0
def syl_en(w):
    w = w.lower()
    p = D.get(w)
    if p: return sum(1 for ph in p[0] if ph[-1].isdigit())
    return max(1, len(re.findall(r'[aeiouy]+', w)))

out = {}
for lang in ('korean', 'english'):
    meta = json.load(open(f'{BASE}/{lang}/metadata.json'))
    files = sorted(glob.glob(f'{BASE}/{lang}/csv/*a.csv'))
    notes_total = syl_total = 0; durs = []; ints = []; ranges = []; tempos = []; ts = collections.Counter()
    per_song_ratio = []; rests = 0; gaps = []
    for f in files:
        sid = os.path.basename(f)[:-4]
        m = meta.get(sid, {})
        tempo = float(m.get('tempo', 0) or 0);
        if tempo: tempos.append(tempo)
        ts[m.get('time_signature', '?')] += 1
        rows = list(csv.DictReader(open(f)))
        notes_total += len(rows)
        lyr = open(f'{BASE}/{lang}/lyric/{sid}.txt', encoding='utf-8').read()
        if lang == 'korean':
            sy = len(re.findall(r'[가-힣]', lyr))
        else:
            sy = sum(syl_en(w) for w in re.findall(r"[A-Za-z']+", lyr))
        syl_total += sy
        per_song_ratio.append(len(rows) / sy if sy else None)
        ps = [int(r['pitch']) for r in rows]
        ranges.append(max(ps) - min(ps))
        ints.extend(b - a for a, b in zip(ps, ps[1:]))
        prev_end = None
        for r in rows:
            s, e = float(r['start']), float(r['end'])
            if tempo: durs.append((e - s) * tempo / 60.0)
            if prev_end is not None:
                gaps.append((s - prev_end) * (tempo / 60.0 if tempo else 1))
            prev_end = e
    n = len(ints)
    cats = collections.Counter()
    for i in ints:
        a = abs(i)
        cats['repetida' if a == 0 else 'grado (1-2)' if a <= 2 else 'tercera (3-4)' if a <= 4 else '4ª-5ª (5-7)' if a <= 7 else 'salto ≥8'] += 1
    # distribución de duración de nota en pulsos
    def bucket(d):
        if d < 0.375: return '≤ 1/4 de pulso (semicorchea)'
        if d < 0.75: return '1/2 pulso (corchea)'
        if d < 1.25: return '1 pulso (negra)'
        if d < 1.75: return '1,5 pulsos'
        if d < 2.5: return '2 pulsos (blanca)'
        return '≥ 3 pulsos'
    db = collections.Counter(bucket(d) for d in durs)
    gp = [g for g in gaps if g > 0.25]
    out[lang] = {
        'canciones (versión "a")': len(files), 'notas': notes_total, 'sílabas de la letra': syl_total,
        'notas_por_sílaba': round(notes_total / syl_total, 3),
        'canciones_con_>1,1_notas_por_sílaba_%': pct(sum(1 for r in per_song_ratio if r and r > 1.1), len(per_song_ratio)),
        'notas_por_sílaba_por_canción_mediana': round(st.median([r for r in per_song_ratio if r]), 3),
        'tempo_bpm_mediana': st.median(tempos), 'tempo_p25_p75': [sorted(tempos)[len(tempos)//4], sorted(tempos)[3*len(tempos)//4]], 'tempo_min_max': [min(tempos), max(tempos)],
        'compás_%': {k: pct(v, len(files)) for k, v in ts.most_common()},
        'ámbito_mediano_semitonos': st.median(ranges), 'ámbito_<=octava_%': pct(sum(r <= 12 for r in ranges), len(ranges)),
        'intervalos_%': {k: pct(v, n) for k, v in cats.most_common()},
        'duración_de_nota_%_pulsos': {k: pct(v, len(durs)) for k, v in db.most_common()},
        'pausas_>1/4_pulso_%_de_los_pares': pct(len(gp), len(gaps)),
    }
print(json.dumps(out, ensure_ascii=False, indent=1))
