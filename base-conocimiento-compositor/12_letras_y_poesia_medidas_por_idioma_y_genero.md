# Letras y poesía medidas por idioma y por género (datos abiertos)

Continuación de `10` y `11`. Todo lo siguiente se **midió con código sobre conjuntos de datos abiertos descargados** de Hugging Face, Zenodo y portales de investigación. No se reproduce ninguna letra; solo se publican totales. Fecha: 2026-12-06.

Etiquetas: **[M]** medido por mí (código en `analisis_corpus/`) · **[D]** diseño mío · **[X]** descartado por no ser fiable (se explica por qué).

**Cómo leer los números de rima:** además de cada porcentaje de rima entre líneas, se da la **línea de base por azar**: la misma medida entre dos líneas al azar de la misma canción. Solo lo que supera la línea de base indica rima **intencional**.

---

## 1. Letras en español (2.165 canciones) [M]

**Corpus:** letras de canciones en español recogidas de YouTube/Genius (`ID3/letras_canciones_youtube`, Hugging Face), mayoritariamente rap y música urbana mexicana y latina; **no es representativa de todo el pop en español**. **Código:** `analisis_corpus/lyrics_multi.py` (la rima se calcula con reglas propias de acentuación y vocal tónica del español: consonante desde la vocal tónica, asonante solo las vocales).

- **Longitud:** mediana de **44 líneas** por canción y **7 palabras por línea** (rango intercuartílico 5-9).
- **Repetición:** el **46,4 %** de las líneas está repetido en la misma canción (mediana). Vocabulario: razón palabras distintas / 200 palabras = **0,48**.
- **Estrofas:** de 4 líneas el **23,7 %**; de 8 líneas 12,9 %; de 12 o más 13,6 %; de 1 línea 9,1 %.
- **Rima entre líneas adyacentes:** ninguna 68,3 %; **asonante 15,4 %**; **consonante 10,3 %**; palabra final idéntica 6,0 %. **Azar:** asonante 9,7 %; consonante 3,8 %; idéntica 5,2 %. Es decir, la **rima consonante adyacente es 2,7 veces el azar** y la asonante 1,6 veces. Entre líneas alternas (una de por medio): asonante 14,5 %; consonante 7,9 %.
- Para comparar: **poesía en español publicada** (4.838 poemas): rima consonante adyacente 7,1 %, asonante 3,4 % (más rima alterna: consonante 10,5 %, asonante 11,4 %).
- **Uso para componer en español [D]:** la letra de rap y canción urbana en español **rima menos de lo que muestran las normas de manual** (dos tercios de los pares de líneas adyacentes no riman), y **cuando rima prefiere la asonancia** (lo habitual en español) pero con una proporción de consonantes notable.

## 2. Letras en árabe (12.237 canciones) [M]

**Corpus:** `akbargherbal/arabic-music-lyrics`: letras de rap (7.757), pop (2.225) y otros géneros, principalmente de Egipto y Levante, **año mediano 2018**. **Código:** `analisis_corpus/lyrics_multi.py`. **Límites:** la rima se aproxima por **las dos últimas letras** (sin vocales cortas porque el árabe no las escribe); predomina el rap; no se separa dialecto.

| Medida | Todos | Rap | Pop |
|---|---|---|---|
| Canciones | 12.237 | 7.757 | 2.225 |
| Líneas por canción (mediana) | 47 | 54 | 33 |
| Palabras por línea (mediana) | 5 | 6 | 5 |
| Líneas repetidas (mediana) | 26,1 % | **18,9 %** | **58,6 %** |
| Vocabulario (200 palabras) | 0,73 | **0,76** | **0,42** |
| Final igual (2 letras) adyacentes | 20,5 % | 20,0 % | 24,3 % |
| Azar | 5,7 % | 3,4 % | 10,7 % |
| Misma palabra final adyacentes | 5,8 % | 4,5 % | 9,7 % |
- La rima por **terminación igual** supera ampliamente el azar (**3,6 veces** en el total y **5,9 veces** en el rap), lo que confirma **rima intencional**, típica del árabe (la *qafiya*).
- **El pop repite mucho más las líneas** (58,6 %) y tiene vocabulario más pobre (0,42) que el rap.

## 3. Letras en mandarín (2.368 canciones) [M]

**Corpus:** `dirtycomputer/chinese_lyrics`; letras de canciones en mandarín. **Límites:** el conjunto **no trae separación de estrofas** (se descartan los datos de estrofas); la rima se mide como **final de pinyin igual** en el último carácter (sin tono, con heterónimos sin resolver); es una medida aproximada. **Código:** `analisis_corpus/lyrics_multi.py`.
- **Líneas por canción:** mediana de **25**; **caracteres chinos por línea:** mediana **9** (rango intercuartílico 6-12).
- **Repetición:** el 35,1 % de las líneas se repite (mediana).
- **Rima de final de línea (pinyin) entre adyacentes:** 24,6 % frente a un **azar del 19,3 %**; es decir, solo **1,3 veces el azar**: pocos finales posibles, así que esta medida **no basta** para mostrar rima intencional. Para eso hay que usar el sistema de rimas por grupos (13 *yunmu*) y el tono, que **no he medido**.
- **Uso [D]:** la longitud de línea típica de una canción en mandarín (~9 caracteres) es la que debe usar un generador; la rima requiere una medida propia con grupos de rima.

## 4. Metros de la poesía persa (118.802 poemas) [M]

**Corpus:** `cnababaie/persian-poetry-meters` (poemas de Ganjoor con el metro etiquetado automáticamente, 159 metros distintos). **Código:** `analisis_corpus/fa_meters_summary.json`. **Límites:** el etiquetado del metro es automático; el conjunto es de poesía clásica persa (no canción actual).
- **Cinco metros base cubren el 93,0 %** de los poemas: **ramal 32,3 %**, **hazaj 20,5 %**, **mudāriʿ 16,0 %**, **mujtathth 14,9 %**, **khafīf 9,3 %**. Los siguientes: rajaz 2,3 %, munsariḥ 2,1 %, sarīʿ 1,2 %, mutaqārib 1,1 %.
- **Por longitud de verso:** **8 pies (mathman) 83,2 %**; **6 pies (musaddas) 14,4 %**; otros 2,4 %.
- **Diez patrones de pies cubren el 84,5 %**; el más frecuente es *mafʿūl mafāʿīl mafāʿīl faʿūl* (hazaj akhrab makfuf mahdhuf) con el **19,5 %**; luego *fāʿilātun fāʿilātun fāʿilātun fāʿilun* (ramal; 11,4 %) y *mafāʿilun faʿilātun mafāʿilun faʿilun* (mujtathth; 9,0 %).
- **Uso [D]:** una letra persa en forma clásica (gacela, *rubāʿī*) debe elegir entre unos pocos metros muy dominantes; el generador puede **elegir primero uno de los cinco metros base** y sus patrones más comunes.

## 5. Letras en inglés por género (7.935 canciones) [M]

**Corpus:** `HowitzerDeBoullion/Multi-Lingual-Lyrics-for-Genre-Classification` (partición de prueba; **todas en inglés** pese al nombre), 10 géneros. **Código:** `analisis_corpus/lyrics_genre_en.py` (sílabas y rima con el diccionario de pronunciación de Carnegie Mellon). **Límites:** las letras provienen de una colección de internet; el conjunto **no trae estrofas separadas de forma fiable** (no se informan estrofas); la rima es solo de final de línea entre adyacentes; géneros con 500-1.400 canciones.

| Género | Canciones | Líneas | Sílabas/línea | Líneas repetidas | Vocab. (200) | Yo / tú (% palabras) |
|---|---|---|---|---|---|---|
| Rock | 1.389 | 29 | 7 | 36,8 % | 0,49 | 7,6 / 5,0 |
| Pop | 1.102 | 36,5 | 7 | **46,9 %** | 0,45 | 8,9 / 5,9 |
| **Hip hop** | 948 | **61** | **10** | **19,9 %** | **0,59** | 7,4 / 3,6 |
| Metal | 790 | 28 | 7 | 24,3 % | 0,53 | 5,9 / 3,9 |
| Country | 788 | 24 | 9 | 29,3 % | 0,53 | 7,7 / 3,9 |
| Jazz | 657 | 26 | 7 | 36,1 % | 0,45 | 8,2 / 4,8 |
| Electrónica | 655 | 32 | 7 | **51,3 %** | 0,42 | 7,9 / 5,5 |
| Indie | 507 | 29 | 8 | 39,3 % | 0,47 | 8,1 / 4,9 |
| R&B | 507 | 32 | 7 | 36,1 % | 0,46 | 8,4 / 5,9 |
| Folk | 491 | 29 | 8 | 31,4 % | 0,51 | 6,2 / 3,1 |

**Rima de final de línea entre adyacentes (rima perfecta | asonante | misma palabra | ninguna; entre paréntesis, perfecta por azar):**
| Género | Perfecta | Asonante | Idéntica | Ninguna |
|---|---|---|---|---|
| Rock | 7,7 % (2,8) | 10,9 % | 8,5 % | 72,8 % |
| Pop | 7,1 % (2,9) | 10,8 % | 9,3 % | 72,8 % |
| Hip hop | 7,2 % (1,3) | **15,4 %** | 9,7 % | 67,6 % |
| Country | **10,0 %** (4,5) | 11,9 % | 5,4 % | 72,7 % |
| Jazz | **10,7 %** (5,2) | 7,4 % | 8,6 % | 73,3 % |
| Metal | 5,6 % (1,7) | 11,4 % | 4,3 % | 78,7 % |
| Electrónica | 6,8 % (2,5) | 11,2 % | **12,5 %** | 69,4 % |
| Folk | 8,2 % (3,2) | 9,0 % | 6,2 % | 76,5 % |

- **El hip hop tiene la letra más larga (61 líneas, 10 sílabas por línea), la menos repetida (20 %) y el vocabulario más rico (0,59)**; en la rima, **más asonancia (15,4 %)** y la rima perfecta es **5,5 veces el azar**.
- **Pop y electrónica repiten más** (47 % y 51 % de líneas repetidas) y tienen **menos vocabulario** (0,42-0,45).
- **Country y jazz** tienen las mayores tasas de **rima perfecta** entre adyacentes (10-11 %).
- En todos los géneros, **entre el 67 y el 79 % de los pares de líneas adyacentes no tienen ninguna relación de rima de final**; la palabra final idéntica (5-12 %) pesa tanto como la rima perfecta.
- **Pronombres:** "yo" ocupa entre el 5,9 % (metal) y el 8,9 % (pop) de las palabras y "tú" entre el 3,1 % (folk) y el 5,9 % (pop y R&B); **el pop y el R&B hablan más con "tú"**.
- **Uso [D]:** un generador de letras en inglés debe **ajustarse al género**: el hip hop pide línea larga y poca repetición; el pop, repetición alta y frases cortas.

## 5b. Pantun malayo (3.152 pantun) [M]

**Corpus:** tres conjuntos abiertos de pantun en malayo e indonesio (`maercaestro/pantun`, 2.998; `antonheryanto/pantun`, 100; `LorthGyu/indonesian-pantun`, 54 con etiqueta propia). **Código:** `analisis_corpus/misc_poetry.py` (sílabas contando grupos de vocales con los diptongos *ai, au, oi* como una sílaba; rima por **última sílaba** y por las dos últimas letras). **Límites:** el conteo silábico es aproximado; los pantun son textos escritos recopilados de internet.

- **Verso:** mediana de **10 sílabas** (rango intercuartílico 9-11); el **87,8 %** de los versos tiene entre **8 y 12 sílabas** (5 sílabas: 1,9 %; 8: 6,3 %; 9: 22,5 %; **10: 37,4 %**; 11: 14,7 %; 12: 6,9 %).
- **Rima:** el esquema **abab** (rimas cruzadas entre versos 1-3 y 2-4) aparece en el **71,9 %** de los 2.998 pantun (por última sílaba; **67,6 %** por las dos últimas letras); **aaaa 11,4 %**; sin rima (abcd) 5,9 %; abcb 2,0 %. En los otros dos conjuntos el abab llega al **93 %** y **98 %** (53 de 54 etiquetados).
- **Estructura:** 4 versos (53 de 54 etiquetados; 100 % de los usados en los otros).
- **Uso para componer [D]:** la forma **cuarteto abab de 8-12 sílabas (la mayoría de 9-11)** se confirma con datos; el generador de pantun debe fijar **4 versos, rima cruzada y 10 sílabas de moda**, y puede variar la parte *sampiran* (versos 1-2, imagen) frente a *isi* (versos 3-4, significado), cuya relación semántica **no se midió**.

## 5c. Gacela urdu y persa [M]

**Corpus:** 9.733 gacelas urdu de Rekhta en texto romanizado (`Pranjalya/ghazals-nazms-shers-rekhta`) y 495 gacelas de Hafez con anotación por *beyt* (`taless474/hafez-ghazals-beyt-level-semantic-annotations`). **Código:** `analisis_corpus/misc_poetry.py`. **Límites:** la detección del *radif* usa texto romanizado y un umbral del 80 % de las segundas líneas; se analizaron 9.167 gacelas con al menos 4 líneas.

- **Longitud:** **Hafez: mediana de 8 *beyts*** (rango intercuartílico 7-9; mínimo 5, máximo 25). **Rekhta: mediana de 7** (rango 5-8); **95,3 % con 5 o más** *beyts*; 53,0 % con 7 o más. Es decir, **la convención de "mínimo 5 *beyts*" se cumple en el 95 %**.
- **Radif (estribillo):** el **96,6 %** de las gacelas tiene radif (el 80 % o más de las segundas líneas acaban en las mismas palabras). Longitud del radif: **1 palabra 34,2 %, 2 palabras 42,0 %, 3 o más 23,8 %**.
- **Matla (primer *beyt*):** en el **98,5 %** de las gacelas con radif, **las dos líneas del primer *beyt* acaban con el mismo radif**, como dice el manual (en el resto de *beyts* solo la segunda línea).
- **Uso para componer [D]:** una gacela se genera con **7-8 *beyts*, radif de 1-2 palabras, *matla* con radif en las dos líneas y rima (*qafiya*) justo antes del radif en cada segunda línea**.

## 5d. Letras de cine telugu (708 canciones) [M]
`Akashpalli/Telugu_songs_lyrics`, letra romanizada. Mediana de **42 líneas** por canción y **3 palabras por línea** (rango 3-4): **líneas cortas**; el **42,6 %** de las líneas se repite. **La rima no se midió** (la transcripción romanizada no sirve para ello).

## 5e. Canciones infantiles en coreano y en inglés: sílaba por nota (100 canciones) [M]

**Corpus:** *Children's Song Dataset* (CSD, Zenodo; licencia CC BY-NC-SA 4.0): 50 canciones infantiles tradicionales en **coreano** y 50 en **inglés**, cantadas por una cantante profesional, con cada nota anotada (inicio, fin, altura y sílaba cantada); se analizó solo la versión original de cada canción ("a", sin la transpuesta). **Código y resultados:** `analisis_corpus/csd_stats.py` y `analisis_corpus/csd_summary.json`. **Límites:** son **canciones infantiles tradicionales** (no pop), una sola cantante, 50 canciones por idioma; el conteo de sílabas del inglés usa el diccionario de pronunciación y el del coreano cuenta sílabas hangul.

| Medida | Coreano | Inglés |
|---|---|---|
| Notas | 7.908 | 7.220 |
| Sílabas de la letra | 7.908 | 7.031 |
| **Notas por sílaba** | **1,000** | **1,027** |
| Canciones con más de 1,1 notas por sílaba | **0 %** | 12 % |
| Tempo mediano (BPM; rango intercuartílico; mín-máx) | 120 (107-120; 65-130) | 98,5 (85-115; 65-140) |
| Compás | 4/4 el 100 % | 4/4 el 88 %, 3/4 el 10 %, 6/8 el 2 % |
| Ámbito mediano (semitonos) | 13,5 | 12 |
| Ámbito dentro de una octava | 48 % | 66 % |
| Intervalos: repetida / grado / tercera / 4ª-5ª / ≥8 st | 27,8 / 44,9 / 16,2 / 8,8 / 2,3 % | 27,0 / 42,4 / 18,0 / 10,4 / 2,1 % |
| Duración de nota: semicorchea o menos / corchea / negra / blanca / ≥3 pulsos | 14,3 / 49,1 / 26,7 / 3,5 / 2,5 % | 24,9 / 42,1 / 24,8 / 2,5 / 1,6 % |
| Pausas de más de 1/4 de pulso entre notas | 19,9 % | 21,7 % |

- **El coreano de estas canciones es estrictamente silábico: una nota por sílaba en las 50 canciones.** El inglés también es casi silábico (1,027), con melismas solo en el 12 % de las canciones.
- **Los intervalos coinciden con las otras medidas:** el 27-28 % de las notas se repite, el 42-45 % se mueve por grado y menos del 3 % salta una sexta o más. Es un patrón **común a canciones infantiles en dos idiomas y a las melodías de pop-rock** (`10` §6.4), lo que sugiere que es una propiedad de lo cantable.
- **Ritmo:** casi la mitad de las notas son corcheas (media pulso) y un cuarto son negras.
- **Uso para componer [D]:** una canción infantil o sencilla en **coreano** debe poner **una nota por sílaba**; en **inglés**, casi todas. El tempo habitual de estos repertorios es **100-120 BPM**.

## 6. Datos descartados [X]
- **Hindi y cingalés:** en ambos mi medida de rima por **últimas letras** no es válida (los signos vocálicos combinados de las escrituras indias no se cuentan como letras y la medida da 0-1 %); además no traen separación de estrofas. No se publican resultados de rima. El conjunto cingalés (1.474 canciones) tiene mediana de 13 líneas y 9 palabras por línea; el hindi/urdu ("poesía", 1.314 textos), 14 líneas y 13 palabras por línea; ninguno es fiable para más.
- **Turco** (35.187 canciones): las letras están en **una sola línea**, sin saltos, así que no se pueden medir líneas ni rima.
- **Árabe MetRec y *Arabic-Poetry-Scansion*:** conjuntos **balanceados a propósito** por metro (unos 4.200 versos por metro); no sirven para estimar frecuencias reales de cada metro.
- **Ruso (Genius, 541 MB), hebreo, indonesio, birmano, tibetano:** o demasiado grandes, o letras generadas por modelos, o muy pequeños. **Sin medir.**
- **Italiano:** el conjunto de poemas de Wikisource (17.969) viene **sin saltos de verso** (cada poema en una sola línea) y no sirve para medir versos; mi método de conteo de sílabas se validó con *La Divina Commedia* (el **70,3 % de los versos sale con 11 sílabas**), pero no se midió poesía italiana más amplia.
- **Japonés, coreano, portugués, francés (salvo rap), alemán, suajili, polaco, catalán, gallego, euskera:** **no se halló un conjunto abierto de letras o poesía con métrica descargable** en esta pasada.

## 7. Lo que sigue sin cubrir
1. **Letras de pop actual en español, portugués, coreano, japonés, hindi, turco y suajili** con estructura de línea y estrofa verificada.
2. **Sílabas por nota en español, portugués, japonés y otros idiomas:** el único corpus alineado hallado es de coreano e inglés infantil (CSD, medido en §5e).
3. **Medida de rima por grupos fonéticos** para chino (*yunmu*), japonés, coreano, hindi y turco.
4. **Música:** acordes y melodías de géneros latinos, asiáticos, árabes y africanos.
5. **Prueba ciega con compositores profesionales.**
