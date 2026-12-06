import glob, json, re, collections, statistics as st, sys
sys.path.insert(0,'.')
ROOT='dl2/choco/smashub-choco-f7dd3ee/partitions'
def pct(a,b): return round(100*a/b,1) if b else 0.0
res={}
for part in ('wikifonia','biab-internet-corpus'):
    fs=sorted(glob.glob(f'{ROOT}/{part}/**/*.jams',recursive=True))
    ts=collections.Counter(); modes=collections.Counter(); n=0; qual=collections.Counter(); voc=[]; nch=[]; mot=collections.Counter()
    PC={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
    def rp(s):
        m=re.match(r'^([A-G])([#b]*)$',s)
        if not m: return None
        v=PC[m.group(1)]
        for c in m.group(2): v+=1 if c=='#' else -1
        return v%12
    for f in fs:
        d=json.load(open(f)); ann={a['namespace']:a for a in d['annotations']}
        ch=ann.get('chord_harte') or ann.get('chord')
        if not ch or len(ch['data'])<8: continue
        n+=1
        if 'timesig' in ann and ann['timesig']['data']:
            c=collections.Counter(json.dumps(x['value'],sort_keys=True) for x in ann['timesig']['data'])
            vv=json.loads(c.most_common(1)[0][0]); ts[(str(vv.get('numerator'))+'/'+str(vv.get('denominator'))) if isinstance(vv,dict) else str(vv)]+=1
        if 'key_mode' in ann and ann['key_mode']['data']:
            c=collections.Counter(); 
            for x in ann['key_mode']['data']: c[json.dumps(x['value'],sort_keys=True)]+=float(x['duration'] or 0)
            v=c.most_common(1)[0][0]; modes['menor' if 'min' in v.lower() else 'mayor']+=1
        roots=[]; labs=[]
        for x in ch['data']:
            v=x['value']
            if v in ('N','X'): continue
            r,_,q=v.partition(':'); r=r.split('/')[0]; p=rp(r)
            if p is None: continue
            q=q.split('/')[0]; b=re.sub(r'\(.*?\)','',q)
            det='triada mayor' if b in ('','maj','maj6','6') else 'triada menor' if b in ('min','min6') else 'séptima de dominante' if b in ('7','9','11','13') else 'maj7' if b in ('maj7','maj9') else 'min7' if b in ('min7','min9','min11') else 'suspendido' if b.startswith('sus') else 'disminuido' if b.startswith('dim') or b=='hdim7' else 'aumentado' if b.startswith('aug') else 'otro'
            qual[det]+=1; roots.append(p); labs.append((p,det))
        prev=None; seq=[]
        for p,det in labs:
            if (p,det)!=prev: seq.append(p); prev=(p,det)
        for a,b2 in zip(seq,seq[1:]):
            if a!=b2: mot[(b2-a)%12]+=1
        voc.append(len(set(labs))); nch.append(len(labs))
    tq=sum(qual.values()); tm=sum(mot.values())
    res[part]={'partituras':n,'compás_%':{k:pct(v,sum(ts.values())) for k,v in ts.most_common(6)},'modo_%':{k:pct(v,sum(modes.values())) for k,v in modes.most_common()},
      'acordes_distintos_mediana':st.median(voc),'acordes_por_pieza_mediana':st.median(nch),
      'calidad_%':{k:pct(v,tq) for k,v in qual.most_common(8)},'movimiento_raiz_%':{str(k):pct(v,tm) for k,v in sorted(mot.items(),key=lambda x:-x[1])[:7]}}
print(json.dumps(res,ensure_ascii=False,indent=1))
