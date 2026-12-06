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

---

## 2. Acordes de cuatro colecciones de pop-rock (ChoCo), medidos con el mismo procedimiento [M]

**Corpus:** *ChoCo, the Chord Corpus* (Universidad de Bolonia, Zenodo, v1.0.0; artículo en *Scientific Data*): más de 20.000 anotaciones de acordes con su momento de inicio, de 18 fuentes. Se usaron cuatro colecciones de música popular: **Billboard** (890 canciones del Hot 100 de EE. UU., 1958-1991, tonalidad anotada), **USPop2002** (195 canciones de álbumes de pop y rock de EE. UU. de los años 80-2002, sin tonalidad anotada), **Robbie Williams** (124 canciones, UK, 1997-2002, tonalidad anotada) y **RWC-Pop** (100 canciones originales de pop de estilo japonés y occidental, grabadas hacia el año 2000, sin tonalidad anotada). **Código y resultados:** `analisis_corpus/choco_stats.py` y `analisis_corpus/choco_summary.json`.

**Limitaciones importantes:**
- **No incluye pop posterior a 2002.** Sigue sin haber datos abiertos de pop actual.
- Las colecciones tienen **anotadores y criterios distintos**; las diferencias entre ellas **no son una serie temporal limpia**. Robbie Williams es un solo artista; RWC-Pop son piezas encargadas para investigación.
- Mi primer intento estimó la tonalidad automáticamente y **falló** (confundía la tonalidad en canciones de I–IV). Por eso los **grados** (I, IV, V…) y los bucles solo se informan donde la colección trae la **tonalidad anotada** (Billboard y Robbie Williams); en USPop2002 y RWC-Pop solo se informan medidas **que no dependen de la tonalidad** (calidad del acorde, movimiento de la raíz, vocabulario).
- Los símbolos de acorde son los de cada anotador; se agruparon por calidad.

**Vocabulario armónico (acordes distintos por canción, mediana; % con 4 o menos):**
| Colección | Acordes distintos | ≤ 4 acordes |
|---|---|---|
| Billboard (1958-1991) | 6 | 26,9 % |
| USPop2002 | 7 | 20,5 % |
| Robbie Williams | 8 | 8,1 % |
| RWC-Pop (~2000) | **11** | **2,0 %** |
La riqueza de vocabulario **crece** entre estas colecciones, pero **no es una serie temporal** (cambian anotadores y estilo).

**Calidad de los acordes (% de los acordes):**
| Calidad | Billboard | USPop2002 | Robbie Williams | RWC-Pop |
|---|---|---|---|---|
| Tríada mayor | 56,2 | 62,0 | **69,1** | 49,5 |
| Tríada menor | 13,0 | 15,2 | **23,8** | 15,1 |
| Séptima de dominante | 10,7 | 6,9 | 1,9 | 7,2 |
| Menor séptima | 8,8 | 9,4 | 1,8 | **15,7** |
| Mayor séptima | 3,0 | 2,9 | 1,4 | **6,9** |
| Suspendido | 3,3 | 3,1 | 1,1 | 3,6 |
| Disminuido | 0,4 | 0,3 | 0,4 | 1,5 |
- **Las tríadas puras dominan en el pop-rock inglés** (69-93 % de los acordes en Robbie Williams: mayor más menor). **Las séptimas pesan mucho más en Billboard (22 %) y RWC-Pop (30 %)** que en Robbie Williams (5 %).

**Movimiento de la raíz entre acordes distintos (semitonos hacia arriba, %):**
| Salto | Billboard | USPop2002 | Robbie Williams | RWC-Pop |
|---|---|---|---|---|
| 5 (cuarta ascendente) | **28,5** | 26,5 | 22,9 | 26,8 |
| 7 (quinta ascendente) | 21,7 | 19,1 | **23,7** | 13,9 |
| 2 (segunda mayor ascendente) | 16,0 | 16,8 | 14,1 | 17,9 |
| 10 (segunda mayor descendente) | 11,8 | 12,3 | 12,4 | 11,1 |
| 9 (sexta mayor ascendente) | 5,5 | 5,7 | 6,3 | 5,7 |
| 3 (tercera menor ascendente) | 4,4 | 4,4 | 7,2 | n/d |
| 11 (segunda menor descendente) | 2,5 | 3,2 | n/d | **6,5** |
- En las cuatro colecciones **cerca del 50 % de los cambios son por cuarta o quinta**, y **cerca del 28 % por segunda mayor**, igual que en el corpus de rock de `10` (§6.2). El patrón de **movimiento de la raíz es muy estable** entre estilos y décadas.
- RWC-Pop tiene más **movimiento de segunda menor descendente** (6,5 % frente a 2,5-3,2 %): más cromatismo y acordes de paso.

**Grados de los acordes, con tonalidad anotada (% de los acordes):**
| Acorde | Billboard (1958-1991) | Robbie Williams (1997-2002) |
|---|---|---|
| I | 29,4 | 23,9 |
| IV | 16,3 | 17,2 |
| V | 14,8 | **9,6** |
| ♭VII | 5,6 | **9,0** |
| i | 7,7 | 7,1 |
| vi | 4,5 | 4,8 |
| ii | 3,9 | 4,8 |
| ♭III | 2,3 | **5,4** |
| ♭VI | 3,2 | 5,0 |
- **El V pierde peso** (14,8 % → 9,6 %) y **crecen ♭VII y ♭III** (acordes de la sonoridad mixolidia y de blues). **El vi sigue en torno al 5 %** en ambas.

**Bucles de cuatro acordes (% de canciones que contienen cada uno en cualquier rotación):**
| Bucle | Billboard | Robbie Williams |
|---|---|---|
| I–IV–I–IV | **31,7** | **24,2** |
| I–IV–V–IV | 23,4 | 11,3 |
| I–vi–IV–V | 15,4 | 8,1 |
| **I–V–vi–IV** | **6,2** | **6,5** |
- **El bucle "I–V–vi–IV" que presentan las fuentes de divulgación como dominante del pop no lo es en ninguna de estas colecciones** (6 % de las canciones). Lo dominante sigue siendo la alternancia I–IV. Esto concuerda con los 200 análisis de `10`.

**Acordes prestados (% de canciones que contienen el acorde):**
| Acorde | Billboard | Robbie Williams |
|---|---|---|
| ♭VII | 41,9 | **77,4** |
| ♭VI | 30,6 | **56,5** |
| ♭III | 28,3 | **51,6** |
| iv menor | 23,5 | **35,5** |
- En Robbie Williams **los acordes prestados son mucho más comunes** que en Billboard: tres de cada cuatro canciones usan ♭VII.

**Conclusiones para el programa [D]:**
1. El **movimiento de la raíz** (cuartas y quintas ascendentes, segundas mayores) es **estable entre estas cuatro colecciones de pop-rock**, pero **no entre repertorios**: en estándares de lead sheet las cuartas ascendentes llegan al 43 % (§3). Es un buen **a priori para pop-rock**, no para cualquier estilo.
2. **El vocabulario armónico, el uso de séptimas y los acordes prestados varían mucho entre colecciones**: el programa debe tener **perfiles por estilo y época**, no una lista única, y los parámetros de "riqueza armónica" deben ser ajustables.
3. **No asumir que el "I–V–vi–IV" domine el pop**: en estos datos aparece en ~6 % de las canciones.
4. **No hay datos abiertos de pop posterior a 2002 ni de música latina, africana o asiática** fuera de RWC-Pop; esos perfiles hay que construirlos con anotaciones propias o licenciadas.

---

## 3. Partituras de canciones populares de estándar (Wikifonia, ChoCo) [M]

**Corpus:** 6.056 partituras de canciones (hojas de acordes) de la colección **Wikifonia** incluida en ChoCo (estándares y canciones populares, sobre todo de la primera mitad y mediados del siglo XX; **sin fecha por pieza**). **Código y resultados:** `analisis_corpus/wikifonia_stats.py` y `analisis_corpus/wikifonia_summary.json`. **Límites:** no hay año ni género por pieza; **el modo (mayor/menor) viene casi 100 % mayor por conversión y se descarta**; se descartó la colección *Band-in-a-Box* (ChoCo) porque la conversión elimina casi todas las séptimas de dominante (0,2 %), lo que indica pérdida de información.

- **Compás:** **4/4 el 68,8 %**, 3/4 el 12,8 %, **2/2 el 12,3 %**, 2/4 el 2,6 %, 6/8 el 2,5 %, 12/8 el 0,5 %.
- **Vocabulario:** mediana de **10 acordes distintos** por pieza y **50 acordes** por pieza (frente a 5-6 distintos en el rock de 1950-1990).
- **Calidad de los acordes:** tríada mayor 43,9 %; **séptima de dominante 25,5 %**; tríada menor 12,6 %; menor séptima 10,4 %; mayor séptima 3,3 %; disminuido 3,0 %; suspendido 0,8 %; aumentado 0,5 %. **Una cuarta parte de los acordes son séptimas de dominante**, frente al 7-11 % de rock y pop de §2.
- **Movimiento de la raíz entre acordes distintos:** **cuarta ascendente (5) 42,6 %**; quinta ascendente (7) 17,5 %; segunda mayor ascendente (2) 10,0 %; sexta mayor ascendente (9) 6,2 %; segunda mayor descendente (10) 5,7 %; segunda menor descendente (11) 4,0 %. **El círculo de quintas domina en este repertorio** (43 % de cuartas ascendentes frente a ~28 % en rock y pop), de modo que **el movimiento de raíz sí cambia entre repertorios**: hay un perfil de "estándar de jazz y canción popular" y otro de "rock".
- **Uso para el programa [D]:** el generador de armonía no puede tener un único modelo de movimiento de raíz; necesita **perfiles por repertorio** (rock: ~28 % de cuartas ascendentes y ~16 % de segundas mayores; estándar: ~43 % y ~10 %).
