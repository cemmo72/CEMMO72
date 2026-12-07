import sys, glob, json, collections, statistics as st, re
import xml.etree.ElementTree as ET
D = sys.argv[1]
def pct(a, b): return round(100 * a / b, 1) if b else 0.0
STEP = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def parse(f):
    root = ET.parse(f).getroot()
    div = 1; t = 0; events = []; mdur = 0; ts = None; meas_start = 0
    for part in root.findall('part'):
        for m in part.findall('measure'):
            meas_start = t if False else None
            for el in m:
                if el.tag == 'attributes':
                    d = el.find('divisions')
                    if d is not None: div = int(d.text)
                    tm = el.find('time')
                    if tm is not None and ts is None: ts = tm.findtext('beats') + '/' + tm.findtext('beat-type')
                elif el.tag == 'backup': t -= int(el.findtext('duration')) / div
                elif el.tag == 'forward': t += int(el.findtext('duration')) / div
                elif el.tag == 'note':
                    dur = int(el.findtext('duration') or 0) / div
                    if el.find('chord') is not None: continue
                    p = el.find('pitch')
                    if p is not None and (el.findtext('voice') in (None, '1')):
                        midi = 12 * (int(p.findtext('octave')) + 1) + STEP[p.findtext('step')] + int(float(p.findtext('alter') or 0))
                        tie_stop = any(x.get('type') == 'stop' for x in el.findall('tie'))
                        ly = el.find('lyric')
                        events.append({'t': t, 'dur': dur, 'midi': midi, 'tie_stop': tie_stop,
                                       'lyric': (ly.findtext('text'), ly.findtext('syllabic')) if ly is not None and ly.findtext('text') else None})
                    elif p is None:
                        events.append({'t': t, 'dur': dur, 'rest': True})
                    t += dur
    return events, ts
res = {}
for lang in ['Spanish','Italian','French','German','Russian','Japanese','Chinese','Korean','English']:
    syl = 0; notes = 0; per_syl = collections.Counter(); wlen = collections.Counter(); sdur = collections.Counter(); onb = collections.Counter()
    ints = collections.Counter(); rng = []; segsyl = []; segs = 0; tsc = collections.Counter(); bad = 0; sdurs = []
    for f in glob.glob(f'{D}/{lang}__*.musicxml'):
        try: ev, ts = parse(f)
        except Exception: bad += 1; continue
        tsc[ts] += 1
        seq = []; cur = None; n_syl_seg = 0; wcount = 0
        for e in ev:
            if e.get('rest'):
                continue
            if e['tie_stop']:
                if cur is not None: cur['dur'] += e['dur']
                continue
            if e['lyric']:
                if cur is not None: cur['n'] and None
                cur = {'n': 1, 'dur': e['dur'], 't': e['t']}
                seq.append(cur); n_syl_seg += 1
                sy = e['lyric'][1]
                if sy in ('begin',): wcount = 1
                elif sy == 'middle': wcount += 1
                elif sy == 'end': wlen[wcount + 1] += 1; wcount = 0
                elif sy == 'single': wlen[1] += 1
            elif cur is not None:
                cur['n'] += 1; cur['dur'] += e['dur']
        if n_syl_seg == 0: continue
        segs += 1; segsyl.append(n_syl_seg)
        pm = [e['midi'] for e in ev if not e.get('rest') and not e['tie_stop']]
        rng.append(max(pm) - min(pm))
        for a, b in zip(pm, pm[1:]):
            x = abs(b - a)
            ints['repetida' if x == 0 else 'grado (1-2)' if x <= 2 else 'tercera (3-4)' if x <= 4 else '4ª-5ª (5-7)' if x <= 7 else 'salto ≥8'] += 1
        for s in seq:
            syl += 1; notes += s['n']; per_syl[min(s['n'], 4)] += 1
            d = s['dur']
            sdur['≤1/4' if d <= .26 else '1/2' if d <= .51 else '1' if d <= 1.01 else '1,5' if d <= 1.51 else '2' if d <= 2.01 else '≥3'] += 1
            fr = s['t'] % 1
            onb['en el pulso' if abs(fr) < .01 else 'a la mitad' if abs(fr - .5) < .01 else 'otra'] += 1
    n = sum(ints.values())
    res[lang] = {'segmentos_con_letra': segs, 'sílabas': syl, 'notas_(ligaduras_unidas)': notes, 'notas_por_sílaba': round(notes / syl, 3),
      'sílabas_con_1_2_3_4+_notas_%': {str(k): pct(v, syl) for k, v in sorted(per_syl.items())},
      'sílabas_por_palabra_%': {str(k): pct(v, sum(wlen.values())) for k, v in sorted(wlen.items())[:5]},
      'sílabas_por_segmento_mediana': st.median(segsyl), 'sílabas_por_segmento_p25_p75': [sorted(segsyl)[len(segsyl)//4], sorted(segsyl)[3*len(segsyl)//4]],
      'duración_de_sílaba_(negras)_%': {k: pct(v, syl) for k, v in sdur.most_common()},
      'inicio_de_sílaba_en_el_pulso_%': {k: pct(v, syl) for k, v in onb.most_common()},
      'intervalos_%': {k: pct(v, n) for k, v in ints.most_common()}, 'ámbito_mediano_st': st.median(rng),
      'compás_%': {str(k): pct(v, sum(tsc.values())) for k, v in tsc.most_common(3)}, 'archivos_ilegibles': bad}
print(json.dumps(res, ensure_ascii=False, indent=1))
