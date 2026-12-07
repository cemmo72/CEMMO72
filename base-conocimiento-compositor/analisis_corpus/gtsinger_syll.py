import sys, glob, json, collections, statistics as st, re
sys.path.insert(0, '.')
import xml.etree.ElementTree as ET
import cmudict
from spanish_verse import info
CMU = cmudict.dict()
D = sys.argv[1]
def pct(a, b): return round(100 * a / b, 1) if b else 0.0
def syl_en(w):
    w = re.sub(r"[^a-z']", '', w.lower()).replace("'", '')
    p = CMU.get(w)
    if p: return sum(1 for ph in p[0] if ph[-1].isdigit())
    return None
def syl_es(w):
    r = info(w)
    return len(r[1]) if r else None
def units(f):
    root = ET.parse(f).getroot(); cur = None; out = []
    for n in root.iter('note'):
        if n.find('chord') is not None: continue
        p = n.find('pitch')
        if p is None: continue
        if any(x.get('type') == 'stop' for x in n.findall('tie')):
            continue
        ly = n.find('lyric')
        if ly is not None and ly.findtext('text'):
            cur = [ly.findtext('text'), 1]; out.append(cur)
        elif cur is not None: cur[1] += 1
    return out
res = {}
for lang, fn in [('English', syl_en), ('Spanish', syl_es), ('Chinese', None), ('Korean', None), ('Japanese', None),
                 ('Italian', None), ('French', None), ('German', None), ('Russian', None)]:
    nunits = nnotes = nsyl = miss = 0; dist = collections.Counter(); sylw = collections.Counter(); lens = collections.Counter()
    # notas por sílaba cuando se pueden contar sílabas por palabra
    perw = collections.defaultdict(list)
    for f in glob.glob(f'{D}/{lang}__*.musicxml'):
        for t, k in units(f):
            nunits += 1; nnotes += k; dist[min(k, 4)] += 1; lens[min(len(t), 4)] += 1
            if fn:
                s = fn(t)
                if s is None or s == 0: miss += 1; continue
                nsyl += s; sylw[min(s, 5)] += 1
                perw[min(s, 4)].append(k)
    r = {'unidades_de_letra': nunits, 'notas': nnotes, 'notas_por_unidad_de_letra': round(nnotes / nunits, 3),
         'unidades_con_1_2_3_4+_notas_%': {str(k): pct(v, nunits) for k, v in sorted(dist.items())},
         'caracteres_por_unidad_%': {str(k): pct(v, nunits) for k, v in sorted(lens.items())}}
    if fn:
        ok = nunits - miss
        syls = sum(s * len(v) for s, v in perw.items())
        notes_ok = sum(sum(v) for v in perw.values())
        r.update({'unidades_sin_sílabas_calculables': miss, 'sílabas': syls, 'notas_en_palabras_calculables': notes_ok,
                  'notas_por_sílaba': round(notes_ok / syls, 3),
                  'sílabas_por_palabra_%': {str(k): pct(v, ok) for k, v in sorted(sylw.items())},
                  'notas_por_palabra_según_sílabas_de_la_palabra': {str(k): round(st.mean(v), 2) for k, v in sorted(perw.items())}})
    res[lang] = r
print(json.dumps(res, ensure_ascii=False, indent=1))
