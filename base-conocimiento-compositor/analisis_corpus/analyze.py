import json, sys, statistics as st, collections, difflib
from music21 import corpus, converter, note, stream, key as m21key

OUT = sys.argv[1]
only = sys.argv[2:] or None

paths = [p for p in corpus.getCorePaths() if ('essenFolksong' in str(p) or 'airdsAirs' in str(p))]
if only:
    paths = [p for p in paths if any(o in str(p) for o in only)]

def melody_notes(score):
    part = score.parts[0] if getattr(score, 'parts', None) and len(score.parts) else score
    ns = [n for n in part.flatten().notes if isinstance(n, note.Note)]
    return part, ns

def bar_pitch_seqs(part):
    seqs = []
    for m in part.getElementsByClass(stream.Measure):
        ps = [n.pitch.midi for n in m.flatten().notes if isinstance(n, note.Note)]
        if ps:
            seqs.append(ps)
    return seqs

def interval_string(ps):
    return tuple(b - a for a, b in zip(ps, ps[1:]))

def form_letters(bars, group=4, thr=0.7):
    chunks = []
    for i in range(0, len(bars) - group + 1, group):
        flat = [p for b in bars[i:i+group] for p in b]
        chunks.append(interval_string(flat))
    letters = []
    reps = []
    for c in chunks:
        found = None
        for idx, r in enumerate(reps):
            if difflib.SequenceMatcher(None, c, r).ratio() >= thr:
                found = idx
                break
        if found is None:
            reps.append(c)
            found = len(reps) - 1
        letters.append('ABCDEFGHIJ'[min(found, 9)])
    return ''.join(letters)

results = collections.defaultdict(list)
for p in paths:
    coll = p.name.replace('.abc', '')
    try:
        s = converter.parse(str(p))
    except Exception as e:
        print('fail', p.name, e, flush=True)
        continue
    scores = s.scores if hasattr(s, 'scores') else [s]
    for sc in scores:
        try:
            part, ns = melody_notes(sc)
            if len(ns) < 12:
                continue
            ps = [n.pitch.midi for n in ns]
            try:
                k = sc.analyze('key')
                tonic = k.tonic.pitchClass
                mode = k.mode
            except Exception:
                continue
            ts = part.flatten().getElementsByClass('TimeSignature')
            tsig = ts[0].ratioString if len(ts) else 'none'
            ints = [b - a for a, b in zip(ps, ps[1:])]
            bars = bar_pitch_seqs(part)
            rec = {
                'coll': coll, 'n': len(ps), 'mode': mode, 'ts': tsig,
                'ambitus': max(ps) - min(ps),
                'ints': ints,
                'first_deg': (ps[0] - tonic) % 12, 'last_deg': (ps[-1] - tonic) % 12,
                'deg_hist': dict(collections.Counter((q - tonic) % 12 for q in ps)),
                'climax_pos': ps.index(max(ps)) / (len(ps) - 1),
                'climax_count': ps.count(max(ps)),
                'half_diff': st.mean(ps[len(ps)//2:]) - st.mean(ps[:len(ps)//2]),
                'nbars': len(bars),
                'form4': form_letters(bars, 4),
                'form2': form_letters(bars, 2),
                'durs': dict(collections.Counter(round(float(n.quarterLength), 3) for n in ns)),
            }
            # exact repeated bar rate
            seen = set(); rep = 0
            for b in bars:
                t = interval_string(b)
                if t in seen and len(t) >= 2: rep += 1
                seen.add(t)
            rec['bar_rep'] = rep / max(1, len(bars))
            results[coll].append(rec)
        except Exception as e:
            continue
    print('done', p.name, len(results[coll]), flush=True)

json.dump(results, open(OUT, 'w'))
print('saved', sum(len(v) for v in results.values()), flush=True)
