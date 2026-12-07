# 13. Datos medidos: pop moderno (POP909), música popular brasileña (MPB Corpus) y sílabas por nota en nueve idiomas (GTSinger)

Fecha: 2026-12-07. Continúa `10`, `11` y `12`. Cada cifra sale de código propio en `analisis_corpus/` (marca **[M]**). Lo que no se pudo medir bien se dice y se marca **[X]**. Sin temas legales.

## 0. Lo que cambia respecto a `00` §6

En `00` figuraba como hueco «pop posterior a 2002», «géneros latinos» y «sílabas por nota fuera del inglés». Sí había datos abiertos que yo no había buscado. Resultado de esta pasada:

| Hueco | Fuente usada | Estado |
|---|---|---|
| Melodía y acordes de pop (colección más reciente que las de 1950-2002) | POP909 (909 canciones; MIDI de melodía y acordes) | **Medido** (§1) |
| Armonía y melodía latina | MPB Corpus v1.1 (500 piezas de 10 compositores brasileños) | **Medido** armonía y grados; contorno y ritmo sin descodificar (§2) |
| Sílabas por nota fuera del inglés | GTSinger (9 idiomas, 12.320 segmentos con partitura) | **Válido** para chino, coreano, japonés e inglés; **no válido** para español y el resto de idiomas alfabéticos (§3) |
| DALI (letra+nota alineadas) | Zenodo, acceso restringido | No solicitado |

Siguen sin cubrir: salsa, reggaeton y músicas africanas y árabes con melodía y acordes abiertos (la búsqueda solo mostró un conjunto de pulsos de salsa); letras alineadas a nota en español, portugués, italiano, francés, alemán y ruso.

---

## 1. POP909 [M]

**Fuente:** Wang et al., *POP909: A Pop-song Dataset for Music Arrangement Generation* (arXiv 2008.07142), repositorio `music-x-lab/POP909-Dataset`. 909 canciones con pista MELODY, BRIDGE y PIANO en MIDI, más acordes y tonalidad. Código: `pop909_stats.py`; resultado: `pop909_summary.json`. 307.468 notas de melodía.

**Cautelas.** Las tonalidades (`key_audio.txt`) y los acordes los extrajeron algoritmos; no he verificado su exactitud contra anotación humana. El compás de los MIDI figura como 1/4 en el 68 % de los archivos (valor por defecto) y la posición dentro del pulso sale ruidosa: **no uso ninguno de los dos**. No he verificado el idioma de las letras.

| Variable | POP909 | Pop-rock 1950-90 (`10` §6.4) |
|---|---|---|
| Intervalo repetido | 23,2 % | 31,4 % |
| Grado (1-2 st) | 44,4 % | 41,7 % |
| Tercera (3-4 st) | 17,8 % | 18,2 % |
| 4.ª-5.ª (5-7 st) | 10,9 % | 6,7 % |
| Salto ≥ 8 st | 3,8 % | 1,8-2,0 % |
| Ámbito mediano | 18 st (69 % cabe en 19 st; solo 3,7 % en una octava) | 17 st |
| Notas de melodía que son notas del acorde | 64,6 % | 61,6 % |
| Acordes distintos por canción (mediana) | 14 | 5-11 según colección |
| Modo de la tonalidad estimada | mayor 55 % / menor 45 % | — |
| Duración mediana de un acorde | 1,79 s | 1 compás |

**Armonía de POP909** (grado de la raíz respecto a la tonalidad estimada):

| Grado | I | V | IV | ♭VII (10) | ♭VI (8) | II | III |
|---|---|---|---|---|---|---|---|
| % de acordes | 23,4 | 18,9 | 14,2 | 8,3 | 6,7 | 6,2 | 5,9 |

*(valores 0, 7, 5, 10, 8, 2, 4 semitonos sobre la tónica; el 9 = vi sale con 8,9 %)*. Movimiento de raíz ascendente: cuarta (5 st) 27,2 %, segunda mayor 15,9 %, repetición 11,6 %, quinta 10,4 %. Calidades: mayor 49,7 %, menor 31,2 %, sus2 5,1 %, menor 7.ª 4,5 %, mayor 7.ª 2,8 %, sus4 2,5 %, dominante 7.ª 1,4 %. Primer acorde = tónica 69 %; último acorde = tónica 64 %.

**Lectura.** Las distribuciones de intervalo y de movimiento de raíz coinciden en lo esencial con las del pop-rock de 1950-90 (grados dominantes, cuartas ascendentes cerca del 28 %). Lo distinto: más saltos de 4.ª-5.ª y mayores, menos repetición de nota, más acordes distintos por canción y presencia de acordes con segunda y cuarta suspendidas. Es una diferencia medida entre dos colecciones, **no** una ley del pop.

---

## 2. MPB Corpus (música popular brasileña) [M]

**Fuente:** *The MPB Corpus* (arXiv 2608.13842; Zenodo, registro 22737013, v1.1, CC-BY-4.0). 500 piezas de Jobim, Lins, Chico Buarque, Edu Lobo, Caetano Veloso, Djavan, João Bosco, Milton Nascimento, Gilberto Gil y Rita Lee. Tablas derivadas de partituras (no hay audio ni MIDI). Código: `mpb_stats.py`; resultado: `mpb_summary.json`. 17.053 acordes, 23.447 notas, 8.426 palabras con contorno y ritmo.

**Cautelas.** El contorno y el ritmo de palabra usan un código (p. ej. `uuPu`, `ejjb`) cuyo diccionario está en el repositorio del proyecto y no lo he leído: **no interpreto esas columnas**. La notación de acorde (`*m7`, `*7.9`, `*4.7.9`) es la del corpus. La tonalidad es la que anotan sus autores.

| Variable | MPB |
|---|---|
| Modo | mayor 71,6 % / menor 28,4 % |
| Acordes por pieza (mediana) | 32 |
| Acordes distintos por pieza (mediana) | 10 (Jobim 15, Edu Lobo 14, Lins 13, Bosco 12,5; Rita Lee 5, Caetano 6, Gil 6, Milton 7) |
| Raíz por grado: I / V / II / IV / VI | 26,7 / 17,8 / 12,2 / 11,9 / 9,0 % |
| Movimiento de raíz: cuarta↑ / repetida / séptima mayor↑ (= segunda menor↓) / quinta↑ / segunda mayor↑ | **34,4** / 16,8 / 9,2 / 8,1 / 6,9 % |
| Acordes más usados | m7 13,7 %, 7 12,9 %, triada 10,4 %, M7 7,4 %, dominante con 9.ª 5,6 %, m7(9) 4,8 % |
| Bajo distinto de la raíz | 11,3 % |
| Dominantes secundarios (V/V, V/II, V/IV, V/VI) | 4,8 + 4,1 + 3,2 + 2,6 % de los acordes |
| Grado de escala de la melodía: 1 / 3 / 5 / 2 / 6 / 4 / 7 | 17,2 / 16,3 / 15,9 / 12,8 / 11,6 / 10,1 / 6,6 % |
| Función de la nota sobre el acorde: 5.ª / 1.ª / 3.ª / 7.ª / extensión 9.ª / 11.ª | 17,5 / 16,8 / 16,6 / 10,1 / 6,1 / 3,2 % (20,2 % «x», sin descodificar) |

**Lectura.** Esta armonía se parece más a los estándares de lead sheet de `11` §3 (cuarta ascendente 43 %) que al pop-rock (28 %), con más acordes de séptima y novena, más dominantes secundarios y más variedad por pieza. La variación entre compositores es grande: un perfil «MPB» único serviría mal; hay que usar el del compositor o estilo elegido.

---

## 3. GTSinger: sílabas por nota en nueve idiomas [M]

**Fuente:** Zhang et al., *GTSinger* (NeurIPS 2024, arXiv 2409.13832). Corpus de canto con partitura MusicXML (letra pegada a cada nota, con ligaduras) y alineación por fonemas. Licencia CC BY-NC-SA 4.0. Uso aquí: solo los segmentos «Control_Group» (canto normal), 12.320 segmentos. Código: `gtsinger_stats.py` (primer intento, descartado), `gtsinger_xml_stats.py`, `gtsinger_syll.py`; resultados: `gtsinger_*_summary.json`.

**Cautelas.** Pocos cantantes por idioma (2 por idioma en el caso del español), repertorio elegido por los autores. Las partituras las transcribieron ellos.

### 3.1 Qué es una «unidad de letra» según el idioma
- **Chino, coreano, japonés:** un carácter o una kana por unidad: equivale a sílaba o mora. **Válido.**
- **Español, inglés, italiano, francés, alemán, ruso:** cada unidad es una **palabra entera**, no una sílaba. Hay que calcular las sílabas por separado.

### 3.2 Notas por sílaba (ligaduras de unión ya fundidas)

| Idioma | Notas por sílaba | Sílabas con 1 / 2 / 3 / 4+ notas |
|---|---|---|
| Inglés | **1,02** (sílabas contadas con el diccionario CMU) | — |
| Coreano | **1,09** | 92,7 / 6,2 / 0,8 / 0,3 % |
| Japonés | **1,10** (por kana) | 91,0 / 8,0 / 0,9 / 0,1 % |
| Chino (mandarín) | **1,21** (por carácter) | 80,9 / 17,4 / 1,5 / 0,2 % |
| Español, italiano, francés, alemán, ruso | **[X] no válido** | ver 3.3 |

Esto concuerda con `10` §6.6 (rock en inglés 1,13) y `12` §5e (canciones infantiles: coreano 1,00; inglés 1,03). **Regla de partida para el programa:** una nota por sílaba como norma en cualquier idioma; un 8-20 % de sílabas con más de una nota, según idioma (menos en japonés y coreano que en chino).

### 3.3 Por qué el español no vale
Con las sílabas calculadas con `spanish_verse.py` (separador propio, validado solo al 82 % en `11`), el español sale a **0,71 notas por sílaba** y las palabras de 3 sílabas llevan 1,51 notas de media. Eso significa que la partitura agrupa varias sílabas en una nota (o no transcribe todas las notas), no que se cante así. En inglés, donde las sílabas salen del diccionario CMU, la misma medida da 1,02. **Descarto la cifra del español, del italiano, del francés, del alemán y del ruso.** Lo único firme para ellos es la cantidad de notas por palabra (1,23 español; 1,53 italiano; 1,38 francés; 1,23 alemán; 1,19 ruso), y esa cifra no se puede convertir en sílabas por nota sin un corpus alineado de verdad.

### 3.4 Melodía por idioma (intervalos entre notas sucesivas) [M]

| Idioma | Repetida | Grado | Tercera | 4.ª-5.ª | ≥ 8 st | Ámbito mediano |
|---|---|---|---|---|---|---|
| Inglés | 21,6 | 50,7 | 17,3 | 8,2 | 2,2 | 9 |
| Español | 17,8 | 48,7 | 18,6 | 9,9 | 5,0 | 10 |
| Italiano | 16,5 | 54,0 | 16,8 | 8,6 | 4,1 | 9 |
| Francés | 18,1 | 50,9 | 17,7 | 10,1 | 3,1 | 9 |
| Alemán | 17,4 | 47,1 | 18,4 | 12,2 | 4,8 | 9 |
| Ruso | 21,1 | 46,8 | 18,7 | 9,1 | 4,2 | 8 |
| Japonés | 27,3 | 45,1 | 14,4 | 9,6 | 3,6 | 10 |
| Chino | 16,9 | 56,1 | 15,2 | 8,3 | 3,5 | 11 |
| Coreano | 30,0 | 46,6 | 14,3 | 6,1 | 3,0 | 10 |

Ámbito por segmento (frases cortas), no por canción. **Lectura:** el coreano y el japonés repiten más la nota; el chino sube más por grados. Son medias de pocos cantantes, no normas del idioma.

### 3.5 Longitud de la frase (sílabas o unidades por segmento) [M]
Mediana (cuartil 1 - cuartil 3): coreano 21 (17-27); japonés 15 (12-19); chino 14 (11-18); inglés 12 (9-17); español 11 (8-14) *palabras*; ruso 7 (5-9) *palabras*. Para los idiomas alfabéticos estas son palabras, no sílabas; solo coreano, japonés y chino están en sílabas o moras.

---

## 4. Qué cambia para el programa

1. **Armonía:** el perfil por defecto sigue siendo el pop-rock de `10` §6.2, pero hay ahora tres perfiles medidos distintos (pop-rock 1950-90, POP909, MPB) más los estándares de `11`. El programa debe poder elegir uno y no mezclarlos.
2. **Sílabas por nota:** valores medidos para inglés, coreano, japonés y chino; norma «1 por sílaba» con 8-20 % de sílabas melismáticas.
3. **Español, italiano, francés, alemán, ruso, portugués, árabe, hindi, turco y suajili:** siguen sin dato medido de sílabas por nota. El programa debe tratarlo como parámetro configurable con el valor 1,0-1,2 como suposición, y marcarlo así.
4. **Gestión del dato:** los archivos de cada colección no se redistribuyen; solo se cita la fuente y se guardan las estadísticas.

## 5. Sigue pendiente
1. Letras alineadas a nota en español y portugués (DALI, si se concede el acceso, o un corpus propio).
2. Acordes y melodía de salsa, reggaeton, músicas africanas y árabes.
3. Descodificación del contorno y ritmo del MPB (leer el repositorio de `ProjetoMPB`).
4. POP909: verificar con una muestra la exactitud de acordes y tonalidades.
5. Prueba ciega con compositores profesionales.
