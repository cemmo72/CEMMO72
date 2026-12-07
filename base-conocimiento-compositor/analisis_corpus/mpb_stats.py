import sys, json, collections, statistics as st
import pandas as pd
B = sys.argv[1]
def pct(a,b): return round(100*a/b,1) if b else 0.0
h = pd.read_csv(B + '/dataset_aggregated/harmony.csv', keep_default_na=False)
nf = pd.read_csv(B + '/dataset_aggregated/note_function.csv', keep_default_na=False)
cr = pd.read_csv(B + '/dataset_aggregated/contour_rhythm.csv', keep_default_na=False)
out = {'piezas': h[['corpus_id','composition_id']].drop_duplicates().shape[0], 'acordes': len(h), 'notas': len(nf), 'palabras_con_contorno': len(cr)}
pieces = h.groupby(['corpus_id', 'composition_id'])
out['modo_%'] = {k: pct(v, len(pieces)) for k, v in pieces['mode'].first().value_counts().items()}
out['acordes_por_pieza_mediana'] = st.median(pieces.size())
out['acordes_distintos_por_pieza_mediana'] = st.median(pieces['chord_symbol'].nunique())
out['tipos_de_acorde_distintos_por_pieza_mediana'] = st.median(pieces['chord_type'].nunique())
h['deg'] = (pd.to_numeric(h['root'], errors='coerce') - pd.to_numeric(h['key'], errors='coerce')) % 12
out['grado_de_la_raíz_%'] = {str(int(k)): pct(v, len(h)) for k, v in h['deg'].value_counts().head(10).items()}
mv = collections.Counter(); bm = 0; nb = 0
for _, g in pieces:
    r = pd.to_numeric(g['root'], errors='coerce').tolist()
    for a, b in zip(r, r[1:]): mv[int((b - a) % 12)] += 1
out['movimiento_de_raíz_(semitonos_asc.)_%'] = {str(k): pct(v, sum(mv.values())) for k, v in mv.most_common(8)}
out['categoría_funcional_%'] = {k: pct(v, len(h)) for k, v in h['functional_category'].value_counts().head(14).items()}
out['símbolo_de_acorde_%'] = {k: pct(v, len(h)) for k, v in h['chord_symbol'].value_counts().head(10).items()}
out['bajo_distinto_de_raíz_%'] = pct((h['bass'] != h['root']).sum(), len(h))
out['por_compositor_acordes_distintos_mediana'] = {k: st.median(g.groupby('composition_id')['chord_symbol'].nunique()) for k, g in h.groupby('corpus_id')}
out['función_de_nota_%'] = {str(k): pct(v, len(nf)) for k, v in nf['note_function'].value_counts().head(8).items()}
out['grado_de_escala_de_la_melodía_%'] = {str(k): pct(v, len(nf)) for k, v in nf['scale_degree'].value_counts().head(8).items()}
w = cr.groupby(['corpus_id', 'composition_id']).size()
out['palabras_por_pieza_mediana'] = st.median(w)
out['contorno_de_palabra_%_top'] = {k: pct(v, len(cr)) for k, v in cr['c_word'].value_counts().head(8).items()}
out['ritmo_de_palabra_%_top'] = {k: pct(v, len(cr)) for k, v in cr['r_word'].value_counts().head(8).items()}
print(json.dumps(out, ensure_ascii=False, indent=1))
