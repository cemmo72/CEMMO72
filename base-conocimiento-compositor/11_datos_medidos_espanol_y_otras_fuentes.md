# Datos medidos: verso en español y otras fuentes abiertas

Continuación de `10`. Todo lo siguiente se **midió con código sobre datos abiertos descargados** (no son opiniones ni resúmenes). Sin temas legales. Fecha: 2026-12-06.

Etiquetas: **[M]** medido por mí con el código del repositorio (`analisis_corpus/`) · **[F]** leído en una fuente · **[D]** diseño mío.

---

## 1. Verso en español: 4.466 sonetos, 62.524 versos (DISCO v5.0) [M]

**Corpus:** DISCO (*Diachronic Spanish Sonnet Corpus*), versión 5.0 (Zenodo): sonetos en español de los siglos XV-XX, 15.º-17.º (1.062), 18.º (321), 19.º (2.889) y 20.º (194, filipinos). Cada verso trae anotados la **métrica** (cadena de sílabas métricas acentuadas `+` y no acentuadas `-`, calculada con las herramientas de escansión ADSO y Jumper, con exactitud declarada de 0,91 y 0,95), el **esquema de rima** (RhymeTagger) y el **encabalgamiento** (herramienta ANJA). **Código y resultados:** `analisis_corpus/disco_stats.py` y `analisis_corpus/disco_summary.json`. **Límites:** es **poesía culta escrita, no canción**; la escansión automática tiene entre un 5 % y un 9 % de error; las 4.466 piezas son solo las que tienen exactamente 14 versos con métrica anotada. Sirve para ver cómo funciona el **verso español**, no la letra de canciones actuales.

**Longitud del verso (sílabas métricas):** **11 sílabas 88,1 %**; 14 sílabas (alejandrino) 7,6 %; 13 sílabas 1,2 %; 12 sílabas 1,2 %; 10 sílabas 0,8 %. Por época: 98,3 % de endecasílabos en los siglos XV-XVII, 98,7 % en el XVIII, 85,1 % en el XIX (aparece el alejandrino modernista) y **60,2 % en el XX** (los sonetos filipinos).

**Acentuación de los endecasílabos** (todos acentuados en la 10.ª sílaba salvo un 0,1 %): **heroico (2-6-10) 30,2 %**; **sáfico (4-8-10) 25,4 %**; **melódico (3-6-10) 25,2 %**; con acento en 6.ª de otro tipo 7,5 %; enfático (1-6-10) 6,4 %; otro 3,3 %; acento en 4.ª de otro tipo 2,0 %. Es decir, **tres moldes de acento reparten el 81 % de los endecasílabos**.

**Rima del soneto:**
- **Cuartetos:** **ABBA ABBA 83,6 %**; ABAB ABAB 4,9 %; ABAB CDCD 3,8 %; ABBA CDDC 1,1 %. En el XVII y el XVIII el abrazado llega al 93-98 %; en el XX baja al 34 %.
- **Tercetos:** **CDC DCD 36,9 %**; **CDE CDE 27,9 %**; **CCD EED 9,6 %**; CDC EDE 4,9 %; EEF GGF 2,8 %; CDC DEE 2,7 %. En el XV-XVII domina **CDE CDE (58,8 %)**; en el XVIII y XIX, CDC DCD.
- **Esquema completo más frecuente:** ABBAABBACDCDCD 35,7 %; ABBAABBACDECDE 27,4 %; ABBAABBACCDEED 6,6 %.
- **Encabalgamiento:** el **20,4 % de los versos** tiene encabalgamiento (el verso no termina en pausa sintáctica); es estable entre épocas (18-23 %).

**Qué dice esto para componer en español [D]:**
1. El **endecasílabo** (11 sílabas métricas) es el verso largo de la tradición; el **alejandrino** (14) es secundario pero real desde el XIX.
2. **El acento en la 10.ª sílaba es casi obligatorio** (99,9 %) y el resto se reparte en **tres patrones** (2-6-10, 4-8-10, 3-6-10): una letra en endecasílabos debe respetarlos.
3. La **rima abrazada** (ABBA) domina en los cuartetos; la **encadenada** (CDC DCD) y la de **tercetos independientes** (CDE CDE) en los tercetos, con moda por época.
4. **Una de cada cinco líneas se encabalga**: un generador no debe forzar que cada verso sea una unidad sintáctica cerrada.
5. Estos datos son de **poesía culta**; para **canción en español** (reguetón, balada, regional mexicano, salsa…) hay que medir con corpus de letras y música, que no he encontrado abiertos (ver §3).

