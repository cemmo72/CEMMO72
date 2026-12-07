import sys, glob, json, collections, statistics as st, os
D = sys.argv[1]
IPAV = set('aeiouyɐɑɒæɛɜəɪɨɔɵœøʉʊʌɯɶ')
CH_INIT = {'b','p','m','f','d','t','n','l','g','k','h','j','q','x','zh','ch','sh','r','z','c','s','y','w'}
def pct(a, b): return round(100 * a / b, 1) if b else 0.0
def nuclei(lang, phs):
    n = 0
    for p in phs:
        if p in ('<AP>', '<SP>'): continue
        if lang == 'English': n += p[-1].isdigit()
        elif lang == 'Chinese': n += p not in CH_INIT
        else:
            if p[0] in IPAV: n += 1
            elif lang == 'Japanese' and p[0] == 'ɴ': n += 1
    return n
res = {}
for lang in ['Spanish','Italian','French','German','Russian','Japanese','Chinese','Korean','English']:
    notes = nuc = words = mel = shr = eq = 0; ints = collections.Counter(); rng = []; durs = []; segs = 0; nps = []
    for f in glob.glob(f'{D}/{lang}__*.json'):
        try: seg = json.load(open(f))
        except Exception: continue
        segs += 1; seq = []
        for w in seg:
            if w['word'] in ('<AP>', '<SP>'): continue
            pit = [x for x in w['note'] if x]
            k = nuclei(lang, w['ph'])
            if not pit or not k: continue
            words += 1; notes += len(pit); nuc += k
            if len(pit) > k: mel += 1
            elif len(pit) < k: shr += 1
            else: eq += 1
            seq += pit
            durs += [x for x in w['note_dur'] if x]
        if len(seq) > 5:
            rng.append(max(seq) - min(seq))
            for a, b in zip(seq, seq[1:]):
                x = abs(b - a)
                ints['repetida' if x == 0 else 'grado (1-2)' if x <= 2 else 'tercera (3-4)' if x <= 4 else '4ª-5ª (5-7)' if x <= 7 else 'salto ≥8'] += 1
    n = sum(ints.values())
    res[lang] = {'segmentos': segs, 'palabras_con_nota': words, 'notas': notes, 'núcleos_silábicos': nuc,
      'notas_por_sílaba': round(notes / nuc, 3),
      'palabras_donde_notas==sílabas_%': pct(eq, words), 'palabras_melismáticas_(más_notas_que_sílabas)_%': pct(mel, words), 'palabras_con_menos_notas_que_sílabas_%': pct(shr, words),
      'intervalos_%': {k: pct(v, n) for k, v in ints.most_common()}, 'ámbito_mediano_st_por_segmento': st.median(rng),
      'duración_de_nota_mediana_s': round(st.median(durs), 3)}
print(json.dumps(res, ensure_ascii=False, indent=1))
