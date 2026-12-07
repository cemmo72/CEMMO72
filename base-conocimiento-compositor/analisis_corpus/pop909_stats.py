import sys, glob, os, json, collections, statistics as st, re, bisect
import mido
P = sys.argv[1]
PC = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def pc(n):
    v = PC[n[0]]
    for c in n[1:]:
        v += 1 if c == '#' else -1 if c == 'b' else 0
    return v % 12
TONES = {'maj':(0,4,7),'min':(0,3,7),'dim':(0,3,6),'aug':(0,4,8),'sus4':(0,5,7),'sus2':(0,2,7),
         'maj7':(0,4,7,11),'min7':(0,3,7,10),'7':(0,4,7,10),'hdim7':(0,3,6,10),'dim7':(0,3,6,9),
         'minmaj7':(0,3,7,11),'maj6':(0,4,7,9),'min6':(0,3,7,9),'9':(0,4,7,10,2),'maj9':(0,4,7,11,2),'min9':(0,3,7,10,2)}
def pct(a,b): return round(100*a/b,1) if b else 0.0
ints = collections.Counter(); dur = collections.Counter(); pos = collections.Counter()
ranges = []; mode = collections.Counter(); tsig = collections.Counter(); phr = []
tones_tot = tones_in = tb_tot = tb_in = 0
deg = collections.Counter(); mv = collections.Counter(); ndist = []; hr = []; qual = collections.Counter()
nsongs = 0; first_deg = collections.Counter(); last_deg = collections.Counter()
for d in sorted(glob.glob(P + '/[0-9][0-9][0-9]')):
    f = d + '/' + os.path.basename(d) + '.mid'
    try:
        m = mido.MidiFile(f)
    except Exception:
        continue
    tpb = m.ticks_per_beat
    mel = next((t for t in m.tracks if t.name == 'MELODY'), None)
    if not mel: continue
    tmap = [(0, 500000)]; at = 0
    for msg in m.tracks[0]:
        at += msg.time
        if msg.type == 'time_signature': tsig[f'{msg.numerator}/{msg.denominator}'] += 1; break
    at = 0; tm = []
    for msg in m.tracks[0]:
        at += msg.time
        if msg.type == 'set_tempo': tm.append((at, msg.tempo))
    if not tm: tm = [(0, 500000)]
    cum = [0.0]
    for i in range(1, len(tm)):
        cum.append(cum[-1] + (tm[i][0] - tm[i-1][0]) / tpb * tm[i-1][1] / 1e6)
    def sec(tk):
        i = bisect.bisect_right([x[0] for x in tm], tk) - 1
        return cum[i] + (tk - tm[i][0]) / tpb * tm[i][1] / 1e6
    at = 0; on = {}; notes = []
    for msg in mel:
        at += msg.time
        if msg.type == 'note_on' and msg.velocity > 0: on[msg.note] = at
        elif msg.type in ('note_off', 'note_on') and msg.note in on:
            s = on.pop(msg.note); notes.append((s, at, msg.note))
    notes.sort()
    if len(notes) < 20: continue
    try:
        ks = open(d + '/key_audio.txt').readline().split()
        kpc = pc(ks[2].split(':')[0]); kmode = ks[2].split(':')[1][:3]
    except Exception:
        continue
    nsongs += 1; mode[kmode] += 1
    ps = [n[2] for n in notes]
    ranges.append(max(ps) - min(ps))
    for a, b in zip(ps, ps[1:]):
        x = abs(b - a)
        ints['repetida' if x == 0 else 'grado (1-2)' if x <= 2 else 'tercera (3-4)' if x <= 4 else '4ª-5ª (5-7)' if x <= 7 else 'salto ≥8'] += 1
    for s, e, p in notes:
        b = (e - s) / tpb
        dur['≤1/4' if b < .375 else '1/2' if b < .75 else '1' if b < 1.25 else '1,5' if b < 1.75 else '2' if b < 2.5 else '≥3'] += 1
        fr = (s / tpb) % 1
        pos['tiempo' if fr < .12 or fr > .88 else 'y (contratiempo)' if abs(fr - .5) < .12 else 'semicorchea/otro'] += 1
    for (s1, e1, _), (s2, _, _) in zip(notes, notes[1:]):
        phr.append((s2 - e1) / tpb)
    # armonía
    ch = []
    for l in open(d + '/chord_midi.txt'):
        a = l.split()
        if len(a) == 3 and a[2] != 'N': ch.append((float(a[0]), float(a[1]), a[2]))
    prev = None; seq = []
    for s, e, c in ch:
        if c != prev: seq.append((s, e, c))
        else: seq[-1] = (seq[-1][0], e, c)
        prev = c
    parsed = []
    for s, e, c in seq:
        r, _, q = c.partition(':'); q = q.split('/')[0]
        try: parsed.append((s, e, pc(r), q))
        except Exception: pass
    for s, e, r, q in parsed:
        deg[(r - kpc) % 12] += 1; qual[q] += 1; hr.append(e - s)
    for a, b in zip(parsed, parsed[1:]):
        mv[(b[2] - a[2]) % 12] += 1
    ndist.append(len(set((x[2], x[3]) for x in parsed)))
    if parsed: first_deg[(parsed[0][2] - kpc) % 12] += 1; last_deg[(parsed[-1][2] - kpc) % 12] += 1
    starts = [x[0] for x in parsed]
    for s, e, p in notes:
        t = sec(s)
        i = bisect.bisect_right(starts, t) - 1
        if i < 0 or t >= parsed[i][1] + 0.05: continue
        r, q = parsed[i][2], parsed[i][3]
        ct = TONES.get(q)
        if not ct: continue
        tones_tot += 1
        inn = ((p - r) % 12) in ct
        tones_in += inn
        fr = (s / tpb) % 1
        if fr < .12 or fr > .88:
            tb_tot += 1; tb_in += inn
n = sum(ints.values()); nd = sum(dur.values()); npos = sum(pos.values())
out = {'canciones': nsongs, 'notas_de_melodía': nd,
 'modo_(tonalidad_estimada_del_audio)_%': {k: pct(v, nsongs) for k, v in mode.most_common()},
 'compás_%': {k: pct(v, sum(tsig.values())) for k, v in tsig.most_common(4)},
 'intervalos_%': {k: pct(v, n) for k, v in ints.most_common()},
 'ámbito_mediano_st': st.median(ranges), 'ámbito_<=12_%': pct(sum(r <= 12 for r in ranges), len(ranges)), 'ámbito_<=19_%': pct(sum(r <= 19 for r in ranges), len(ranges)),
 'duración_de_nota_(negras)_%': {k: pct(v, nd) for k, v in dur.most_common()},
 'posición_en_el_pulso_%': {k: pct(v, npos) for k, v in pos.most_common()},
 'pausa_entre_notas_>=0,5_pulso_%': pct(sum(1 for x in phr if x >= .5), len(phr)),
 'notas_del_acorde_total_%': pct(tones_in, tones_tot), 'notas_del_acorde_en_tiempo_%': pct(tb_in, tb_tot),
 'acordes_distintos_por_canción_mediana': st.median(ndist),
 'grado_del_acorde_%': {str(k): pct(v, sum(deg.values())) for k, v in deg.most_common(8)},
 'movimiento_de_raíz_(semitonos_asc.)_%': {str(k): pct(v, sum(mv.values())) for k, v in mv.most_common(6)},
 'calidades_%': {k: pct(v, sum(qual.values())) for k, v in qual.most_common(8)},
 'duración_de_acorde_mediana_s': round(st.median(hr), 2),
 'primer_acorde_grado_%': {str(k): pct(v, sum(first_deg.values())) for k, v in first_deg.most_common(3)},
 'último_acorde_grado_%': {str(k): pct(v, sum(last_deg.values())) for k, v in last_deg.most_common(3)}}
print(json.dumps(out, ensure_ascii=False, indent=1))
