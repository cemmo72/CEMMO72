# 13. Datos medidos: pop (POP909 y Hooktheory), música popular brasileña (MPB Corpus), sílabas por nota en nueve idiomas (GTSinger) y melodía vocal árabe (AMICOR)

Fecha: 2026-12-07. Continúa `10`, `11` y `12`. Cada cifra sale de código propio en `analisis_corpus/` (marca **[M]**). Lo que no se pudo medir bien se dice y se marca **[X]**. Sin temas legales.

## 0. Lo que cambia respecto a `00` §6

En `00` figuraba como hueco «pop posterior a 2002», «géneros latinos» y «sílabas por nota fuera del inglés». Sí había datos abiertos que yo no había buscado. Resultado de esta pasada:

| Hueco | Fuente usada | Estado |
|---|---|---|
| Melodía, ritmo y acordes de pop (colecciones más recientes que las de 1950-2002) | POP909 (909 canciones; MIDI) y **Hooktheory** (13.700 canciones, 22.870 secciones con melodía y acordes en pulsos) | **Medido** (§1 y §6) |
| Melodía vocal árabe | AMICOR (improvisación vocal y de laúd, 6.751 frases vocales, texto) | **Medido** con límites (§7) |
| Armonía y melodía latina | MPB Corpus v1.1 (500 piezas de 10 compositores brasileños) | **Medido** armonía y grados; contorno y ritmo sin descodificar (§2) |
| Sílabas por nota fuera del inglés | GTSinger (§3) y **MIDIs de karaoke de Lakh MIDI, con la sílaba pegada a cada nota** (§8) | **Medido** en inglés, español, portugués, francés, italiano, alemán, holandés, indonesio, coreano, japonés y chino |
| Contraste entre estrofa, estribillo, pre-estribillo y puente | Hooktheory con nombre de sección (§9) | **Medido** |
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

### 3.3 Por qué el español de GTSinger no vale (el español válido está en §8)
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

1. **Armonía y melodía:** hay perfiles medidos distintos (pop-rock 1950-90, POP909, Hooktheory, MPB, estándares de `11`, vocal árabe). El programa debe poder elegir uno y no mezclarlos.
2. **Ritmo melódico:** ahora hay posición de inicio por pulso y duraciones medidas en una colección grande (Hooktheory §6), no solo en canciones infantiles.
3. **Sílabas por nota** (§3 y §8): medidas en inglés, español, portugués, francés, italiano, alemán, holandés, indonesio, coreano, japonés y chino. Norma «1 por sílaba» con 5-13 % de sílabas con más de una nota; el alemán lleva más melismas.
4. **Estructura de contraste** (§9): subir el registro del estribillo, mantener el rango y la densidad, y terminar pre-estribillo y puente en V.
5. **Idiomas sin dato de sílabas por nota** (ruso, árabe, hindi, turco, suajili y otros): usar 1,0-1,2 como suposición marcada como tal.
6. **Gestión del dato:** los archivos de cada colección no se redistribuyen; solo se cita la fuente y se guardan las estadísticas.

---

## 6. Hooktheory (TheoryTab) [M]

**Fuente:** Donahue et al., *Melody transcription via generative pre-training* (arXiv 2212.01884); repositorios `chrisdonahue/sheetsage` y `chrisdonahue/sheetsage-data`, archivo `Hooktheory.json.gz` (26.175 anotaciones de usuarios de Hooktheory, melodía y acordes en pulsos, tonalidad y compás). Licencia CC BY-NC-SA 3.0. Código: `hooktheory_stats.py`; resultado: `hooktheory_summary.json`.

**Cautelas.** Son **secciones** (mediana 8 compases, 44 notas), no canciones enteras; las transcribe gente aficionada de una plataforma abierta; no sé el idioma ni el género de cada canción. Usé las 22.870 anotaciones con melodía y armonía, una sola tonalidad y un solo compás: 13.700 canciones de 5.638 artistas. 1.154.364 notas.

| Variable | Hooktheory | POP909 | Pop-rock 1950-90 |
|---|---|---|---|
| Modo | mayor 48,6 / menor natural 41,0 / otros modos 10,4 % | 55 / 45 % | — |
| Compás | 4/4 91 %, 6/4 4,8 %, 3/4 3,6 % | — | — |
| Intervalo repetido | 22,2 % | 23,2 % | 31,4 % |
| Grado (1-2 st) | 41,9 % | 44,4 % | 41,7 % |
| Tercera (3-4 st) | 17,4 % | 17,8 % | 18,2 % |
| 4.ª-5.ª (5-7 st) | 12,3 % | 10,9 % | 6,7 % |
| Salto ≥ 8 st | 6,1 % | 3,8 % | 2,0 % |
| Ámbito mediano por sección | 12 st (53 % ≤ una octava, 84 % ≤ 19 st) | 18 st por canción | 17 st por canción |
| Notas de melodía en el acorde | 67,2 % (71,0 % en el pulso) | 64,6 % | 61,6 % |
| Acordes distintos por sección (mediana) | 5 | 14 por canción | 5-11 |
| Acordes por compás (mediana) | 1,2 | — | 1 por acorde |

**Grados de la melodía (semitonos sobre la tónica):** I 21,3; V 17,2; II 12,5; IV 10,7; ♭III 9,3; III 9,3; ♭VII 6,0; VI 5,7; VII 3,7; ♭VI 2,8; ♯IV 0,9; ♭II 0,6 %. La nota ♭III + III suma 18,6 %: la melodía mezcla ambas terceras mucho más de lo que sugeriría una escala mayor o menor pura.

**Ritmo de la melodía (rasgo nuevo, medido en pulsos):**
- Duración de nota: corchea (1/2 pulso) 44,8 %; negra 23,7 %; ≤ 1/4 de pulso 20,1 %; 1,5 pulsos 4,6 %; blanca 3,2 %; 3-4 pulsos 2,9 %; más de 4 pulsos 0,7 %.
- Inicio dentro del pulso: **en el pulso 48,1 %; en la mitad (corchea) 36,5 %; en el cuarto (semicorchea) 15,2 %**; tresillo 0,1 %.
- Inicio por pulso en 4/4: 1.º 25,5 %; 2.º 24,6 %; 3.º 23,8 %; 4.º 26,1 % (casi uniforme: no hay «pulso débil» en el reparto de inicios de nota).
- Entre notas: sin pausa 90,3 %; pausa menor que un pulso 5,7 %; 1-3 pulsos 3,5 %; ≥ 4 pulsos 0,5 %.

**Armonía:** raíz por grado: I 30,0; V 15,9; IV 15,0; ♭VII 7,9; ♭VI 7,8; VI 6,6; II 5,9; ♭III 4,9; III 3,3 %. Movimiento de raíz ascendente: repetición 25,8; cuarta 15,6; quinta 12,8; segunda mayor 12,3; ♭VII↓ (10 st) 8,5; sexta mayor 4,8; ♭VI 4,6 %. Calidades: mayor 47,8; menor 24,2; m7 7,7; 7.ª de dominante 4,5; maj7 4,2; sus4 1,5; dim 1,4; sus2 0,9 %; 5,7 % otras (extendidos); inversión en 14,4 %. Primer acorde: I 63 %, IV 12 %, ♭VI 8 %. Último: I 29 %, V 27,5 %, IV 13 %, ♭VII 10 %. **Las secuencias de cuatro acordes más frecuentes:** I-IV-I-IV 1,2 %; IV-I-IV-I 1,0 %; I-V-I-V 0,9 %; I-V-VI-IV 0,6 % de los tramos. Ninguna domina: no hay una «progresión universal».

**Lectura.** En una colección de 13.700 canciones, la melodía tiene más saltos de cuarta o más (18 % frente al 9 % del pop-rock de 1950-90) y repite menos la nota (22 % frente al 31 %). La raíz de los acordes parece más variada y la sección termina en la quinta tantas veces como en la tónica (los finales de sección suspensivos son frecuentes). Son rasgos de una muestra de transcripciones de usuarios, que no es lo mismo que las canciones.

---

## 7. AMICOR (melodía vocal árabe) [M]

**Fuente:** Al-Ghawanmeh, Jensenius y Smaïli, *Arab Music Improvisation Corpus for Research (AMICOR)*, repositorio `FadiGhawanmeh/AMICOR`. Frases de improvisación (mawwal) en ocho maqamat, transcritas a texto: una letra de la a a la g para el grado de la escala (sin octava) y un número de 1 a 8 para la duración cuantizada. Archivos «Clean corpus»: `vocal.txt` y `oud.txt`. Código: `amicor_stats.py`; resultado: `amicor_summary.json`.

**Cautelas.** No son canciones con letra sino improvisación vocal y de laúd. Los grados van sin octava (un salto de octava cuenta como repetición) y sin microtonos. Descarté 84 líneas vocales con formato roto.

| Variable | Vocal (6.751 frases, 86.742 notas) | Laúd (6.799 frases) |
|---|---|---|
| Notas por frase (mediana; cuartiles) | 10 (6-17) | 20 (11-33) |
| Movimiento entre notas: por grado / repetida / ±2 grados / ±3 | **76,8 / 8,5 / 11,9 / 2,8 %** | 55,2 / 26,5 / 15,5 / 2,8 % |
| Último grado de la frase: 1.º / 2.º / 5.º / 4.º | 36,3 / 15,3 / 12,9 / 12,2 % | 54,1 / 8,0 / 11,4 / 8,2 % |
| Primer grado de la frase: 1.º / 3.º / 4.º / 7.º | 23,9 / 15,5 / 13,8 / 13,3 % | 38,0 / 14,6 / 11,2 / 12,2 % |
| Duración cuantizada 1 (la más corta) / 2 / 3 / 8 (la más larga) | 33,2 / 19,5 / 14,6 / 5,8 % | 8,6 / 24,7 / 28,2 / 3,5 % |
| Última nota con la duración más larga (8) | 17,8 % | 38,9 % |

**Lectura.** La línea vocal árabe improvisada se mueve por grados conjuntos en el 77 % de los casos (frente al 42-44 % del pop) y casi no repite nota (8,5 % frente al 22-31 %). Cuatro de cada diez frases terminan en la tónica del maqam. Es melodía vocal de improvisación, no canción estrófica: no sirve para sustituir el perfil del pop árabe moderno, que sigue sin datos.

---

## 8. Sílabas por nota en MIDIs de karaoke (Lakh MIDI), por idioma [M]

**Fuente:** Colin Raffel, Lakh MIDI Dataset (`lmd_full`, 176.000 MIDIs). Los MIDIs de karaoke llevan **un evento de letra por sílaba en el instante de su nota**, lo que da la alineación sílaba-nota directamente. Código: `lakh_karaoke_stats.py` (procesa el archivo en streaming y no guarda texto de letras, solo estadísticas por canción) y `lakh_karaoke_aggregate.py`; resultado: `lakh_karaoke_summary.json`.

**Método.** De los 176.000 MIDIs, 24.076 tienen eventos de letra. Para cada uno elegí la pista cuyas notas coinciden (±1/8 de pulso) con al menos el 70 % de los eventos de letra (pista vocal). Idioma: detector `lingua` con confianza ≥ 0,9. Descarté 573 canciones cuyos eventos son palabras enteras y no sílabas (media de grupos de vocales por evento > 1,3) y 108 de idioma incierto. Notas por sílaba = número de inicios de nota de la pista vocal entre un evento de letra y el siguiente.

**Cautelas.** Transcripciones de aficionados al karaoke, sobre todo de canciones comerciales; no sé el año ni el género de cada una. El inicio dentro del pulso y los intervalos son menos fiables que las sílabas por nota (MIDIs sin cuantizar, doblados a octavas): los doy solo orientativos. El resultado «Latin» (55 canciones) es una detección errónea de idioma y lo descarto.

| Idioma | Canciones | Sílabas | Notas por sílaba | Sílabas con 1 / 2 / 3 / 4+ notas | Sílabas por verso: mediana (cuartiles) |
|---|---|---|---|---|---|
| Inglés | 9.854 | 2.872.208 | **1,14** (mediana por canción 1,05) | 91,5 / 5,2 / 1,4 / 2,0 % | 6 (5-8) |
| Italiano | 1.518 | 535.319 | **1,09** | 94,2 / 3,6 / 0,9 / 1,3 % | 6 (5-8) |
| Alemán | 1.375 | 468.118 | **1,26** | 87,3 / 5,1 / 2,1 / 5,6 % | 7 (5-8) |
| Portugués | 1.242 | 443.131 | **1,08** | 94,9 / 3,5 / 0,7 / 0,9 % | 7 (5-9) |
| Francés | 1.092 | 360.037 | **1,07** | 95,4 / 2,8 / 0,9 / 0,9 % | 7 (5-8) |
| **Español** | **661** | **240.687** | **1,13** (mediana por canción 1,02) | **92,5 / 4,1 / 1,3 / 2,1 %** | **7 (6-9)** |
| Holandés | 51 | 14.890 | 1,17 | 91,0 / 3,8 / 2,2 / 2,9 % | 7 (5-8) |
| Indonesio | 31 | 8.629 | 1,09 | 93,2 / 5,4 / 0,8 / 0,6 % | 10 (6-13) |

**Lectura.** Con una muestra grande y una alineación real, la norma es la misma en todos los idiomas: **una sílaba, una nota** (87-95 % de las sílabas), con un 5-13 % de sílabas con dos o más notas. El inglés da 1,14 en 9.854 canciones (GTSinger 1,02; rock 1,13; ver `10` §6.6), lo que refuerza la cifra. **El alemán es el idioma con más melismas (12,8 % de sílabas con 2 o más notas)**; el francés, el portugués y el italiano, los que menos (4,6-5,8 %). Un verso cantado dura de 6 a 7 sílabas en mediana (de 5 a 9 entre los cuartiles) en los idiomas europeos: más corto que los versos cultos (`11` §1: 11 sílabas) y casi igual que los 7 del inglés de `10` §6.6.

---

## 9. Contraste entre secciones (Hooktheory, con el nombre de sección) [M]

**Fuente:** `Hooktheory_Raw.json.gz` (campo de sección) unido a `Hooktheory.json.gz`. Código: `hooktheory_sections.py`; resultado: `hooktheory_sections_summary.json`. Secciones con melodía y armonía: estribillo 7.579, estrofa 5.734, intro 2.766, pre-estribillo 1.343, puente 1.038, outro 457. Comparaciones por pares dentro de la misma canción: estrofa-estribillo 2.842 canciones; estrofa-pre-estribillo 874; estrofa-puente 608; estribillo-puente 659.

**Por sección (media o mediana):**

| Sección | Compases (mediana) | Notas por pulso | Altura media (st) | Ámbito (st) | Repetición de nota | Empieza en I | Termina en I | Termina en V |
|---|---|---|---|---|---|---|---|---|
| Estrofa | 9 | 1,12 | 7,1 | 12 | 22,6 % | **77 %** | 31 % | 28,5 % |
| Pre-estribillo | 8 | 1,14 | 7,8 | 12 | 22,7 % | 37 % | 18 % | **35 %** |
| Estribillo | 8 | 1,17 | 8,3 | 12 | 23,8 % | 58 % | 30 % | 26 % |
| Puente | 9 | 1,09 | 8,1 | 12 | 21,9 % | 42 % | 19 % | **36 %** |
| Intro | 8 | 1,26 | 7,9 | 12 | 16,6 % | 69 % | 28 % | 26 % |
| Outro | 9 | 1,08 | 10,3 | 14 | 14,6 % | 56 % | **44 %** | 21 % |

**Comparaciones dentro de la misma canción:**

| Par | Canciones | La 2.ª sección es más aguda | Diferencia media de altura | Más notas por pulso | Más ámbito | Más acordes por compás |
|---|---|---|---|---|---|---|
| Estrofa → Estribillo | 2.842 | **66,4 %** | **+1,6 st** | 46,0 % | 46,8 % | 45,1 % |
| Estrofa → Pre-estribillo | 874 | 63,8 % | +1,4 st | 46,3 % | 45,8 % | 42,8 % |
| Estrofa → Puente | 608 | 65,0 % | +1,4 st | 43,6 % | 45,2 % | 42,1 % |
| Estribillo → Puente | 659 | 49,0 % | -0,1 st | 45,4 % | 48,3 % | 37,2 % |

**Lectura (lo que la medida dice y lo que no).**
- **Lo que sí aparece:** el estribillo es más agudo que la estrofa de su propia canción en el 66 % de los casos, unos 1,6 semitonos de media; el pre-estribillo y el puente también. La estrofa empieza casi siempre en la tónica (77 %); el estribillo menos (58 %). El pre-estribillo y el puente terminan en el acorde de quinta grado más que las demás secciones (35-36 % frente a 26-28 %): señal armónica de «esto conduce a algo».
- **Lo que no aparece:** el estribillo **no** tiene en general más notas por pulso, más rango ni más acordes que la estrofa (menos de la mitad de las parejas). La idea de que «el estribillo es más denso» no se sostiene en esta muestra; sí la de «más agudo». El rango mediano es de 12 semitonos en todas las secciones.
- **Cautela:** son secciones transcritas por usuarios, no el reparto de una canción completa; «altura» usa octavas relativas anotadas por quien transcribe.

---

## 5. Sigue pendiente
1. Acordes y melodía de salsa y reggaeton (solo hay un conjunto de pulsos para salsa y otro comercial de pago para reggaetón), de músicas africanas (solo conjuntos comerciales) y de pop árabe con letra.
2. Descodificación del contorno y ritmo del MPB (leer el repositorio de `ProjetoMPB`).
3. POP909 y Hooktheory: verificar con una muestra la exactitud de acordes y tonalidades.
4. Prueba ciega con compositores profesionales.
