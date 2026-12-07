import sys, json, collections, statistics as st
D = sys.argv[1]
def pct(a, b): return round(100 * a / b, 1) if b else 0.0
out = {}
for name in ('vocal', 'oud'):
    raw = [l.split() for l in open(f'{D}/{name}.txt', encoding='utf-8') if l.strip()]
    lines = [t for t in raw if len(t) % 2 == 0 and all((t[i].isalpha() and t[i + 1].isdigit()) for i in range(0, len(t), 2))]
    skipped = len(raw) - len(lines)
    deg = collections.Counter(); step = collections.Counter(); dur = collections.Counter(); ln = []; fin = collections.Counter(); first = collections.Counter(); finaldur = collections.Counter()
    for t in lines:
        notes = [(t[i], int(t[i + 1])) for i in range(0, len(t) - 1, 2)]
        if len(notes) < 2: continue
        ln.append(len(notes)); fin[notes[-1][0]] += 1; first[notes[0][0]] += 1; finaldur[notes[-1][1]] += 1
        for p, d in notes: deg[p] += 1; dur[d] += 1
        for (a, _), (b, _) in zip(notes, notes[1:]):
            x = (ord(b) - ord(a)) % 7
            k = min(x, 7 - x)
            step['repetida' if k == 0 else 'grado (±1)' if k == 1 else '±2' if k == 2 else '±3' ] += 1
    n = sum(step.values())
    out[name] = {'líneas_descartadas_por_formato': skipped, 'frases': len(ln), 'notas': sum(deg.values()), 'notas_por_frase_mediana': st.median(ln), 'notas_por_frase_p25_p75': [sorted(ln)[len(ln)//4], sorted(ln)[3*len(ln)//4]],
      'movimiento_entre_grados_%_(módulo_7; sin octava)': {k: pct(v, n) for k, v in step.most_common()},
      'grados_%': {k: pct(v, sum(deg.values())) for k, v in sorted(deg.items())},
      'duración_cuantizada_1-8_%': {str(k): pct(v, sum(dur.values())) for k, v in sorted(dur.items())},
      'último_grado_de_la_frase_%': {k: pct(v, sum(fin.values())) for k, v in fin.most_common(4)},
      'primer_grado_%': {k: pct(v, sum(first.values())) for k, v in first.most_common(4)},
      'última_nota_duración_8_%': pct(finaldur[8], sum(finaldur.values()))}
print(json.dumps(out, ensure_ascii=False, indent=1))
