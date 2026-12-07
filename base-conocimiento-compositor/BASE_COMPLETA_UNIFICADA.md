# BASE DE CONOCIMIENTO UNIFICADA PARA EL PROGRAMA COMPOSITOR

Este archivo concatena **íntegros y sin resumir** los 14 documentos de la carpeta `base-conocimiento-compositor/` (del `00` al `13`), en orden. Es la fuente de verdad completa del conocimiento recopilado. El archivo `PROMPT_MAESTRO_PARA_CLAUDE.md` contiene las instrucciones para construir el programa; este contiene todo el conocimiento. El código y los resultados numéricos de las medidas están en la carpeta `analisis_corpus/` (no se duplican aquí).

Etiquetas usadas en los documentos: **[F]** verificado en una fuente enlazada; **[M]** medido por código del repositorio; **[D]** propuesta de diseño; **[B]** bloqueado o no verificado; **[P]** por medir; **[?]** no encontrado; **[X]** descartado por no fiable.

## Contenido

1. `00_INDICE_Y_ESPECIFICACION.md` — Índice de la base de conocimiento y especificación del programa compositor
2. `01_base_de_conocimiento.md` — Base de conocimiento para un programa compositor de canciones y letras
3. `02_mapa_universal_del_compositor.md` — Mapa universal del conocimiento de un compositor experto
4. `03_poesia_retorica_y_escritura_de_letras.md` — Poesía, retórica y escritura de letras: lo que influye en crear una letra
5. `04_diccionarios_por_idioma.md` — Diccionarios y recursos léxicos por idioma
6. `05_paquetes_de_idioma_verso_y_cancion.md` — Paquetes de idioma: cómo funciona el verso y la canción en cada lengua
7. `06_mas_idiomas_y_cancion_popular.md` — Más idiomas y tradiciones, y la canción popular de cada uno
8. `07_oficio_del_compositor_como_se_crea_una_cancion.md` — El oficio: cómo crea una canción un compositor humano experto
9. `08_tecnicas_leidas_en_texto_completo.md` — Técnicas del oficio leídas en texto completo (segunda pasada)
10. `09_titulos_forma_armonia_pop_y_recursos.md` — Títulos, forma de canción, armonía pop, recursos melódicos y sonido (tercera pasada)
11. `10_voz_ritmo_letra_balada_y_datos.md` — Voz, pulso y compás, herramientas de Pattison, balada, estadísticas y análisis de corpus (cuarta pasada)
12. `11_datos_medidos_espanol_y_otras_fuentes.md` — Datos medidos: verso en español y otras fuentes abiertas
13. `12_letras_y_poesia_medidas_por_idioma_y_genero.md` — Letras y poesía medidas por idioma y por género (datos abiertos)
14. `13_datos_medidos_pop909_mpb_gtsinger.md` — 13. Datos medidos: pop (POP909 y Hooktheory), música popular brasileña (MPB Corpus), sílabas por nota en nueve idiomas (GTSinger) y melodía vocal árabe (AMICOR)

---


<!-- ======================= INICIO DE 00_INDICE_Y_ESPECIFICACION.md ======================= -->

# ▶ ARCHIVO 00_INDICE_Y_ESPECIFICACION.md

# Índice de la base de conocimiento y especificación del programa compositor

Documento de entrada. Reúne qué hay en cada archivo, qué valores medidos puede usar el programa como punto de partida, qué comprobaciones automáticas necesita y qué falta. Fecha: 2026-12-07.

Reglas de todo el repositorio: cada dato lleva su fuente o su método; lo medido por mí se marca **[M]** y su código está en `analisis_corpus/`; lo propuesto como diseño se marca **[D]**; lo no verificado se dice. No incluye temas legales ni comerciales.

---

## 1. Qué contiene cada documento

| Archivo | Contenido |
|---|---|
| `01_base_de_conocimiento.md` | Primera pasada: prosodia, forma, psicología de la música, español, géneros verificados. |
| `02_mapa_universal_del_compositor.md` | Los 12 dominios del oficio, afinaciones y modos no occidentales, percepción y emoción, texto sobre la música en varios idiomas. |
| `03_poesia_retorica_y_escritura_de_letras.md` | Función poética, formas poéticas del mundo (árabe, persa, chino, japonés, español, galés), metáfora, rima y cognición, narrativa, proceso creativo. |
| `04_diccionarios_por_idioma.md` | Recursos de diccionario, pronunciación, morfología y emoción por idioma. |
| `05_…` y `06_…` | Verso y canción en unas 45 lenguas y tradiciones, con tabla de cobertura. |
| `07_oficio_…`, `08_…`, `09_…` | Técnicas del oficio leídas en texto completo: letra, melodía, armonía, forma, arreglo, títulos, narrativa, retórica, recursos melódicos. |
| `10_voz_ritmo_letra_balada_y_datos.md` | Voz humana, pulso y compás, herramientas de Pattison, balada y **seis medidas sobre corpus** (melodías, armonía, prosodia del inglés, melodía-acordes, letras). |
| `11_datos_medidos_espanol_y_otras_fuentes.md` | Verso español (4.466 sonetos), armonía de cuatro colecciones de pop-rock y de partituras de estándares (Wikifonia). |
| `12_letras_y_poesia_medidas_por_idioma_y_genero.md` | Letras en español, árabe, mandarín y por género en inglés; metros persas; pantun; gacela; telugu; sílaba por nota en canciones infantiles coreanas e inglesas. |
| `13_datos_medidos_pop909_mpb_gtsinger.md` | Melodía, ritmo y acordes de POP909 (909 canciones) y Hooktheory (13.700 canciones, 1,15 millones de notas); armonía de 500 piezas brasileñas (MPB Corpus); notas por sílaba en chino, coreano, japonés e inglés y melodía por idioma (GTSinger); melodía vocal árabe (AMICOR); **sílabas por nota en 8 idiomas con MIDIs de karaoke de Lakh (español: 661 canciones)**; contraste estrofa-estribillo-puente en Hooktheory. |
| `analisis_corpus/` | Código y resultados de todas las medidas. |

---

## 2. Valores de partida medidos para el programa [M]

Todos son **a priori** que el programa debe poder **sustituir por perfiles medidos de su propio estilo, idioma y época**. Las fuentes son datos de 1950-2002 (rock y pop en inglés) salvo donde se indica.

### 2.1 Melodía
| Variable | Valor | Fuente |
|---|---|---|
| Intervalos (pop-rock): repetida / grado / tercera / 4ª-5ª / ≥8 st | 31,4 / 41,7 / 18,2 / 6,7 / 2,0 % | `10` §6.4 |
| Ámbito mediano de una canción | 17 semitonos (63 % cabe en una duodécima) | `10` §6.4 |
| Tras un salto ≥ 5 st: cambia de dirección | 56,6 % (66 % tras ≥ 8 st) | `10` §6.1, §6.4 |
| Frase mediana | 8 notas, 1,25 compases | `10` §6.4 |
| Final de frase en tónica / quinta / 3.ª mayor | 38,4 / 15,7 / 11,8 % | `10` §6.4 |
| Notas del acorde (total / tiempo 1 / final de frase) | 61,6 / 69,2 / 73,2 % | `10` §6.5 |
| Notas por sílaba | inglés 1,13 (8,4 % de sílabas melismáticas); canciones infantiles: **coreano 1,00**, inglés 1,03; GTSinger: inglés 1,02, coreano 1,09, japonés 1,10, chino 1,21; **MIDIs de karaoke (Lakh): inglés 1,14, español 1,13, portugués 1,08, francés 1,07, italiano 1,09, alemán 1,26** | `10` §6.6, `12` §5e, `13` §3 y §8 |
| Ritmo: inicios en tiempo / "y" / semicorchea | 42 / 36 / 22 % | `10` §6.4 |

### 2.2 Armonía
| Variable | Valor | Fuente |
|---|---|---|
| Acordes más frecuentes (I / IV / V / ♭VII / vi) | 25 / 21 / 16 / 7 / 6 % (200 canciones, 1950-1990) | `10` §6.2 |
| Movimiento de raíz en pop-rock: cuarta↑ / quinta↑ / segunda mayor↑ | ~28 / ~22 / ~16 % (estable en 4 colecciones); **en estándares de lead sheet: 43 / 18 / 10 %** | `10` §6.2, `11` §2-3 |
| Acordes distintos por canción | 5-6 (Billboard 6; Robbie Williams 8; RWC-Pop 11) | `11` §2 |
| Ritmo armónico | mediana de 1 compás por acorde; 37-40 % de un compás, 36 % de medio | `10` §6.2 |
| I–V–vi–IV en canciones | ~6 % (no es dominante); I–IV–I–IV, 24-32 % | `11` §2 |
| Acordes prestados (% de canciones): ♭VII / ♭VI / ♭III / iv | 42 / 31 / 28 / 24 % (Billboard) – 77 / 57 / 52 / 36 % (Robbie Williams) | `11` §2 |

### 2.3 Letra
| Variable | Valor | Fuente |
|---|---|---|
| Sílabas por línea (inglés, rock/pop) | mediana 7; 6-8 en el 51 % | `10` §6.6 |
| Estrofas de 4 líneas | 31 % | `10` §6.6 |
| Líneas repetidas por canción | 41 % (pop 47 %, electrónica 51 %, hip hop 20 %) | `10` §6.6, `12` §5 |
| Rima de final de línea entre líneas adyacentes | perfecta ~7-11 %, asonante ~9-15 %, palabra idéntica ~5-12 %, ninguna 67-79 % | `12` §5 |
| Esquemas de estrofa de 4 líneas | ABCD 23 %, ABCB 13,5 %, ABAB 11 %, AABB 6,5 % | `10` §6.6 |
| Pronombre "yo" / "tú" (% de palabras) | 8 / 4 % (pop 9 / 6) | `10` §6.6, `12` §5 |

### 2.4 Prosodia (inglés) [M]
| Posición | % de sílabas acentuadas |
|---|---|
| Tiempo 1 | 79 % |
| Tiempo 3 | 74 % |
| Tiempos 2 y 4 | 36-42 % |
| "y" tras tiempo 1 o 3 | 22-29 % |
Las sílabas acentuadas son más largas (46 % ≥ una negra frente al 24 %) y más agudas que las vecinas (19 % frente al 8 %). `10` §6.3.

### 2.5 Español y otros idiomas
- **Verso español culto:** 88 % endecasílabos; acento en 10.ª casi obligatorio; tres moldes de acento (heroico 30 %, sáfico 25 %, melódico 25 %); cuarteto ABBA ABBA 84 %; encabalgamiento 20 %. `11` §1.
- **Letras de canción en español (rap y urbano):** 44 líneas, 7 palabras por línea, 46 % de líneas repetidas; rima consonante adyacente 10,3 % (2,7 veces el azar) y asonante 15,4 %. `12` §1.
- **Árabe:** rima por terminación 3,6 veces el azar (5,9 veces en rap); el pop repite el 59 % de las líneas. `12` §2.
- **Persa clásico:** 5 metros base cubren el 93 %; 83 % con 8 pies. `12` §4.
- **Pantun:** 4 versos, abab 72 % (93-98 % en otros conjuntos), 10 sílabas de moda. `12` §5b.
- **Gacela:** 7-8 *beyts*, radif en el 97 %, matla con radif en las dos líneas 98,5 %. `12` §5c.

---

## 3. Arquitectura propuesta del programa [D]

1. **Brief:** género, subgénero, idioma, tema, emoción (valencia-activación y categoría), intensidad, público, referencias, tipo, duración, punto de vista, estructura. El programa **no escribe** hasta tener el brief completo.
2. **Plan interno** (no se muestra): conflicto, hook, imágenes, metáfora dominante, arco emocional, estabilidad por sección (Pattison), título convergente.
3. **Forma y arreglo:** secciones con función; mapa de energía; ritmo armónico por sección.
4. **Armonía:** progresión generada con un **modelo de transición medido** por estilo y época (a priori en §2.2), con un parámetro de riqueza (vocabulario, séptimas, acordes prestados).
5. **Melodía:** motivos, repetición, contraste ritmo/registro verso-estribillo; **a priori de §2.1**; ámbito dentro de la tesitura del cantante.
6. **Letra sobre la melodía:** texto con **comprobador de prosodia por idioma** (sílabas, acento, tiempo), rima por **tipo y estabilidad** y repetición controlada; **los conteos y la rima los hace código determinista, no el modelo de lenguaje**.
7. **Críticos independientes:** prosodia, rima, clichés, concreción (normas de concreción), consistencia de punto de vista y de metáfora, similitud con obras existentes, emoción.
8. **Revisión iterativa** con el procedimiento de reescritura de `07` §10, hasta superar umbrales; el humano elige.
9. **Evaluación:** prueba ciega con compositores profesionales. **Sin ella no se afirma nivel de experto.**

## 4. Comprobadores automáticos que el programa necesita [D]
- **Sílabas y acento por idioma** (paquete de idioma, `04` §5). Estado: inglés (diccionario CMU), español (reglas RAE; mi estimador de sílabas métricas solo acierta el 82 % frente a la escansión anotada, hace falta una herramienta de escansión validada como ADSO/Jumper), resto sin herramienta validada.
- **Prosodia:** señalar sílaba átona en tiempo 1/3 con nota larga, o acentuada en contratiempo con nota corta (umbrales de §2.4 a calibrar por idioma).
- **Rima:** tipo (perfecta, de familia, asonante, consonante, idéntica) y su relación con la estabilidad pretendida de la sección.
- **Armonía:** vocabulario, ritmo armónico y movimiento de raíz dentro de la distribución del perfil elegido.
- **Melodía:** distribución de intervalos, ámbito, compensación tras saltos, notas del acorde en tiempo fuerte.

## 5. Estado por idioma (resumen; detalle en `06` y `12`)
| Idioma | Reglas del verso | Datos medidos de canciones | Herramienta de sílabas/rima |
|---|---|---|---|
| Inglés | sí | **sí** (rock/pop 1950-1990; géneros) | **sí** |
| Español | sí | letras urbanas, versos cultos (sonetos) | parcial (rima sí; sílabas no validadas) |
| Árabe | sí | letras (rap, pop) | aproximada |
| Mandarín | sí | letras (rima mal medida); **GTSinger: 1,21 notas por carácter** | parcial |
| Persa, urdu | sí | metros (118.802 poemas) y gacelas | — |
| Malayo/indonesio | sí | pantun (3.152) | aproximada |
| Telugu, cingalés, hindi, turco | parcial | longitud de línea o nada | — |
| Coreano | solo reglas (fuentes) | canciones infantiles (CSD, 50): 1,00 nota por sílaba; **GTSinger: 1,09** y melodía | — |
| Japonés, portugués, francés, alemán, italiano, ruso, suajili y el resto | solo reglas (fuentes) | **sin datos abiertos de canciones** | — |

## 6. Lo que falta de verdad
1. **Salsa, reggaeton, músicas africanas y pop árabe con letra** con acordes y melodía abiertos (solo hay conjuntos comerciales de pago o de pulsos). Cubierto en parte y medido en `13`: pop (POP909, Hooktheory), música brasileña (MPB Corpus) e improvisación vocal árabe (AMICOR).
2. **Sílabas por nota en árabe, hindi, turco, ruso y suajili.** Medido en `13` §3 y §8: inglés, español, portugués, francés, italiano, alemán, holandés, indonesio, coreano, japonés y chino.
3. **Herramientas validadas** de sílabas y rima para casi todos los idiomas.
4. **Libros primarios** (Webb, Perricone, Davis, Blume) y artículos de BMI.
5. **Sonido y producción** como identidad de la canción.
6. **Prueba ciega con compositores profesionales.**

<!-- ======================= FIN DE 00_INDICE_Y_ESPECIFICACION.md ======================= -->

---


<!-- ======================= INICIO DE 01_base_de_conocimiento.md ======================= -->

# ▶ ARCHIVO 01_base_de_conocimiento.md

# Base de conocimiento para un programa compositor de canciones y letras

Documento de investigación. Fecha de elaboración: 2026-12-06.

## 0. Regla de honestidad de este documento

Cada afirmación lleva una etiqueta de certeza. Nada se rellena de memoria sin decirlo.

| Etiqueta | Significado |
|---|---|
| **[F]** | Fuente: la afirmación sale de una página consultada en esta investigación. Se enlaza la URL. Son resúmenes de búsqueda, no lectura de la obra completa, salvo que se indique. |
| **[M]** | Manual: conocimiento estándar de teoría musical y métrica. Es consenso de cualquier manual, pero **no se contrastó con un enlace en esta sesión**. Hay que citar un manual concreto antes de darlo por cerrado. |
| **[P]** | Por medir: dato numérico o estadístico que **no** se afirma aquí. El programa debe calcularlo desde datasets reales (sección 7), no hardcodearlo. |

Lo que NO está en este documento a propósito: BPM "típicos" por género, porcentajes de uso de progresiones, "fórmulas secretas de hits" sin fuente. Los BPM y las estadísticas se tratan como [P]. Los temas legales y comerciales quedan fuera de este documento.

Limitación declarada: las búsquedas devolvieron resúmenes, y varias fuentes son divulgativas (blogs, Wikipedia, tiendas). Donde la fuente es débil se dice.

---

## 1. Qué hace un compositor profesional (marco)

Un compositor de canciones controla cinco sistemas a la vez: **armonía, melodía, ritmo, letra y forma**, y los hace coincidir en una intención emocional. El eje que une letra y música es la **prosodia**.

### 1.1 Prosodia (letra + música deben decir lo mismo)
- Pat Pattison (Berklee) basa su método en la prosodia: cómo encajan palabras y música. Su enfoque parte de preguntar si la idea de una sección es **estable o inestable**, y usa esa respuesta para elegir rima, longitud de línea y melodía. [F] [Berklee Online](https://online.berklee.edu/takenote/?p=18154) · [Coursera: Songwriting, Writing the Lyrics](https://www.coursera.org/learn/songwriting-lyrics)
- Según ese material: rimas perfectas y de familia apoyan significado estable; rimas más remotas (asonancia, etc.) apoyan significado inestable. Longitudes de línea iguales o desiguales, número de líneas, sílabas acentuadas y melodía también comunican estabilidad. [F] mismas fuentes.
- Consecuencia de diseño: el programa debe **codificar la estabilidad de cada sección** y exigir que rima, métrica y melodía la respalden.

### 1.2 Forma y función de las secciones
- Forma verso-estribillo con puente y pre-estribillo como tejido conectivo: el pre-estribillo prepara el estribillo (a menudo contrasta melódicamente con el verso, p. ej. verso agudo, pre-estribillo grave para que el estribillo aterrice con más fuerza); el puente aporta contraste y suele ir tras el segundo estribillo. [F] [Berklee Online, Writing Hit Songs](https://online.berklee.edu/courses/songwriting-writing-hit-songs) · [Ableton, Common Forms](https://makingmusic.ableton.com/common-forms-1-elements-of-song-form) · [MasterClass](https://www.masterclass.com/articles/songwriting-101-learn-common-song-structures)
- Formas comunes citadas: verso/estribillo con puente (ABABCB), verso/pre-estribillo/estribillo, y AABA de 32 compases (dominante en la canción estadounidense de la primera mitad del siglo XX). [F] mismas fuentes.
- Las fuentes **discrepan** en si el pre-estribillo es obligatorio: no lo es, y un verso largo se confunde a veces con uno. [F] Para el programa: es opcional, no un requisito.
- Open Music Theory (Univ. de Nebraska) tiene un capítulo de música popular utilizable como referencia académica abierta: [pressbooks.nebraska.edu/openmusictheory](https://pressbooks.nebraska.edu/openmusictheory/?p=529). [F]

### 1.3 Duración e introducción (evidencia empírica)
- Estudio de Hubert Léveillé Gauvin (*Musicae Scientiae*) sobre top 10 de 1986-2015: las introducciones pasaron de más de 20 s a unos 5 s de media. [F] [Ohio State News](https://news.osu.edu/has-music-streaming-killed-the-instrumental-intro/)
- Billboard recoge que las canciones del Hot 100 han acortado unos 40 s desde 2000 (cálculo de Michael Tauberg, 2018). [F] [Billboard](https://www.billboard.com/?p=8514407)
- Informe Hit Songs Deconstructed 2025: canciones con 10+ semanas en el Hot 100 duraron de media 3:17, 12 s menos que las de 9 o menos semanas. [F] [HSD 2025 Staying Power](https://www.hitsongsdeconstructed.com/wp-content/uploads/2026/03/2025-Staying-Power-Highlights-from-the-Report.pdf)
- Advertencia: son correlaciones sobre listas de éxitos, no leyes. No usar como regla dura, solo como prior ajustable por género y año.

---

## 2. Armonía y melodía

### 2.1 Notación de trabajo
- **Sistema numérico de Nashville**: cada grado de la escala es un número, el número solo es acorde mayor, el guion marca menor (en Do, 2– = Re menor). Permite escribir una progresión independiente de la tonalidad. Surgió en el trabajo de sesión de Nashville y es notación práctica de interpretación, no de análisis armónico. [F] [Sweetwater](https://www.sweetwater.com/insync/the-nashville-number-system-demystified/) · [Wikipedia](https://en.wikipedia.org/wiki/Nashville_Number_System) · [Premier Guitar](https://www.premierguitar.com/lessons/chords/nashville-number-system)
- Consecuencia: representar progresiones internamente en **grados (números romanos o Nashville)** y transponer al final.

### 2.2 Datos reales de progresiones
- Hooktheory mantiene una base de unos 40.000 análisis de canciones y una herramienta (Trends) con probabilidades de transición entre acordes calculadas con cadenas de Markov. Ejemplo oficial: tras I, el acorde V aparece el 31 % de las veces. [F] [Hooktheory, Trends tool](https://www.hooktheory.com/blog/trends-tool/)
- Un informe universitario sobre más de 10.000 canciones de Hooktheory halló como 4-gramas más frecuentes C-G-Am-F y C-F-G-C. [F] [Informe PDF](https://salu133445.github.io/pdf/chord_progression_analysis_report.pdf)
- Sesgo a declarar: Hooktheory es una base de transcripción voluntaria, no una muestra aleatoria de la música mundial.
- Teoría base de armonía tonal (funciones tónica/subdominante/dominante, cadencias, intercambio modal, dominantes secundarias, voice leading): **[M]**. Citar un manual concreto antes de fijar reglas; el programa puede aprender las transiciones reales de los datos en lugar de depender de reglas escritas a mano.

### 2.3 Melodía y "pegadizo" (evidencia)
- Estudio de Jakubowski y colegas: con unas 3.000 personas y 83 rasgos melódicos, las canciones más reportadas como "gusano de oído" se distinguen de otras igual de populares por rasgos **de contorno melódico y tempo**, además de factores extramusicales como la popularidad. [F] [PMC7704448](https://pmc.ncbi.nlm.nih.gov/articles/PMC7704448) · [Durham](https://dro.dur.ac.uk/20274)
- Resumen de la APA: contorno común con primera frase ascendente y segunda descendente (tipo "Twinkle, Twinkle"), con estructura interválica algo inusual. [F] [APA](https://www.apa.org/news/press/releases/2016/11/earworms)
- **Hallazgos no concordantes**: otra revisión reporta intervalos más pequeños y notas más largas, lo que contradice el énfasis en "intervalos inusuales". Tempo rápido y presencia de letra se asocian con gusanos de oído. Toda la evidencia es correlacional y de autoinforme retrospectivo. [F] [Liptak y Omigie 2022](https://eprints-gro.gold.ac.uk/30547/10/Liptak%20et%20al.%20%282022%29.pdf)
- Consecuencia: **no existe una receta probada del hook**. El programa debe tratar el "pegadizo" como hipótesis a puntuar, no como regla.

### 2.4 "Matemática melódica" de Max Martin (qué está y qué no está probado)
- Descrita cualitativamente: melodías simples; sílabas de la letra ajustadas a las notas; simetría de sílabas entre líneas (Bonnie McKee: "es muy matemático", cada línea tiene un número de sílabas y la siguiente debe igualarlo). [F] [The Ringer](https://www.theringer.com/2020/12/17/music/60-songs-backstreet-boys-i-want-it-that-way-history) · [Music Business Worldwide](https://musicbusinessworldwide.com/how-max-martins-songwriting-techniques-are-used-to-write-hit-after-hit-after-hit) · [American Songwriter](https://americansongwriter.com/all-those-pop-songs-you-love-thats-not-magic-thats-melodic-math-and-this-is-how-it-works)
- El teórico Asaf Peres dice que el término es una etiqueta algo engañosa: tiene más de psicología humana que de matemática. [F] mismas fuentes.
- **No se halló** una cifra verificable de "sílabas por nota". No inventarla. Existe una tesis (UDLA, 2018, en español) con transcripciones de ocho números uno de Martin: [PDF](https://dspace.udla.edu.ec/bitstream/33000/8558/1/UDLA-EC-TLMU-2018-12.pdf). [F] (contenido no leído en detalle)

### 2.5 Teoría de intervalos, escalas, modos, ritmo y compás
Estándar de manual **[M]**: intervalos, escalas y modos, tríadas y séptimas, subdivisión rítmica, síncopa. Pendiente: citar manual y poblar tablas desde datos.

---

## 3. Psicología y emoción

- **Expectativa**: Huron, *Sweet Anticipation* (MIT Press, 2006), propone la teoría ITPRA (Imaginación, Tensión, Predicción, Reacción, Valoración) para explicar por qué cumplir o violar expectativas produce placer y emoción. Construye sobre Leonard Meyer. [F] [MIT Press](https://mitpressbookstore.mit.edu/book/9780262582780) (resúmenes secundarios; las etapas no se verificaron en el texto del libro).
- **Repetición**: Margulis, *On Repeat* (Oxford, 2013), sostiene que la repetición genera una "sensación de presente expandido" y de escuchar *con* la música, no solo escucharla. El lenguaje evita la repetición; la música la explota. Premios: Wallace Berry (SMT) y Deems Taylor/Virgil Thomson (ASCAP). [F] [Zbikowski, reseña](https://zbikowski.uchicago.edu/pdfs/Zbikowski_Review_of_Margulis_2017.pdf) · [OUP](https://academic.oup.com/book/9924/chapter/157250514)
- **Escalofríos y recompensa**: Blood y Zatorre (PNAS 2001, PET) hallaron que la música que da escalofríos activa regiones de recompensa y emoción (estriado ventral, mesencéfalo, amígdala, corteza orbitofrontal, prefrontal ventromedial). Salimpoor et al. (2011) vincularon el placer intenso con liberación de dopamina en el estriado. [F] [PubMed 11573015](https://pubmed.ncbi.nlm.nih.gov/11573015/) · [PMC58814](https://pmc.ncbi.nlm.nih.gov/articles/PMC58814)
- **Modelo de emoción**: el modelo circumplejo de Russell (valencia × activación) domina la investigación de reconocimiento de emoción musical. El audio predice bien la activación y peor la valencia; las letras ayudan más con la valencia. Alternativas: Thayer (energía/tensión) y Hevner (categorías). [F] [Survey arXiv 2406.08809](https://arxiv.org/html/2406.08809v2)
- Consecuencia: representar la emoción objetivo como **(valencia, activación) + etiqueta** y medirla tanto en música como en letra por separado.
- Aplicar estos hallazgos a diseño es una **inferencia**: son resultados de laboratorio sobre oyentes, no recetas de composición.

---

## 4. Letra: oficio

### 4.1 Libros de referencia (existen; contenido a leer antes de codificar reglas)
- Pat Pattison: *Writing Better Lyrics*, *The Essential Guide to Lyric Form and Structure*, *The Essential Guide to Rhyming*. [F] [Berklee](https://online.berklee.edu/takenote/author/pat-pattison/)
- Jimmy Webb: *Tunesmith: Inside the Art of Songwriting* (Hyperion 1998). Capítulos de letra, forma, progresión y melodía. [F] [Hachette](https://www.hachettebookgroup.com/titles/jimmy-webb/tunesmith/9781401305680/)
- Pendiente de verificar existencia y contenido: Jack Perricone, *Melody in Songwriting* (Berklee Press). La búsqueda no devolvió nada; **no se afirma nada sobre su contenido**.

### 4.2 Principios de oficio que el programa debe operacionalizar
Estos son principios de oficio de la tradición (escena concreta, detalle específico, evitar cliché, "mostrar y no explicar"). **[M]**: son consenso de práctica, no hallazgos empíricos. Cada uno debe convertirse en un chequeo medible (sección 7).

---

## 5. Español: métrica, acento y rima (crítico para letras en español)

### 5.1 Acento
- La RAE clasifica palabras por sílaba tónica: agudas, llanas (graves), esdrújulas, sobresdrújulas. Reglas de tilde: agudas con tilde si acaban en vocal, -n o -s; llanas con tilde si acaban en consonante distinta de -n/-s; esdrújulas siempre. [F] [RAE, Libro de estilo](https://www.rae.es/libro-estilo-lengua-espa%C3%B1ola/acentuaci%C3%B3n) · [DPD](https://www.rae.es/dpd/acento)
- Consecuencia: el programa necesita un **detector de sílaba tónica** fiable. Muchas palabras monosílabas son átonas en la frase; esto es **[M]** y requiere verificación contra un corpus.

### 5.2 Métrica
- Sinalefa une vocales contiguas entre palabras en una sílaba métrica; hiato las separa; diéresis divide un diptongo dentro de una palabra; sinéresis lo contrario. El conteo termina en la última sílaba tónica del verso y se añade una sílaba. Conviene contar el verso como si fuera una sola palabra. [F] [UNC Charlotte](https://pages.charlotte.edu/rgleaves/wp-content/uploads/sites/664/2014/06/Versification.pdf) · [Rhythmica (UNED)](https://revistas.uned.es/index.php/rhythmica/article/download/29141/22454/68507)
- **Cuidado**: la métrica poética y la **métrica cantada** no son idénticas. En una canción, el compositor puede romper sinalefas o alargar sílabas por melodía. El programa debe contar sílabas contra las **notas reales**, no solo contra la métrica poética.

### 5.3 Rima
- Consonante: coinciden todos los sonidos desde la última vocal acentuada; asonante: solo las vocales desde ahí. [F] [UNC Charlotte](https://pages.charlotte.edu/rgleaves/wp-content/uploads/sites/664/2014/06/Versification.pdf) y [Quia](https://www.quia.com/files/quia/users/sragonzalez_wright/AP_SPA_LIT/Spanish_versification_-_Practica.pdf) (la búsqueda sobre RAE no devolvió fuente RAE para rima, así que esa parte descansa en material universitario).
- Este es el punto donde un LLM falla más: **no fiarse de su intuición de sílabas ni de rima**. Usar código determinista (sección 7).

---

## 6. Géneros (solo lo verificado; el resto, a medir)

Principio: en vez de tablas de "características por género" escritas a mano, el programa debe **derivarlas de datos por género** ([P]). Lo que sigue es lo que sí se contrastó.

| Género | Dato verificado | Fuente |
|---|---|---|
| **Dembow / reggaetón** | El nombre viene de "Dem Bow" (Shabba Ranks, 1990), pero el riddim lo produjeron antes Steely & Clevie (Gregory Peck, "Poco Man Jam", 1989). Patrón 3+3+2 (tresillo) con síncopa. Fuentes dan rangos de tempo muy amplios, sin cifra canónica ([P]). | [Berklee](https://www.berklee.edu/berklee-now/news/what-is-dembow-tracing-the-roots-of-a-global-phenomenon) · [Red Bull Music Academy](https://daily.redbullmusicacademy.com/2013/07/dembow-a-loop-history) · [Wikipedia](https://en.wikipedia.org/wiki/Dembow_beat) |
| **Salsa / son** | La clave son es un patrón de cinco golpes en dos compases (lado de 3 y lado de 2), con orientaciones 3-2 y 2-3. La salsa usa casi exclusivamente clave son de pulso binario. Hay desacuerdo entre fuentes no académicas sobre qué orientación pertenece a cada estilo. | [Wikipedia, Clave](https://wikipedia.com/wiki/Son_clave) · [Wikipedia, Salsa](https://en.wikipedia.org/wiki/Salsa_(musical_structure)) · [Berklee PULSE](https://pulse.berklee.edu:443/content/public/pub_unit_assets/lessons/lesson5_banded/The%20Clave_lesson.pdf) |
| **Bachata** | Nació en el siglo XX en República Dominicana (bolero, son cubano, chachachá, merengue). Compás 4/4. Conjunto típico: requinto, segunda, bajo, bongó, güira. Patrones por sección (derecho en estrofas, majao en estribillos, mambo en puentes). Inscrita por la UNESCO en 2019. | [UNESCO](https://ich.unesco.org/es/RL/la-bachata-dominicana-01514) · [MasterClass](https://www.masterclass.com/articles/bachata-music-guide) · [Rocksmith/Ubisoft](https://www.ubisoft.com/es-es/game/rocksmith/plus/news-updates/4JGuRsatSHe2lZ4XuGxuUF/anlisis-de-la-bachata-parte-1-descripcin-general) |
| **Norteño / banda / sierreño / corrido tumbado** | Norteño: acordeón diatónico + bajo sexto (consolidado hacia 1930), con tarola y bajo. Banda: originada en Sinaloa; metales, tambora, tarola. Sierreño: requinto, guitarra acústica, bajo, derivado del norteño. Corrido: balada narrativa. Corrido tumbado: dato de una sola fuente comercial (blog), sin respaldo académico. | [USC Scalar, Music in Global America](https://scalar.usc.edu/works/music-in-global-america/musica-nortena--tejano-music.106) · [Soundtrap](https://blog.soundtrap.com/what-is-corridos-tumbados) (débil) |

**Géneros sin investigar aún** (pendiente real, no relleno): pop, rock, indie, folk, country, rap, trap, drill, R&B, soul, funk, merengue, electrónica/house/techno, metal, punk, flamenco, cumbia, vallenato, tango, bossa nova, K-pop, afrobeats. Para cada uno hay que consultar fuentes específicas antes de escribir su ficha.

---

## 7. Cómo debe ser el programa (diseño a partir de lo anterior)

Esto es una propuesta de ingeniería, no un hecho de investigación.

### 7.1 Principio central
Un LLM solo **no** compone a nivel experto: falla en conteo de sílabas, acento y rima en español (§5), y tiende a la media estadística, es decir, al cliché. La arquitectura debe combinar:
1. **LLM** para ideación, imagen, narrativa y reescritura.
2. **Código determinista** para sílabas, acento, rima, métrica contra notas, similitud y cumplimiento de forma.
3. **Datos reales** para progresiones, contornos y estadísticas de género.
4. **Bucle de crítica y revisión** con rúbrica.
5. **Humano en el bucle** para juzgar calidad artística.

### 7.2 Flujo
1. **Entrevista (brief)**: género, subgénero, idioma, tema, emoción, intensidad 1-10, público, referencias, tipo, duración, perspectiva, estructura. Es el flujo que pide el usuario: no escribir sin completarlo.
2. **Plan interno**: conflicto, objetivo emocional, hook principal y secundario, imágenes, metáfora dominante, arco emocional, estabilidad por sección (§1.1).
3. **Forma**: secciones con función (§1.2), duración objetivo.
4. **Armonía y melodía** (simbólico, MIDI/MusicXML), guiadas por transiciones reales de datos (§2.2) y contornos (§2.3).
5. **Letra contra la melodía**: asignar sílabas a notas con el detector de acento; acentos fuertes sobre tiempos fuertes.
6. **Críticos**: prosodia, rima, clichés, imágenes concretas, coherencia emocional, similitud con obras existentes.
7. **Revisión iterativa** hasta cumplir umbrales; salida solo del resultado final, como pide el usuario.

### 7.3 Chequeos medibles (convertir el oficio en pruebas)
- Cada línea: conteo de sílabas cantadas = notas asignadas; acento tónico sobre pulso fuerte.
- Rima: tipo (consonante/asonante) coherente con la estabilidad pretendida.
- Lista de frases-cliché por idioma (se construye con corpus, no de memoria).
- Concreción: proporción de sustantivos concretos y detalles sensoriales vs. abstractos.
- Hook: aparece en título y estribillo; repetición controlada.
- Emoción: valencia/activación objetivo vs. medida, por separado en música y letra (§3).
- Similitud: comparación contra corpus con umbral; nunca copiar melodía ni versos.

### 7.4 Herramientas y datasets (existencia verificada)
- **POP909**: 909 canciones pop, melodía vocal, instrumento principal y acompañamiento de piano en MIDI alineados con el audio; anotaciones de tempo, pulso, tonalidad y acordes. [F] [GitHub](https://www.github.com/music-x-lab/POP909-Dataset) · [arXiv 2008.07142](https://arxiv.org/abs/2008.07142)
- **Lakh MIDI**: cerca de 176.000 MIDIs (las cifras varían por fuente), **sin metadatos**. [F] [Anticipatory Music Transformer](https://arxiv.org/pdf/2306.08620)
- **Hooktheory** (TheoryTab/Trends): ver §2.2. Revisar sus términos de uso antes de entrenar o raspar datos. **[no verificado]**
- music21 (toolkit de musicología computacional): la búsqueda no devolvió fuente. **No verificado en esta sesión.**

---

## 8. Lagunas pendientes (qué falta para que el documento sea completo y contrastado)

1. **Teoría base** [M]: cerrar con un manual concreto citado (armonía tonal, escalas/modos, ritmo).
2. **Fichas por género**: investigar cada género de la lista del §6 con fuentes específicas y estadísticas desde datasets, sin cifras de memoria.
3. **Estadísticas de forma y tempo por género y año**: calcularlas desde datos reales ([P]).
4. **Letra en español**: corpus de letras para listar clichés y medir concreción; verificar reglas de sílaba tónica y monosílabos átonos.
5. **Lectura primaria**: leer los libros citados (Pattison, Webb, Huron, Margulis) en lugar de resúmenes. Los hallazgos de este documento son de segunda mano.
8. **Evaluación humana**: diseñar una prueba ciega con compositores profesionales para medir "calidad de experto". Sin esa prueba, la afirmación "nivel de compositor humano" no se puede demostrar.

---

## 9. Bibliografía y enlaces consultados

Todos consultados vía búsqueda web; el contenido citado son resúmenes de la búsqueda, no lectura completa, salvo indicación.

- Berklee Online / Pat Pattison: https://online.berklee.edu/takenote/?p=18154 · https://www.coursera.org/learn/songwriting-lyrics · https://online.berklee.edu/takenote/author/pat-pattison/
- Berklee Online, Writing Hit Songs: https://online.berklee.edu/courses/songwriting-writing-hit-songs
- Ableton, Common Forms: https://makingmusic.ableton.com/common-forms-1-elements-of-song-form
- Open Music Theory, música popular: https://pressbooks.nebraska.edu/openmusictheory/?p=529
- Huron, *Sweet Anticipation*: https://mitpressbookstore.mit.edu/book/9780262582780
- Margulis, *On Repeat*: https://academic.oup.com/book/9924/chapter/157250514 · https://zbikowski.uchicago.edu/pdfs/Zbikowski_Review_of_Margulis_2017.pdf
- Blood y Zatorre 2001: https://pubmed.ncbi.nlm.nih.gov/11573015/
- Earworms: https://pmc.ncbi.nlm.nih.gov/articles/PMC7704448 · https://www.apa.org/news/press/releases/2016/11/earworms · https://eprints-gro.gold.ac.uk/30547/10/Liptak%20et%20al.%20%282022%29.pdf
- Emoción musical (Russell): https://arxiv.org/html/2406.08809v2
- Nashville: https://www.sweetwater.com/insync/the-nashville-number-system-demystified/ · https://en.wikipedia.org/wiki/Nashville_Number_System
- Hooktheory: https://www.hooktheory.com/blog/trends-tool/ · https://salu133445.github.io/pdf/chord_progression_analysis_report.pdf
- Max Martin: https://www.theringer.com/2020/12/17/music/60-songs-backstreet-boys-i-want-it-that-way-history · https://musicbusinessworldwide.com/how-max-martins-songwriting-techniques-are-used-to-write-hit-after-hit-after-hit · https://americansongwriter.com/all-those-pop-songs-you-love-thats-not-magic-thats-melodic-math-and-this-is-how-it-works
- Duración e intros: https://news.osu.edu/has-music-streaming-killed-the-instrumental-intro/ · https://www.billboard.com/?p=8514407 · https://www.hitsongsdeconstructed.com/wp-content/uploads/2026/03/2025-Staying-Power-Highlights-from-the-Report.pdf
- Métrica y acento (español): https://pages.charlotte.edu/rgleaves/wp-content/uploads/sites/664/2014/06/Versification.pdf · https://revistas.uned.es/index.php/rhythmica/article/download/29141/22454/68507 · https://www.rae.es/libro-estilo-lengua-espa%C3%B1ola/acentuaci%C3%B3n
- Géneros: https://www.berklee.edu/berklee-now/news/what-is-dembow-tracing-the-roots-of-a-global-phenomenon · https://daily.redbullmusicacademy.com/2013/07/dembow-a-loop-history · https://en.wikipedia.org/wiki/Salsa_(musical_structure) · https://ich.unesco.org/es/RL/la-bachata-dominicana-01514 · https://scalar.usc.edu/works/music-in-global-america/musica-nortena--tejano-music.106
- Datasets: https://www.github.com/music-x-lab/POP909-Dataset · https://arxiv.org/abs/2008.07142 · https://arxiv.org/pdf/2306.08620

<!-- ======================= FIN DE 01_base_de_conocimiento.md ======================= -->

---


<!-- ======================= INICIO DE 02_mapa_universal_del_compositor.md ======================= -->

# ▶ ARCHIVO 02_mapa_universal_del_compositor.md

# Mapa universal del conocimiento de un compositor experto

Alcance: **todo lo que hace falta saber para crear canciones y letras**, en cualquier idioma y tradición musical. No es una guía por géneros. No incluye temas legales, comerciales ni de distribución.

Fecha: 2026-12-06. Complementa a `01_base_de_conocimiento.md`.

## 0. Reglas del documento

| Etiqueta | Significado |
|---|---|
| **[F]** | Verificado en una página consultada (enlazada). Son resúmenes de búsqueda, no lectura completa de la obra. |
| **[M]** | Conocimiento estándar de manual, no contrastado con enlace en esta sesión. Citar un manual antes de codificarlo como regla. |
| **[R]** | Referencia canónica que hay que leer (existe, pero su contenido no se verificó aquí). |
| **[P]** | Por medir con datos. No se afirma ninguna cifra. |

Cuando dos fuentes se contradicen, se dice. No se rellena ningún hueco con cifras de memoria.

---

## 1. Mapa de dominios

Un compositor de nivel mundial domina doce áreas, y lo importante es cómo se conectan:

| # | Dominio | Pregunta que responde |
|---|---|---|
| A | Percepción y cognición | ¿Qué hace el cerebro del oyente con lo que escribo? |
| B | Altura y afinación | ¿Con qué notas y sistemas de afinación trabajo? |
| C | Armonía, contrapunto, voice leading | ¿Cómo se mueven y se combinan las voces? |
| D | Melodía | ¿Qué línea canta la voz y por qué se recuerda? |
| E | Ritmo, compás, groove | ¿Cómo se organiza el tiempo? |
| F | Forma y dramaturgia | ¿Cómo se ordena la canción en el tiempo? |
| G | Arreglo y textura | ¿Qué instrumento hace qué, y cuándo? |
| H | La voz humana | ¿Qué puede cantar un cuerpo real? |
| I | Lengua y letra | ¿Cómo suena y significa cada idioma al cantarse? |
| J | Emoción y arco | ¿Qué siente el oyente y cuándo? |
| K | Proceso creativo | ¿Cómo trabajan los profesionales? |
| L | Ingeniería de la composición | ¿Cómo se representa, genera y evalúa todo esto en código? |

---

## A. Percepción y cognición musical

**Qué hay que dominar:** cómo se forman expectativas, cómo la repetición crea familiaridad, qué produce placer y emoción, qué es universal y qué es cultural.

**Evidencia contrastada**
- **Expectativa.** Huron (*Sweet Anticipation*, MIT Press 2006) propone ITPRA (Imaginación, Tensión, Predicción, Reacción, Valoración) sobre la base de Leonard Meyer. [F] [MIT Press](https://mitpressbookstore.mit.edu/book/9780262582780) (las etapas vienen de resúmenes secundarios).
- **Repetición.** Margulis (*On Repeat*, Oxford 2013): la repetición produce un "presente expandido" y hace que el oyente escuche *con* la música. [F] [OUP](https://academic.oup.com/book/9924/chapter/157250514) · [Zbikowski](https://zbikowski.uchicago.edu/pdfs/Zbikowski_Review_of_Margulis_2017.pdf)
- **Modelos probabilísticos.** Temperley (*Music and Probability*, MIT Press 2007) aplica modelos bayesianos a la percepción de tonalidad y compás y tiene un modelo de melodía con perfiles de rango, proximidad y tonalidad. Su modelo de tonalidad coincidió con la anotada en 87,7 % y 83,3 % de los casos en dos conjuntos de prueba. [F] [ISMIR 2006](https://archives.ismir.net/ismir2006/paper/000030.pdf) · [Powell's](https://www.powells.com/book/music-and-probability-9780262515191)
- **Expectativa melódica.** Narmour (modelo Implicación-Realización, 1990 y 1992) y la simplificación de Schellenberg (*Music Perception* 14(3), 1997). [F] [Wikipedia I-R](https://en.wikipedia.org/wiki/Implication-Realization). El principio de "gap-fill" no se pudo verificar en esta búsqueda.
- **Gramática de la música.** Lerdahl y Jackendoff, *A Generative Theory of Tonal Music* (1983) y *Tonal Pitch Space* (2001), que calcula distancias y tensión tonal. [F] [OUP](https://academic.oup.com/book/32497)
- **Recompensa.** Blood y Zatorre (PNAS 2001) y Salimpoor et al. (2011): placer intenso y dopamina en el estriado. [F] [PubMed](https://pubmed.ncbi.nlm.nih.gov/11573015/)
- **Universales.** Savage et al. (PNAS 2015) documentan rasgos casi universales con métodos filogenéticos sobre un gran conjunto de grabaciones. Mehr et al. (*Science*, 2019, "Natural History of Song") usaron un corpus etnográfico de casi 5.000 descripciones de canciones en 60 sociedades. Crítica citada: ninguno de los 19 autores era etnomusicólogo. [F] [Harvard Gazette](https://news.harvard.edu/gazette/story/2019/11/new-harvard-study...) · [PMC4517276](https://pmc.ncbi.nlm.nih.gov/articles/PMC4517276)
- **Emociones.** Cowen et al. (PNAS 2020): al menos 13 dimensiones de experiencia en oyentes de EE. UU. y China (diversión, alegría, erotismo, belleza, relajación, tristeza, ensoñación, triunfo, ansiedad, miedo, molestia, desafío, euforia). Los sentimientos específicos se conservaron entre culturas mejor que valencia y activación. La valencia fue lo más dependiente de cultura. [F] [PMC6995018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6995018)
- **Claves acústicas.** Juslin y Laukka: tempo, modo y dinámica están entre las claves más fuertes; las claves son probabilísticas y se combinan, no actúan solas. Felicidad suele ir con tempo rápido y modo mayor, tristeza con lo contrario. [F] [PMC3726864](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3726864/)
- **Gusanos de oído.** Contorno melódico y tempo predicen qué canciones se quedan en la cabeza, junto con la popularidad. Evidencia correlacional y retrospectiva; hay contradicciones entre estudios (intervalos inusuales frente a intervalos pequeños). [F] [PMC7704448](https://pmc.ncbi.nlm.nih.gov/articles/PMC7704448) · [Liptak y Omigie](https://eprints-gro.gold.ac.uk/30547/10/Liptak%20et%20al.%20%282022%29.pdf)
- **Éxito impredecible.** En el experimento MusicLab (Salganik, Dodds y Watts, *Science* 2006, 14.341 participantes) el éxito dependió solo en parte de la calidad: las mejores canciones rara vez fracasaban y las peores rara vez triunfaban, pero cualquier otro resultado era posible. Discutido después por Berbeglia et al. [F] [Princeton](https://collaborate.princeton.edu/en/publications/experimental-study-of-inequality-and-unpredictability-in-an-artif/)
  - Consecuencia: el programa debe optimizar **calidad artística y coherencia**, no prometer éxito.

**Cómo operacionalizarlo:** un modelo de **sorpresa/expectativa** por nota y por acorde (entropía y probabilidad condicional aprendidas de corpus), con objetivo de tensión por sección.

---

## B. Altura y afinación (más allá del piano occidental)

**Qué hay que dominar:** que "las notas" dependen de un sistema de afinación y de una tradición.

- **Afinaciones.** Pitagórica (quintas puras, terceras anchas), entonación justa (razones enteras), temperamento igual (la raíz doceava de 2), mesotónica y temperamentos buenos. La coma pitagórica es 3¹²/2¹⁹ ≈ 1,01364, unos 23,46 cents. [F] [Britannica](https://www.britannica.com/art/tuning-and-temperament/Classic-tuning-systems) · [Baez, tuning](https://math.ucr.edu/home/baez/tuning_book/) · [Stanford](https://theory.stanford.edu/~blynn/sound/tuning.html)
- **Maqam árabe.** Sistema microtonal; cada maqam se construye con unidades llamadas *ajnas* (jins); se teoriza con 24 cuartos de tono pero en la práctica la entonación varía por escala y no es exactamente 50 cents. Se transmite sobre todo por vía oral. Hay discusión académica sobre si la visión por tetracordos es completa. [F] [UAlberta](https://www.artsrn.ualberta.ca/ccewiki/index.php/Introducing_maqamat) · [Wikipedia](https://en.wikipedia.org/wiki/Arabic_maqam) · [UCI, Maqam analysis](https://music.arts.uci.edu/abauer/6.2/readings/Maqam_analysis.pdf)
- **Raga/tala/rasa (India).** Raga: marco melódico entre escala y melodía, ligado a un estado emocional (rasa); tala: ciclos rítmicos con *khali* (vacío); rasa viene del *Natyashastra* de Bharata; dos tradiciones, hindustani y carnática. [F] [Britannica](https://www.britannica.com/art/raga) · [Wikipedia](https://www.Wikipedia.com/wiki/Raga)
- **Consecuencia de diseño:** la representación de alturas no puede ser solo MIDI de 12 notas. Debe admitir **desviación en cents** y modos con conducta específica (notas de reposo, ornamentos).
- **Pendiente:** pentatónicas y escalas de gamelán (slendro/pelog), makam turco, modos de Europa del Este, flamenco (modo frigio con tercera mayor), escalas africanas, afinación de la voz sin acompañamiento. **No investigado todavía.**

---

## C. Armonía, contrapunto y conducción de voces

- **Contrapunto de especies de Fux** (*Gradus ad Parnassum*): cinco especies para dos voces, que enseñan conducción de voces y tratamiento de la disonancia. [F] [Open Music Theory](https://viva.pressbooks.pub/openmusictheory/chapter/species-counterpoint/)
- **Armonía del rock/pop por datos.** De Clercq y Temperley (*Popular Music* 30(1), 2011) analizaron 100 canciones (20 por década, 1950-1990, del Rolling Stone 500), con concordancia entre analistas del 97 % en tonalidad y 94 % en raíz del acorde. Concluyen que no hay un lenguaje armónico monolítico del rock. [F] [PDF](https://rockcorpus.midside.com/2011_paper/declercq_temperley_2011.pdf) · [Cambridge Core](https://core-prod.cambridgecore.org/core/journals/popular-music/article/corpus-analysis-of-rock-harmony/C5210A8EC985DDF170B53124F4464DA4)
- **Transiciones medidas.** Hooktheory (≈40.000 análisis): tras I, V aparece el 31 %. Progresiones más frecuentes en un informe sobre >10.000 canciones: C-G-Am-F y C-F-G-C. Sesgo declarado: transcripción voluntaria. [F] [Hooktheory](https://www.hooktheory.com/blog/trends-tool/) · [informe](https://salu133445.github.io/pdf/chord_progression_analysis_report.pdf)
- **Notación en grados.** Sistema Nashville (números por grado de la escala). [F] [Sweetwater](https://www.sweetwater.com/insync/the-nashville-number-system-demystified/)
- **Armonía funcional, cadencias, dominantes secundarias, intercambio modal, jazz** [M]/[R]: leer un manual (p. ej. Piston, Kostka-Payne, Levine). La reseña de *The Jazz Theory Book* de Levine lo describe como compendio de procedimientos, con poca discusión teórica. [F] [MTO](https://mtosmt.org/issues/mto.00.6.1/mto.00.6.1.rawlins.html)
- **Pendiente:** armonía no tonal (modal, cuartal, atonal), armonías de tradiciones no occidentales, heterofonía, bordones.

---

## D. Melodía

- Modelo de melodía de Temperley: probabilidad de una nota = rango × proximidad × perfil de tonalidad. [F] (ver A).
- Contorno: la primera frase asciende y la segunda desciende en muchos temas pegadizos (ejemplo de la APA). [F] [APA](https://www.apa.org/news/press/releases/2016/11/earworms)
- Simplicidad y ajuste sílaba-nota en la escuela de Max Martin; simetría de sílabas entre líneas (Bonnie McKee). Sin cifra verificada de sílabas por nota. [F] [The Ringer](https://www.theringer.com/2020/12/17/music/60-songs-backstreet-boys-i-want-it-that-way-history) · [MBW](https://musicbusinessworldwide.com/how-max-martins-songwriting-techniques-are-used-to-write-hit-after-hit-after-hit)
- Motivo, secuencia, desarrollo, rango, tesitura, puntos de clímax, notas guía y notas de paso [M]: leer manual (p. ej. Perricone, no verificado).
- **Cómo operacionalizarlo:** puntuar contorno, rango, saltos y repetición contra distribuciones **medidas por idioma y estilo** [P], no con umbrales de memoria.

---

## E. Ritmo, compás y groove

- **Sincopa y groove.** Witek et al. (PLoS ONE 2014): relación en U invertida entre síncopa y placer/deseo de moverse (máximo con síncopa media). Estudios de tapping contradicen en parte; depende de cómo se mida el movimiento. [F] [DOAJ](https://doaj.org/article/743d9013fbde436999b78a244c718d37) · [Birmingham](https://research.birmingham.ac.uk/en/publications/syncopation-body-movement-and-pleasure-in-groove-music/)
- **Patrones asimétricos de referencia.** Clave son (cinco golpes en dos compases, 3+2) y dembow (3+3+2). [F] [Berklee PULSE](https://pulse.berklee.edu:443/content/public/pub_unit_assets/lessons/lesson5_banded/The%20Clave_lesson.pdf) · [Berklee dembow](https://www.berklee.edu/berklee-now/news/what-is-dembow-tracing-the-roots-of-a-global-phenomenon)
- **Ciclos rítmicos no occidentales.** Tala, con ciclos de unidades cortas, medias y largas y *khali*. [F] ver B.
- **Pendiente:** compases de amalgama (5/4, 7/8...), polirritmia africana, ritmos aksak balcánicos, swing, rubato, flow del rap (Adam Bradley, *Book of Rhymes*, 2009, trata flow y rima del rap como poesía). [F] [Wikipedia](https://en.wikipedia.org/wiki/Book_of_Rhymes). Detalles de flow multisilábico **no verificados**.

---

## F. Forma y dramaturgia

- Funciones: el estribillo es el foco; el pre-estribillo prepara; el puente da contraste; formas ABABCB, verso/pre/estribillo, AABA de 32 compases. Las fuentes discrepan sobre si el pre-estribillo es obligatorio. [F] [Berklee Online](https://online.berklee.edu/courses/songwriting-writing-hit-songs) · [Ableton](https://makingmusic.ableton.com/common-forms-1-elements-of-song-form)
- Tendencia empírica: intros mucho más cortas (de >20 s a ~5 s en top 10, 1986-2015) y canciones más cortas. Correlación de listas, no ley. [F] [OSU](https://news.osu.edu/has-music-streaming-killed-the-instrumental-intro/) · [Billboard](https://www.billboard.com/?p=8514407)
- Formas de otras tradiciones (suite, raga con alap-jor-jhala, qasida, formas de rumba, etc.): **pendiente**.

---

## G. Arreglo y textura (como parte de la composición)

- Orquestación: Samuel Adler, *The Study of Orchestration* (4.ª ed., Norton 2016) con grabaciones. Contenido de rangos y transposiciones **no verificado**. [F] [Norton](https://wwnorton.co.uk/books/9780393283730-the-study-of-orchestration-0675df45-d3d3-415e-9e42-9c331b5c46c7)
- Funciones de capa (bajo, ritmo, armonía, contramelodía, colchón) y densidad por sección [M]. Un buen arreglo cambia la densidad para sostener el arco emocional.
- **Pendiente:** rangos y registros de instrumentos, voicings de guitarra/piano, orquestación de cuerdas y vientos, arreglo de coros, guitarras de cuerdas de nailon frente a acero, instrumentos étnicos.

---

## H. La voz humana como instrumento

- Sundberg: el "formante del cantante" ronda 2000-3000 Hz y ayuda a proyectar sobre el acompañamiento; las sopranos sintonizan un resonador del tracto vocal con la nota que cantan. Los registros de voz corresponden a ajustes distintos de la laringe. [F] [KTH 1995](https://www.speech.kth.se/qpsr/1995/1995_36_2-3_083-096.pdf) · [HyperPhysics](https://hyperphysics.gsu.edu/hbase/Music/singfor.html) · [UNSW](https://www.phys.unsw.edu.au/jw/soprane.html)
- Consecuencia práctica [M]: escribir dentro de la tesitura cómoda del cantante objetivo, cuidar vocales abiertas en notas agudas y respiraciones. Faltan fuentes con rangos por tipo de voz. **Pendiente.**

---

## I. Lengua y letra (núcleo de la parte "letras")

### I.1 Principio universal
La letra y la melodía son un solo objeto: la **prosodia**. Pattison: la idea (estable/inestable) decide rima, longitud de línea y melodía. [F] [Berklee](https://online.berklee.edu/takenote/?p=18154)

### I.2 Colocación del texto sobre el compás (inglés)
- Hayes y Kaun (1996): hablantes nativos colocaron 670 líneas de canciones populares sobre una plantilla binaria con alto acuerdo entre sujetos; los acentos léxicos tienden a ir en posiciones fuertes; la duración natural de la sílaba también influye. Un corpus de 2.371 canciones populares en inglés lo respalda. La inteligibilidad mejora cuando las sílabas fuertes coinciden con posiciones métricas fuertes. [F] [UCLA, Hayes](https://linguistics.ucla.edu/people/hayes/BrownMinicourse/HayesSwarthmorePresentation.pdf) · [Cambridge, duración natural](https://www.cambridge.org/core/journals/english-language-and-linguistics/article/abs/syllable-weight-and-natural-duration-in-textsetting-popular-music-in-english/50F8885341914C37D6F1BD22A632A0B6)

### I.3 Idiomas tonales (mandarín, cantonés, etc.)
- El cantonés exige más correspondencia entre tono y melodía que el mandarín, donde "tiende a dominar la melodía global". Patrón general: **evitar asentamientos contrarios**. Marco: Ladd y Kirby. [F] [Language Log](https://languagelog.ldc.upenn.edu/nll/?p=69330)
- Taniguchi comparó cantonés, mandarín y japonés y no halló correlación entre la carga funcional de los tonos y el grado de correspondencia. [F] [Taniguchi (ICU)](https://icu.repo.nii.ac.jp/record/2000016/files/09_Taniguchi.pdf)
- Cifras citadas (649 de 668 sílabas alineadas en 10 canciones chinas; 80,3 % de alineación diagonal en canciones pop; 91,8 % en cantonés según Wong y Diehl 2002) vienen de fuentes secundarias o de tesis pequeñas: **usar solo como indicio**. [F, débil] [CUHK](https://www.cuhk.edu.hk/journal/jcl/jcl/chin_lin/35/35_1_5.html)
- Generación de letra en mandarín con agentes que separan rima, sílabas y alineación, evaluada con un sintetizador de voz cantada. [F] [arXiv 2410.01450](https://arxiv.org/html/2410.01450v1)

### I.4 Japonés
- Evidencia a favor de colocación por mora en canciones infantiles y en "Happy Birthday" en japonés; estudio de Glossa (2017) halla colocación silábica en canciones nativas y traducidas, así que **el debate sílaba/mora sigue abierto**. Acento tonal y melodía muestran correlaciones. [F] [Taniguchi](https://icu.repo.nii.ac.jp/record/2000016/files/09_Taniguchi.pdf) · [Glossa 2017](https://doaj.org/article/ce5f24694b3f4a97bc2e3b6cfabd8f75)

### I.5 Español
- Acento: agudas, llanas, esdrújulas y sobresdrújulas; reglas de tilde. Sinalefa, hiato, diéresis y sinéresis alteran el conteo; el verso termina contando una sílaba tras la última tónica. Rima consonante (desde la última vocal tónica, todos los sonidos) y asonante (solo vocales). [F] [RAE](https://www.rae.es/libro-estilo-lengua-espa%C3%B1ola/acentuaci%C3%B3n) · [UNC Charlotte](https://pages.charlotte.edu/rgleaves/wp-content/uploads/sites/664/2014/06/Versification.pdf) · [Rhythmica](https://revistas.uned.es/index.php/rhythmica/article/download/29141/22454/68507)
- Métrica poética ≠ métrica cantada: contar contra las notas reales.

### I.6 Rima
- Rima como señal de estabilidad (perfecta y de familia = resuelto; remota = inestable). [F] Pattison.
- Rima interna, aliteración y asonancia en el rap. [F] [Wikipedia, Book of Rhymes](https://en.wikipedia.org/wiki/Book_of_Rhymes)
- **Definición de rima por idioma:** no es universal. Hay que definirla por lengua (qué cuenta desde la sílaba tónica, vocales, consonantes, tono). **Pendiente** salvo español.

### I.7 Contenido y tendencias de las letras
- DeWall et al. (2011), top 10 de Billboard 1980-2007: más pronombres de primera persona singular, menos plurales, más palabras hostiles y menos palabras sociales, controlando por género; no midieron efectos en oyentes; hubo críticas metodológicas. [F] [UKnow](https://uknow.uky.edu/research/hit-songs-offer-window-societys-psyche) · [Language Log](https://languagelog.ldc.upenn.edu/nll/?p=3080)
  - Útil como dato descriptivo del corpus pop de EE. UU., no como regla de calidad.

### I.8 Dificultad de las máquinas con esto (guía del diseño)
- Los LLM fallan al contar sílabas; incluso modelos entrenados con melodía y letra alineadas fallan; hay brecha de cantabilidad frente a letristas humanos; falta de datos alineados. Soluciones parciales: imponer restricciones de melodía en inferencia (modelo entrenado solo con texto), objetivos auxiliares de entrenamiento (+3,8 % en número de líneas y +21,4 % en sílabas, absolutos) o descomposición por agentes. [F] [arXiv 2411.13100](https://arxiv.org/html/2411.13100v2) · [arXiv 2305.19228](https://arxiv.org/pdf/2305.19228) · [arXiv 2307.02146](https://arxiv.org/html/2307.02146v3) · [arXiv 2410.01450](https://arxiv.org/html/2410.01450v1)

### I.9 Lo que se debe saber de **cada** idioma (plantilla "paquete de idioma")
Para soportar cualquier idioma, cada uno necesita su ficha con:
1. Fonología: inventario de fonemas, estructura silábica, tonos, longitud vocálica.
2. Acento: tipo (léxico, tonal, de mora), reglas de posición y palabras átonas.
3. Silabificación y unidad de ritmo (sílaba, mora, pie).
4. Reglas de elisión/enlace entre palabras (sinalefa, liaison, etc.).
5. Definición de rima y sus grados.
6. Tradición poética y formas métricas propias.
7. Léxico de registros (coloquial, poético, jerga) y de clichés [P].
8. Reglas de colocación del texto en música, con evidencia (como Hayes y Kaun para inglés).
9. Herramienta de pronunciación (G2P) disponible.
- Herramienta: `phonemizer` con backend `espeak-ng` cubre más de 100 idiomas según una tabla comparativa; no produce sílabas en ese backend (solo el backend festival, según una sola fuente). [F] [PyPI phonemizer](https://pypi.org/project/phonemizer/3.0) · [JOSS](https://joss.theoj.org/papers/10.21105/joss.03958.pdf)
- Pendiente: herramientas de silabificación y acento por idioma, cobertura de idiomas pequeños.

---

## J. Emoción y arco

- Representación recomendada: **dos niveles**. (1) valencia × activación (Russell), dominante en reconocimiento de emoción musical, donde el audio predice bien la activación y mal la valencia y la letra ayuda más con la valencia [F] [arXiv 2406.08809](https://arxiv.org/html/2406.08809v2); (2) categorías finas (las 13 de Cowen) porque conservan mejor el significado entre culturas. [F]
- Rasa (India) como marco emocional de una tradición distinta. [F]
- El arco: tensión y liberación por sección, controlado con expectativa (A) y densidad de arreglo (G).

---

## K. Proceso creativo profesional

- Los campamentos de composición (songwriting camps): colaboración limitada en el tiempo, roles definidos y competencia entre autores; investigación aún escasa. Etnografía finlandesa: pensamiento orientado al futuro. Estilo pop sueco descrito como analítico, "matemático" y de sonido simplificado. [F] [Herbst, Ahlers y Barber 2024](https://www.open-access.bcu.ac.uk/15929/7/Herbst%2C%20Ahlers%2C%20Barber%202024%20-%20The%20Song%20Factories%20Have%20Closed.pdf) · [Springer](https://link.springer.com/chapter/10.1007/978-3-031-66363-5_1)
- Libros del oficio: Pattison (letra), Webb *Tunesmith* (letra, forma, progresión y melodía). [F]
- **Pendiente:** técnicas concretas (escritura de objetos, banco de títulos, diario de ideas, edición por pasadas), con fuente primaria.

---

## L. Ingeniería de la composición (cómo se construye el programa)

- **Representaciones.** MusicXML (mantenido por el W3C Music Notation Community Group; 4.0 de 2021 y borrador 4.1 de 2025; no es estándar W3C) y MNX en desarrollo. MIDI para eventos. [F] [W3C](https://www.w3.org/2021/06/musicxml40) · [GitHub](https://github.com/w3c/musicxml)
- **Datos simbólicos.** POP909 (909 canciones pop con melodía, instrumento principal y piano, alineados con audio, con acordes, pulso y tonalidad) y Lakh MIDI (~176.000 MIDIs, sin metadatos). [F] [POP909](https://www.github.com/music-x-lab/POP909-Dataset) · [Anticipatory Music Transformer](https://arxiv.org/pdf/2306.08620)
- **Estado de la generación.** Las revisiones coinciden en que sigue siendo difícil modelar estructura de largo plazo; la evaluación carece de métricas estándar y las métricas objetivas concuerdan poco con el juicio humano. [F] [arXiv 2509.00051](https://arxiv.org/html/2509.00051v1) · [arXiv 2403.07995](https://arxiv.org/html/2403.07995v1) · [arXiv 2409.03715](https://arxiv.org/html/2409.03715v1)
- **Diseño que se deduce** (propuesta, no hecho):
  1. Planificador de alto nivel (intención, emoción, forma) con LLM.
  2. Generadores simbólicos de armonía y melodía guiados por modelos estadísticos de corpus.
  3. Módulo de texto-sobre-notas por idioma (paquete de idioma, §I.9) con **código determinista**, no con el LLM.
  4. Críticos independientes (prosodia, estructura, clichés, concreción, emoción, contorno).
  5. Bucle de revisión hasta superar umbrales.
  6. **Prueba ciega con compositores profesionales**: sin ella no se puede afirmar nivel de experto.

---

## 2. Lagunas reales (por orden de importancia)

1. **Letra por idioma:** solo inglés, español, mandarín/cantonés y japonés tienen evidencia aquí. Falta árabe, hindi/urdu, portugués, francés, alemán, italiano, coreano, ruso, turco, swahili, yoruba y más.
2. **Teoría base citada de manual:** armonía, ritmo, melodía y escalas [M]/[R].
3. **Afinación y modos no occidentales:** pentatónicas, gamelán, makam turco, africanas, flamenco.
4. **Ritmo:** compases irregulares, polirritmia, flow del rap.
5. **Voz:** rangos y tesituras por tipo de voz con fuente.
6. **Arreglo:** rangos de instrumentos, voicings, coros.
7. **Técnicas de escritura:** métodos primarios (Pattison, Webb) leídos de primera mano.
8. **Estadísticas por idioma y estilo:** calcular desde corpus propios [P].
9. **Lectura de fuentes primarias** en lugar de resúmenes: todo lo marcado [F] aquí es de segunda mano.

---

## 3. Fuentes principales

Todas consultadas por búsqueda web; son resúmenes, no lectura completa. Enlaces en línea en cada sección. Las más importantes: Berklee/Pattison ([enlace](https://online.berklee.edu/takenote/?p=18154)), Huron ([MIT Press](https://mitpressbookstore.mit.edu/book/9780262582780)), Margulis ([OUP](https://academic.oup.com/book/9924/chapter/157250514)), Temperley ([ISMIR 2006](https://archives.ismir.net/ismir2006/paper/000030.pdf)), Lerdahl y Jackendoff ([OUP](https://academic.oup.com/book/32497)), Cowen et al. ([PMC6995018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6995018)), Hayes y Kaun ([UCLA](https://linguistics.ucla.edu/people/hayes/BrownMinicourse/HayesSwarthmorePresentation.pdf)), de Clercq y Temperley ([PDF](https://rockcorpus.midside.com/2011_paper/declercq_temperley_2011.pdf)), Sundberg ([KTH](https://www.speech.kth.se/qpsr/1995/1995_36_2-3_083-096.pdf)), encuestas de generación ([arXiv 2509.00051](https://arxiv.org/html/2509.00051v1)).

<!-- ======================= FIN DE 02_mapa_universal_del_compositor.md ======================= -->

---


<!-- ======================= INICIO DE 03_poesia_retorica_y_escritura_de_letras.md ======================= -->

# ▶ ARCHIVO 03_poesia_retorica_y_escritura_de_letras.md

# Poesía, retórica y escritura de letras: lo que influye en crear una letra

Alcance: el saber humano detrás de una buena letra (poesía, poemas, figuras, imagen, narrativa, sonido, psicología de la escritura y proceso). Sin temas legales ni comerciales.

Fecha: 2026-12-06. Complementa `01` y `02`.

Etiquetas: **[F]** verificado en una página consultada (enlazada; son resúmenes de búsqueda, no lectura completa) · **[M]** conocimiento estándar de manual, sin enlace verificado aquí · **[R]** obra de referencia a leer · **[P]** dato a medir con corpus. No se rellena ninguna cifra de memoria.

---

## 1. Qué distingue una letra de un poema

Tema clave y a menudo mal resuelto. Lo que sí está sostenido:
- Una letra **se oye junto con música**; un poema vive en la página. La letra comparte con la poesía el trabajo sobre el sonido y la imagen, pero depende de la melodía, el ritmo y la repetición. [M]
- La **función poética** (Jakobson, 1960): el mensaje se centra en sí mismo; el principio de equivalencia pasa del eje de selección (sinónimos, antónimos, similitud) al eje de combinación (la secuencia). En verso eso produce rima, metro, paralelismo; Jakobson quiere extender la equivalencia por sonido a todos los niveles, incluido el semántico. Críticos señalan que esa "regla de proyección" no explica por sí sola el carácter dinámico del texto poético. [F] [Jakobson, PDF (Monoskop)](https://monoskop.org/images/archive/8/84/20141028191454%21Jakobson_Roman_1960_Closing_statement_Linguistics_and_Poetics.pdf) · [Princeton](https://commons.princeton.edu/eng266-s25/wp-content/uploads/sites/433/2025/04/Jakobson-Linguistics-and-Poetics.pdf) · [Wikipedia](https://www.wikipedia.org/wiki/Poetic_function)
- Consecuencia para el programa: tratar cada letra como una **malla de equivalencias** (sonoras, léxicas, sintácticas, semánticas) y medirlas, en lugar de pensar solo en "rima al final".

---

## 2. Formas poéticas del mundo (lo verificado)

Cada tradición ofrece moldes que un compositor puede usar o tomar como inspiración. Solo se incluyen aquí datos con fuente.

| Tradición | Forma | Rasgos verificados | Fuente |
|---|---|---|---|
| **Árabe** | Métrica del *'arud* | Al-Khalil ibn Ahmad al-Farahidi (s. VIII) fijó 15 metros; al-Akhfash añadió un 16.º (*mustadārik*). Se escandía por letras vocalizadas y no vocalizadas (unidades *watid* y *sabab*), no por sílabas. El 85-90 % de la poesía clásica temprana usa solo cuatro metros: *ṭawīl, kāmil, wāfir, basīṭ*. Casi toda va en dísticos con la misma rima en la segunda mitad de cada uno. | [Wikipedia, Arabic prosody](https://en.wikipedia.org/wiki/Arabic_prosody) · [Swarthmore](https://www.swarthmore.edu/sites/default/files/assets/documents/linguistics/2010_hazelscott.pdf) |
| **Persa/urdu** | Gacela (*ghazal*) | Unidad: el *sher* (dístico). El primero (*matla'*) fija *radif* (estribillo), *qafiya* (rima justo antes del radif) y *bahr* (metro). El radif cierra la segunda línea de cada sher (en el matla' cierra las dos). Los sher son independientes entre sí. El último (*maqta'*) suele contener el seudónimo del poeta (*takhallus*). Con radif = *muradaf*; sin él, *ghair muradaf*. Un mínimo de 5 sher viene de una sola fuente, tratarlo como convención. Llegó a Asia del Sur en el siglo XII. | [Rekhta](https://rekhta.org/urdu-resources/ghazal-it-s-definition-and-elements) · [Wikipedia, Ghazal](https://en.wikipedia.org/wiki/Ghazal) · [Radif](https://en.wikipedia.org/wiki/Radif) |
| **Chino** | Verso regulado (*jintishi*), *lüshi* | Ocho líneas de 5 o 7 caracteres; rima obligatoria en las líneas pares, una sola rima en todo el poema; tono llano (*ping*) solo rima con llano y tono oblicuo (*ze*) con oblicuo; patrones fijos de alternancia tonal, con reglas de "pegado" (*nian*) y "oposición" (*dui*) entre líneas; los dos dísticos centrales exigen paralelismo (*duizhang*). Codificado en el siglo VII; la idea de regular el tono se remonta a Shen Yue. Una fuente académica avisa de que *ping-ze* es solo una de varias formas de manipular el tono y que los esquemas varían según la fuente. | [Wikipedia, Regulated verse](https://en.wikipedia.org/wiki/Regulated_verse) · [Lüshi](https://en.wikipedia.org/wiki/L%C3%BCshi_(poetry)) |
| **Japonés** | Haiku | Tres frases con 17 *on* (moras) en 5-7-5, con un *kireji* ("palabra de corte", que yuxtapone dos imágenes y rompe el ritmo) y un *kigo* (referencia estacional). Los *on* no equivalen a sílabas inglesas (vocal larga cuenta dos; ん cuenta uno). Hay haiku de forma fija (*teikei*) y libre (*jiyuritsu*). De la tanka solo se halló que es más antigua y de temas personales como el amor; **su patrón no se verificó**. | [Wikipedia, Haiku](https://en.wikipedia.org/wiki/Haiku) · [Kireji](https://en.wikipedia.com/wiki/Kireji) · [Embajada de Japón, kigo](https://www.sg.emb-japan.go.jp/JCC/E-Magazine-Apr-2021-Kigo.html) |
| **Español** | Romance, copla, redondilla, seguidilla, décima/espinela, soneto | Romance: octosílabos con rima asonante en los versos pares. Redondilla: 8a 8b 8b 8a, consonante abrazada. Copla: cuatro versos de arte menor (romance, seguidilla 7-5a 7-5a o redondilla). Décima: diez octosílabos, abbaaccddc. Soneto: catorce endecasílabos, ABBA-ABBA-CDC-DCD (introducido por Boscán y Garcilaso). La seguidilla y la espinela tienen descripciones divergentes: contrastar con un manual de métrica. | [Métrica cervantina](https://www.carm.es/edu/pub/FILAA_VOL01/Text/Section0004.html) · [Wikipedia, Copla](https://en.wikipedia.org/wiki/Copla_(poetry)) · [JCyL](https://www.educa.jcyl.es/educacyl/cm/gallery/recursos_educativa/metrica/pdf/4_poemas.pdf) |
| **Galés / germánico antiguo** | *Cynghanedd*; verso aliterativo | Cynghanedd: sistema de sonido basado en acento, aliteración y rima interna en cada línea (variantes *groes* "cruzada" y *lusg* "arrastrada"); desarrollado hasta el siglo XIV. En el verso aliterativo germánico la aliteración es el principio rector. Las fuentes describen rasgos paralelos, **no demuestran herencia directa**. | [Britannica](https://www.britannica.com/art/alliterative-verse) · [Aberystwyth](https://www.aber.ac.uk/en/news/archive/2025/01/title-278344-en.html) |

**Pendiente (no investigado):** poesía clásica grecolatina, formas francesas (balada, rondó, villanelle), sextina, formas del blues y del *ballad stanza*, copla andaluza y cante flamenco, *décima* improvisada (trova), *zajal* y *muwashshah*, *doha* y *chhand* de la India, *pantun* malayo, *tanka* completa, poesía oral africana (*griot*), *joik* sami y otras tradiciones orales, canto épico, *rap battle*.

---

## 3. Figuras y recursos del lenguaje poético

**Qué es [M]:** el catálogo clásico de la retórica (metáfora, símil, metonimia, sinécdoque, hipérbole, paradoja, oxímoron, antítesis, anáfora, epífora, paralelismo, quiasmo, aliteración, asonancia, personificación, ironía, elipsis, enumeración, gradación, prosopopeya, apóstrofe). **No se verificó una fuente en esta sesión; hay que tomar un manual de retórica (p. ej., un tratado clásico y un manual moderno de estilística) y construir el catálogo con ejemplos reales por idioma.**

**Lo que sí está contrastado sobre metáfora:**
- Teoría de la metáfora conceptual (Lakoff y Johnson, *Metaphors We Live By*, 1980): entendemos un dominio abstracto (*meta*) en términos de uno concreto (*fuente*), con correspondencias sistemáticas ("el amor es un viaje", "la discusión es una guerra"). Desde entonces la teoría ha cambiado (Kövecses); la teoría de la metáfora primaria sostiene que el mapeo es unidireccional. [F] [Wikipedia](https://www.wikipedia.com/wiki/Conceptual_metaphor) · [Kövecses](https://is.muni.cz/el/phil/podzim2018/PHV421en/um/7_Kovecses__Conceptual_Metaphor_Theory.pdf?lang=en)
- **Consecuencia práctica:** una metáfora dominante coherente (principio de la canción) equivale a **elegir un dominio fuente y mantener sus correspondencias**. El programa puede representarlo como mapa fuente→meta y vigilar que las metáforas mezcladas no se contradigan, salvo por intención.

**Pendiente:** ironía, ambigüedad, polisemia deliberada, doble sentido, juego de palabras y su dependencia del idioma; lenguaje figurado en tradiciones no occidentales.

---

## 4. Sonido y significado

- **Efecto bouba/kiki:** ciertos sonidos se asocian con formas redondeadas o puntiagudas. Köhler (1929) lo identificó; Ćwiek et al. (2022) lo probaron con 917 hablantes de 25 idiomas de nueve familias y diez sistemas de escritura, y lo hallaron robusto. No aparece en todas las comunidades, es más débil en algunos idiomas y falla si las palabras no son legítimas en la lengua. [F] [PMC8591387](https://pmc.ncbi.nlm.nih.gov/articles/PMC8591387) · [Birmingham](https://www.birmingham.ac.uk/news-archive/2021/which-shape-is-the-bouba-and-which-is-the-kiki)
- **Iconicidad léxica:** las palabras muy icónicas se aprenden con más facilidad. [F] ver misma fuente.
- **Fonestemas** (grupos recurrentes sonido-significado, como *gl-* en *glow*/*glitter*): **la búsqueda no devolvió fuente**. Pendiente.
- **Consecuencia:** elegir vocales y consonantes acordes con la emoción (cerradas y oclusivas para tensión, abiertas y fluidas para amplitud) es una **hipótesis** con apoyo parcial, no una regla. Debe medirse por idioma [P].

---

## 5. Cognición de la letra: por qué ciertas palabras funcionan

- **La rima y la sensación de verdad.** Rima-como-razón (McGlone y Tofighbakhsh): versiones rimadas de aforismos se juzgaron más precisas que versiones con el mismo sentido sin rima, aunque igual de comprensibles; el efecto se atribuye a la **fluidez de procesamiento** y se redujo cuando se advirtió a los participantes. Efecto pequeño pero fiable. Dos artículos distintos (*Poetics* 1999 y *Psychological Science* 2000): citar los originales. [F] [PubMed 11228916](https://pubmed.ncbi.nlm.nih.gov/11228916/) · [McGlone 1999](https://gwern.net/doc/psychology/cognitive-bias/1999-mcglone.pdf) · [The American Scholar](https://theamericanscholar.org/if-it-talks-like-the-truth/)
  - Implicación: la rima da **autoridad aparente**; cuidar que no sustituya al contenido.
- **Concreción.** Brysbaert, Warriner y Kuperman (2013): normas de concreción de unos 40.000 lemas del inglés (37.058 palabras y 2.896 expresiones de dos palabras; escala de 1 muy abstracto a 5 muy concreto; más de 4.000 participantes). Críticas: las palabras de la zona media son ambiguas; las normas sensoriomotoras de Lancaster muestran sesgo hacia la modalidad visual. Linaje que arranca con Paivio, Yuille y Madigan (1968). [F] [Concepticon](https://concepticon.clld.org/sources/Brysbaert2014) · [McMaster](https://experts.mcmaster.ca/scholarly-works/57343) · [Springer 2017](https://link.springer.com/article/10.3758/s13428-017-0938-y)
  - Consecuencia: "mostrar y no explicar" se puede **medir** con normas de concreción. Solo existen verificadas para inglés; para otros idiomas, ver `04`.
- **Teoría de la codificación dual (Paivio) y efecto de concreción en la memoria:** la búsqueda **no devolvió** fuente sobre esta parte. Pendiente.
- **Léxico emocional.** NRC EmoLex (Mohammad y Turney): asociaciones palabra-emoción con 14.182 entradas en inglés, traducidas automáticamente a unos 40 idiomas según NRC (otras fuentes citan más de 100; contar con la página oficial). Las traducciones automáticas pueden introducir errores, diferencias culturales y de connotación. [F] [NRC Canada](https://nrc.canada.ca/en/research-development/products-services/technical-advisory-services/sentiment-emotion-lexicons) · [arXiv 2011.03492](https://ar5iv.arxiv.org/html/2011.03492) · [Finnish lexicon](https://arxiv.org/pdf/2104.13691)
- **Tendencias del vocabulario pop.** DeWall et al. (2011): más "yo", menos "nosotros", más palabras hostiles y menos sociales en el top 10 de EE. UU. 1980-2007. Descriptivo del corpus, con críticas. [F] [UKnow](https://uknow.uky.edu/research/hit-songs-offer-window-societys-psyche)

---

## 6. Narrativa y estructura de la historia

- **Aristóteles, *Poética*:** la trama (*mythos*) es el elemento central de la tragedia y está por encima del personaje; la trama es la relación lógica entre los hechos, no solo su orden; la tragedia imita una acción para suscitar piedad y miedo y producir *catarsis*. El sentido de *catarsis* se discute entre especialistas. [F] [Wikipedia](https://wikipedia.com/wiki/The_Poetics) · [EBSCO](https://www.ebsco.com/research-starters/religion-and-philosophy/poetics-aristotle)
- **Pendiente (la búsqueda no lo cubrió):** pirámide de Freytag, funciones de Propp, el monomito de Campbell, narratología de Genette, punto de vista y focalización, narrador no fiable, elipsis y tiempo narrativo.
- **En una canción** [M]: la narrativa debe condensarse. Una escena concreta, un cambio y una imagen final bastan; la repetición del estribillo reinterpreta la historia cuando cambia el contexto. Documentar con ejemplos y fuentes primarias antes de fijar reglas.

---

## 7. Proceso creativo y trabajo de escritura

- **Modelo de Wallas (*The Art of Thought*, 1926):** preparación, incubación, iluminación y verificación; las etapas se solapan en la práctica. Críticas: estudios posteriores no respaldan la necesidad de la incubación; el modelo es descriptivo, no explicativo. [F] [The Marginalian](https://www.themarginalian.org/2013/08/28/the-art-of-thought-graham-wallas-stages/) · [Surrey](https://openresearch.surrey.ac.uk/esploro/outputs/journalArticle/Wallas-four-stage-model-of-the-creative/99515924502346) · [PMC4956660](https://pmc.ncbi.nlm.nih.gov/articles/PMC4956660)
- **Pensamiento divergente (Guilford) y flujo (Csikszentmihalyi):** la búsqueda **no devolvió** fuente. Pendiente.
- **Escritura expresiva (Pennebaker):** meta-análisis de Frattaroli (2006) sobre 146 estudios aleatorizados: efecto positivo pero pequeño (r = 0,075); evidencia más sólida en síntomas de estrés postraumático y mixta en salud física y estado de ánimo. Aviso: estudia **bienestar**, no calidad de la escritura; no usar como prueba de que escribir sobre emociones "mejora una canción". [F] [Frattaroli 2006](https://Www.Gwern.net/doc/psychology/2006-frattaroli.pdf) · [PubMed 17073523](https://pubmed.ncbi.nlm.nih.gov/17073523/)
- **Testimonios de oficio:** Paul Zollo, *Songwriters on Songwriting* (52 entrevistas, entre ellas Bob Dylan y Paul Simon) y *More Songwriters on Songwriting* (casi 50): centrados en el proceso de casar palabras con melodías. **No se verificó el contenido de ningún capítulo.** [F] [Hachette/Da Capo](https://www.hachettebookgroup.com/titles/paul-zollo/more-songwriters-on-songwriting/9780306817991/) · [American Songwriter](https://americansongwriter.com/book-review-songwriters-songwriting-paul-zollo/)
- **Escritura en colaboración:** campamentos de composición con colaboración limitada en el tiempo y roles definidos; estudios etnográficos con compositores. [F] [Herbst et al. 2024](https://www.open-access.bcu.ac.uk/15929/7/Herbst%2C%20Ahlers%2C%20Barber%202024%20-%20The%20Song%20Factories%20Have%20Closed.pdf)
- **Pendiente con fuente primaria:** escritura de objetos, cuaderno de ideas, banco de títulos, escritura libre, reescritura por pasadas, edición en voz alta, test de la "canción en una frase".

---

## 8. Contenido: de dónde sale lo que se dice

Este apartado es **propuesta de diseño**, no hallazgo de investigación. Un compositor humano obtiene material de:
1. **Experiencia vivida** y memoria autobiográfica (específica, sensorial).
2. **Observación** (escenas, conversaciones, objetos, lugares).
3. **Reflexión**: preguntar qué significa algo, cuál es la tensión y cuál es el cambio interior.
4. **Imaginación y personaje** (escribir desde otra voz).
5. **Tradición** (mitos, refranes, canciones populares, formas fijas).
6. **Contexto cultural** (lengua, jerga, referencias).

El programa debe pedir al usuario material propio concreto (nombres, objetos, lugares, frases) porque **la especificidad auténtica no se puede inventar sin caer en el cliché**. Falta investigación primaria sobre cómo se estimula la reflexión en escritores y cómo se evalúa la "autenticidad".

---

## 9. Lagunas pendientes, por prioridad

1. Catálogo de figuras retóricas con fuente y ejemplos por idioma [M].
2. Teoría narrativa (Freytag, Propp, Campbell, Genette).
3. Formas poéticas del mundo no cubiertas (§2 Pendiente).
4. Fonestemas, codificación dual, divergente/flujo.
5. Técnicas de escritura con fuente primaria (Pattison, Webb, Zollo).
6. Estudios sobre cómo se perciben la autenticidad y la originalidad en letras.
7. Lectura de las obras completas: todo lo marcado [F] es de segunda mano.

<!-- ======================= FIN DE 03_poesia_retorica_y_escritura_de_letras.md ======================= -->

---


<!-- ======================= INICIO DE 04_diccionarios_por_idioma.md ======================= -->

# ▶ ARCHIVO 04_diccionarios_por_idioma.md

# Diccionarios y recursos léxicos por idioma

Objetivo: lo que el programa necesita para **tener el diccionario de cada idioma** y trabajar con él como lo haría un letrista nativo: pronunciación, sílabas, acento, tono, rima, frecuencia, concreción, emoción, registro, morfología y campos semánticos.

Sin temas legales. Fecha: 2026-12-06.

Etiquetas: **[F]** verificado en una página consultada (enlazada; resumen de búsqueda) · **[M]** estándar de manual sin enlace verificado · **[P]** por medir/construir con datos · **[?]** no encontrado o no verificado.

---

## 1. Entrada de diccionario que necesita el programa (esquema propuesto)

Esto es **diseño**, no hecho de investigación. Cada palabra de cada idioma debería poder devolver:

| Campo | Para qué sirve | ¿Hay recurso verificado? |
|---|---|---|
| lema y formas flexivas | conjugar, concordar, variar | UniMorph, Wiktextract (ver §2) |
| pronunciación (IPA) | rima, sonido, ritmo | CMUdict (inglés), Wiktextract (multilingüe), espeak-ng/phonemizer |
| sílabas y acento | métrica cantada | parcial (ver §3) |
| tono / mora / longitud | idiomas tonales y de mora | pendiente por idioma |
| clave de rima | buscar rimas | construible desde IPA |
| frecuencia | evitar rarezas o clichés | wordfreq (≈ decenas de idiomas) |
| concreción / imaginabilidad | "mostrar y no explicar" | solo inglés verificado |
| emoción (léxico) | coherencia emocional | NRC EmoLex (≈40 idiomas, traducción automática) |
| registro y jerga | autenticidad | **[?]** casi nada verificado |
| campo semántico y relaciones | sinónimos, imagen, metáfora | WordNet multilingüe |
| etimología y ejemplos | matices | Wiktextract |

---

## 2. Recursos verificados

### 2.1 Pronunciación y léxico
- **CMU Pronouncing Dictionary (CMUdict).** Inglés norteamericano; versión 0.7b con más de 134.000 entradas; ARPAbet modificado con marcas de acento en vocales (0 sin acento, 1 primario, 2 secundario); varias pronunciaciones numeradas WORD(1). Usado en síntesis y reconocimiento de voz. [F] [Wikipedia](https://en.wikipedia.org/wiki/CMU_Pronouncing_Dictionary) · [GitHub](https://www.Github.com/words/cmu-pronouncing-dictionary)
- **Wiktextract / kaikki.org.** Convierte Wiktionary en datos estructurados (JSON Lines): lemas, formas flexivas, traducciones, etimología, ejemplos, relaciones léxicas y **pronunciaciones en IPA, archivos de sonido y formatos específicos por idioma**. Edición en inglés con más de 8 millones de entradas en más de 300 idiomas (una fuente). Descarga por idioma. No pude confirmar los nombres de archivo actuales. [F] [LREC 2022](https://aclanthology.org/2022.lrec-1.140/) · [GitHub](https://www.github.com/tatuylonen/wiktextract)
- **espeak-ng vía phonemizer.** Transcripción a IPA para más de 100 idiomas según una tabla comparativa; **no produce sílabas** (solo el backend festival, según una única fuente); backend `segments` para lenguas de pocos recursos. [F] [PyPI](https://pypi.org/project/phonemizer/3.0) · [JOSS](https://joss.theoj.org/papers/10.21105/joss.03958.pdf)

### 2.2 Significado y relaciones
- **Open Multilingual Wordnet.** Wordnets enlazados al de Princeton; ≥26 idiomas grandes y 57 menores en 2013; "más de 40" wordnets en un artículo posterior; cifra actual **no confirmada**. En una tabla de 2019: inglés 117.659 synsets, neerlandés 30.177, español 38.512; los no ingleses son más pequeños. [F] [ACL 2013](https://preview.aclanthology.org/fix_video/P13-1133.pdf) · [arXiv 1903.01411](https://arxiv.org/pdf/1903.01411.pdf)
- **Japonés: JMdict/EDICT** (EDRDG, mantenido desde 2000; datos en PostgreSQL, ficheros por FTP y rsync). [F] [EDRDG](https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project)
- **Chino: CC-CEDICT**, descendiente de EDICT (CEDICT inició en 1997, Paul Denisowski). **Formato y notación de tonos no verificados.** [F parcial] [Wikipedia, EDICT](https://www.Wikipedia.org/wiki/EDICT)
- **Datamuse API** (inglés): rimas y "suena como" (`sl`), con generación de fonemas aproximada para palabras sin pronunciación conocida. Los códigos exactos (`rel_rhy`, near-rhymes) varían según fuentes, **comprobar con la documentación oficial**. [F] [datamuse.com/api](https://www.datamuse.com/api/) · [rhymer (R)](https://search.r-project.org/CRAN/packages/rhymer/vignettes/intro-to-rhymer.html)

### 2.3 Frecuencia, concreción, emoción
- **wordfreq** (Robyn Speer): frecuencias de palabras en muchos idiomas (el recuento varía por versión: 27 en una, 36 en otra); combina varias fuentes recortando los valores extremos; escala Zipf (propuesta por Marc Brysbaert, creador de SUBTLEX). [F] [PyPI](https://pypi.org/project/wordfreq)
- **Normas de concreción de Brysbaert** (inglés, ≈40.000 lemas). [F] ver `03`. Equivalentes en otros idiomas: **[?]**, hay que buscarlas.
- **NRC EmoLex**: 14.182 entradas en inglés; ≈40 idiomas por traducción automática según NRC; error por connotación y cultura. [F] [NRC](https://nrc.canada.ca/en/research-development/products-services/technical-advisory-services/sentiment-emotion-lexicons)

### 2.4 Morfología y sintaxis
- **UniMorph 4.0:** 182 idiomas con tablas de flexión (67 nuevos en esa versión; segmentación morfológica para 16). **Universal Dependencies v2.7 (2020):** 183 treebanks en 104 idiomas. Se complementan: UD es por token, UniMorph por tipo. [F] [UniMorph 4.0](https://arxiv.org/pdf/2205.03608) · [UD v2](https://arxiv.org/pdf/2004.10643) · [UD+UniMorph](https://arxiv.org/pdf/1810.06743v1.pdf)

### 2.5 Árabe
- **CAMeL Tools** (NYU Abu Dhabi): herramienta en Python para árabe (preprocesado, morfología, dialectos, NER, sentimiento) con un diacritizador por línea de comandos basado en base de datos morfológica. [F] [NYUAD](https://nyuad.nyu.edu/en/research/centers-labs-and-projects/computational-approaches-to-modeling-language-lab/research/morphological-analysis-of-arabic.html) · [docs](https://camel-tools.readthedocs.io/en/latest/cli/camel_diac.html)
- **Problema clave para la letra:** el árabe estándar suele escribirse sin las vocales cortas. Sin diacríticos no se puede saber pronunciación, métrica ni rima con exactitud. Restituirlos es una tarea de investigación propia. [F] [arXiv 2406.05760](https://arxiv.org/pdf/2406.05760)
- **Escansión del *'arud* por ordenador:** existe al menos un trabajo sobre aprendizaje de metros árabes e ingleses con redes recurrentes. **No hay herramienta verificada de uso directo.** [F débil] [arXiv 1905.05700](https://arxiv.org/pdf/1905.05700)

---

## 3. Cómo se calcula la clave de rima por idioma (lo verificado y lo pendiente)

La definición de rima **cambia con la lengua**; el programa debe llevar un módulo por idioma.

| Idioma | Definición verificada | Fuente |
|---|---|---|
| **Español** | Consonante: coinciden todos los sonidos desde la última vocal tónica. Asonante: solo las vocales desde esa vocal. Hay que resolver sinalefa, hiato y acento de la palabra final. | [UNC Charlotte](https://pages.charlotte.edu/rgleaves/wp-content/uploads/sites/664/2014/06/Versification.pdf) |
| **Chino (verso regulado)** | Las líneas pares riman con **una sola rima** en todo el poema; tono llano solo con llano, oblicuo solo con oblicuo; rima agrupada según el sistema Pingshui. | [Wikipedia](https://en.wikipedia.org/wiki/Regulated_verse) |
| **Árabe clásico** | Dísticos con la misma rima en la segunda mitad de cada verso (*qafiya*). Falta detalle de la regla fonética. | [Wikipedia](https://en.wikipedia.org/wiki/Arabic_prosody) |
| **Persa/urdu** | *Qafiya* (rima) seguida de *radif* (refrán que se repite). | [Rekhta](https://rekhta.org/urdu-resources/ghazal-it-s-definition-and-elements) |
| **Inglés** | Rimas perfectas y de familia (estable) frente a remotas/asonancia (inestable), según Pattison. La regla fonética exacta no se verificó aquí. | [Berklee](https://online.berklee.edu/takenote/?p=18154) |
| **Resto** | **[?]** francés, portugués, alemán, italiano, hindi, coreano, ruso, turco, etc.: sin verificar. | — |

---

## 4. Estado de cada idioma (qué hay verificado y qué falta)

| Idioma | Prosodia y colocación del texto | Métrica / formas poéticas | Diccionario / pronunciación | Falta |
|---|---|---|---|---|
| **Inglés** | Hayes y Kaun, corpus de 2.371 canciones (`02`) | Estrofas; pendiente | CMUdict, Datamuse, Brysbaert, wordfreq | léxico de registros y clichés |
| **Español** | Reglas RAE, sinalefa y hiato (`01`) | Romance, soneto, décima, copla (`03`) | Wiktextract, OMW (38.512 synsets en 2019), UniMorph, wordfreq (si está) | normas de concreción, registro por país, silabificador con evidencia |
| **Mandarín** | Mandarín laxo en tono-melodía (`02`) | Verso regulado, rima Pingshui | CC-CEDICT (formato no verificado) | G2P con tonos verificado, léxico emocional nativo |
| **Cantonés** | Correspondencia tono-melodía estricta (`02`) | Verso regulado | **[?]** | todo el léxico |
| **Japonés** | Mora vs. sílaba debatido (`02`) | Haiku (`03`) | JMdict | acento tonal en diccionario, léxico emocional |
| **Árabe** | **[?]** | *'Arud*: 16 metros | CAMeL Tools, diacritización | silabificación, rima fonética, escansión automática verificada |
| **Persa/urdu** | **[?]** | Gacela | **[?]** | todo el diccionario y la prosodia en canto |
| **Hindi** | raga/tala (`02`) | **[?]** | **[?]** | todo |
| **Portugués, francés, alemán, italiano, coreano, ruso, turco, suajili, yoruba y demás** | **[?]** | **[?]** | Wiktextract y OMW cubren parte; espeak-ng pronuncia la mayoría | investigación desde cero |

Regla del programa: **un idioma sin "paquete verificado" no se declara como soportado con calidad de experto**. Se ofrece como beta con la advertencia explícita y se prioriza mejorarlo.

---

## 5. Arquitectura propuesta del "paquete de idioma"

Propuesta de diseño (no hecho de investigación):

```
idioma/
  fonologia        inventario de fonemas, tonos, mora, longitud
  acento           reglas de posición, palabras átonas
  silabas          silabificador con pruebas contra ejemplos
  elisiones        sinalefa, liaison, contracciones
  rima             definición por grados y función clave_de_rima(palabra)
  lexico           lema, IPA, frecuencia, concreción, emoción, registro
  morfologia       flexión (UniMorph) y derivación
  poetica          formas fijas y su metro (con pruebas)
  texto_en_musica  reglas de colocación con evidencia del idioma
  tests            casos reales anotados por nativos
```

Principios:
1. **Cada regla trae sus casos de prueba anotados por hablantes nativos.**
2. **Fuente de verdad en datos**, no en el LLM: el LLM propone, el código valida.
3. **Degradación honesta:** si falta un recurso, el programa lo declara y reduce garantías.
4. **Diccionario vivo:** palabras nuevas, jerga y neologismos se incorporan con revisión humana.

---

## 6. Lagunas pendientes (prioridad)

1. Diccionarios y G2P verificados para: portugués, francés, alemán, italiano, hindi/urdu, persa, coreano, ruso, turco, suajili y otros.
2. Silabificación con evidencia por idioma (en español, inglés, japonés, chino, árabe).
3. Normas de concreción, imaginabilidad y emoción **nativas** (no traducidas) para cada idioma.
4. Diccionarios de registro, jerga y regionalismos (por país).
5. Bases de rimas (RhymeZone/Datamuse tienen inglés; otros idiomas sin verificar).
6. Escansión automática de metros no occidentales (*'arud*, verso regulado chino, métrica sánscrita).
7. Léxico de metáforas y clichés por idioma, construido desde corpus [P].
8. Confirmar versiones y recuentos actuales (OMW, wordfreq, Wiktextract, NRC) en sus páginas oficiales.

<!-- ======================= FIN DE 04_diccionarios_por_idioma.md ======================= -->

---


<!-- ======================= INICIO DE 05_paquetes_de_idioma_verso_y_cancion.md ======================= -->

# ▶ ARCHIVO 05_paquetes_de_idioma_verso_y_cancion.md

# Paquetes de idioma: cómo funciona el verso y la canción en cada lengua

Continuación de `02`, `03` y `04`. Aquí se recoge, idioma por idioma, **cómo se cuentan las sílabas, dónde cae el acento, cómo se rima, qué formas poéticas existen y cómo se coloca el texto sobre la música**, solo con lo que pude contrastar.

Sin temas legales. Fecha: 2026-12-06.

Etiquetas: **[F]** verificado en una página consultada (enlazada; resumen de búsqueda, no lectura completa) · **[M]** conocimiento estándar sin enlace verificado · **[?]** no encontrado · **[P]** por medir con corpus.

Aviso general: muchas fuentes son materiales docentes, Wikipedia o recursos divulgativos. Donde esto ocurre se indica. Ninguna regla de este documento debe codificarse sin una prueba con ejemplos anotados por hablantes nativos.

---

## 0. Cuadro comparativo de la unidad de medida

| Idioma | Unidad que se cuenta en el verso | Papel del acento | Papel del tono | Rima |
|---|---|---|---|---|
| Español | sílaba (con sinalefa) | cuenta hasta la última tónica | no | consonante / asonante desde la última vocal tónica |
| Italiano | sílaba (con sinalefe) | cuenta hasta la última tónica; verso *piano*, *tronco* o *sdrucciolo* | no | ver §3 |
| Portugués | sílaba poética | sílabas tónicas (el decassílabo es de naturaleza yámbica) | no | ABCB frecuente en cordel |
| Francés | sílaba | **no** cuenta acento; sí el *e* mudo | no | pobre / suficiente / rica; masculina y femenina |
| Alemán | acentos (pies) | basado en acento | no | pares (Knittelvers AABB) |
| Ruso | pie (acentual-silábico) | estructura silábico-tónica | no | masculina/femenina **[?]** |
| Turco | sílaba (*hece*) o peso (*aruz*) | **[?]** | no | **[?]** |
| Hindi | mora (*mātrā*) | no es acentual | no | final de dohā |
| Coreano | grupos de 3-4 sílabas | acentual en sijo | no | **[?]** |
| Vietnamita | sílaba | no | **sí** (*bằng* / *trắc*) | sobre sílabas *bằng* |
| Tailandés | **[?]** | **[?]** | **sí** | **[?]** |
| Yoruba | **[?]** | **[?]** | **sí** (3 tonos) | **[?]** |
| Malayo/indonesio | sílaba (8-12) | **[?]** | no | abab en pantun |
| Mandarín / cantonés | carácter (sílaba) | no | **sí** | una rima por poema (verso regulado) |
| Japonés | mora (*on*) | **[?]** | acento tonal | no obligatoria |
| Árabe | letras vocalizadas/no vocalizadas (*'arud*) | no | no | qafiya, igual en cada dístico |
| Persa/urdu | *bahr* (metro) | **[?]** | no | qafiya + radif |

---

## 1. Portugués

- **Medida y formas.** La redondilla mayor, el verso de siete sílabas poéticas, es la forma estándar de la sextilla del cordel brasileño, con rima ABCB. El decassílabo se estudia en períodos históricos (trovadoresco, romántico, decadente y simbolista) y muestra gran variación de ritmo y de acentos, con pocos rasgos fijos aparte de su longitud. Un enfoque generativo (Fabb y Halle) lo trata como de naturaleza yámbica, con acento en sílabas pares. Un tratado del siglo XIX los clasifica por número de sílabas tónicas. [F] [Benjamins](https://www.benjamins.com/catalog/bjl.15.12spa) · [UFMG](https://periodicos.ufmg.br/index.php/relin/article/download/27648/21391/83767) · [SBC](https://sol.sbc.org.br/index.php/eniac/article/download/38764/38537)
- **Escansión por ordenador.** Para el cordel, las herramientas existentes subieron la exactitud del ritmo del 18 % al 75 % al incorporar fonología del Nordeste y detección de rima ABCB; el estado del arte en endecasílabos se cita en 96,23 %. El portugués está poco atendido frente a otras lenguas. Cifras de artículos específicos: tomarlas como indicio. [F] [ICCC26](https://computationalcreativity.net/iccc26/papers/ICCC26_paper_57.pdf) · [ICCC25](https://computationalcreativity.net/iccc25/papers/iccc25-valenca2025experimenting.pdf)
- **No verificado:** reglas de sinalefa/elisión, diferencias entre portugués europeo y brasileño en el conteo, rima en canción popular (samba, bossa nova, sertanejo).

## 2. Francés

- **Cómputo:** el verso se cuenta por sílabas, **no por acento**. Un *e* mudo cuenta como sílaba ante consonante y se elide ante vocal; al final de verso no se cuenta. Metros principales: doce (alejandrino, con cesura central y dos hemistiquios de seis), diez y ocho. El hiato entre palabras se evitaba en la práctica clásica. [F] [Larousse](https://www.larousse.fr/encyclopedie/divers/versification_fran%C3%A7aise/181635) · [Wikipedia, alexandrin](https://Www.Wikipedia.org/wiki/Alexandrin) · [OpenEdition, e muet](https://books.openedition.org/pup/1361)
- **Rima:** femenina (termina en *e* mudo) y masculina; el verso clásico alterna. Calidad: **pobre** (un sonido común, *lit/nid*), **suficiente** (dos, *merci/souci*), **rica** (más de dos, *pari/mari*); algunos añaden la **leonina** (cuatro o más). [F] [Larousse](https://www.larousse.fr/encyclopedie/divers/versification_fran%C3%A7aise/181635)
- **En la canción:** el *e* mudo suele pronunciarse y colocarse como sílaba aparte salvo elisión; en música popular de las últimas décadas puede ser sílaba o no según convenga al ritmo y la melodía; en las melodías de Fauré se critica la "mala prosodia" por desajustes entre el acento musical y el del texto. Guía práctica: *French Lyric Diction: A Singer's Guide*. [F] [MTO](https://mtosmt.org/issues/mto.15.21.3/mto.15.21.3.pau.php) · [OUP](https://academic.oup.com/book/46702)
- **No verificado:** la tradición de la *chanson* concreta (Brassens, Piaf y similares), acento de grupo rítmico en canción.

## 3. Italiano

- **Cómputo:** se cuenta hasta la última sílaba tónica como si fuera la penúltima. El endecasílabo es de 11 sílabas si es *piano*, 10 si es *tronco*, 12 si es *sdrucciolo*; el acento fijo cae en la 10.ª sílaba métrica. **Sinalefe** fusiona vocales contiguas entre palabras; **dialefe** las mantiene separadas. Las normas son históricas, no absolutas (difieren en Petrarca y Dante). [F] [Compendio de métrica](https://www.dilass.unich.it/sites/st06/files/metrica_compendio_studenti.pdf) · [atuttarte](https://www.atuttarte.it/metrica/endecasillabo.pdf)
- **Fuente débil:** materiales docentes y apuntes; la fuente de referencia citada es Beltrami, *Gli strumenti della poesia* (no verificada).
- **No verificado:** rima (tipos y calidad), canción italiana (*canzone d'autore*, ópera y pop).

## 4. Alemán

- **Verso por acentos.** Knittelvers: medieval, cuatro acentos, rima por pares (AABB), sílabas fijas o libres; sobrevive en verso popular y satírico. Alejandrino alemán (Opitz, siglo XVII): yámbico con cesura media, seis acentos, final masculino o femenino; se construye con pies acentuales, a diferencia del francés. Un yambo alemán admite sílaba antes del acento en posición fuerte (*Philosophie*). [F] [Wikipedia, Knittelvers](https://en.wikipedia.org/wiki/Knittelvers) · [Vogt](https://is.muni.cz/el/phil/podzim2004/NJI_04/um/Vers_und_Strophenformen_Vogt.pdf?lang=cs) · [Sound and Metre](https://ojs.utlib.ee/index.php/smp/article/download/smp.2015.2.2.07/7633/9749)
- **No verificado:** colocación del texto en *Lied* y en el pop alemán, tipos de rima y rima pobre, cortes silábicos y compuestos.

## 5. Ruso

- **Sistema silábico-tónico** (siglos XVIII a principios del XX): un acento rodeado de sílabas átonas; metros: yambo, troqueo, dáctilo y trisilábicos. La dominancia del yambo vino de la reforma de los años 1730-1740 (Trediakovski, Lomonósov, Sumarókov), no de la lengua. El troqueo de cuatro pies es el más común en verso trocaico. El yambo ruso no equivale al inglés. [F] [HSE](https://publications.hse.ru/pubs/share/direct/211541263.pdf) · [HSE](https://publications.hse.ru/pubs/share/folder/9ok3i0e4de/171821505.pdf) · [Sign Systems Studies (Lotman)](https://ojs.utlib.ee/index.php/smp/article/download/24864/18900/37453)
- **No verificado:** rima masculina/femenina/dactílica, acento móvil y su efecto en la rima, canción de autor (*avtorskaya pesnya*) y pop.

## 6. Turco

- **Dos sistemas:** *hece* (cómputo de sílabas, cesura fija o *durak*, típico del folclore; ejemplo de koşma de 11 sílabas 6+5; estrofa de cuatro versos) y *aruz* (peso silábico, un metro por poema, tradición escrita del diván). La poesía popular se componía para ser cantada (*türkü*). [F] [elon.io](https://elon.io/grammar/turkish/register/poetic-meter-note) · [Wikipedia](https://en.wikipedia.org/wiki/Ottoman_literature)
- **Existe** trabajo de escansión automática del *aruz* otomano. [F] [arXiv](https://arxiv.org/pdf/2611.12691)
- **No verificado:** armonía vocálica y su efecto en la rima, formas de rima de la *türkü*, ritmos (*usûl*) y su relación con el verso (hay un estudio de Erzurum sin leer).

## 7. Hindi / urdu

- **Medida por moras (*mātrā*).** Sílaba ligera (*laghu*) = 1 mora; vocal larga, diptongo o vocal corta seguida de grupo consonántico = 2. El **dohā** tiene 24 mātrās por verso, divididos 13 + 11, con rima al final de las mitades pares. El verso sánscrito se basa en *laghu/guru* y grupos (*gana*); el métrico hindi combina métrica silábica sánscrita y moraica prácrita-apabhramsa, con agrupaciones rítmicas 3-3-2 y 4-4. [F] [Wikipedia, Mātrika](https://en.wikipedia.org/wiki/M%C4%81trika_metre) · [Kaavyaalaya](https://kaavyaalaya.org/en/hindipoetrystructure2) · [Nagasaki (Tokyo)](https://repository.dl.itc.u-tokyo.ac.jp/record/2008118/files/ggr_045008.pdf) · [NIOS](https://www.nios.ac.in/media/documents/bgp/348English/L23.pdf)
- **Fuentes mixtas:** hay un artículo académico y varios sitios educativos o comunitarios.
- **Urdu:** gacela con *qafiya*, *radif* y *bahr* (ver `03`). El metro urdu se basa en el sistema persa-árabe, no en mātrā; no verificado aquí.
- **No verificado:** colocación del texto en canción (filmi, ghazal cantada, bhajan), tipos de rima en hindi, diccionario y G2P.

## 8. Coreano

- **El sijo** no es de sílabas estrictas: es acentual; una distribución típica de 3-4-4-4 / 3-4-4-4 / 3-6-4-3 es forma ideal, con variación frecuente; según un estudio (*Korea Journal* 2016), lo central es el paralelismo de medias líneas. La prosodia poética tradicional coreana descansa en grupos alternos de tres y cuatro sílabas y la poesía se hacía para cantar. El bloque silábico del hangul no determina por sí solo la ritmicidad: el tiempo se organiza en unidades prosódicas del tamaño de una palabra. [F] [Poets.org](https://poets.org/glossary/sijo) · [Korea Journal](https://www.accesson.kr/kj/v.56/3/113/8408) · [Britannica](https://britannica.com:443/art/Korean-literature) · [UCLan](https://clok.uclan.ac.uk/id/eprint/12400/1/ICPHS0129.pdf)
- **No verificado:** colocación del texto en K-pop (sílabas por nota), mezcla de coreano e inglés, rima en canciones, patrón de sijo en música.

## 9. Vietnamita (tonal)

- **Lục bát** ("seis-ocho"): alterna verso de 6 y de 8 sílabas. Tonos divididos en *bằng* (llano: ngang y huyền) y *trắc* (agudo: sắc, hỏi, ngã, nặng). Patrón base del verso de 6: bằng bằng trắc trắc bằng bằng; del de 8: bằng bằng trắc trắc bằng bằng trắc bằng. La rima cae en sílabas *bằng* y enlaza cada verso con el siguiente; hay rima "rica" y "pobre" por categoría tonal. Fuentes: Wikipedia y presentación universitaria; **no se comprobó con un tratado de prosodia vietnamita**. [F] [Wikipedia](https://en.wikipedia.org/wiki/L%E1%BB%A5c_b%C3%A1t) · [Columbia](https://video.afe.easia.columbia.edu/wp-content/uploads/2025/09/Poetic-Structure-and-Genre-in-The-Tale-of-Kieu-Presentation-PDF.pdf)
- **No verificado:** correspondencia tono-melodía en canción vietnamita (nhạc vàng, V-pop).

## 10. Tailandés (tonal)

- **Tono y melodía:** paralelismo entre tono y altura cantada de alrededor del 90 % en recitado tradicional y del 60-70 % en canciones contemporáneas (dos fuentes coinciden). Los desajustes en el pop afectan sobre todo al tono descendente. Los compositores evitan el movimiento contrario entre tono y melodía sin exigir alineación exacta. Un estudio de 2026 sobre seis éxitos tailandeses aplica el método cantopop "Ling Yi Sei Saam" y halla un patrón de alineación consistente. [F] [Thai-Jo](https://so04.tci-thaijo.org/index.php/mmj/article/view/284689) · [Ladd 2018](https://www.phonetik.uni-muenchen.de/~jkirby/docs/ladd2018tone.pdf) · [Language Log](https://languagelog.ldc.upenn.edu/nll/?p=69330)
- **No verificado:** métrica y rima del *klong*, silabificación tailandesa.

## 11. Yoruba (tonal; tres tonos: alto, medio y bajo)

- La canción exige alto grado de coincidencia entre tono y melodía para que se conserve el significado. En himnos ingleses traducidos al yoruba y cantados con melodías europeas, los traductores que priorizaron melodía y metro produjeron textos difíciles de entender cantados; compositores locales reescribieron las primeras estrofas. El tambor parlante *dùndún* es un sustituto del habla. En poesía oral (*Ìjálá* y *Ẹ̀sà*), la melodía poética determina en gran parte el mapeo tono-melodía pero acomoda la lengua cuando es posible. [F] [Yoruba Studies Review](https://journals.flvc.org/ysr/article/view/131447) · [Frontiers in Communication](https://frontiersin.org/articles/10.3389/fcomm.2022.1029400/full) · [Cambridge](https://www.cambridge.org/core/product/909799F6B46F08DC5CD8B357E1E7DB26/core-reader)
- **No verificado:** ewe, igbo y otras lenguas africanas; rima y forma de la letra del afrobeats, juju o fuji; mezcla de yoruba e inglés (*pidgin*).

## 12. Malayo / indonesio

- **Pantun:** cuarteta con rima abab, versos típicos de 8 a 12 sílabas; dos mitades: *sampiran* (o *pembayang*; imágenes de la naturaleza, poco vínculo lógico) e *isi* (o *maksud*; el significado), unidas por rima y asociaciones sonoras. Variante larga: *pantun enam belas kerat* (16 líneas). El *pantoum* occidental deriva del *pantun berkait*. Fuentes de calidad mixta, con el estudio de Cambridge como referencia. [F] [Cambridge](https://www.cambridge.org/core/books/history-of-classical-malay-literature/poetic-forms-pantun-and-syair/0019E1C050078FFFADF096501095D243) · [Wikiwand](https://wikiwand.com/en/Pantun)
- **No verificado:** *syair*, *gurindam*, colocación del texto en dangdut, pop indonesio.

---

## 13. Complementos de `03`

### 13.1 Tanka
- Cinco líneas con 5-7-5-7-7 *on* (31). El original solía escribirse en una línea. Formas relacionadas: *bussokusekika* (se añade 7 al final) y *sedōka* (5-7-7-5-7-7). Suele haber un giro (*pivot*) hacia la tercera línea que divide el poema en 5-7-5 / 7-7. La posición de la ruptura ha cambiado con las modas. **El *kakekotoba* (palabra bisagra con dos sentidos) no se confirmó como rasgo estándar de la tanka.** [F] [Poets.org](https://poets.org/glossary/tanka) · [Wikipedia, Waka](https://Www.Wikipedia.org/wiki/Waka_poem)

### 13.2 Narratología (lo que la búsqueda sí cubrió)
- **Freytag** (*Die Technik des Dramas*, 1863): pirámide de cinco partes (exposición, acción ascendente, clímax, desenlace, resolución), ampliada con tres momentos (fuerza excitante, fuerza trágica, fuerza del suspense final). **Propp** (*Morfología del cuento*, 1928) inicia la narratología moderna con enfoque temático; **Genette** abre la tradición modal (voz, modo, tiempo). **Campbell** busca una estructura única del mito. [F] [Wikipedia, Narratology](https://Www.wikipedia.org/wiki/Narratology) · [Hamburg LHN](https://www-archiv.fdm.uni-hamburg.de/lhn/node/48.html) · [MasterClass](https://www.masterclass.com/articles/freytags-pyramid)
- **No confirmado en esta búsqueda:** las 31 funciones de Propp, las etapas del monomito y los tipos de focalización de Genette.

### 13.3 Figuras retóricas
- Catálogos de referencia: *Handlist of Rhetorical Terms* de Richard Lanham y los glosarios de la BYU y otras universidades. Las **figuras de repetición** (anáfora = repetición al inicio de cláusulas sucesivas; epístrofe = al final; simploce, clímax) y la **antítesis** (contraste, a menudo en forma paralela) están descritas; **quiasmo y antimetábole** no tienen fronteras claras entre fuentes. **Metonimia, sinécdoque y oxímoron** aparecen listados pero no se obtuvo su definición. [F] [BYU, Schemes](https://rhetoric.byu.edu/Figures/Schemes.htm) · [Wake Forest](https://users.wfu.edu/zulick/300/tropes.html) · [Longwood](https://www.longwood.edu/staff/smithsb/figures.html)
- **Pendiente:** construir el catálogo con ejemplos reales por idioma y fuente primaria.

---

## 14. Reglas de diseño que se deducen (propuesta, no hecho de investigación)

1. **Cada idioma declara su unidad métrica** (sílaba, mora, acento, peso, carácter) y el programa cuenta con esa unidad, **no con sílabas genéricas**.
2. **Idiomas tonales** (mandarín, cantonés, vietnamita, tailandés, yoruba): el módulo de colocación debe **evitar movimiento contrario entre tono léxico y contorno melódico** (consenso de varias fuentes), con tolerancia mayor en mandarín y menor en cantonés o yoruba; la tolerancia exacta se mide con corpus [P].
3. **Idiomas con elisión** (español, italiano, francés, portugués): el módulo de sílabas aplica reglas de sinalefe/liaison/e mudo **antes** de asignar notas.
4. **Idiomas de mora** (japonés, hindi): el verso y la canción cuentan moras; verificar cada regla contra ejemplos.
5. **Formas fijas como plantillas opcionales**: lüshi, lục bát, pantun, gacela, haiku, soneto, dohā, sijo, redondilla; el programa las genera con **comprobadores formales automáticos**, no confiando en el LLM.
6. **Declaración honesta de cobertura:** si un idioma tiene lagunas marcadas [?], el programa avisa al usuario y ofrece solo lo verificado.

---

## 15. Lo que sigue sin investigar

- Idiomas completos: **árabe** (canción, dialectos), **persa**, **hebreo**, **griego** (antiguo y moderno), **polaco**, **neerlandés**, **suajili**, **tagalo**, **bengalí**, **tamil/telugu**, **punjabi**, **sueco y nórdicos**, **finés y húngaro**, **catalán/gallego/euskera**, **quechua y lenguas indígenas americanas**, **maorí y lenguas del Pacífico**, **amhárico**, **zulú/xhosa**, **hausa**, **igbo/ewe**.
- Para cada uno de los ya cubiertos: la rima en canción popular, la colocación del texto sobre la música, el diccionario y el G2P, y las listas de lugares comunes.
- Tradiciones orales y géneros textuales: flamenco, trova, rap en distintas lenguas, canción épica, canto ritual.

---

Nota: la cobertura de los idiomas pendientes de esta sección 15 continúa en `06_mas_idiomas_y_cancion_popular.md`.

<!-- ======================= FIN DE 05_paquetes_de_idioma_verso_y_cancion.md ======================= -->

---


<!-- ======================= INICIO DE 06_mas_idiomas_y_cancion_popular.md ======================= -->

# ▶ ARCHIVO 06_mas_idiomas_y_cancion_popular.md

# Más idiomas y tradiciones, y la canción popular de cada uno

Continuación de `05`. Cubre los idiomas y tradiciones que quedaban pendientes y completa, para los ya tratados, la **rima y la colocación del texto sobre la música en canción popular**.

Sin temas legales. Fecha: 2026-12-06.

Etiquetas: **[F]** verificado en una página consultada (enlazada; resumen de búsqueda, no lectura completa) · **[?]** no encontrado o no verificado · **[P]** por medir con corpus.

Aclaración sobre "todos": existen alrededor de 7.000 lenguas y no es posible investigarlas una a una. Este documento y el `05` cubren **una selección amplia (unas 45 lenguas y tradiciones, de las principales familias y regiones)** con la profundidad que permitieron las fuentes. En la sección 7 hay una tabla maestra con el estado real de cada una y una lista de lo que sigue sin cubrir. Para las lenguas sin estudio, el programa debe apoyarse en el método del `04` (diccionario + fonología + pruebas con nativos) en vez de reglas de memoria.

---

## 1. Oriente Próximo y Asia central

### Persa
- **Cuantitativo, no acentual.** Los metros persas son patrones de sílabas largas y cortas; el mismo metro se usa en todo el poema, con variantes menores permitidas. Los poetas turcos otomanos y urdu del Mogol tomaron los metros persas, no los árabes. [F] [Wikipedia, Persian metres](https://en.wikipedia.org/wiki/Persian_metres)
- **Formas:** *masnavi* (pareados rimados; casi siempre uno de siete metros de 11 sílabas, o de 10 en un caso); *gacela* (una guía describe de 5 a 15 *beyt* con radif y matla'; ver `03`); *rubai* (cuarteta con rima aaba). Britannica indica monorrima en *qasida* y gacela. [F] [Britannica](https://www.britannica.com:443/topic/Islamic-arts/Middle-Period-the-rise-of-Persian-and-Turkish-poetry) · [Iranica](https://www.iranicaonline.org/?p=5944)
- **[?]** rima (*qafiya*) con regla fonética; canción persa pop; colocación del texto en canción.

### Hebreo
- **Poesía bíblica:** se discute si hay métrica regular; el rasgo identificado es el **paralelismo** (equilibrio entre unidades pareadas; el sintético desarrolla la unidad anterior). **Hebreo medieval ibérico:** desde Dunash ben Labrat (siglo X) se adoptó la métrica cuantitativa árabe. Un panorama distingue poesía puramente acentual (Biblia) y poesía cuantitativa (España e Italia medievales). Hebreo moderno: métrica acentual-silábica y norma de rima exacta (una fuente). [F] [Encyclopedia.com](https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/prosody-hebrew) · [Wikipedia, Biblical poetry](https://wikipedia.com/wiki/Hebrew_verse) · [Wikipedia, medieval meters](https://en.wikipedia.org/wiki/List_of_meters_in_medieval_Hebrew_poetry)
- **[?]** letra de canción hebrea moderna, acento y rima.

### Turco, árabe (canción)
- Turco: ver `05`.
- **Árabe canción:** el corpus *Tarab* reúne letras y poesía con etiquetas de dialecto (clásico, árabe estándar moderno, egipcio, del Golfo, levantino, iraquí, sudanés, magrebí); la etiqueta es de clasificación, no de nacionalidad del cantante. El **zéjel** (*zajal*) es poesía oral estrófica en dialecto coloquial, de versificación silábico-acentual, frente al monorrima y cuantitativo de la poesía clásica. Los *maqam* sustentan composiciones e improvisaciones y **no incluyen componente rítmico**. [F] [ACL Anthology, Tarab](https://aclanthology.org/2026.abjadnlp-1.5/) · [arXiv 2603.16601](https://arxiv.org/abs/2603.16601) · [Wikipedia, Zajal](https://www.wikipedia.com/wiki/Zajal)
- **[?]** rima de la *qafiya* en letra cantada y colocación del texto en pop actual.

---

## 2. Asia meridional

- **Sánscrito:** el texto más antiguo conservado es el *Chandah Sutra* de Pingala (aprox. 600-200 a. C.); su sistema de grupos por peso (*gana*) es base de métricas posteriores. [F] [Wikipedia, Chanda](https://en.Wikipedia.com/wiki/Chanda) · [Pingala (PDF)](https://sanskrit.uohyd.ac.in/Algorithms_in_Ancient_India/Material/Pingala.pdf)
- **Bengalí:** métricas de raíz sánscrita, modificadas desde el *charyapada*; en *aksarbrtta* se cuentan sílabas; Tagore reformó el sistema (sílaba cerrada como mora larga; el último pie de cada verso tiene dos sílabas en vez de cuatro, alargadas); *svarabrtta* es la aportación propia del bengalí. El metro bengalí siguió su propio camino y no es comparable sin más al hindi o al urdu. [F] [Banglapedia](https://en.banglapedia.org/index.php/Prosody) · [Tagore sobre prosodia bengalí](https://royalasiaticsociety.org/wp-content/uploads/2023/09/mr-rabindranath-tagore-on-bengali-prosody.pdf)
- **Canarés:** reglas de *Chandombudhi* de Nagavarma I; la prosodia se clasifica en *prāsa* (rima), *yati* (cesura) y *gana* (grupos de sílabas). [F] [Banglapedia / Wikipedia](https://en.wikipedia.com/wiki/Chandas_(poetry))
- **[?]** tamil (*venpa*, *kural*), telugu, punyabí, urdu en canción, métrica de rabindrasangeet.
- **Canción de cine hindi:** la poesía urdu influyó de forma decisiva; los letristas fueron poetas urdu (Sahir Ludhianvi, Kaifi Azmi, Majrooh Sultanpuri, Shakeel Badayuni) y se tomaron rasgos de la gacela (versos repetidos, rimas musicales, metáforas profundas); la mezcla de urdu y hindi marcó tendencia; el *filmi-ghazal* decayó en parte porque la poesía ghazal urdu salió del sistema educativo indio. **No se verificó** la estructura *mukhda/antara*, ni el metro o la rima de la letra de cine. [F] [Hans India](https://www.thehansindia.com/posts/index/Hans/2017-07-30/The-poetic-roots/315598) · [Wikipedia](https://wikipedia.com/wiki/Filmi-ghazal)

---

## 3. Europa

### Griego y latín
- **Griego antiguo:** la métrica es **cuantitativa** (secuencias de sílabas largas y breves; duración fijada por la vocal o el diptongo); el hexámetro dactílico de Homero y Hesíodo (siglo VIII a. C.) admite espondeo en lugar de dáctilo en casi todas las posiciones. **Latín:** métrica cuantitativa con **elisión**; un estudio de Harvard sostiene que el hexámetro latino no es puramente cuantitativo: la cadencia sigue casi estrictamente el acento además del peso. Salvo el verso saturnino y algunos ritmos medievales, toda la métrica clásica griega y latina es cuantitativa. [F] [Wikipedia, Greek and Latin metre](https://en.wikipedia.com/wiki/Greek_and_Latin_metre) · [Britannica](https://www.britannica.com/art/prosody/Quantitative-metres) · [Harvard (DASH)](https://dash.harvard.edu/server/api/core/bitstreams/76b26e64-ec71-4847-8bd6-093c9ee73e8f/content)
- **[?]** griego moderno (verso de quince sílabas, canción demótica, rima).

### Eslavos
- **Polaco:** verso **silábico** (similar al francés): el verso de 9 sílabas (yámbico o coriámbico) es muy común hoy; el endecasílabo con cesura tras la 5.ª; el pentasílabo (*polonik*). Acento fijo en la penúltima: aporta poco a distinguir versos, por eso pesa el cómputo silábico. Las fuentes discrepan sobre cuándo llegó el verso acentual (finales del XVIII o siglo XX). Patrones silábicos de 4 y 7 en canciones populares de la región de Podhale. [F] [Wikipedia, Syllabic verse](https://en.Wikipedia.com/wiki/Syllabic_verse) · [Sound and Metre](https://ojs.utlib.ee/index.php/smp/article/download/smp.2014.1.2.06/7070/8749) · [UW Polon](https://journals.polon.uw.edu.pl/index.php/pfl/article/download/229/166)
- **Checo:** la constante del verso checo es el número de sílabas (el inglés cuenta acentos); acento fijo en la sílaba inicial. [F] [Sound and Metre (Lotman)](https://ojs.utlib.ee/index.php/smp/article/download/24864/18900/37453) · [Wikipedia](https://wikipedia.com/wiki/Accentual_verse)
- **[?]** ucraniano, rumano, serbocroata, búlgaro; rima y canción popular.

### Germánicos y nórdicos
- **Neerlandés:** lengua de acento libre-isócrono; métrica basada en acento; en el Renacimiento adoptó el yambo por influencia francesa; existe una máquina de escansión para neerlandés y un generador de escansión de la Biblioteca Real. [F] [Loquens](https://loquens.revistas.csic.es/index.php/loquens/article/view/13) · [KBNLresearch](https://codeberg.org/KBNLresearch/scansion-generator)
- **Islandés:** las *rímur* combinan **aliteración** (dos palabras aliterantes en versos impares, una en pares, en acentos concretos) y **rima**; la forma básica es la *ferskeytla* (cuarteta abab). Verso edda: líneas aliterativas sin número fijo de sílabas, con cesura. [F] [Wikipedia, Rímur](https://en.Wikipedia.com/wiki/Rimur) · [Wikipedia, Alliterative verse](https://en.wikipedia.org/wiki/Alliterative_verse)
- **[?]** sueco, noruego, danés (tradición de la *visa*, Bellman).

### Uralicos
- **Finés (Kalevala):** tetrámetro trocaico de ocho sílabas con **aliteración** intensa; hay línea normal y línea "rota"; el acento en la primera sílaba favorece el troqueo. Se cree de origen protofínico. Las traducciones al inglés suelen allanar el metro y olvidar la aliteración. [F] [Wikipedia](https://en.wikipedia.org/wiki/Trochaic_tetrameter) · [Finnic Tetrameter](https://core.ac.uk/works/147582203)
- **Húngaro:** acento invariable en la primera sílaba; tendencia trocaica; el verso de sílabas contadas es regional (a lo largo del Danubio) y en el siglo XVI entró un nuevo principio métrico; en el XVIII se formularon reglas cuantitativas. El "metro húngaro tradicional" está poco comprendido según la literatura. [F] [Kerecsenyi](https://sisu.ut.ee/wp-content/uploads/sites/626/256.GS_Kerecsenyi.pdf) · [MTAK](https://real.mtak.hu/170149)

### Lenguas ibéricas minoritarias
- **Euskera: *bertsolaritza*.** Canto improvisado sobre melodías y esquemas de rima fijados; formas habituales: *zortziko* y *hamarreko*, "grande" y "pequeño". Las fuentes **discrepan en el cómputo** (10/8, 7/6, 18, 13), probablemente por cómo miden cada verso; el improvisador **no cuenta sílabas**: la melodía elegida conduce el ritmo. La rima se gradúa en rica y pobre. Un estudio computacional halla que se siguen los cómputos en la mayoría de los casos con cierta flexibilidad silábica. [F] [Gobierno Vasco](https://euskadi.eus/gobierno-vasco/contenidos/informacion/bertsoa/en_1338/bertso01_i.html) · [Bertsozale](https://www.bertsozale.eus/en/bertsolaritza/what-is-a-bertso) · [EKE](https://www.eke.eus/en/kultura/improvisation/basic-technique/rhythm) · [ACL W12-6206](https://preview.aclanthology.org/moar-dois/W12-6206.pdf)
- **Gallego (canción popular):** un estudio sostiene que analizar solo el texto no basta y hay que atender a rasgos melódicos como la fuerza del pulso. [F] [Rhythmica](https://revistas.uned.es/index.php/rhythmica/article/download/13120/12099/20049)
- **[?]** catalán y gallego-portugués medieval (*cantigas*): la búsqueda no devolvió fuentes.

---

## 4. África

- **Suajili:** *utenzi* (forma narrativa; verso de ocho sílabas, sin patrón acentual fijo; rima que recorre toda la epopeya), *shairi* (lírica; estrofas de cuatro versos con rima AAAB; las guías docentes dan ocho sílabas por verso, pero un artículo académico muestra varios metros), *wimbo* (verso de 11 a 16 sílabas; el de 12 con cesura). Un artículo de *Kervan* (2020) sitúa su origen en una mezcla de la poesía yemení *ḥumaynī* y una tradición local (*utumbuizo*). Se recita con entonación rítmica. **Se debe preferir el artículo académico a la guía docente.** [F] [Kervan](https://ojs.unito.it/index.php/kervan/article/download/4463/4676) · [Wikipedia, Utenzi](https://en.wikipedia.org/wiki/Utenzi)
- **Amhárico: *qene*.** Poesía oral improvisada de origen eclesiástico ortodoxo; su recurso central es *sem-ena-werq* ("cera y oro"): el significado superficial (cera) oculta uno más profundo (oro); *wista weira* es una ambigüedad más rara que depende del conjunto. El qene secular criticaba a la autoridad. Se apoya en Donald Levine, *Wax & Gold* (1965), con críticas posteriores. [F] [Wikipedia, Qene](https://en.wikipedia.org/wiki/Qene) · [Springer](https://link.springer.com/article/10.1007/s11841-010-0201-9)
- **Zulú: *izibongo*.** Poesía de alabanza; la repetición es central (paralelismo y encadenamiento; paralelismo triple); problema de delimitar estrofas; función política y social. Estudios antiguos. [F] [UNISA](https://ir.unisa.ac.za/handle/10500/28770) · [Kresse](https://www.polsoz.fu-berlin.de/ethnologie/personen/professorinnen/kresse/artikel/Political_Art_of_Praising.pdf)
- **Yoruba:** ver `05` (tono-melodía estrecho; himnos traducidos; poesía oral).
- **Igbo y ewe:** Ekwueme (1974) es la referencia sobre determinantes lingüísticos de las propiedades musicales igbo; se observa que "-hà" y "kè-" son ambos tonos bajos pero se cantan con alturas distintas, **la melodía no refleja los tonos de forma rígida**; una fuente docente indica que la dirección de intervalos **dentro de las palabras** pesa más que entre palabras. Agawu (1988) estudió el ewe del norte ("Tone and tune"), cuyos resultados no se leyeron. En lenguas kpelle y guro, los tonos de contorno se conservan menos que los de nivel y la melodía refleja tonos de superficie. Un estudio por restricciones sobre cantonés y yoruba halla casos con y sin correlación y que **la carga funcional del tono condiciona el rango de las restricciones**. [F] [Cambridge, Agawu](https://www.cambridge.org/core/journals/africa/article/tone-and-tune-the-evidence-for-northern-ewe-music/A386D61997CED486B12DB4E0069311BB) · [Frontiers](https://www.frontiersin.org/articles/10.3389/fcomm.2021.653747) · [Morehouse](https://news.morehouse.edu/morehouse-faculty/melodic-language-and-linguistic-melodies-morehouse-college)
- **[?]** hausa (*waka*), isicathamiya, afrobeats, highlife, kwaito, amapiano y rumba congoleña: sin fuente.

---

## 5. Américas y Pacífico

- **Quechua y aimara:** el recurso básico es el **paralelismo**, no una prosodia métrica: el artículo de Mannheim se titula "Time, not the syllables, must be counted" ("hay que contar el tiempo, no las sílabas"); la arte verbal aimara usa más el patrón de significado que el de sonidos; una canción aimara analizada muestra los tres tipos de paralelismo (sintáctico, fonológico y léxico). **Huayno:** ritmo binario, estructura estrófica; según una fuente, el primer tiempo se acentúa y sigue con dos cortos. Del *yaraví* no se obtuvo forma. [F] [LIAMES](https://periodicos.sbu.unicamp.br/ojs/index.php/liames/article/download/8660368/23091/80831) · [Cuadernos UCSS](https://cuadernos.ucss.edu.pe/index.php/cl/article/download/6/5) · [Wikipedia, Wayno](https://www.wikipedia.com/wiki/Wayno)
- **Maorí:** una tesis cuestiona que los *mōteatea* tengan estructura métrica común; los tipos son *oriori* (nanas), *waiata tangi* (lamentos) y *waiata aroha* (amor); se valoran la alusión, la metáfora y la imagen; la mayoría de las canciones tradicionales estaban compuestas de antemano y con texto fijo. [F] [Waikato](https://researchcommons.waikato.ac.nz/items/6f46b9c7-00c4-4f22-adf3-a08694cb7a72) · [Te Ara](https://teara.govt.nz/en/traditional-maori-songs-waiata-tawhito/print) · [Oral Tradition (Orbell)](https://journal.oraltradition.org/wp-content/uploads/files/articles/5ii-iii/3_orbell.pdf)
- **Hawaiano:** *mele* es el término para la poesía (palabras, pensamientos, significados literales y metafóricos y recursos poéticos). **Kaona** (significado oculto) no se verificó. [F] [Ethnomusicology Review](https://ethnomusicologyreview.ucla.edu/print/journal/volume/18/piece/698)
- **Tagalo/filipino:** verso organizado por *sukat* (cómputo de sílabas) y *tugma* (rima); el ritmo viene de la alternancia de sonido y no-sonido, no de acento inglés; *tanaga* (cuartetos de siete sílabas, rima AABB, ABAB, ABBA, AAAB, etc.); *awit* (cuartetos de 12 sílabas; *Florante at Laura*, 1838). **Kundiman:** sin datos. Un estudio de corpus de pop filipino halla que las sílabas más prominentes fonológicamente se ponen en notas más largas y fuertes. [F] [UP repositorio](https://repository.mainlib.upd.edu.ph/omekas/files/original/415f0520a7f23b658824286f63beeb55e1049a60.pdf) · [Wikipedia, Tanaga](https://en.wikipedia.org/wiki/Tanaga)
- **[?]** náhuatl, maya, guaraní, mapudungun, lenguas indígenas norteamericanas, aborígenes australianas, samoano, tahitiano, maorí contemporáneo.

---

## 6. Canción popular: rima y colocación del texto en los idiomas ya cubiertos

| Idioma | Lo verificado | Fuente |
|---|---|---|
| **Español** | En canciones tradicionales españolas el primer tiempo del compás **no coincide necesariamente** con sílaba tónica (a diferencia de lo que suele asumirse para el inglés). Rodríguez Vázquez (tesis de Edimburgo, 2007; teoría de la optimalidad): en español la prosodia del habla y del verso **ceden ante el ritmo musical**, mientras que en inglés las tres coinciden casi del todo. Un estudio de 2024 (no centrado en español) halla que los tipos de palabra se alinean con los tipos de pulso, y las sílabas, mucho menos. **Sin datos de pop actual (sílabas por nota).** | [Cambridge](https://www.cambridge.org/core/product/749B69E22EEFE610B29535C6830D4575) · [arXiv 2412.04202](https://arxiv.org/html/2412.04202v1) · [Rhythmica](https://revistas.uned.es/index.php/rhythmica/article/download/13136/12114/20079) |
| **Portugués (Brasil)** | Estudio de Ricci sobre samba y bossa nova: el acento melódico cae con más frecuencia en sílabas tónicas y el acompañamiento lo refuerza; son géneros que **mantienen la prosodia del portugués brasileño**. Carmo Jr.: las palabras cantadas rompen a menudo las reglas fonológicas; **añadir sílabas** es común en canciones. | [Repositorio](https://repositorioslatinoamericanos.uchile.cl/handle/2250/1326432) · [UNESP](https://periodicos.fclar.unesp.br/alfa/article/download/14845/17916/75788) · [Treece](https://kclpure.kcl.ac.uk/ws/files/110437233/Treece._Language_in_song.pdf) |
| **Inglés** | Hayes y Kaun y el corpus de 2.371 canciones (`02`). | [UCLA](https://linguistics.ucla.edu/people/hayes/BrownMinicourse/HayesSwarthmorePresentation.pdf) |
| **Coreano (K-pop)** | **Cambio de código** coreano-inglés: la mayoría de casos entra en pocas categorías (modelo del lenguaje matriz de Myers-Scotton; ~15.000 palabras de las listas de Melon de 2022 y 2023); el cambio intraoracional domina y las interjecciones son la clase de palabra más frecuente; un conjunto 2017-2025 no halla diferencias por género; los compositores usan el inglés para ritmo, rima y musicalidad; el inglés ha crecido. Se adapta el acento inglés al ritmo silábico coreano. **Sin datos de sílabas por nota ni de métrica.** | [BYU](https://scholarsarchive.byu.edu/asj/vol10/iss1/4) · [arXiv 2509.23197](https://arxiv.org/html/2509.23197v1) · [UCLA](https://languagedlife.ucla.edu/?p=3592) · [Cambridge](https://www.cambridge.org/core/product/72B36CA7AB1660F8E20082D4D7DB2154/core-reader) |
| **Japonés (J-pop)** | 15,0 % de los términos y 11,4 % de los tipos eran ingleses en las 100 canciones más vendidas de 2013; se usa inglés para sentimientos y adjetivos; las duraciones sucesivas son menos contrastivas en la música popular japonesa que en la inglesa (efecto pequeño pero significativo, acorde con una lengua de moras). | [ANLP 2015](https://www.anlp.jp/proceedings/annual_meeting/2015/pdf_dir/D6-4.pdf) · [SDHPI 2003](https://mcg.uva.nl/mcg-2023/papers/SDHPI-2003.pdf) |
| **Francés** | `05`: el *e* mudo se coloca como sílaba salvo elisión; más libre en pop. | `05` |
| **Árabe** | Ver §1. | — |
| **Hindi / urdu** | Ver §2. | — |
| **Alemán, italiano, ruso, turco, mandarín, cantonés, vietnamita, tailandés** | Colocación de texto en canción popular: **[?]** salvo lo de `02` y `05` sobre tonos. | — |

---

## 7. Tabla maestra de cobertura

Escala: **A** reglas y formas con varias fuentes; **B** reglas básicas con alguna fuente; **C** solo una tradición o dato suelto; **—** nada.

| Idioma / tradición | Verso y métrica | Rima | Canción popular | Diccionario/G2P | Nivel |
|---|---|---|---|---|---|
| Español | A | A | B | B | A |
| Inglés | B | B | A | A | A |
| Portugués | B | C | B | C | B |
| Francés | A | A | B | C | A |
| Italiano | B | — | — | C | B |
| Alemán | B | — | — | C | B |
| Ruso | B | — | — | C | B |
| Polaco | B | — | C | C | B |
| Checo | C | — | — | C | C |
| Neerlandés | B | — | — | B | B |
| Islandés | B | B | — | C | B |
| Finés | B | — | — | C | B |
| Húngaro | B | — | — | C | B |
| Euskera | B | B | B | C | B |
| Turco | B | — | C | C | B |
| Árabe | A | B | C | B | B |
| Persa | B | C | — | C | B |
| Hebreo | B | C | — | C | B |
| Griego antiguo / latín | B | — | — | C | B |
| Hindi | B | C | C | C | B |
| Bengalí | C | — | — | C | C |
| Canarés | C | C | — | C | C |
| Mandarín | A | A | B | B | A |
| Cantonés | B | A | B | — | B |
| Japonés | B | — | B | B | B |
| Coreano | C | — | C | C | C |
| Vietnamita | B | B | — | C | B |
| Tailandés | — | — | B | C | C |
| Malayo/indonesio | B | B | — | C | B |
| Tagalo | B | B | B | C | B |
| Suajili | B | B | — | C | B |
| Yoruba | B | — | B | C | B |
| Igbo y ewe | — | — | C | C | C |
| Amhárico | C | — | — | C | C |
| Zulú | C | — | — | C | C |
| Quechua / aimara | C | — | C | C | C |
| Maorí / hawaiano | C | — | C | C | C |
| Catalán, gallego, hausa, sueco, noruego, danés, tamil, telugu, punyabí, ucraniano, rumano y el resto | — | — | — | — | — |

Los niveles reflejan **cantidad de fuentes encontradas**, no la calidad de las lenguas ni su riqueza poética.

---

## 8. Reglas para el programa

1. **Cobertura declarada.** Cada idioma muestra su nivel. Por debajo de B, el programa avisa de que opera con reglas generales sin verificación y no promete calidad de experto.
2. **Aprender de datos locales.** Para lenguas sin estudios, el programa construye su perfil prosódico midiendo un corpus propio de canciones con apoyo de hablantes nativos, en vez de importar reglas de otra lengua.
3. **La melodía y el idioma negocian.** En varias lenguas la prosodia cede ante el ritmo musical (español) o ante la melodía (mandarín, yoruba hasta cierto punto); en otras el tono manda (cantonés, tailandés, vietnamita). El programa debe tener **un parámetro de rigidez prosódica por idioma**, medido y no supuesto.
4. **Tradiciones de paralelismo** (quechua, aimara, zulú, hebreo bíblico, qene): la estructura se basa en el significado y la repetición, no en conteo silábico. Las formas de entrada del programa no pueden asumir solo "versos de N sílabas".
5. **Improvisación guiada por melodía** (bertsolaritza): la plantilla es la melodía, no la cuenta de sílabas.
6. **Variantes de código mixto** (K-pop, J-pop, pop filipino): el programa debe poder mezclar idiomas dentro de la misma línea con reglas de adaptación fonológica.

---

## 9. Lo que sigue sin cubrir

- Todas las lenguas marcadas "—" en la tabla y los miles de lenguas no listadas.
- Rima fonética por idioma casi en todos los casos.
- Datos de **sílabas por nota** y alineación acento-pulso en pop actual para casi todos los idiomas (el único corpus encontrado es de inglés; hay trabajos parciales sobre español, portugués, filipino y japonés).
- Diccionario y pronunciación por idioma: ver `04`, que sigue vigente.
- Lectura de fuentes primarias: todo lo [F] es de segunda mano.

<!-- ======================= FIN DE 06_mas_idiomas_y_cancion_popular.md ======================= -->

---


<!-- ======================= INICIO DE 07_oficio_del_compositor_como_se_crea_una_cancion.md ======================= -->

# ▶ ARCHIVO 07_oficio_del_compositor_como_se_crea_una_cancion.md

# El oficio: cómo crea una canción un compositor humano experto

Este es el documento central. Recoge **las técnicas concretas que usan los compositores profesionales para escribir letra, melodía, armonía y estructura, y cómo trabajan**, en el orden en que se hace. Los idiomas (`04`, `05`, `06`) son un anexo técnico; esto es el oficio.

Sin temas legales. Fecha: 2026-12-06.

Etiquetas: **[F]** verificado en una página consultada (enlazada; son resúmenes de búsqueda, no lectura de la obra completa) · **[D]** diseño mío para el programa (propuesta, no hallazgo) · **[?]** no encontrado · **[P]** por medir con corpus. Cuando una fuente es débil (blog, Wikipedia, divulgación), se avisa.

---

## 0. Actitud de oficio: herramientas, no reglas (con una excepción)

Pattison (Berklee): "en composición solo hay herramientas, no reglas", con **una excepción: la prosodia**. [F] [Berklee Online](https://online.berklee.edu/takenote/?p=18154)

Consecuencia para el programa [D]: casi todo lo que sigue son **herramientas con efecto conocido**, que el compositor elige por intención. El programa no debe imponerlas como reglas. Solo la prosodia (§6) es restricción dura.

---

## 1. El punto de partida: qué idea o elemento arranca la canción

- Una canción suele empezar por **un solo elemento que atrapa antes que los demás**: una melodía con acordes, solo acordes, una línea de letra o un concepto (Andrea Stolpe, Berklee, compositora de plantilla en Nashville desde 1998). El groove y los acordes escritos primero ya establecen un rango emocional para los personajes. [F] [Berklee Online](https://online.berklee.edu/takenote/how-to-write-a-song/) · [Stolpe](https://online.berklee.edu/takenote/author/andrea-stolpe/)
- **Título primero.** La mayoría de los compositores de Nashville empieza la letra eligiendo un título. [F] [BMI](https://www.bmi.com/news/entry/tips-for-supporting-your-song-title)
- Para fijar la intención de cada línea: examinar la letra línea por línea, identificar la **intención** detrás de las palabras y explorar opciones melódicas que la amplíen (Stolpe). [F] [Negative White](https://www.negativewhite.com/maintaining-creativity-as-a-songwriter-part-3-melody/)
- **[D]** El programa debe aceptar cualquiera de estos puntos de entrada (título, línea, progresión, melodía, concepto, groove) y completar el resto, en vez de imponer un orden único.

---

## 2. Reunir materia prima: escritura de objetos y detalle sensorial

- **Object writing** (Pat Pattison, *Writing Better Lyrics*, 1995, según una fuente): se describe un objeto a través de los sentidos con asociación libre limitada a lo sensorial. Los sentidos: vista, oído, olfato, tacto, gusto, **más dos**: el *orgánico* (sensaciones internas del cuerpo ante el objeto) y el *kinestésico* (posición y relación del cuerpo con el mundo). Se hace con tiempo limitado. *Songwriting Without Boundaries* (2011) organiza retos de 14 días con más de 150 consignas sensoriales. [F] [MasterClass](https://www.masterclass.com/articles/object-writing) · [Berklee Online](https://online.berklee.edu/courses/songwriting-tools-and-techniques) · [Writer's Digest](https://writersdigest.com/wd-books/songwriting-without-boundaries)
  - Aviso: una fuente atribuye el término a Pattison con reserva ("se cree que acuñó").
- **El detalle sensorial vuelve vivas las letras simples.** [F] [Berklee Online](https://online.berklee.edu/takenote/how-to-write-a-song/)
- Para letras emocionales: pensar un objeto que provoque la emoción y escribir sobre él sensorialmente (Stolpe). [F]
- Un curso comercial resume la letra en "las 5 S": simplicidad, historia (*story*), sentidos, especificidad y subtexto (fuente débil: Skillshare). [F débil] [Skillshare](https://www.skillshare.com/en/classes/level-up-your-lyric-writing-a-creative-guide-to-songwriting-like-a-pro/750041165?via=browse)
- **[D]** El programa debe ejecutar una fase de **banco de materiales** (listas sensoriales de objetos y escenas) antes de escribir versos, y exigir al usuario detalles propios cuando los haya.

---

## 3. Elegir el punto de vista y la distancia

- **Primera persona:** el cantante habla como personaje (yo, mí, nosotros). **Segunda:** se dirige al personaje (tú). **Tercera:** el cantante es narrador externo (él, ella, ellos). BMI advierte de que mezclar puntos de vista en una canción no suele funcionar bien, con excepciones (en "Attention" de Charlie Puth, versos en primera y estribillos en segunda). [F] [BMI](https://bmi.com/news/entry/which-point-of-view-is-best-for-your-song)
- **Distancia de cámara:** Pattison compara el punto de vista con una cámara: de plano general a primer plano. Primera persona = conciencia privada; segunda = coloca al oyente en el papel del protagonista. [F] [iZotope](https://www.izotope.com/en/learn/songwriting-basics-choosing-the-right-point-of-view) · [Berklee, dirección directa](https://online.berklee.edu/takenote/direct-address-in-songwriting-writing-lyrics-that-feel-like-conversations/)
- El curso Lyric Writing 2 de Berklee incluye el **narrador no fiable**, el punto de vista mixto y "los cuatro tipos de tú". [F] [Berklee Online](https://online.berklee.edu/courses/lyric-writing-2)
- **[D]** El programa guarda el punto de vista como parámetro y comprueba **consistencia de pronombres** y de referente (los resúmenes de reescritura coinciden en que es un error frecuente; ver §10).

---

## 4. Construir la forma de la letra: estabilidad y movimiento

Herramientas de Pattison (fuentes secundarias; verificar en el libro, caps. de forma): [F] [Sound on Sound](https://www.soundonsound.com/techniques/pat-pattison-writing-better-lyrics) · [Berklee Online](https://online.berklee.edu/takenote/?p=18154) · [American Songwriter](https://americansongwriter.com/lyrically-speaking-putting-nothing-together/)

1. **Primero la idea: ¿estable o inestable?** Luego se construye esa sensación con la forma. Es raro que toda una canción sea solo estable o solo inestable.
2. **Longitud de línea:** líneas de igual longitud transmiten equilibrio; longitudes desiguales hacen que el oyente se mueva.
3. **Esquema de rima:** ABAB se siente estable; ABBA inestable (ejemplo de la entrevista).
4. **Tipo de rima:** rima perfecta y de familia apoyan significado resuelto; tipos remotos (asonancia, consonancia) apoyan significado sin resolver.
5. **Número de líneas:** un número impar se lee inestable y una pizca de inestabilidad atrae la atención.
6. **Contraste entre secciones:** conviene que las secciones tengan estructuras distintas. Hay un contraejemplo comentado: en "Nothing" el puente tiene la misma longitud de línea y esquema de rima que los versos. Es decir, **el contraste es una elección, no una ley**.
7. Los capítulos del libro: longitud de línea, ritmo, esquema de rima, tipos de rima, "Estabilidad frente a inestabilidad", "El movimiento crea la emoción" y "El número de líneas: equilibrar o no".

**[D]** Cada sección lleva una etiqueta de estabilidad objetivo y el programa comprueba que longitud de línea, rima y número de líneas la respalden.

---

## 5. Dar función a cada sección

Síntesis de varias fuentes de oficio (Berklee/Stolpe, BMI, American Songwriter, Rolling Stone):

| Sección | Función | Fuente |
|---|---|---|
| **Verso** | Responde quién, qué, cuándo y dónde; conduce al estribillo y al título. | [Berklee (Stolpe)](https://online.berklee.edu/takenote/?p=13951) · [BMI](https://www.bmi.com/news/entry/tips-for-supporting-your-song-title) |
| **Pre-estribillo (*lift*)** | Acumula tensión y empuja melódica y líricamente al estribillo. | [American Songwriter](https://americansongwriter.com/songwriter-u-the-job-of-each-part-of-a-song/) |
| **Estribillo** | Responde el *por qué*; contiene el título como foco; es el punto emocional alto. | [Berklee Online, Writing Hit Songs](https://online.berklee.edu/courses/songwriting-writing-hit-songs) |
| **Puente** | Contraste con el resto. | `01` |

Más herramientas verificadas:
- **Contraste, "la gran palabra" de la composición** (Stolpe). Truco de Berklee: escribir en el verso **lo opuesto al título**, de modo que el estribillo revele el pago. [F] [Berklee Online](https://online.berklee.edu/takenote/?p=13951)
- **Repetición del título:** Ralph Murphy (citado por Rolling Stone) observa que los éxitos de **country** repiten el título entre tres y siete veces. Es una observación de un género, no una ley universal. [F] [Rolling Stone](https://www.rollingstone.com/music/music-news/how-to-write-a-country-song-240961/)
- **Pintura de palabras** (*word painting*): en "Friends in Low Places", al cantar *low* en el estribillo, Garth Brooks va a una nota grave (ejemplo de Berklee). [F] [Berklee, prosodia](https://www.berklee.edu/berklee-now/news/berklee-riffs-natural-music-in-language)
- Las fuentes **discrepan** en si un pre-estribillo es obligatorio (ver `01`).

---

## 6. Prosodia: la única restricción dura

- Las sílabas fuertes van en tiempos fuertes y las débiles en tiempos débiles: suena natural. Lo contrario suena forzado. Un contraejemplo descrito: sílabas poco acentuadas en tiempos fuertes con notas largas y sílabas acentuadas cortas en tiempos débiles resulta difícil de cantar e incómodo de oír. [F] [Berklee](https://www.berklee.edu/berklee-now/news/berklee-riffs-natural-music-in-language) · [Ableton, ritmo de la letra](https://makingmusic.ableton.com/the-rhythm-of-lyrics) · [Guitar World](https://www.guitarworld.com/acoustic-nation/acoustic-nation-songwriting-steps-power-prosody)
- Una melodía con buena prosodia no asigna notas largas ni tiempos fuertes a sílabas insignificantes. [F] [Wikipedia, Prosody (music)](https://en.Wikipedia.com/wiki/Prosody_(music))
- El curso de Berklee enseña a identificar sílabas acentuadas y no acentuadas y notas acentuadas en tiempos débiles. [F] [Berklee Online](https://online.berklee.edu/courses/lyric-writing-writing-lyrics-to-music)
- Más allá del acento: la prosodia también es coherencia entre **significado y música** (la palabra *low* en nota grave; ver §5).
- **[D]** Es el único chequeo "duro" del programa: revisión sílaba por sílaba contra la melodía. Cada idioma lo aplica con su unidad (`05`, `06`).

---

## 7. Melodía: motivo, repetición, contraste, contorno

- **Motivo:** la unidad básica de la melodía; unas pocas notas o uno o dos compases. Verso y estribillo suelen tener motivos distintos. [F] [Berklee Online, melodía](https://online.berklee.edu/takenote/simple-tools-for-better-melodies/)
- **Repetición:** Stolpe sostiene que los compositores usan poca repetición y varían tanto la melodía que el oyente no capta cuál es. [F] misma fuente.
- **Contraste por ritmo:** notas cortas y más silencios en el verso; notas largas en el estribillo. [F] misma fuente.
- **Carácter de la melodía:** según Jack Perricone, depende de su estructura rítmica, su contorno, su composición tonal y su contenido de intervalos; vigilar que el rango de una sección no cambie demasiado rápido. [F] [Berklee Online](https://online.berklee.edu/takenote/simple-tools-for-better-melodies/)
- **Estribillo más agudo y más simple:** una guía universitaria propone que el estribillo use alturas más altas o más bajas que el verso, y que sea más simple, con frases cortas y repetitivas. Es sugerencia, no regla de Berklee. [F débil] [Paradise Valley libguide](https://paradisevalley.libguides.com/MUC140/melody-writing-dev)
- Cursos de Berklee: "Secciones en contraste: verso/pre-estribillo/estribillo" y "el estribillo como punto emocional alto". [F] [Berklee Online](https://online.berklee.edu:443/courses/songwriting-melody)
- Datos de gusanos de oído y contorno: `01`.
- **[D]** El programa debe puntuar: claridad del motivo, grado de repetición, contraste rítmico entre secciones, rango, contorno y saltos, contra distribuciones medidas por estilo [P].

---

## 8. Armonía: color, tensión y ritmo armónico

### Color armónico
- **Acordes prestados** (intercambio modal): se toman del tono o modo paralelo; añaden color sin perder el centro tonal. Descripciones de oficio: **♭VII** = empuje de rock (modo mixolidio); **♭VI** = cambio de escena, oscuro y panorámico, inquieto; **iv menor en tonalidad mayor** = agridulce y nostálgico (p. ej., F → Fm → C). Demasiados acordes prestados difuminan la tonalidad. Fuentes divulgativas: tratar las asociaciones emocionales como convenciones de oficio, no como hechos medidos. [F débil] [Guitar World](https://www.guitarworld.com/lessons/how-to-borrow-chords-from-a-parallel-minor-key-and-lend-your-songs-a-bittersweet-edge) · [Disc Makers](https://blog.discmakers.com/2021/02/add-drama-with-a-flat-six-chord/) · [MusicRadar](https://www.musicradar.com/how-to/songwriting-basics-borrowed-chords)
- Datos medidos de progresiones: Hooktheory y de Clercq-Temperley en `01` y `02`.

### Ritmo armónico (cuántos acordes y cada cuánto)
- Ritmo armónico = velocidad de cambio de acorde respecto a las notas de la melodía. Cambios rápidos suelen aumentar la energía percibida: verso con un acorde por compás y estribillo con dos eleva el estribillo. [F] [Secrets of Songwriting](https://www.secretsofsongwriting.com/2020/01/13/pacing-your-chord-changes-to-create-musical-energy)
- Un cambio de patrón armónico también levanta: el estribillo de "Smells Like Teen Spirit" pasa de i–iv en el verso a v–iv, lo que da nueva energía. [F] [Soundfly](https://flypaper.soundfly.com/write/where-did-all-the-chords-go/)
- Mantener un ritmo armónico regular varios compases y luego **alargar un acorde más de lo esperado** retiene al oyente en ese instante. [F] [Berklee, Harmonic Rhythm](https://www.berklee.edu/node/2474896)
- Duraciones asimétricas (por ejemplo, un tiempo para un acorde y tres para el siguiente) funcionan bien en patrones de cuatro, seis u ocho acordes (Shane Adams, Berklee). [F] [Berklee Online](https://online.berklee.edu/takenote/video-tutorial-8-songwriting-tips-with-shane-adams/)

### Teoría de apoyo para la armonía de canción
- Funciones, cadencias, dominantes secundarias, conducción de voces: `01` y `02` (Fux, Open Music Theory, manuales).
- Libro con teoría de acordes pensada para compositores: *Tunesmith* de Jimmy Webb (capítulos de letra, forma, progresión y melodía; la parte armónica exige vocabulario musical); un lector menciona tríadas, inversiones y acordes *sus*. [F] [Hachette](https://www.hachettebookgroup.com/titles/jimmy-webb/tunesmith/9781401305680/) · [Goodreads](https://www.goodreads.com/book/show/614772)

---

## 9. Hooks: qué son y qué tipos hay

- Burns (1987), "A Typology of 'Hooks' in Popular Records" (*Popular Music* 6): parte de la definición de hook como parte recurrente de una canción; usa a Kasha y Hirschhorn, para quienes los hooks son el fundamento de la composición comercial: **un ritmo que empuja, una melodía que se pega y una letra que avanza el drama**; puede ser incluso un sonido no léxico (*da doo ron ron*). Separa elementos textuales y no textuales (interpretación y producción). Trabajos posteriores amplían a hooks melódicos, rítmicos, armónicos e instrumentales. **El detalle exacto de las categorías no se verificó.** [F] [Cambridge, Burns](https://resolve.cambridge.org/core/journals/popular-music/article/abs/typology-of-hooks-in-popular-records/865047E7758CFBF25D9CD24D09FA454F)
- En revisión, los hooks merecen la mirada más estricta: el éxito puede depender de una línea o frase melódica que provoque reacción (BMI). [F] [BMI](https://www.bmi.com/news/entry/the_art_of_rewriting_songs)
- **[D]** El programa debe poder declarar uno o más hooks por canción (melódico, rítmico, de letra, de sonido) y verificar que aparecen donde corresponde y con la repetición adecuada.

---

## 10. Reescribir y editar (donde se hace la calidad)

Consenso de varios artículos de oficio (BMI, American Songwriter, SongTown, Sonicbids, Hypebot): [F] [BMI](https://www.bmi.com/news/entry/the_art_of_rewriting_songs) · [American Songwriter](https://americansongwriter.com/songwriter-u-art-of-revision/) · [SongTown](https://songtown.com/on-songwriting/how-to-master-the-art-of-rewriting-lyrics/) · [BMI, ¿terminada?](https://bmi.com/news/entry/are-you-sure-your-song-is-finished)

1. **Diagnosticar antes de reescribir:** ¿el estribillo es memorable?, ¿la letra es genérica?, ¿el puente está desconectado? Cambiar solo lo que falla.
2. **Escribir dos o tres versiones** de la sección problemática y compararlas; no conformarse con la primera revisión.
3. **Separar sombreros:** creador al escribir, editor al reescribir; estar dispuesto a soltar un título, una línea o una melodía que no funciona.
4. **Lista de comprobación recurrente:** credibilidad, **consistencia de pronombres** y de quién es "tú", saltos de tiempo, falta de trasfondo, claridad del cantante.
5. **Mirar los hooks con más rigor.**
6. **Saber cuándo parar:** el exceso de edición puede perder el destello inicial; una publicista citada en BMI dice que la canción está lista cuando sus autores lo dicen.
7. **Pedir opinión externa.**

---

## 11. Cómo trabajan los profesionales (hábitos)

- Estudio de entrevistas del pódcast *Sodajerker on Songwriting* (más de 270 episodios): los compositores profesionales usan **muchas técnicas diferentes**, y el consenso más claro es **aplicarlas de forma consistente para ser productivos**. [F] [Barber, BCU](https://pureportal.bcu.ac.uk/en/publications/professional-songwriting-techniques-a-range-of-views-from-the-sod/)
- Colaboración: estudio con 17 episodios de compositores que escriben para y con artistas; **modos de colaboración** útiles para sacar las canciones. [F] [Herbst et al.](https://www.open-access.bcu.ac.uk/16147/1/The%20Benefits%20of%20Collaborative%20Popular%20Music%20Songwriting%20-%20A%20Spectrum%20of%20Artist-Songwriter%20Involvement.pdf)
- Aprendizaje: en Nashville, los compositores aprenden por vías formales e informales; sesiones de coescritura observadas etnográficamente. [F] [MSU, tesis](https://d.lib.msu.edu/etd/4442/FULL_TEXT/view)
- Los campamentos de composición añaden roles definidos, tiempo limitado y competencia (`01` y `03`).
- **No se verificó** el contenido de los capítulos de Zollo, Webb o Perricone; solo su existencia y descripciones.

---

## 12. Estructura en el tiempo (datos de listas de éxitos, con cautela)

- **Tiempo hasta el primer estribillo (Hit Songs Deconstructed, top 10, 2014):** del 0:42 en el T2 al 0:33 en el T3; el porcentaje de canciones con primer estribillo después de 1:00 cayó al 5 % (T3 de 2014). Los éxitos de Taylor Swift (2008-2023) tardan de media 42 s en llegar al primer estribillo, con tendencia a reducirse. Casi todas las canciones tienen tres estribillos, con puente. [F] [HSD](https://reports.hitsongsdeconstructed.com/articles/hit-song-choruses/) · [HSD, Swift](https://hitsongsdeconstructed.com/wp-content/uploads/2024/04/The-Taylor-Swift-Evolution-Structure.pdf)
- Un estudio académico halla un efecto **pequeño pero significativo** del streaming en la hora de inicio del estribillo. [F] [eScholarship](https://escholarship.org/content/qt6wh2n829/qt6wh2n829.pdf)
- Afirmaciones sobre posestribillos "casi duplicados a 50 %" vienen de una nota divulgativa de 2019: **no usarlas como dato**.
- Estas cifras describen listas de éxitos de un periodo; **no son leyes** y deben cargarse por género y año [P].

---

## 13. Flujo de trabajo de un compositor experto (lo que el programa debe imitar)

**[D]** Propuesta de diseño basada en lo anterior.

1. **Intención:** qué se quiere hacer sentir y por qué; elegir título, hook y emoción (valencia × activación + categoría fina; `01`).
2. **Punto de partida abierto:** título, línea, groove, progresión o melodía.
3. **Banco de materiales:** escritura de objetos con siete sentidos; detalles específicos y concretos.
4. **Punto de vista y distancia de cámara.**
5. **Mapa de secciones con función y estabilidad** (§4, §5).
6. **Armonía y ritmo armónico** con arco de energía por sección (§8).
7. **Melodía:** motivos, repetición, contraste rítmico y de registro entre secciones (§7).
8. **Letra sobre melodía con prosodia comprobada** (§6).
9. **Hooks verificados** (§9).
10. **Primera revisión:** diagnóstico; dos o tres versiones de lo que falla (§10).
11. **Lista de comprobación final:** pronombres, tiempo, especificidad, cliché, prosodia, consistencia metafórica.
12. **Humano en el bucle** para juzgar y elegir.

---

## 14. Tipos de rima como herramienta de estabilidad

Fuentes secundarias (divulgación y descripciones del libro); la fuente primaria es *Songwriting: Essential Guide to Rhyming* de Pat Pattison (Berklee Press; 1.ª ed. 1991, 2.ª ed. 2014), que trata rima perfecta e imperfecta, rima interna, rima aditiva y sustractiva y relaciones fonéticas (oclusivas, fricativas, nasales). Una reseña lo describe como una **escala de rima** que clasifica los tipos por su nivel de estabilidad, como los acordes. [F] [Hal Leonard](https://www.halleonard.com/product/124366/pat-pattisons-songwriting-essential-guide-to-rhyming-2nd-edition) · [J.W. Pepper](https://www.jwpepper.com/songwriting-essential-guide-to-rhyming-5879333/p) · [Goodreads](https://www.goodreads.com/book/show/22654633)

| Tipo | Qué es (según fuentes secundarias) | Efecto |
|---|---|---|
| **Perfecta** | Coinciden la vocal tónica y las consonantes finales. | Máximo cierre. |
| **De familia** | Misma vocal; la consonante final es afín (*primas* de la perfecta). | Cierre algo menor. |
| **Aditiva / sustractiva** | A una palabra se le añade o quita una consonante final (*feels* / *steals*, *wheels*). | Cierre parcial. |
| **Asonancia** | Coinciden las vocales tónicas, difieren las consonantes finales. Puede acercarse a la de familia si las consonantes son afines. | Inestable o sin resolver. |
| **Consonancia** | **Definición no confirmada** en estas fuentes. | — |

Fuente de divulgación: [iZotope](https://www.izotope.com/en/learn/5-types-of-rhymes-you-can-use-in-your-song) · [American Songwriter, entrevista](https://americansongwriter.com/q-and-a-on-rhyme-with-pat-pattison). El ranking de fuerza (perfecta > de familia > aditiva/sustractiva > asonancia) es de estas fuentes; **su formulación exacta en el libro no se verificó**.

**[D]** El programa guarda cada par de rima con su tipo y lo contrasta con la estabilidad pretendida de la sección (§4).

---

## 15. Tipos de canción según su función y enfoque

Fuentes de calidad desigual (Wikipedia, cursos universitarios, notas de oficio). [F] [Wikipedia, Song](https://en.Wikipedia.com/wiki/Song) · [Wikipedia, Protest song](https://www.Wikipedia.com/wiki/Protest_song) · [American Songwriter, story songs](https://americansongwriter.com/songwriter-u-story-songs/) · [Robin Frederick](https://robinfrederick.com/writing-songs-of-social-commentary/)

- **Canción de historia** (*story song*): narrativa, normalmente en tercera persona; dos clases modernas: la **épica de muchos versos** y la **historia compacta**.
- **Canción de amor:** romance, enamoramiento, desamor; casi siempre desde el punto de vista de un cantante con el que se simpatiza.
- **Canción de protesta:** ligada a movimientos sociales; Denisoff distingue "magnética" y "retórica" (mensaje político directo); permite elegir entre una gran variedad de personajes y puntos de vista.
- **Lamento:** tradicionalmente por una muerte; el uso moderno se amplía a duelo político, social o ambiental.
- **Himno:** patriótico o ceremonial.
- **Tipos populares y folclóricos:** baladas, nanas, canciones de amor, de duelo, de baile, de trabajo y rituales.
- **Ciclo de canciones:** conjunto que cuenta una historia emocionalmente compleja sin mucho argumento.
- **[?]** no hay una clasificación única aceptada. **[D]** El programa debe tratar el "tipo" como entrada del brief, no como categoría cerrada, y ofrecer plantillas de enfoque (punto de vista, grado de narración, uso de personajes) para cada una.

---

## 16. Títulos

- BMI afirma que el título y el concepto sostienen toda la letra y estima que **alrededor del 95 % de las letras de Nashville parten de un título** (cifra de un artículo de BMI, no un estudio). [F] [BMI](https://www.bmi.com/news/entry/finding_great_song_titles_and_fresh_angles)
- Cualidades de un buen título: fácil de captar, resume el tema y encaja con el género (fuente divulgativa). [F débil] [eMastered](https://emastered.com/blog/song-title-ideas)
- **Jugar con la expectativa:** el título plantea una expectativa y el estribillo la da la vuelta (ejemplo citado: "Worst of You", de Maisie Peters). [F] [Soundfly](https://flypaper.soundfly.com/?p=25937)
- **Escribir *desde* o *hacia* el título:** Marty Dodson dice que escribir *desde* el título le daba canciones débiles y ahora escribe *hacia* él, comprobando que cada idea apunta al título. Berklee trata el buen título como semilla del estribillo. [F] [American Songwriter](https://americansongwriter.com/writing-to-your-title-marty-dods0n-songwriter-u/) · [Berklee](https://online.berklee.edu/takenote/?p=3032)
- **No dar en el clavo con demasiada exactitud:** hay un artículo de BMI con ese consejo, pero **no se pudo leer su contenido**. [F parcial] [BMI](https://www.bmi.com/news/entry/when-it-comes-to-song-titles-dont-hit-the-nail-too-squarely-on-the-head)
- Fuentes de títulos: lluvia de ideas por tema, apuntar títulos a diario, títulos de libros o artículos. [F débil] [Songstuff](https://songstuff.com/songwriting/article/creating_a_song_title)
- **No se halló** guía concreta sobre títulos ambiguos o de doble sentido.

---

## 17. Tensión y resolución en la melodía

- Los grados **1, 3 y 5** se tratan como los más **estables**; los grados **2, 4, 6 y 7** son más inestables y tienden a moverse a un vecino estable cercano; los perfiles dependen del contexto. [F] [Parncutt (PDF)](https://static.uni-graz.at/fileadmin/_Persoenliche_Webseite/parncutt_richard/Pdfs/Pa11_tonic.pdf)
- **Gravedad y magnetismo** (teoría musical): la gravedad es la tendencia de una nota inestable a descender a una más estable; el magnetismo, a moverse a la nota estable más cercana, arriba o abajo. [F] [Notas de curso](https://rothfarb.faculty.music.ucsb.edu/courses/11/Notes_7_27_06.pdf)
- **Expectativa y frecuencia (Huron):** se espera que V7 resuelva en I simplemente porque es lo que ocurre con más frecuencia; la expectativa sigue de cerca lo que la música suele hacer. En una encuesta informal de Huron (2006, diez músicos), los grados estables se asociaron con sensaciones agradables y los cromáticos inestables con ansiedad; el trabajo posterior cuestiona cuánto se generaliza. [F] [arXiv 2103.09709](https://arxiv.org/pdf/2103.09709) · [Tension (SAGE)](https://sk.sagepub.com/ency/edvol/embed/music-in-the-social-and-behavioral-sciences/chpt/tension)
- **[D] Uso de oficio:** terminar una frase en nota estable da cierre; acabar en inestable deja la frase abierta; el punto más alto o la nota inestable más larga suelen marcar el clímax. Hay que comprobarlo contra corpus [P].

---

## 18. Arreglo como parte de la escritura

Fuentes de producción y música electrónica, con una alusión a pop. [F] [BeatKitchen](https://beatkitchen.io/guides/electronic-music/06-arrangement-and-energy/) · [Soundfly](https://flypaper.soundfly.com/write/scaffolding-song-structure/) · [Hit Songs Deconstructed](https://accelerator.hitsongsdeconstructed.com/?p=3213) · [MusicRadar](https://musicradar.com/news/song-arrangement-template-explained)

- **Arreglo = gestión de energía:** controlar tensión y liberación a lo largo del tiempo **añadiendo, quitando y transformando elementos**.
- **Mapa de energía:** fila de secciones con nivel y número de compases (por ejemplo introducción, ascenso, principal, ruptura, pico, final).
- **Contraste:** los picos de energía se perciben más potentes si los rodean momentos más tranquilos y vulnerables (Charles Alexander, Berklee, vía HSD).
- **Silencio antes del estribillo o caída:** una parada breve (de un cuarto de compás a un compás) hace más fuerte el impacto.
- **Longitud de la subida:** un *drop* tras 16 compases de subida con filtrado golpea mucho más que tras 8 compases de arreglo completo (fuente de electrónica).
- **Capas:** en un arreglo pop estándar la batería a menudo se retira por completo y deja un arreglo escaso.
- Estas fuentes son de **producción**. Lo útil para la composición: decidir *cuándo entra y sale cada capa* y planificarlo como parte de la canción.
- **No se halló** material propio de Berklee sobre arreglo en estas búsquedas.

---

## 19. Cómo se aprende el oficio: análisis de canciones

- **Descomponer una canción en cuatro componentes (Berklee):** melodía, acordes, letra y *groove*. Dos pasos: identificar los elementos y examinar su efecto para saber por qué funciona. [F] [Berklee Online](https://online.berklee.edu/takenote/four-critical-listening-tips-for-songwriters/)
- Estudiar un conjunto pequeño (por ejemplo cinco canciones favoritas) y compararlas; el valor aparece tras una docena o más de análisis; contar las secciones y observar la estructura de 5 a 10 canciones; notar cuándo se retiran los instrumentos y probar añadir y quitar capas en canciones propias; aplicar lo aprendido a la propia escritura. [F] [Study Guitar](https://study-guitar.com/blog/improve-your-songwriting-with-song-analysis) · [Secrets of Songwriting](https://www.secretsofsongwriting.com/?p=5252) · [American Songwriter, ingeniería inversa](https://americansongwriter.com/songwriter-u-reverse-engineering-part-i)
- **[D]** El programa debe construir su conocimiento por **análisis estructurado de un corpus** (cuatro componentes + estructura + capas), no por memoria sobre "cómo suenan" las canciones.

---

## 20. Cómo se evalúa una canción (criterios que usan jurados y escuelas)

- **International Songwriting Competition:** creatividad, originalidad, letra, melodía, arreglo y atractivo general; producción, calidad de grabación y vocal no cuentan (salvo en una categoría). [F] [ISC](https://songwritingcompetition.com/)
- **Premio de la Universidad de Monash:** calidad de la letra y del contenido melódico, armónico y rítmico, ajuste de la estructura a la narración, originalidad e innovación. [F] [Monash](https://www.monash.edu/arts/music-performance/information-for-current-students/scholarships-and-prizes/monash-university-popular-music-songwriting-prize)
- **Songdoor:** forma general y ritmo de la melodía; en la letra, fluidez, desarrollo de la historia, destreza en la rima, conexión emocional y encaje de las palabras con la música; avisa de que **la inteligencia verbal no compensa una melodía débil**. [F] [Songdoor](https://songdoor.com/entry-secrets.html)
- **John Lennon Songwriting Contest:** decide solo por melodía, acordes y letra (según un juez en Berklee). [F] [Berklee](https://college.berklee.edu/node/1030609)
- Rúbricas escolares: letra (originalidad, tema, forma, ajuste a la música) y música (originalidad, melodía, armonía, ritmo, acompañamiento, dinámica). [F] [Rúbrica DKG](https://gallery.dkg.org/wp-content/uploads/2025/01/Music-Rubric.pdf)
- **No se halló** una rúbrica de ASCAP.
- **[D]** Con estos criterios se arma la **rúbrica interna** del programa: originalidad, letra (fluidez, historia, rima, emoción, encaje con la música), melodía (forma, ritmo, memorabilidad), armonía, ritmo, estructura, arreglo. Se puntúa por separado y se contrasta con jueces humanos [P].

---

## 21. Lo que sigue sin verificar o sin cubrir (oficio)

1. **Obras primarias:** *Writing Better Lyrics* (Pattison), *Tunesmith* (Webb), *Melody in Songwriting* (Perricone), *Successful Lyric Writing* (Davis), *The Craft and Business of Songwriting* (Braheny): solo se halló su existencia y resúmenes de terceros; Davis y Braheny no devolvieron nada.
2. **Estribillo más agudo:** no hay regla verificada; una guía universitaria lo sugiere.
3. **Consonancia** como tipo de rima: definición no confirmada; ranking exacto de Pattison no verificado.
4. **Títulos ambiguos** y de doble sentido: sin fuente.
5. **Arreglo de pop** con fuente propia de Berklee: sin cubrir.
6. **Armonía de canción más allá del color y el ritmo armónico:** preparación y resolución con fuente de manual.
7. **Análisis completo de canciones concretas** (con partitura y letra) como método de formación: se ha descrito el método, no se ha aplicado.
8. **Pruebas ciegas con profesionales** para medir "nivel de experto".

<!-- ======================= FIN DE 07_oficio_del_compositor_como_se_crea_una_cancion.md ======================= -->

---


<!-- ======================= INICIO DE 08_tecnicas_leidas_en_texto_completo.md ======================= -->

# ▶ ARCHIVO 08_tecnicas_leidas_en_texto_completo.md

# Técnicas del oficio leídas en texto completo (segunda pasada)

Esta pasada sustituye los resúmenes de búsqueda por **lectura de las páginas completas** cuando fue posible. Reglas, ejercicios y definiciones aparecen tal como los dan los autores. Complementa y corrige `07`.

Sin temas legales. No se reproduce ninguna letra; se nombran canciones solo como ejemplos del punto que ilustran. Fecha: 2026-12-06.

Etiquetas: **[L]** leído en el texto de la página (enlazada) · **[R]** reportado por un agente que lo leyó; citas breves y paráfrasis · **[B]** bloqueado / ilegible / sin verificar · **[D]** diseño mío para el programa.

## 0. Qué se pudo leer y qué no

- **Leído completo:** extracto de *Writing Better Lyrics* (Writer's Digest), artículos de Pattison en American Songwriter y Sound on Sound, serie de Sam Inglis (SOS, partes 1-4), artículos de Berklee (Stolpe, Keys, Adams, Chase), artículos de Ewer, MusicRadar, SOS "Arranging Pop" y "Making Arrangements Part 3", Ableton "Making Music", iZotope, índices de LibreTexts (Open Music Theory, cuatro capítulos), glosario de la BYU, Wikipedia (Propp, Campbell, Genette, Booth y otras).
- **Bloqueado o ilegible (no se usa):**
  - **BMI** (siete artículos: títulos, reescritura, punto de vista): 403. Un intento de leerlos mediante una copia de archivo web fue **denegado por el sistema de permisos**; no se reintentó ni se buscaron rodeos. Lo que `07` atribuye a BMI viene de resúmenes de búsqueda.
  - **MasterClass, Poetry Foundation, Soundfly, Britannica, Hit Songs Deconstructed (páginas de verificación):** 403 o páginas vacías.
  - **Hooktheory** (libro y teoría): el texto se renderiza con JavaScript y no es legible; solo el índice.
  - **Open Music Theory** en su sitio original: 403; el espejo de LibreTexts permitió solo cuatro capítulos.
- **No hay acceso a los libros completos** (Pattison, Webb, Perricone, Davis, Braheny). Del de Braheny hay índice oficial. Para los demás solo descripciones del editor.

---

## 1. Letra

### 1.1 Escritura de objetos (procedimiento exacto)
Fuente primaria accesible: extracto de *Writing Better Lyrics* de Pat Pattison en Writer's Digest. [R] [Writer's Digest, extracto](https://writersdigest.com/wd-books/writing-better-lyrics-excerpt)

- **Tiempo:** "diez minutos y solo diez minutos"; con temporizador, parar en cuanto suena; funciona mejor a primera hora de la mañana, **diez minutos al día durante al menos seis semanas**.
- **Procedimiento:** elegir un objeto real de forma arbitraria y centrar los sentidos en él; vale cualquier cosa siempre que esté **ligada a los sentidos**.
- **Reglas de forma:** escribir con libertad; sin ritmo ni rima; sin necesidad de frases completas; los giros bruscos o saltos a otros lugares están permitidos e incluso se fomentan; no preocuparse por argumento ni por "cómo ocurrió de verdad"; **es mostrar, no contar**.
- **Siete sentidos:** vista, oído, olfato, gusto, tacto, **orgánico** ("conciencia de las funciones internas del cuerpo", por ejemplo latido, pulso, tensión muscular) y **kinestésico** (aproximadamente "tu sentido de la relación con el mundo que te rodea").
- No aparecen en el extracto las reglas de "escribir en presente" ni "no juzgar" como tales.
- Fuente secundaria (iZotope, David Bawiec) atribuye el origen a Pattison y añade reglas propias: exactamente 10 minutos, no parar a pensar ni a pulir, no corregir ortografía. [R] [iZotope](https://www.izotope.com/en/learn/object-writing-your-secret-to-vivid-song-lyrics.html)

### 1.2 Mostrar antes de contar ("la regla de la hermana Mary Elizabeth")
Del sitio oficial de Pattison. [R] [patpattison.com](https://www.patpattison.com/rusty-s-collar)
- Anécdota: de niño quiso llevar a su cachorro a "mostrar y contar"; la maestra sugirió llevar algo del cachorro; olvidó el collar. Regla: **"no puedes contar si no has mostrado primero"**.
- **Principio de "los colores gotean":** una imagen concreta al inicio de una sección tiñe las líneas siguientes como una bolsa de tinte; si la imagen llega después, tiñe menos las anteriores. Aplicación: **poner la imagen concreta al principio de la sección**.
- Consejos: estar atento a "collares potenciales" (imágenes útiles); practicar la escritura de objetos por la mañana para tener más imágenes.
- Es el capítulo 2 del libro (según un índice secundario).

### 1.3 Cómo se construye una metáfora (Pattison)
[R] [American Songwriter, Making Metaphors Part One](https://americansongwriter.com/making-metaphors-part-one/) · [patpattison.com](https://www.patpattison.com/pat-s-lyric-tips)
- Una metáfora es **"una colisión entre ideas que no se llevan bien"**; toda metáfora es literalmente falsa; el conflicto es esencial; **los verbos son los amplificadores de potencia del lenguaje**.
- Tres tipos: **identidad expresada** ("x es y", "el y de x", "el y de x" posesivo), **metáfora calificadora** (adjetivo-sustantivo, adverbio-verbo: "nubes apresuradas") y **metáfora verbal** ("las nubes navegan").
- Método: elegir dos ideas dispares (por ejemplo viento y autopista) y probarlas en las tres formas; preguntarse **qué características tiene mi idea** y **qué otra cosa tiene esas características** (la segunda libera "una avalancha de metáforas posibles"); "jugar en una tonalidad" (elegir una palabra central y listar palabras afines para combinarlas).
- Símil para varias comparaciones; metáfora para una comparación sostenida.
- Ejercicios: segunda parte del artículo (no leída).

### 1.4 Estabilidad, inestabilidad y prosodia: la caja de herramientas
[R] [American Songwriter, Q&A sobre rima con Pattison](https://americansongwriter.com/q-and-a-on-rhyme-with-pat-pattison/) · [Sound on Sound, 2022](https://www.soundonsound.com/techniques/pat-pattison-writing-better-lyrics) · [Berklee, prosodia](https://online.berklee.edu/takenote/prosody-in-music-and-songwriting/)
- Pattison: "no hay reglas, solo herramientas". Principio de prosodia: **todos los elementos apoyan la idea central de la canción**. Herramienta: determinar si la idea se siente asentada (estable) o abierta (inestable); "tu tono de voz será tu señal". La mayoría de las canciones alternan.
- Herramientas concretas para la inestabilidad:
  1. **Número de líneas:** par o impar; esquema asimétrico.
  2. **Longitud de líneas:** acortar la cuarta (ejemplo citado: puente de Paul Simon en "Still Crazy After All These Years") o alargar la última (ejemplo: "Train In The Distance").
  3. **Esquema de rima:** ABBA es inestable; ABAB estable.
  4. **Tipo de rima:** más remota (asonancia, consonancia).
  5. **Ritmo:** empezar las frases musicales **después** del tiempo fuerte, no en él.
  6. **Rima contra melodía o armonía:** si la rima no sigue a la melodía, crea tensión; la rima puede cerrar mientras la armonía pide movimiento.
  7. **Patrones de melodía:** frases de igual longitud invitan a rimar; larga/corta/larga/corta invita a ABAB.
- Ejemplo de **incoherencia**: una canción sobre un corazón roto escrita en cuatro versos AABB de igual longitud "suena a hechos", no a dolor.
- **Grados de rima según Pattison:** perfecta ("cierra la verja de golpe"), casi perfectas (cat/hack, cat/nap, cat/sad, cat/grab: aún bastante estables), menos estables (cat/rats, cat/laugh, cat/spot: "abren más la verja"); asonancia y consonancia como rimas "más remotas".
- Otras herramientas con nombre: **usar el diccionario de rimas para explorar la idea** (lo hacen, según él, Sondheim y Eminem); "encontrar rimas no es un acto creativo"; **reescritura** ("lo que escribes es para tener algo que reescribir"; pregunta clave: "¿y si esto fuera la segunda estrofa?"); **15 o 20 minutos de escritura al día**; **escribir una mala canción al día durante 12 días** contra el bloqueo; **verbos de acción** frente a los de "ser"; **dar espacio al oyente** colocando las líneas importantes antes de un silencio; **especificidad y sentidos**; evitar clichés; puntos de vista (tercera, segunda, primera persona y dirección directa). Un dato de lengua: el inglés tiene 17 sonidos vocálicos, frente a 5 del español o italiano, de ahí que depender solo de rima perfecta limite las opciones (en español la rima perfecta es más fácil de encontrar).

### 1.5 Tipos de rima (cinco niveles, de más a menos fuerte)
Fuente de divulgación (David Bawiec, iZotope, 2018; **no es de Pattison**, que solo aparece como mentor). [R] [iZotope](https://www.izotope.com/en/learn/5-types-of-rhymes-you-can-use-in-your-song)
1. **Perfecta:** misma vocal acentuada y mismos sonidos consonánticos posteriores; cambia la consonante inicial (try/cry, sad/mad).
2. **De familia:** misma vocal; la consonante final cambia por otra de la misma **familia** (oclusivas b d g p t k; fricativas; nasales m n ng) (had/bat).
3. **Aditiva/sustractiva:** se añade o quita un sonido tras la vocal (feel/feels, feeling; believers/believe).
4. **Asonancia:** misma vocal, la consonante final pasa a otra familia (had/jazz, had/half).
5. **Consonancia:** vocal distinta, mismas consonantes finales (bike/lake, fun/on); la más débil, sirve para algo no resuelto.

Complementos de Sam Inglis (SOS, parte 3): **rima masculina** (sin sílabas átonas tras la vocal tónica) y **femenina** (con ellas); **rima media** (vocales parecidas; ejemplo de uso deliberado en "Anarchy In The UK"); **asonancia**; **rima interna**, aliteración y asonancia dentro del verso (ejemplo: "Hit Me With Your Rhythm Stick"); consejo de **identificar palabras clave del verso y extender la aliteración**; esquemas con letras (abab, aabb, xaxa), poco habituales (aaab/cccb, aabba, abccab); **verso blanco** (acentos alineados sin rima); diccionarios de rimas con cautela; tono: rima cómica o llamativa para humor, discreta para lo serio. [R] [SOS parte 3](https://www.soundonsound.com/techniques/understanding-writing-lyrics-part-3)

### 1.6 Modos de la canción y consistencia (Sam Inglis)
[R] [SOS parte 1](https://www.soundonsound.com/techniques/understanding-writing-lyrics-part-1) · [parte 2](https://www.soundonsound.com/techniques/understanding-writing-lyrics-part-2)
- **Tres modos:** **lírico** (emociones del narrador, siempre en primera persona; puede evocarlas de forma indirecta, como "Dock Of The Bay"), **dramático** (discurso dirigido a alguien, algo o un grupo; incluye la **apóstrofe**, dirigida a algo abstracto, inexistente o muerto, como en "Candle In The Wind"; "I Will Survive", "Jolene"; también "en personaje") y **narrativo** (cuenta una historia en primera o tercera persona; puede empezar *in medias res*, como "Harper Valley PTA").
- Se pueden combinar (ejemplos: "Common People", "She's Leaving Home").
- **Tiempos verbales y persona** deben mantenerse salvo razón.
- **El primer verso** es el gancho más importante tras el estribillo; ejemplos de tres funciones: declaración, presentar al personaje, despertar curiosidad.
- **Revisión:** escribir más de lo necesario y elegir lo mejor.
- **Ejercicios:** brainstorming alrededor de los ganchos; **métodos aleatorios** (palabras al azar, recortes, imanes de nevera, juegos de asociación); partir de la frase opuesta a un verso ajeno; escribir una **canción de respuesta**; transcribir fonéticamente una letra incomprensible; llevar libreta; escribir en un modo distinto al habitual; reescribir una historia en otro modo; escribir una canción de amor desde una anécdota concreta en vez de declarar el sentimiento.

### 1.7 Connotación y metonimia (Sam Inglis, parte 4)
[R] [SOS parte 4](https://www.soundonsound.com/techniques/understanding-writing-lyrics-part-4)
- **Denotación** (literal) y **connotación** (asociaciones del oyente). **Ejercicio de sustitución:** escribir lo que se quiere decir, marcar palabras clave, buscar sinónimos y comprobar si las asociaciones son las deseadas.
- **Connotación inversa:** partir de un recuerdo personal y explicar por qué ese lugar o cosa pesa tanto (ejemplos: "Penny Lane", "Strawberry Fields").
- **Metonimia:** nombrar algo por un atributo asociado ("the big smoke" por Londres). El significado depende de la música (ejemplo de letra alegre sobre música sombría: "Fitter Happier").
- **Ausencia de connotación:** "Band Of Gold" usa la frase literal para mostrar que el matrimonio ya no existe.

### 1.8 Dirección directa: los cuatro tipos de "tú" (Berklee)
[R] [Berklee Online, Erin Chase, 2026](https://online.berklee.edu/takenote/direct-address-in-songwriting-writing-lyrics-that-feel-like-conversations/)
- La letra se sitúa entre un "yo" y un "tú". Cuatro tipos de "tú": **singular específico, plural específico, autorreflexivo, universal**.
- Equilibrar el peso de "yo" y "tú" según el efecto buscado.
- **Conocimiento limitado:** el narrador no sabe lo que piensa el "tú"; usar comportamientos observables, detalles específicos y tensión por lo no dicho; evitar generalidades y clichés; combinar tono conversacional con metáfora o imagen.
- Ejemplos con el punto que ilustran: "Fever" (la repetición del "tú" ancla la relación), "Sober & Skinny" (encuadre condicional entre esperanza y realidad), "The Night We Met" (primera línea conversacional y luego imagen), "River" (frases simples frente a metáfora), "Sugar" (centrada en el "yo"), "Jolene" (centrada en el "tú", anclada en el miedo del narrador).

### 1.9 Canciones de historia (Paul Zollo)
[R] [American Songwriter, Zollo](https://americansongwriter.com/songwriter-u-story-songs/)
- Normalmente en tercera persona; base: detalles vívidos, visuales y específicos (lo más específico suele ser lo más universal). Dos tipos: **épica de muchos versos** (ritmo narrativo por expansión del tiempo; "Tangled Up In Blue", "Isis") y **historia compacta** (economía del lenguaje).
- Recursos: que un personaje hable y revele más de sí mismo que de la escena; lo no dicho y el misterio ("Norwegian Wood"); **pregunta sin respuesta** ("Me and Julio"); **narrador no fiable** y personajes en primera persona (Randy Newman, "Sail Away"); realismo específico ("Coal Miner's Daughter").

### 1.10 Función de cada sección (Marty Dodson)
[R] [American Songwriter, Dodson](https://americansongwriter.com/songwriter-u-the-job-of-each-part-of-a-song/)
1. **Primera estrofa:** establece personajes, contexto y escenario; no hace falta decirlo todo.
2. **Estribillo:** la gran idea o emoción, el momento "tada".
3. **Segunda estrofa:** lleva la gran idea más lejos; error más común: que sea la primera reescrita.
4. **Puente:** su única meta es hacer la gran idea **aún más grande**; si no puede, no se escribe ("no construyas un puente si no hay río que cruzar").
5. Revisar canciones antiguas según la función de cada parte.

### 1.11 Qué cubre el manual de Braheny (índice oficial)
[R] [johnbraheny.com, índice](https://johnbraheny.com/book/table-of-contents/)
- **Parte 1, El oficio:** creatividad e inspiración (bloqueo, flujo de conciencia, resolución de problemas, hábitos); **tema** (ideas, atractivo masivo, emoción, canciones de mensaje, novedad); **medios y oyentes** (un poema no es una letra); **escribir letras** (simplicidad, foco, actitud, títulos, primeras líneas, *Second Verse Curse*, rima, recursos poéticos, pronombres, prosodia y métrica, contexto, clichés); **construir una canción** (principios comerciales, palabras y música juntas, ganchos, construcción del estribillo, repetición, dinámica, reescritura); **escribir música** (melodía, rango, contexto de escala, armonía, groove); colaboración.
- La parte 2 es de negocio y queda fuera. **No se halló el contenido de los capítulos**, solo los títulos.

### 1.12 Ideas del manual de Davis (descripción del editor)
[R] [Penguin, The Songwriter's Idea Book](https://www.penguin.com.au/books/the-songwriters-idea-book-9781440322693)
- 40 estrategias: proceso creativo (activar, incubar, separar, discriminar ideas), métodos de cerebro completo (imaginería, brainstorming, *clustering*), lenguaje figurado (paragramas, metonimias, sinécdoque, antonomasia), diseño de metáforas, formación de símbolos, juegos de palabras, acuñar palabras, prevención del bloqueo. **Detalle no hallado**.

---

## 2. Melodía, armonía y ritmo

### 2.1 Tres herramientas de melodía (Andrea Stolpe, Berklee)
[R] [Berklee Online](https://online.berklee.edu/takenote/simple-tools-for-better-melodies/)
- **Motivo:** unidad básica; repetido dentro de la sección; verso y estribillo con motivos distintos.
- **Controles:** duración de las notas, cantidad de silencio, longitud de las frases, y si la frase empieza **antes, en o después del tiempo fuerte**.
- **Repetición:** los autores usan poca por miedo a aburrir; el exceso de variación hace que la melodía no se reconozca.
- **Ejercicio de contraste:** elegir **una sola técnica por canción** y llevarla al extremo (notas cortas con mucho silencio en el verso, notas largas de golpe en el estribillo).

### 2.2 Protocolo de escucha crítica (Stolpe)
[R] [Berklee Online](https://online.berklee.edu/takenote/four-critical-listening-tips-for-songwriters/)
Analizar cuatro componentes: melodía, acordes, groove y letra; hacerlo en **10 canciones**.
- **Melodía:** ¿notas agrupadas?, ¿saltos?, ¿asciende o desciende?, ¿largo o corto?, ¿registro grave, medio o agudo?
- **Melodía y acordes:** ¿son notas del acorde?, ¿la melodía se queda fija mientras cambian los acordes?, ¿se mueve en paralelo o en contra del bajo?
- **Ritmo melódico:** ¿notas cortas o largas?, ¿empieza antes, en o después del tiempo?, ¿síncopa?, ¿cuántas veces aparece el motivo en un ciclo de la progresión?
- **Acordes:** cuántos tiempos dura cada uno; cuántos compases tiene la progresión; comparar verso con estribillo o puente; consejo: progresión simple y repetitiva en verso y estribillo, para que la melodía cree el contraste.
- **Acordes prestados, en tres pasos:** progresión diatónica → cambiar un acorde mayor por su menor (o al revés) → tocarla y escribir encima un motivo corto y repetitivo; usarlos con moderación y en momentos clave de la letra.
- **Groove:** tocarlo con las manos sobre las piernas; bailar o tocar con el instrumento que más lo define, con una canción nueva cada día.
- **Letra:** el título suele estar en la primera o última línea del estribillo; el verso prepara el mensaje; analizar el punto de vista.

### 2.3 Ocho consejos de Shane Adams (Berklee)
[R] [Berklee Online](https://online.berklee.edu/takenote/video-tutorial-8-songwriting-tips-with-shane-adams/)
1. **Melodías inesperadas:** usar *color notes* (2.º, 3.º y 6.º grado) y empezar la melodía en el 2.º grado.
2. **Color y contraste:** convertir tríadas mayores en acordes suspendidos; usar el 3.º grado como nota del bajo.
3. **La letra cambia de emoción:** elegir dos emociones y que el personaje tenga una experiencia transformadora.
4. **Seis formas melódicas:** zigzag, arco, arco invertido, ascendente, descendente, nota única; analizar la usada y elegir otra, o combinarlas, con contraste entre secciones.
5. **Acordes nuevos desde la melodía:** tomar una nota de la melodía y buscar un acorde que la contenga, o usarla como segunda nota del acorde siguiente.
6. **Letra:** empezar por el **momento más emocional** de la narración y completar lo demás después (no en orden cronológico).
7. **No empezar en el tiempo fuerte:** desplazar la melodía a los tiempos 3, 4 o 5.
8. **Ritmo armónico asimétrico:** un acorde de 1 tiempo y el siguiente de 3; funciona bien con patrones de 4, 6 y 8 acordes.

### 2.4 Ritmo armónico
- **Definición y uso narrativo (Scarlet Keys, Berklee):** cuántos tiempos dura cada acorde. Al tomar una progresión de otra canción se hereda su ritmo armónico; se puede cambiar para apoyar el tema de la letra (ejemplo: ralentizarlo para transmitir "quedar atrapado"). Técnica: mantener un ritmo constante varios compases y **sostener un acorde más de lo esperado** para detener al oyente y destacar la letra (ejemplo: "Gravity" de John Mayer). [R] [Berklee](https://www.berklee.edu/node/2474896)
- **Medida (Gary Ewer):** lento = 8 a 16 notas de melodía por cambio de acorde (verso de "Billie Jean"); rápido = 4 a 8 notas por cambio. Ejemplo: "Conversation" (Catfish and the Bottlemen): verso con cambio por compás, estribillo con unos dos por compás, melodías parecidas. Opciones: subir el ritmo armónico del estribillo o bajar el del verso. [R] [Secrets of Songwriting](https://www.secretsofsongwriting.com/2020/01/13/pacing-your-chord-changes-to-create-musical-energy)

### 2.5 Notas ajenas al acorde (la relación melodía-armonía)
[R] [Wikipedia, Non-chord tone](https://en.wikipedia.org/wiki/Non-chord_tone)
- Se clasifican según caigan en tiempo fuerte o débil; suelen seguir el patrón **nota de acorde → nota ajena → nota de acorde** (preparación, disonancia, resolución).
- **Débiles:** nota de paso (grado conjunto, misma dirección), **bordadura** (se aleja por grado y vuelve), **escapada** (grado y salto en dirección opuesta), **anticipación** (llega antes como parte del acorde siguiente).
- **Fuertes:** paso acentuado, bordadura acentuada, **retardo/suspensión** (nota del acorde anterior mantenida; resuelve por grado; 4-3 resolviendo hacia abajo), **apoyatura** (se alcanza por salto y resuelve por grado).

### 2.6 Síncopa y ganchos rítmicos
- Síncopa: acento en tiempos o subdivisiones donde no es normal; tipos: suspensión rítmica, **contratiempo** (el "y"), bajo anticipado, **backbeat** (2 y 4). Omnipresente en estilos pop americanos (Temperley). [R] [Wikipedia](https://en.wikipedia.org/wiki/Syncopation)
- **Gary Ewer sobre ganchos** (pautas, no reglas): corto, pegadizo, divertido de repetir; progresión simple y tonalmente fuerte; melodía normalmente por grado con un salto interesante; **si la melodía casi no se mueve, el ritmo importa más; cuanto más activa la melodía, menos necesaria la síncopa**. [R] [Secrets of Songwriting](https://secretsofsongwriting.com/?p=18656)
- **MusicRadar:** "más simple suele ser mejor"; el hook más simple es un cántico de una nota; elegir bien la nota (no siempre la raíz; una b7 puede funcionar); ritmo y síncopa tan importantes como las notas; se puede empezar por melodía o por acordes. [R] [MusicRadar](https://www.musicradar.com/how-to/how-to-create-a-hook-the-basics)

### 2.7 Contorno y registro
- Contornos (etnomusicología, Nettl): ascendente, descendente, ondulante, pendular, terraza/cascada, **arco**. Movimiento conjunto frente a disjunto (saltos mayores que un tono). Fuente no pop. [R] [Wikipedia, Melodic motion](https://en.wikipedia.org/wiki/Melodic_motion)
- **Desarrollo motívico:** secuencia (repetición diatónica en la tonalidad o por sucesión de tonalidades) y fragmentación (desarrollar partes del tema por separado o recombinarlas). **Inversión, aumentación y disminución: no confirmadas en fuente accesible.** [R] [Wikipedia, Musical development](https://en.wikipedia.org/wiki/Musical_development)
- **Estribillo más agudo y más simple (iZotope, Daniel Dixon):** estribillo rítmicamente más simple, con notas largas, melodía más aguda que la estrofa (ejemplo: "Rolling in the Deep") y letra más simple y emotiva. [R] [iZotope](https://izotope.com/en/learn/music-production-tips-to-create-contrast-between-verse-and-chorus)

### 2.8 Progresiones, hechos de referencia (Wikipedia)
[R] [I–V–vi–IV](https://en.wikipedia.org/wiki/I%E2%80%93V%E2%80%93vi%E2%80%93IV_progression) · [50s](https://en.wikipedia.org/wiki/50s_progression) · [12 compases](https://en.wikipedia.org/wiki/Twelve-bar_blues) · [ii–V–I](https://en.wikipedia.org/wiki/ii%E2%80%93V%E2%80%93I_progression) · [Mezcla modal](https://en.wikipedia.org/wiki/Modal_mixture)
- **I–V–vi–IV** ("Axis"); rotaciones V–vi–IV–I, vi–IV–I–V, IV–I–V–vi; ii puede sustituir a vi. Ejemplos: "Despacito" y "Hello" (vi–IV–I–V), "Umbrella" (IV–I–V–vi).
- **I–vi–IV–V** (años 50): vi sustituye a I y prolonga la tónica; el bajo desciende por terceras.
- **12 compases:** I I I I | IV IV I I | V IV I V (variantes: *quick to four*, dominantes séptimas, blues menor).
- **ii–V–I:** raíces por quintas descendentes; implica tonalidades pasajeras y conduce a I.
- **Mezcla modal:** acorde del modo paralelo; la tónica no cambia; **bVI** (eólico, suele ir a V), **bVII** (mixolidio, puede sustituir a V en cadencia), **iv** (menor paralelo, color más oscuro).
- Las cifras de frecuencia de Hooktheory que cita un agente (15,8 % la progresión más popular, etc.) vienen de un resumen de página no verificable: **no usarlas**.

### 2.9 Reglas de armonía y conducción de voces (Open Music Theory, espejo LibreTexts)
[R] [Cadencias](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/04%3A_Diatonic_Harmony_Tonicization_and_Modulation/4.01%3A_Introduction_to_Harmony_Cadences_and_Phrase_Endings) · [Frase](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/03%3A_Form/3.02%3A_The_Phrase_Archetypes_and_Unique_Forms) · [Especies](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/02%3A_Counterpoint_and_Galant_Schemas/2.01%3A_Introduction_to_Species_Counterpoint) · [Pentatónica](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/07%3A_Popular_Music/7.13%3A_Pentatonic_Harmony)
- **Cadencias:** PAC = V–I con 1 en la soprano, ambos en posición fundamental; IAC = V–I que incumple una condición (3 o 5 en la soprano, o acordes invertidos); HC = frase que termina en V. Jerarquía: PAC > IAC > HC. Plagal y engañosa no se leyeron.
- **Funciones:** tónica (I); predominante (fuertes IV y ii; débiles iii y vi); dominante (V y vii°). Una frase necesita al menos tónica y dominante; "más a menudo" incluye predominante.
- **Frase:** pensamiento relativamente completo con trayectoria hacia una meta (4, 8 o 16 compases). **Oración:** presentación (idea y repetición) + continuación (fragmentación, más actividad rítmica, secuencias, más ritmo armónico). **Periodo:** antecedente (suele acabar en HC) + consecuente (suele acabar en PAC); el consecuente no suele ser más corto. **Frase repetida:** la segunda es repetición escrita.
- **Contrapunto de especies, reglas de melodía:** aproximar la final por grado; cada salto de cuarta o mayor seguido de movimiento por grado en sentido contrario; evitar saltos de séptima, de sexta (salvo la sexta menor ascendente), aumentados, disminuidos o mayores que la octava; un solo clímax.
- **Armonía entre voces:** consonancias perfectas (unísono, quinta, octava) e imperfectas (3.ª, 6.ª); disonancias (2.ª, 7.ª, aumentadas/disminuidas; la 4.ª justa es disonante si incluye la voz grave); evitar octavas y quintas paralelas y directas.
- **Pentatónica:** cinco notas sin semitonos; al usar sus notas como raíces de acordes mayores aparecen conflictos de grado (mi/me, la/le); "quintuple plagal" como extensión del doble plagal (ejemplo: "Hey Joe").
- **No leídos:** primera especie, plagal/engañosa, mezcla, esquemas, ritmo de frase, hipermétrica, pulso/división.

---

## 3. Arreglo (cómo se reparte la energía)

### 3.1 Principios de arreglo pop
[R] [SOS, Arranging Pop](https://www.soundonsound.com/techniques/arranging-pop) · [SOS, Making Arrangements Part 3](https://www.soundonsound.com/techniques/making-arrangements-part-3)
- **Capas:** los buenos arreglos pop usan unos **cinco elementos** (la batería cuenta como uno), a veces seis; con muchas partes, cada una debe ser simple.
- **Sustracción:** ir quitando instrumentos de uno en uno hasta quedar uno; parar el acompañamiento para que una frase vocal clave quede a capella; reconstruir para un final grande.
- **Intros:** fade-in largo; empezar con ambiente y entrar instrumentos; o abrir con un riff pegadizo; una intro inusual debe ser breve. La intro suele ser un estribillo recortado que adelanta los riffs (Hawken).
- **Estribillo:** cuerdas que empiezan graves y suben; nuevos acordes bajo una melodía ya repetida; primera mitad instrumental y la voz vuelve al final; disonancia antes de volver para que suene fresco; estribillo instrumental al inicio o tras el puente.
- **Voces:** coros que entran poco antes de la línea que armonizan; procesarlos como un aparte; **dar siempre espacio a la voz principal** (los riffs no ocupan su registro).
- **Hook usado de más de una forma** (por ejemplo, instrumentos tocando la melodía vocal); repetir riffs 2 o 3 veces y añadir ideas nuevas.
- **Papeles rítmicos distintos** para cada instrumento; bajo fijado al bombo; batería simple con backbeat estable; percusión para dar *lift*; **tercera estrofa más escasa** (Gunn); un *stop break* para dar impulso; metales como condimento.
- **Orden de trabajo (Hawken):** intro, estribillo, segunda estrofa, puente, final; grabar una voz guía pronto y construir el arreglo a su alrededor.
- Advertencia: el artículo de 1998 refleja el estudio de su época.

### 3.2 Pre-estribillo (Gary Ewer, tres artículos)
[R] [2017](https://www.secretsofsongwriting.com/2017/05/03/momentum-and-musical-energy-what-the-pre-chorus-does-for-a-song/) · [2014](https://www.secretsofsongwriting.com/?p=8304) · [2010](https://www.secretsofsongwriting.com/?p=2585)
- Sube la energía al final del verso; **es opcional y necesita una razón**. Cuatro rasgos: los acordes acaban llevando al primer acorde del estribillo (ii–IV–V, vi–IV–ii); la melodía asciende (o empieza más baja si el verso ya es agudo); la letra gana intensidad emocional; el volumen aumenta.
- **Cuándo añadirlo:** si verso y estribillo suenan parecidos, el verso es corto o usa pocos acordes, o el estribillo está mucho más alto o con más energía; o si el verso solo plantea, sus acordes acaban en tónica, o su melodía desciende.
- **Prueba:** dejar la canción unos días y cantar del verso directo al estribillo; si llega demasiado pronto, añadir pre-estribillo. Células melódicas cortas y repetidas dan energía.

### 3.3 Contraste verso-estribillo (iZotope)
[R] [iZotope](https://izotope.com/en/learn/music-production-tips-to-create-contrast-between-verse-and-chorus)
- Estribillo con al menos tantos instrumentos como el verso; si el verso es muy escaso, un estribillo con batería completa puede ser brusco y un pre-estribillo lo suaviza.
- Voz del verso en mono; en el estribillo, doblar o triplicar con tomas panoramizadas y ligeras diferencias de tiempo y tono (ejemplo: "Homemade Dynamite").
- Estribillo rítmicamente más simple, con notas largas, más agudo; letra más simple y emotiva.

### 3.4 Plantilla de forma y consejos (MusicRadar)
[R] [Plantilla](https://musicradar.com/news/song-arrangement-template-explained) · [11 consejos](https://www.musicradar.com/how-to/improve-your-song-arrangements) · [22 consejos](https://www.musicradar.com/how-to/22-arranging-tips-and-tricks-to-try-today)
- **Orden típico:** intro, verso 1, pre-estribillo, estribillo, *tag*, verso 2, pre-estribillo, estribillo, puente, estribillo final. Secciones de 8 compases (4 y 16 "no son inusuales"). **Estribillo** de 8 compases, a veces 16 en el segundo o tercero. **Tag** de 2 a 4 compases (da respiro al cantante). **Middle 8:** salen los elementos principales, entran otros, puede cambiar la armonía o la melodía. Si verso y estribillo usan los mismos acordes, el pre-estribillo puede llevar una progresión nueva.
- **Técnicas:** arreglo sustractivo (llenar y luego quitar); "robar estructura" de una referencia; boceto "todos menos un compás"; silencio de 1 a 4 compases antes de un cambio importante; escuchar la canción exportada como oyente.
- **22 consejos:** timbres distintos entre capas; dejar solo la voz en secciones; reforzar la voz del estribillo con un instrumento que toque las mismas notas; quitar partes que chocan con la voz; un *breakdown* corto con voz hablada o efectos; una sección en silencio para aplauso (8 o 16 compases); final abrupto memorable.

### 3.5 Arco dramático y sustracción (Ableton, *Making Music*)
[R] [Arreglo como proceso sustractivo](https://makingmusic.ableton.com/arranging-as-a-subtractive-process) · [Arco dramático](https://makingmusic.ableton.com/dramatic-arc)
- Llenar toda la línea de tiempo y dar forma **quitando** ("suele ser más fácil oír que algo está mal que imaginar algo bueno").
- **Arco dramático:** exposición, acción ascendente, **clímax (a menudo marcado por un aumento repentino de la densidad textural)**, acción descendente, desenlace; no toda la música lo sigue. Orientado a música electrónica.

---

## 4. Narrativa

[R] Wikipedia (fuente secundaria): [Propp](https://en.wikipedia.org/wiki/Vladimir_Propp) · [Monomito](https://en.wikipedia.org/wiki/Monomyth) · [Genette](https://en.wikipedia.org/wiki/G%C3%A9rard_Genette) · [Focalización](https://en.wikipedia.org/wiki/Focalization) · [Narrador no fiable](https://en.wikipedia.org/wiki/Unreliable_narrator) · [Show, don't tell](https://en.wikipedia.org/wiki/Show,_don%27t_tell) · [Balada](https://en.wikipedia.org/wiki/Ballad)
- **Propp (1928): 31 funciones en orden fijo:** alejamiento; prohibición; transgresión; interrogatorio; información; engaño; complicidad; fechoría o carencia; mediación; comienzo de la acción contraria; partida; primera función del donante; reacción del héroe; recepción del objeto mágico; traslado; combate; marca; victoria; reparación; regreso; persecución; socorro; llegada de incógnito; pretensiones falsas; tarea difícil; cumplimiento; reconocimiento; descubrimiento del falso héroe; transfiguración; castigo; boda. **Siete esferas de acción:** agresor, donante, auxiliar, princesa (o personaje buscado) y su padre, mandatario, héroe, falso héroe.
- **Campbell (monomito, 17 etapas en tres actos):** *Partida* (llamada, rechazo, ayuda sobrenatural, primer umbral, vientre de la ballena); *Iniciación* (camino de pruebas, encuentro con la diosa, la mujer como tentación, reconciliación con el padre, apoteosis, la gracia última); *Retorno* (rechazo del regreso, huida mágica, rescate, cruce del umbral, maestro de los dos mundos, libertad para vivir).
- **Genette:** orden (analepsis, prolepsis), duración, frecuencia, **voz** (intradiegético/extradiegético; homodiegético/heterodiegético) y **modo** (distancia y focalización). **Focalización:** cero (omnisciente), interna (limitada a un personaje) y externa (solo conducta observable).
- **Narrador no fiable (Wayne Booth, 1961):** fiable si habla según las normas de la obra (las del autor implícito); si no, no fiable. Tipología de Riggan para primera persona: pícaro, payaso, loco, ingenuo.
- **Mostrar y no contar:** mediante acción, diálogo, subtexto, pensamientos y sensaciones, en lugar de explicación; **crítica:** "contar" sirve para resumir tiempo y dar ritmo.
- **Balada:** forma narrativa cantada; estrofa de cuatro versos con tetrámetro y trímetro yámbicos alternos (8/6 sílabas) y rima abcb (a veces abab); relatos autónomos y concisos, imágenes más que descripción, repetición y estribillo. **Compresión narrativa** (comenzar en la crisis, repetición incremental, "saltar y detenerse"): solo por extractos de buscador no verificados. [B]
- **Niveles narrativos (Genette):** solo resumen de buscador no verificado. [B]

---

## 5. Retórica: definiciones de recursos

Definiciones de la BYU (*Silva Rhetoricae*), traducidas; el resto, de Wikipedia. [R] [BYU, tropos](https://rhetoric.byu.edu/Figures/Tropes.htm) · [BYU, esquemas](https://rhetoric.byu.edu/Figures/Schemes.htm) · [Wikipedia, Literary device](https://en.wikipedia.org/wiki/Figure_of_speech)
- **Tropos (cambio de sentido):** **metáfora** (referirse a una cosa como si fuera otra, implicando comparación); **símil** (comparación explícita); **sinécdoque** (el todo por una parte); **metonimia** (algo por uno de sus atributos); **personificación**; **hipérbole**; **litotes** (atenuación mediante negación); **oxímoron** (términos opuestos juntos; "paradoja comprimida"); **paradoja** (afirmación aparentemente contradictoria con parte de verdad); **ironía** (decir lo opuesto de lo que denotan los términos; subtipos verbal, situacional, dramática); **paronomasia** (juego de palabras); **onomatopeya**; **antanaclasis** (repetir una palabra en dos sentidos distintos); alusión, apóstrofe y eufemismo (solo en resumen de Wikipedia).
- **Esquemas (ordenación):** **paralelismo**; **antítesis** (contraste, a menudo en paralelo); **anáfora** (repetición al inicio de cláusulas); **epífora** (al final); **símploce** (anáfora más epífora); **quiasmo** (estructuras gramaticales en orden inverso) y **antimetábole** (palabras en orden inverso; a menudo confundidos); **asíndeton** (sin conjunciones); **polisíndeton** (exceso de conjunciones); **aliteración**, **asonancia** (vocales similares en sílabas tónicas de palabras adyacentes) y **consonancia**.
- **Cesura:** pausa, normalmente hacia el medio de un verso. **Motivo:** palabra, frase, imagen o idea que se repite en una obra con variaciones de formulación.
- **No hallado:** símbolo, conceit, refrán, encabalgamiento, sibilancia, y cualquier página de Poetry Foundation o Britannica.

---

## 6. Lo que sigue sin cubrir tras esta pasada

Orden de prioridad:
1. **Títulos (ambiguos, de doble sentido, escribir "a" un título) y reescritura/punto de vista de BMI:** los siete artículos no se pudieron leer (403; acceso por archivo web denegado). Cubrir con fuentes alternativas de Berklee, American Songwriter, Songstuff, iZotope.
2. **Open Music Theory pendiente:** primera especie, plagal/engañosa, mezcla modal, esquemas (blues, de cuatro acordes, puff, modales), ritmo de frase, hipermétrica, pulso, división y subdivisión, síncopa, compases simples y compuestos. (LibreTexts abrió solo cuatro capítulos y tiene páginas vacías.)
3. **Hooktheory** (teoría y tendencias): ilegible por JavaScript.
4. **Post-estribillo** y **estructuras alternativas** (Stroud en *Music Theory Online*, Peres): solo resúmenes de buscador.
5. **Llamada y respuesta, contramelodía, inversión/aumentación/disminución de motivos, tesitura:** sin fuente abierta verificada.
6. **Libros primarios:** Pattison (más allá del extracto y de la entrevista), Webb, Perricone, Davis, Blume, Braheny (más allá del índice).
7. **Sonido como gancho** (timbre, producción como identidad de una canción): sin fuente abierta.
8. **Compresión narrativa en la balada y niveles narrativos:** sin verificar.
9. **Todo lo no cubierto de idiomas** (ver `06`).

<!-- ======================= FIN DE 08_tecnicas_leidas_en_texto_completo.md ======================= -->

---


<!-- ======================= INICIO DE 09_titulos_forma_armonia_pop_y_recursos.md ======================= -->

# ▶ ARCHIVO 09_titulos_forma_armonia_pop_y_recursos.md

# Títulos, forma de canción, armonía pop, recursos melódicos y sonido (tercera pasada)

Continuación de `08`. Todo lo siguiente se **leyó en el texto de la página** (enlazada) salvo donde se marca. Sin temas legales. No se reproduce ninguna letra; las canciones se nombran solo como ejemplos del punto que ilustran. Fecha: 2026-12-06.

Etiquetas: **[L]** leído en el texto de la página · **[W]** de Wikipedia (fuente secundaria) · **[B]** bloqueado o sin verificar · **[D]** diseño mío para el programa.

---

## 1. Títulos (técnicas leídas)

### 1.1 Escribir *hacia* el título (Marty Dodson)
[L] [American Songwriter, 3 ago. 2020](https://americansongwriter.com/writing-to-your-title-marty-dods0n-songwriter-u/)
1. Empezar por el título (Dodson dice que casi siempre lo hace así).
2. Preguntarse: **"¿qué idea prepara mejor este título la primera vez?"** Objetivo: que sea **"inesperado e inevitable"** (cita a su mentor Tom Shapiro).
3. Decidir el ángulo de la **segunda aparición** del título, que debe ser **aún más interesante**.
4. Escribir toda la canción apuntando al título. Imagen: el título es el centro de una rueda de bicicleta y las estrofas y el puente son los radios; escribir *desde* el título hace que los radios salgan en direcciones distintas; escribir *hacia* él los hace converger.
5. **Filtro de control:** "¿estoy apuntando a mi título?". Si no, la idea se descarta, aunque esté relacionada. Las palabras asociadas en una lluvia de ideas no tienen que entrar en la canción.
- Ejemplo: "Everybody Wants To Go To Heaven" (co-escrita con Jim Collins): se descartan ideas sobre hospitales, mascarillas o guantes porque apuntan a la enfermedad y no al gancho del título.
- Observación: en mentorías, a menudo puede señalar en qué punto de la canción el autor encontró el título; antes de ese punto la canción "deambula".

### 1.2 Siete métodos para generar títulos (Kate Brunotts, eMastered, 2022)
[L] [eMastered](https://emastered.com/blog/song-title-ideas)
- Rasgos: títulos **cortos**, que generen **curiosidad** (título vulnerable, pregunta o referencia cultural) y **imágenes mentales** mediante recursos literarios; el título es la "puerta de entrada" al *play*.
- Métodos: (1) **usar el gancho**, una versión corta del estribillo ("Our Song"); (2) **referencia cultural** (solo si sigue vigente al publicarse); (3) **modismo**, y explorar qué significaría tomado literalmente; (4) **oxímoron** ("alone together"); (5) **frase de letra "cortada"** (el título no tiene que aparecer en la letra); (6) **algo muy específico** ("Flaming Hot Cheetos"); (7) **partir del tema central** y generar nombres desde el mensaje que debe quedar.
- Ejemplos: "This Must Be The Place" (hace preguntarse "¿qué lugar?"), "Fast Car", "Illicit Affairs", "So Hot You're Hurting My Feelings".

### 1.3 Cualidades y técnicas de generación (Songstuff)
[L] [Songstuff](https://songstuff.com/songwriting/article/creating_a_song_title)
- Once cualidades, entre ellas: evocar emoción e imágenes, ser memorable, original y universal, **insinuar sin revelarlo todo** (*tease*), **cinco palabras o menos**, reflejar el gancho lírico principal según género y perspectiva.
- Técnicas: **listas de sustantivos y adjetivos** combinadas en pares; investigar noticias e imágenes para extraer palabras clave y frases; **prosa libre** sobre el tema y extraer frases; combinar, medir contra la lista de cualidades y quedarse con una o más versiones de trabajo.

### 1.4 Qué falta
- Procedimiento detallado de **título ambiguo o de doble sentido**: solo se halló la sugerencia de modismo literal, oxímoron e insinuación. Nadie explica **cuántas veces** repetir el título. [B] Los siete artículos de BMI (sin leer) y dos de Berklee/iZotope devolvieron páginas de índice o tienda.
- **[D]** El programa debe generar varios títulos con distintos métodos, puntuarlos con las cualidades de Songstuff y exigir un **filtro de convergencia** (cada línea apunta al título).

---

## 2. Forma de canción (definiciones leídas)

### 2.1 Pre-estribillo, estribillo, puente
- **Pre-estribillo:** sección **opcional** tras el verso; otros nombres: *build*, *channel*, *transitional bridge*; conecta verso y estribillo con material intermedio, típicamente subdominante (IV o ii) u otras armonías de transición. Ejemplo teórico en Do mayor: un compás de La menor y uno de D7 (V7/V) preparan el estribillo en Sol mayor. El término *lift* no aparece definido en estas páginas. [W] [Song structure](https://en.wikipedia.org/wiki/Song_structure)
- **Puente:** sección contrastante que prepara el retorno del material original; añade sensación de progreso y puede introducir tensión; suele terminar en dominante y llevar una re-transición; sinónimos: *release*, *boredom-breaker*. Cita: el 80 % de los 20 primeros del Billboard Year-End Hot 100 de 2011 seguían una forma con puente (Stricklin, 2012). **Middle eight:** sección B de ocho compases de la forma de 32 compases, melodía significativamente distinta, suele aparecer tras el segundo estribillo; la terminología no está estandarizada. [W] [Bridge](https://en.wikipedia.org/wiki/Bridge_(music)) · [Thirty-two bar form](https://en.wikipedia.org/wiki/Thirty-two-bar_form)
- **Formato típico del pop moderno:** intro, verso, pre-estribillo, estribillo, verso, pre-estribillo, estribillo, puente, estribillo, con outro opcional. [W] [Song structure](https://en.wikipedia.org/wiki/Song_structure)

### 2.2 Formas
- **Verso-estribillo:** se remonta a los años 1840; dominante en el rock desde los años 60. *Contrastante* (verso y estribillo con música distinta: "That'll Be the Day", "California Girls", "Foxy Lady"); *simple* (misma armonía, como el blues de 12 compases: "Shake, Rattle, and Roll", "La Bamba"); *forma de verso simple* (una estrofa repetida: "Evil Ways"). [W] [Verse–chorus form](https://en.wikipedia.org/wiki/Verse%E2%80%93chorus_form)
- **AABA / 32 compases:** cuatro secciones de 8 compases; las A comparten melodía ("Over the Rainbow", "I Got Rhythm", "Make You Feel My Love"); puede haber un verso introductorio de unos 16 compases. [W] [Thirty-two bar form](https://en.wikipedia.org/wiki/Thirty-two-bar_form)
- **Estrófica** (misma música en cada estrofa) y **continua o *through-composed*** (música nueva en cada estrofa): solo nombradas, con definición mínima. **Blues de 12 compases:** ver §3.

### 2.3 Post-estribillo (Peres y Stroud)
- **Criterios de Asaf Peres:** (1) mantiene o aumenta la energía (si no, es puente o verso); (2) contiene un **gancho** melódico, vocal o instrumental (si no, es transición); viene justo después del estribillo. Tipos: **separado** (*detached*: funciona como un segundo estribillo con melodía y letra distintas, "Chandelier"), **adjunto** (*attached*: extensión directa del estribillo que repite el gancho, a menudo con vocables, "Umbrella", "Shape of You"), **híbrido** y **pop-drop** (término de Charlie Harding para la secuencia ascenso-caída de la música electrónica; "Delicate", "Clarity"). [W y L] [Wikipedia](https://en.wikipedia.org/wiki/Post-chorus) · [Top40 Theory](https://www.top40theory.com/blog/everything-you-need-to-know-about-the-postchorus)
- **Stroud (*Music Theory Online* 28.2, 2022)** sobre 1.335 canciones del Top 40 de 2010-2015: **13,3 %** tenían post-estribillo. Dos tipos: **codetta** (sección independiente de material de cierre que sigue al logro de cierre del estribillo; el estribillo es el clímax; "Roar", "Undo It") y **anthem** (sección memorable y climática tras un estribillo que construye tensión; el clímax cae en el post-estribillo; "Party Rock Anthem", "I Need Your Love"). Indicadores de cierre: repetición de motivos cortos y fragmentación de vocables; proporciones de 8 o 16 compases. [L] [MTO](https://mtosmt.org/ojs/index.php/mto/article/view/809/197)

---

## 3. Armonía pop: esquemas leídos (Open Music Theory 2e, LibreTexts)

[L] [7.07 Esquemas](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/07%3A_Popular_Music/7.07%3A_Introduction_to_Harmonic_Schemas_in_Pop_Music) · [7.08 Blues](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/07%3A_Popular_Music/7.08%3A_Blues-Based_Schemas) · [7.09 Cuatro acordes](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/07%3A_Popular_Music/7.09%3A_Four-Chord_Schemas) · [7.11 Puff](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/07%3A_Popular_Music/7.11%3A_Puff_Schemas) · [7.12 Modales](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/07%3A_Popular_Music/7.12%3A_Modal_Schemas)

- **Esquema armónico:** progresión de acordes habitual que suele repetirse en ciclos (sobre todo en estribillos); puede alterarse (cromatismo, inversiones) y seguir siendo reconocible.
- **Basados en el blues** ("lado bemol" del círculo de quintas; todos incluyen movimiento plagal): vamp **I–IV** (R&B, soul); **"suspiro plagal"** IV–iv–I; **doble plagal** ♭VII–IV–I; **plagal extendido** ♭VI–♭III–♭VII–IV–I; blues de 12 y 16 compases.
- **Cuatro acordes:** los más comunes son I, IV, V y vi. **Doo-wop** I–vi–IV–V (variante I–vi–ii–V; rotación IV–V–I–vi); **cantautor** vi–IV–I–V o I–V–vi–IV (ambiguo sin cadencia auténtica; variante deceptiva IV–I–V–vi); **hopscotch** IV–V–vi–I (habitual desde c. 2010; en menor VI–VII–i–III).
- **Puff:** basado en I–iii–IV (con mediante); variantes I–III♯–IV e i–III–iv; suele aparecer al inicio de frase, no en bucle; III♯ se interpreta como V/vi.
- **Modales:** mixolidio (doble plagal; vaivén I–♭VII); eólico (i–♭VII–♭VI–♭VII; cadencia eólica ♭VI–♭VII–i; lamento i–♭VII–♭VI–v); dórico (vaivén i–IV; color la ♮6); lidio (vaivén I–II♯; cadencia II♯–IV–I; color fi ♯4). Identificación por oído: primero la tercera del acorde de tónica, luego la séptima y el color.
- **Frase y forma de verso en pop:** una frase suele durar **cuatro compases** y corresponder a un verso de letra; estructuras **aa′** (dos partes), **aa′b** (tres, a menudo blues de 12 compases) y **srdc** (cuatro: *statement, restatement/response, departure, conclusion*, término de Walter Everett). [L] [7.03](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/07%3A_Popular_Music/7.03%3A_Melody_and_Phrasing)
- **Ritmo pop:** síncopa "directa" = acortar a la mitad la primera de una serie de notas iguales y adelantar las siguientes esa misma media duración (nivel de pulso o de división); **tresillo** 3+3+2 (también 3+2+3, 2+3+3; doble tresillo 3+3+3+3+2+2), más común que los tresillos reales. [L] [7.01](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/07%3A_Popular_Music/7.01%3A_Rhythm_and_Meter_in_Pop_Music)
- **Hipermétrica:** patrones de acento fuerte y débil por encima del compás escrito; lo habitual es agrupar de dos en dos (cuatro, ocho); la agrupación por tres es más rara. [L] [11.5](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/11%3A_Rhythm_and_Meter/11.05%3A_Hypermeter)
- **Movimiento plagal y engañoso:** (IV)–I prolonga la tónica (más que cerrar una frase); V(7)–vi evita una cadencia en lugar de crearla; vi en el bajo puede prolongar la tónica con IV6 o conectar tónica y predominante. [L] [4.10](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/04%3A_Diatonic_Harmony_Tonicization_and_Modulation/4.10%3A_Plagal_Motion_as_a_Form_of_Prolongation) · [4.11](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/04%3A_Diatonic_Harmony_Tonicization_and_Modulation/4.11%3A_La_(Scale_Degree_6)_in_the_Bass_at_Beginnings_Middles_and_Endings)
- **Mixtura modal:** tomar notas de la tonalidad paralela; cambia la calidad del acorde, no la función; más común en mayor tomando del menor; acordes con ♭6 solo: iiº6, ii∅7, iv; raíces alteradas se escriben ♭VI; I→i es habitual; V→v menos. **Tercera de Picardía:** pieza en menor que acaba en tónica mayor. [L] [5.1](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/05%3A_Chromaticism/5.01%3A_Modal_Mixture)
- **Contrapunto de primera especie** (nota contra nota sobre un *cantus firmus*): inicio con consonancia perfecta, final con unísono u octava; "clausula vera" en la cadencia final; prohibidas dos consonancias perfectas del mismo tipo seguidas; preferir grados conjuntos; sin tritono ni séptima como salto; **un solo clímax por línea, sin coincidir con el del cantus**; preferir movimiento contrario; no más de tres consonancias imperfectas del mismo tipo seguidas. [L] [2.2](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_(Gotham_et_al.)/02%3A_Counterpoint_and_Galant_Schemas/2.02%3A_First-Species_Counterpoint)
- **No hallado:** definiciones de pulso, división, compás simple y compuesto (páginas 11.2-11.4 vacías o 404).

---

## 4. Recursos melódicos y de textura (definiciones leídas en Wikipedia)

[W] Fuentes: [Call and response](https://en.wikipedia.org/wiki/Call_and_response_(music)) · [Counter-melody](https://en.wikipedia.org/wiki/Counter-melody) · [Inversion](https://en.wikipedia.org/wiki/Inversion_(music)) · [Augmentation](https://en.wikipedia.org/wiki/Augmentation_(music)) · [Diminution](https://en.wikipedia.org/wiki/Diminution) · [Retrograde](https://en.wikipedia.org/wiki/Retrograde_(music)) · [Ostinato](https://en.wikipedia.org/wiki/Ostinato) · [Riff](https://en.wikipedia.org/wiki/Riff) · [Ambitus](https://en.wikipedia.org/wiki/Ambitus_(music)) · [Tessitura](https://en.wikipedia.org/wiki/Tessitura) · [Hook](https://en.wikipedia.org/wiki/Hook_(music)) · [Word painting](https://en.wikipedia.org/wiki/Word_painting) · [Melisma](https://en.wikipedia.org/wiki/Melisma) · [Pedal point](https://en.wikipedia.org/wiki/Pedal_point) · [Backing vocalist](https://en.wikipedia.org/wiki/Backing_vocalist)

- **Llamada y respuesta:** técnica compositiva, a menudo dos frases distintas a modo de conversación; vocal, instrumental o ambas; equivale a la antifonía. Ejemplos: "Mannish Boy", "School Day", "Call Me Maybe", "The Boy Is Mine".
- **Contramelodía:** línea percibida como melodía, escrita para sonar a la vez que la principal, con papel subordinado; es polifonía, a diferencia de una parte de armonía de corista; en la fuga se llama contrasujeto.
- **Inversión melódica:** reflejar el contorno (si sube una tercera, baja una tercera); los intervalos pueden ser exactos o equivalentes diatónicos.
- **Aumentación:** presentar el motivo con valores más largos (canon por aumentación, a menudo el doble). **Disminución:** valores más breves, o dividir notas largas en adorno. **Retrógrado:** línea en reverso (*cancrizans*); puede aplicarse a alturas, ritmos o ambos.
- **Ostinato:** motivo o frase repetido de forma persistente, a menudo en la misma altura; en rock y jazz se llama riff o vamp; bajo ostinato = *ground bass*. **Riff:** figura corta y repetida en la melodía o el acompañamiento; BBC Radio 2 lo describe como el gancho principal; ejemplos citados: "Smoke on the Water", "Whole Lotta Love", "Smells Like Teen Spirit".
- **Ámbito (*ambitus*):** distancia entre la nota más alta y la más baja de una línea. **Tesitura:** el rango más cómodo para un cantante, donde su voz tiene su timbre característico; se determina por la porción más usada del rango (su "corazón"), no por los extremos; incluye el contorno melódico y la proporción de saltos.
- **Gancho:** idea musical, a menudo un riff, pasaje o frase corta, para hacer atractiva la canción y "atrapar el oído"; puede ser vocal o lírico, y suele estar en el estribillo; puede atraer por timbre vocal o instrumentación (el Electro-Theremin de "Good Vibrations").
- **Pintura de palabras:** música que refleja el significado literal de la letra (Handel, "Every valley": nota grave en *valley*; "Friends in Low Places": nota grave en *low*).
- **Melisma:** cantar una sílaba sobre varias notas; frente al canto silábico (una nota por sílaba). Ejemplos: "Vision of Love", "I Will Always Love You".
- **Pedal:** nota sostenida, típicamente en el bajo, durante la cual suena al menos una armonía extraña en las demás partes; empieza en consonancia y es la armonía la que resuelve; pedal invertido (fuera del bajo), doble pedal, *drone*.
- **Corista:** aporta armonía vocal al solista; puede cantar solo como introducción a la entrada del solista o como contramelodía.

---

## 5. Sonido, silencio, voz y cambios de tono

- **Sonido como gancho:** el timbre vocal o la instrumentación puede ser el gancho (Wikipedia, "Hook"); ganchos de sonido citados por *Computer Music*: percusión tonal (clave, cowbell 808), voz picada con reverb y delay, bajo con timbre automatizado, capa de transitorio, y "prestar atención al espacio entre las notas". Orientado a producción electrónica. No hay definición autorizada de *sonic hook*. [L] [MusicRadar](https://www.musicradar.com/how-to/16-quick-fire-ways-to-come-up-with-a-hook)
- **Silencio:** pausa justo antes del *fill* de batería en "In the Air Tonight", falso final en "Hallelujah" de Jeff Buckley y corte abrupto en "A Day in the Life". [L] [American Songwriter, Hopper](https://americansongwriter.com/3-of-the-best-uses-of-silence-in-rock-music)
- **Coros pop (Ingmar Kiang, SOS, 2013):** planificar el arreglo antes de grabar; las armonías no suelen aparecer hasta que la melodía está bien establecida; líneas simples en versos y armonías multipista para los momentos grandes; en muchos estribillos el coro se une al solista "como un igual" y le permite improvisar si está potente y ajustado; evitar unísonos donde las líneas cruzan la melodía. [L] [SOS](https://www.soundonsound.com/techniques/crafting-perfect-pop-backing-vocals)
- **Tonalidad y registro vocal:** conocer la extensión vocal; no construir melodías en los extremos; **la mayor parte en la zona media cómoda, la zona alta reservada a picos emocionales (p. ej. la nota más alta del estribillo)**; transponer para llegar a la zona alta solo cuando sea emocionalmente apropiado. Fuente de aficionado, calidad media. [L] [Music Theory for Guitar](https://www.musictheoryforguitar.com/right-key-for-singing) · [Singing For Dummies](https://www.dummies.com/article/academics-the-arts/music/voice/determining-your-appropriate-singing-key-177911)
- **Tempo y emoción (Eerola, Friberg y Bresin, 2013):** la clave más importante fue el **modo**, seguida de tempo, registro, dinámica, articulación y timbre; tempos rápidos predicen más felicidad y serenidad, lentos más tristeza; casi sin efecto en miedo. Es experimental, no consejo de composición. [L] [PMC3726864](https://pmc.ncbi.nlm.nih.gov/articles/PMC3726864)
- **Cambio de tono (Berklee, Pat Healy, 2024):** inyecta interés; el cambio ascendente es una forma "simple pero visceral" de reenganchar al oyente; debe usarse con moderación. Usos: coincidir con el significado de la letra; que la voz lidere el cambio tras caer los instrumentos ("I Will Always Love You"); sin preparación como narrativa de escape ("Getaway Car"); volver a casa ("Overjoyed"); más ejemplos: "Love On Top", "I Wanna Dance with Somebody", "Livin' on a Prayer". Técnicas (MusicRadar, 2024): salto directo (*trucker's gearchange*, mal visto), dominante aplicada, acorde pivote, tonalidades vecinas en el círculo de quintas; poner la nueva tónica en tiempo fuerte. [L] [Berklee](https://online.berklee.edu/takenote/modulation-101-berklee-online-instructors-on-how-to-leap-into-a-key-change/) · [MusicRadar](https://www.musicradar.com/how-to/use-key-changes-in-songs)

---

## 6. Lo que sigue sin cubrir (tras tres pasadas)

1. **Cómo se pone en práctica la distribución de dinámica y densidad por sección con medidas.** Las fuentes dan principios; los datos cuantitativos (cuántas capas por sección) solo aparecen en un blog sin respaldo. [P]
2. **Pedagogía vocal** (pecho, cabeza, *passaggio*) con fuente rigurosa: no hallada.
3. **Tempo (bpm) y elección de tempo** desde fuente de composición: no hallada; solo estudios experimentales.
4. **Definiciones de pulso, división y tipos de compás** del manual: no accesibles (404/vacías).
5. **Hooktheory** (teoría, tendencias): ilegible por JavaScript.
6. **Los siete artículos de BMI** (títulos, reescritura, punto de vista): 403; el acceso por archivo web fue denegado por el sistema de permisos y no se intentó de nuevo.
7. **Libros primarios** (Pattison completo, Webb, Perricone, Davis, Blume, Braheny): solo extractos, índices y descripciones.
8. **Compresión narrativa en la balada** y niveles narrativos de Genette: sin verificar.
9. **Ad-libs y ganchos vocales** como técnica de escritura: solo menciones.
10. **Análisis aplicado:** el método de análisis de canciones está descrito; falta aplicarlo a un corpus (con acceso a partituras y a letras con licencia de análisis).
11. **Demostración de nivel de experto:** ninguna fuente sustituye una prueba ciega con compositores profesionales.

<!-- ======================= FIN DE 09_titulos_forma_armonia_pop_y_recursos.md ======================= -->

---


<!-- ======================= INICIO DE 10_voz_ritmo_letra_balada_y_datos.md ======================= -->

# ▶ ARCHIVO 10_voz_ritmo_letra_balada_y_datos.md

# Voz, pulso y compás, herramientas de Pattison, balada, estadísticas y análisis de corpus (cuarta pasada)

Continuación de `09`. Se leyeron las páginas completas salvo donde se marca. Sin temas legales; no se reproducen letras. Fecha: 2026-12-06.

Etiquetas: **[L]** leído en el texto de la página · **[W]** Wikipedia (secundaria) · **[M]** medido por mí sobre un corpus (código y método descritos) · **[B]** bloqueado o sin verificar · **[D]** diseño mío.

---

## 1. La voz humana: registros, rangos y passaggio (para escribir a la medida del cantante)

Fuente: Wikipedia, leída en texto completo (con disputas señaladas); casi todas las cifras de registros y passaggio vienen del libro de Richard Miller y se presentan como "propuestas", no como consenso. [W] [Vocal register](https://en.wikipedia.org/wiki/Vocal_register) · [Voice type](https://en.wikipedia.org/wiki/Voice_type) · [Vocal range](https://en.wikipedia.org/wiki/Vocal_range) · [Passaggio](https://en.wikipedia.org/wiki/Passaggio) · [Belting](https://en.wikipedia.org/wiki/Belting_(music)) · [Falsetto](https://en.wikipedia.org/wiki/Falsetto) · [Fach](https://en.wikipedia.org/wiki/Fach)

- **Registros (ciencia del habla):** cuatro, de grave a agudo: *vocal fry*, **modal**, **falsete** y **silbido**. El modal es la voz normal del habla y de la mayoría del canto; un cantante entrenado puede emitir dos octavas o más. El falsete se solapa con el modal unas tres a cinco notas y suena "de flauta", con pocos armónicos y menos variación dinámica y de timbre. En pedagogía vocal el número de registros va de **1 a 7 según el autor, sin consenso**.
- **Pecho, mixta, cabeza:** pecho = registro más grave de los tres; "mixta" = zona intermedia (Miller: "medio bajo" mayormente pecho con algo de cabeza; "medio alto" al revés); cabeza = zona aguda sin ser falsete ni forzada. **Belting** = llevar la voz de pecho por encima del *passaggio* con una proporción de voz de cabeza; se llama también "pecho alto" o voz mixta; es un término descriptivo del uso de un registro. Las fuentes no coinciden en si "mixta" y *belting* son lo mismo, ni en su riesgo (unos hablan de constricción sin técnica, otros de que es seguro como "grito suave").
- **Passaggio:** zona de transición entre registros (también *break* o *lift*). Mujeres: dos (*primo* y *secondo*). Hombres: se debate si uno o dos. Ubicaciones de Miller (primo; secondo): soprano E♭4; F♯5. Mezzo E4; E5 o F5. Contralto G♯4/A4; D5. Tenor lírico D4; G4. Barítono lírico B3; E4. Bajo-barítono A3; D4. Fuentes distintas dan el paso de pecho a cabeza en E4, F4, G4, D4 o C♯4 según voz y autor.
- **Rangos orientativos de tipos de voz** (aproximados): soprano C4–C6; mezzo A3–A5; contralto F3–F5; tenor C3–C5; barítono A2–A4; bajo E2–E4. El rango "útil" es menor que el máximo.
- **Tesitura frente a rango:** la clasificación se basa en la **tesitura** (la zona donde la voz está más cómoda la mayor parte del tiempo), que pesa más que el rango. Lo más arriesgado es el agudo forzado: practicar por encima de la mejor tesitura de la persona aumenta la tensión y el riesgo de nódulos; los extremos del rango exigen una emisión "muy cuidadosa"; cantar grave es menos dañino salvo que se fuerce. El *passaggio* son zonas inestables; una grieta puede corregirse cambiando de vocal.
- **Consecuencias para componer [D]:** (1) fijar la tesitura del cantante y escribir la mayor parte de la melodía ahí; (2) reservar los picos de altura para momentos emocionales (acorde con el consejo de §ya leído en `09`); (3) evitar que frases largas cuelguen justo en el *passaggio*; (4) permitir transposición; (5) para cada línea, indicar el registro previsto (pecho/mixta/cabeza/falsete).

---

## 2. Pulso, división, compás y tempo (definiciones leídas)

[W] [Beat](https://en.wikipedia.org/wiki/Beat_(music)) · [Meter](https://en.wikipedia.org/wiki/Metre_(music)) · [Time signature](https://en.wikipedia.org/wiki/Time_signature) · [Tempo](https://en.wikipedia.org/wiki/Tempo) · [Tuplet](https://en.wikipedia.org/wiki/Tuplet) · [Swing](https://en.wikipedia.org/wiki/Swing_time) · [Backbeat](https://en.wikipedia.org/wiki/Beat_(music)) · [Four on the floor](https://en.wikipedia.org/wiki/Four_on_the_floor_(music)) · [Groove](https://en.wikipedia.org/wiki/Groove_(music)) · [Rubato](https://en.wikipedia.org/wiki/Tempo_rubato) · [Anacrusis](https://en.wikipedia.org/wiki/Anacrusis)

- **Pulso (*beat*):** unidad básica de tiempo, el pulso regular del nivel mensural. Los niveles métricos más rápidos que el pulso son **divisiones**; los más lentos, **múltiplos**. **Subdivisión:** empieza dos niveles por debajo del pulso (con negra como pulso, al dividir en semicorcheas); otra página la define como la figura siguiente más corta que el pulso (**discrepancia entre páginas**). **Downbeat:** primer tiempo del compás. **Upbeat:** último tiempo del compás anterior.
- **Compás (*meter*):** patrón regular y recurrente de tiempos fuertes y débiles; los puntos métricos no siempre suenan, pero se implican. Por número de tiempos: duple, triple, cuádruple; más de cuatro: quíntuple, séptuple. **Simple:** cada tiempo se divide en dos (numerador 2, 3, 4…). **Compuesto:** cada tiempo se divide en tres (numerador 6, 9, 12, que cuenta divisiones, no tiempos): 6/8 compuesto duple, 9/8 triple, 12/8 cuádruple. Un compás de 5 se trata como 3+2 o 2+3.
- **Lectura del compás:** el número inferior es la figura contada (potencia de 2); el superior, cuántas de esas figuras hay por compás. Pulso habitual: **60 a 140 por minuto** (según la página).
- **Tempo:** velocidad en pulsos por minuto; a menudo indica también carácter. Tabla de la página, "muy aproximada" en 4/4: Largo 40–66; Adagio 44–76; Andante 56–108; Moderato 108–120; Allegro 120–156; Vivace 156–176; Presto 168–200. Una marca verbal no permite deducir un metrónomo.
- **Tresillos y tuplets:** dividir el pulso en un número de partes iguales distinto del que permite el compás; tresillo = tres figuras ocupan lo que normalmente ocupan dos.
- **Swing:** alargar y acortar alternadamente la primera y la segunda nota de pares de subdivisiones. Razones del texto: *straight* 1:1; *swing suave* entre 1:1 y 2:1; *swing de tresillo* 2:1; *swing duro* entre 2:1 y 3:1; 3:1 con puntillo. En jazz "suele estar entre 1:1 y 3:1"; es más amplia a tempos lentos y más estrecha a tempos rápidos. **Shuffle:** la primera nota de un par puede durar el doble o más que la segunda.
- **Backbeat:** acentuación sincopada en el contratiempo; en 4/4 son los tiempos 2 y 4. **Four on the floor:** acentos uniformes con bombo en cada tiempo (1, 2, 3, 4), asociado a disco y música electrónica de baile.
- **Groove:** sensación de "feel"; según Pressing, fenómeno cognitivo que surge de patrones rítmicos concurrentes alineados con pulsos recurrentes; según Coquelet, tocar ligeramente antes o después del pulso.
- **Rubato:** libertad expresiva con aceleraciones y frenados; "tiempo robado" de un compás para dárselo a otro; el acompañamiento puede mantener un pulso estricto mientras la melodía es flexible.
- **Anacrusa (*pickup*):** nota o grupo que precede al primer tiempo fuerte de un compás dentro de una frase; refuerza el primer tiempo; el primer compás completo tras la anacrusa es el compás 1; en poesía, sílabas átonas extramétricas al inicio del verso.
- **Elección de tempo en composición [B/débil]:** un blog (Fast Rhymes, 2025, sin autor, rangos sin respaldo empírico) propone 60–80 intimista, 80–110 relajado con *groove*, 110–130 enérgico o bailable, 130+ urgente; texto triste sobre tempo alegre da efecto agridulce. **No usar como dato.** [L] [Fast Rhymes](https://fastrhymes.com/blog/the-role-of-tempo-in-songwriting-how-speed-affects-your-songs-feel)

---

## 3. Más herramientas de Pat Pattison (su sitio oficial)

[L] [Lyric tips](https://www.patpattison.com/pat-s-lyric-tips) · [POV](https://www.patpattison.com/pov) · [Productive repetition](https://www.patpattison.com/productive-repetition) · [Setting words to music](https://www.patpattison.com/setting-words-to-music) · [Rhythms and variations](https://www.patpattison.com/rhythms-and-variations) · [Rhyme schemes](https://www.patpattison.com/copy-of-pov-verse-development) · [Making Metaphors II](https://americansongwriter.com/making-metaphors-part-ii-exercises/)

- **Metáforas, ejercicios:** (1) con otras personas, hacer listas arbitrarias de cinco adjetivos y cinco sustantivos, combinar pares y escribir una frase por cada uno; (2) igual con **verbos y sustantivos** (da mejores resultados; los verbos son los "amplificadores de potencia"); (3) pares sustantivo-sustantivo escritos en las tres formas de identidad expresada; (4) cinco pasos: cinco adjetivos → un sustantivo para cada uno; cinco sustantivos → un verbo; cinco verbos → un sustantivo; cinco sustantivos → un adjetivo (incluye participios); cinco sustantivos → otro sustantivo.
- **Símil frente a metáfora:** el símil no transfiere el foco, la metáfora sí; varias comparaciones → símil; una comparación sostenida en toda la canción → metáfora. **"Tocar en una tonalidad":** agrupar palabras de la "tonalidad" de una palabra central (por ejemplo *marea* o *luna*) y combinarlas en frases cortas.
- **Punto de vista:** preguntas base: **¿quién habla?, ¿a quién?, ¿por qué?** Primera persona narrativa (una historia con lección para el oyente, "plano medio") frente a **dirección directa** (hablar al interlocutor, "primer plano"); según Pattison, la canción debe tratar del oyente, no del cantante. Hacer una **revisión de punto de vista** con los cuatro puntos de vista antes de cerrar la canción y fijar el punto de vista antes de construir los versos. "You" puede ser singular, plural, genérico o equivalente a "yo"; si hay contraste implícito, se acentúa y va en tiempo fuerte.
- **Repetición productiva:** (1) en preguntas con pronombre interrogativo, quitar el pronombre y repetir el auxiliar (*"Who do you love?"* → *"Do you love?"*); (2) en presente de primera o segunda persona, quitar el sujeto para aislar el verbo y crear un mandato (no funciona en tercera); (3) en pasado o futuro, usar el infinitivo (*to*) para crear un mandato en presente.
- **Prosodia, método:** decir la línea varias veces sin escucharse, luego despacio, y anotar qué sílabas suben de tono; comprobar que las acentuadas caen en tiempos fuertes y que las átonas no; las frases musicales deben coincidir con las ideas de la letra (si una pausa corta una idea, se pierde el sentido); distinguir "what's" interrogativo (acentuado) del relativo (átono); lema: **"preservar la forma natural del lenguaje"**.
- **Ritmo y variaciones:** un patrón establecido crea expectativa; la síncopa es una sílaba átona en posición fuerte que la rompe; la variación debe lograrse **ordenando las sílabas naturales**, no torciendo la acentuación de las palabras; usar el patrón para apoyar el significado.
- **Esquemas de rima y movimiento:** las mismas palabras con distinto esquema cambian el "movimiento": **aabb** (se detiene cada dos versos), **abab** (unidades de cuatro), **xxaa** (rima sorpresa al final), **abba** (ondulante, nostálgico), más rima interna. Consejo: "probar siempre las opciones". Poner las imágenes primero: cuanto antes aparece una imagen, antes la canción se vuelve sobre el oyente.
- **No leídos (enlaces del menú):** "Looking for the Perfect Match", "Developing Verse Ideas", "Co-Writing", "Structure Creates Expectations", "Language & Songwriting", "Lyric & Melodic Phrases", "Body Language of Your Song", "The Art of Phrasing".

---

## 4. La balada: narración cantada (lo leído)

[W] [Ballad](https://en.wikipedia.org/wiki/Ballad) · [Child Ballads](https://en.wikipedia.org/wiki/Child_Ballads) · [Murder ballad](https://en.wikipedia.org/wiki/Murder_ballad) · [Broadside ballad](https://en.wikipedia.org/wiki/Broadside_ballad) · [Refrain](https://en.wikipedia.org/wiki/Refrain) · [Strophic form](https://en.wikipedia.org/wiki/Strophic_form) · [Through-composed](https://en.wikipedia.org/wiki/Through-composed_music)

- **Balada:** forma de verso, a menudo narrativa y cantada; sin estructura prescrita; muchas usan cuartetas ABCB o ABAB; los pareados son raros; suele ser concisa y apoyarse en **imágenes más que en descripción**. La repetición puede ser del cuarto verso de estrofas sucesivas, de los versos tercero y cuarto, o de estrofas enteras; los **refranes** se incluyen en cada estrofa. Nacieron como canciones de baile con refrán. Tres clases: tradicional, *broadside* (hoja impresa por un lado, desde el siglo XVI, a menudo con el título de una melodía conocida) y literaria.
- ***Child Ballads*:** 305 baladas inglesas y escocesas recopiladas por Francis James Child (1882-1898); más pesadas y oscuras.
- **Balada de asesinato:** subgénero que narra un suceso y a veces antecedentes y consecuencias; tres perspectivas: la del asesino, la de la víctima y la distante.
- **Refrán frente a estribillo:** el refrán es la línea repetida dentro de una sección, con la misma melodía y rimas; puede ser independiente de la narración o portar contenido narrativo; el estribillo es una sección formal aparte.
- **Estrófica** (la misma música en cada estrofa, AAA) frente a ***through-composed*** (música nueva en cada estrofa; "Erlkönig" de Schubert; pocas canciones populares la usan).
- **No confirmado:** técnicas de compresión narrativa (empezar en la crisis, repetición incremental, saltar y detenerse). La página de "repetición incremental" de Wikipedia redirige a un método de estudio y no sirve. [B]

---

## 5. Estadísticas de listas de éxitos con fuente (limitadas)

- **Tempo y modo en el Hot 100 (Schellenberg y von Scheve, divulgado por Scientific American, 2012):** el tempo medio bajó de **116 BPM en los años 60 a unos 100 en los 2000**; las canciones pasaron de menos de 3 minutos a unos 4; el **modo mayor** pasó de ~85 % en los 60 a ~40 % en los 2000. No da tamaño de muestra y no se leyó el artículo original. [L] [Scientific American](https://www.scientificamerican.com/article/scientists-discover-trends-in-pop-music/)
- **Variabilidad de tempo (Carter y von Appen, *Intégral*, 2025):** sobre 255 sencillos del Hot 100 (1966-1995) hay fuerte caída de variabilidad de tempo desde 1979 por click tracks y secuenciación. Solo el resumen. [L] [Intégral](https://theory.esm.rochester.edu/integral/?p=9705)
- **Cifras de BPM medio por década, claves más comunes y cuota de menor en top 10:** vienen de resúmenes de búsqueda o páginas no abiertas (Towards Data Science 403, Rolling Stone 402). **No usar.** [B]
- **Ad-libs y ganchos vocales (iZotope, Daniel Dixon, 2018):** el auge de los ad-libs "los ha hecho tan importantes, si no más, que las voces principales"; se usan como firma sonora; funcionan en rutina de llamada y respuesta; técnica: doblar una sola palabra o frase con distinta voz o efecto. [L] [iZotope](https://www.izotope.com/en/learn/vocal-production-tips-6-ways-to-create-magic-vocal-moments) · [Berklee, topline](https://online.berklee.edu/takenote/what-is-topline-songwriting/)
- **[D]** El programa no debe fijar un tempo "típico": debe medirse por género y año con datos propios (ver §6).

---

## 6. Análisis propio de un corpus de canciones populares (medido, reproducible)

**Corpus:** colección Essen de canciones populares incluida en la librería de análisis music21 (baladas alemanas, canciones infantiles, canciones de Erk, Böhme, Fink, Zuccalmaglio, canciones de Luxemburgo, Irlanda, Chequia y **canciones populares chinas** del grupo "han") más *Aird's Airs* (melodías escocesas). **Método:** se tomó la voz superior de cada melodía; se estimó la tonalidad con el analizador de la librería; se midieron intervalos, ámbito, posición del clímax, grados de escala, repetición de compases y forma por grupos de cuatro compases (semejanza de intervalos ≥ 0,7). **Código y datos de salida (reproducibles):** `analisis_corpus/analyze.py`, `analisis_corpus/aggregate.py` y `analisis_corpus/summary.json`.

### 6.1 Resultados medidos (9.682 melodías; 550.801 intervalos) [M]

**Límites antes de usar estos números:** es música **popular y folclórica transcrita** (siglos XVIII-XX, sobre todo europea y china), **no pop actual**; cada canción es una sola estrofa de la voz superior, sin letra ni armonía; la tonalidad la estima un algoritmo (en las melodías pentatónicas chinas puede equivocarse de centro); la "forma" por grupos de cuatro compases es aproximada. Sirven como **datos de partida sobre cómo se mueve una melodía cantable**, no como reglas de éxito.

**Intervalos entre notas consecutivas (todo el corpus):** grado conjunto (1-2 semitonos) **47,4 %**; tercera (3-4) **19,9 %**; nota repetida **19,2 %**; cuarta a quinta (5-7) **10,1 %**; salto de 8-12 semitonos **3,2 %**; más de una octava **0,1 %**. Es decir, **cerca del 87 % de los movimientos son grado, tercera o nota repetida**. El 46,3 % de los intervalos con movimiento son ascendentes.

**Ámbito de la melodía:** mediana **13 semitonos** (octava más un semitono); **46,6 %** cabe en una octava y **69,4 %** en una novena (14 semitonos). Escocia (*Aird's Airs*, melodías de aire) es la excepción: mediana 17 y solo 9,8 % en una octava.

**Qué ocurre después de un salto (≥ 5 semitonos), 73.613 casos:**
| Intervalo previo | Cambia de dirección | Misma dirección | Repite nota |
|---|---|---|---|
| Paso (1-2 st), 254.767 casos | 35,0 % | 51,1 % | 13,9 % |
| Tercera (3-4 st) | 49,1 % | 33,4 % | 17,4 % |
| Salto 5-7 st | 54,8 % | 21,0 % | 24,3 % |
| Salto ≥ 8 st | **66,1 %** | 12,9 % | 21,0 % |
- Tras un salto grande, **la melodía suele volver en sentido contrario** (66 % tras ≥ 8 semitonos) y **raramente sigue en la misma dirección** (13 %). Tras un paso, en cambio, lo más probable es **seguir en la misma dirección** (51 %). Los saltos descendentes se recuperan en sentido contrario con más frecuencia (62,4 %) que los ascendentes (54,5 %). Se confirma con datos la regla de oficio de "compensar un salto con movimiento en sentido contrario", aunque aquí solo el **21,6 %** de los casos recupera además por grado (1-2 semitonos).

**Clímax (nota más aguda):** posición mediana en el **35 %** de la melodía; solo el **30,2 %** de las canciones tiene la nota más aguda **una sola vez** (clímax único), lo normal es repetirla. La **segunda mitad** de la melodía es más grave que la primera en el **40,8 %** de las canciones (en las canciones chinas, **73 %**, con el clímax al comienzo, mediana 9 % de la melodía: contorno claramente descendente).

**Inicio y final (grado de la escala sobre la tónica estimada):** terminan en la **tónica el 69,0 %**, en la tercera el 9,8 % (4 semitonos, en mayor) y en la quinta el 9,1 %. **Empiezan en la quinta el 47,7 %** y en la tónica el 30,0 %: muchísimas canciones comienzan con anacrusa sobre la dominante. En las canciones chinas el final está repartido entre tónica (41,2 %) y quinta (39,1 %); puede reflejar su pentatonía y no un error, pero **no se verificó**.

**Notas de la escala (porcentaje de notas, mayor):** tónica 19,1 %; segundo grado 15,8 %; tercero 19,6 %; cuarto 9,9 %; quinto 21,6 %; sexto 8,6 %; séptimo 4,5 %; notas cromáticas <1 % cada una. Es decir, **tónica, tercero y quinto suman ~60 %** de las notas. En menor: tónica 19,7 %, tercero menor 16,8 %, cuarto 16,9 %, quinto 19,7 %, y el séptimo bajo un 8,5 %.

**Modo (estimado):** **78,1 % mayor**, 21,9 % menor (las alemanas 85 % mayor; las chinas 57,5 % mayor).

**Compás:** 2/4 (26,2 %), 4/4 (25,2 %), 3/4 (15,9 %), 6/8 (12,9 %), 3/8 (3,7 %). Mediana de **14 compases** por melodía (Escocia e Irlanda, 17).

**Repetición y forma (grupos de 4 compases):** el **16,0 %** de los compases repite exactamente el contorno de intervalos de un compás anterior (Irlanda 24,4 %, Escocia 22,7 %). Las formas más frecuentes: **ABCD 24,7 %** (cuatro frases distintas), **AABC 13,9 %**, ABCDE 7,6 %, **AABA 4,9 %**, AABB 3,5 %, ABCB 3,2 %. Las melodías irlandesas se distinguen: **AABA 19,2 %**. Interpretación: en estas canciones **la frase se repite menos de lo que sugieren las plantillas de pop** (que tienen versos y estribillos repetidos); aquí cada canción es una sola estrofa.

**Uso para el programa [D]:** estas distribuciones son **a priori** razonables para generar melodías cantables (sobre todo la mezcla de intervalos, la compensación tras saltos, el ámbito de una octava y la alta presencia de tónica-tercera-quinta), pero hay que **medir el mismo conjunto de variables sobre un corpus de canciones pop con licencia de análisis, por idioma y época**, antes de fijar umbrales de calidad.

### 6.2 Armonía de pop-rock medida: 200 canciones (Rock Corpus, De Clercq y Temperley) [M]

**Corpus:** *Rock Corpus* (de Clercq y Temperley; portal público rockcorpus.midside.com): 200 canciones de la lista de Rolling Stone de las 500 mejores (1950-1990) con análisis armónico en números romanos hecho **por dos analistas por separado** (DT y TdC) y archivos de acordes con su momento de inicio en compases. Se analizaron 194 y 195 canciones (las demás no tenían suficientes acordes). **Código y resultados:** `analisis_corpus/harmony.py` y `analisis_corpus/harmony_summary.json`. Referencia académica: De Clercq y Temperley (2011), *Popular Music* 30(1). **Límites:** es rock y pop de 1950-1990 de EE. UU. y Reino Unido; no incluye pop actual ni música latina; la lista tiene sesgo de canon; no conseguí la lista con años, así que **no hay comparación por décadas**.

**Los dos analistas coinciden casi al detalle** (diferencias de 1-2 puntos), lo que da confianza en las medidas.

**Frecuencia de acordes** (% de los acordes; DT / TdC): **I 25,5 / 24,9**, **IV 21,0 / 21,1**, **V 15,3 / 15,7**, i 7,7 / 8,2, **♭VII 7,7 / 7,0**, **vi 5,8 / 5,7**, ii 4,3 / 3,7, ♭VI 3,7 / 3,5, ♭III 2,1 / 2,3, iii 1,8 / 1,6, v 1,5 / 1,7, iv 1,3 / 2,0. **I, IV y V suman ~62 %.** Acorde de menor ausente de la tonalidad mayor: el **vi** pesa solo ~6 % en este corpus (muy por debajo de su peso en el pop posterior a 2000, que no está medido aquí).

**Vocabulario:** mediana de **5 acordes distintos por canción**; **45-48 % usan 4 o menos** y **76-77 % usan 6 o menos**. Solo ~9-10 % del tiempo armónico cae en acordes con raíz no diatónica (♭II, ♭III, ♯IV, ♭VI, ♭VII).

**Acordes "prestados" (porcentaje de canciones que los contienen):** **♭VII 36,6 / 36,9 %**, **♭VI 20,6 / 19,5 %**, **♭III 19,1 / 18,5 %**, **iv menor 10,8 / 11,3 %**, ♭II 4,1 / 5,1 %.

**Movimiento de la raíz entre acordes distintos** (semitonos hacia arriba, % de los movimientos; DT / TdC): **cuarta ascendente (5) 27,5 / 28,4 %** (equivale a quinta descendente: V→I, I→IV), **quinta ascendente (7) 23,5 / 24,6 %**, **segunda mayor ascendente (2) 15,7 / 15,2 %** (por ejemplo ♭VII→I), **segunda mayor descendente (10) 14,0 / 12,8 %** (I→♭VII, IV→♭III…), tercera menor (3) ~4,4 %, sexta mayor ascendente (9) ~4,8 %, trítono 0,2 %. Es decir, **más de la mitad de los cambios son por cuarta o quinta** y casi otro tercio por segunda mayor.

**Pares de acordes más comunes** (% de los cambios; DT): IV→I 11,9 %, I→IV 10,8 %, V→I 7,9 %, I→V 5,5 %, IV→V 5,1 %, V→IV 2,9 %, I→♭VII 2,9 %, I→vi 2,8 %, ♭VII→I 2,2 %.

**Tres acordes más frecuentes** (apariciones; canciones que los contienen, DT): **I–IV–I (1.221; 103)**, IV–I–IV (959; 77), **V–I–IV (740; 90)**, IV–V–I (611; 65), IV–I–V (583; 72), I–V–I (498; 63), I–IV–V (493; 44). **Cuatro acordes** más frecuentes: IV–I–IV–I (756; 66), I–IV–I–IV (744; 59), IV–V–I–IV (402; 43), I–IV–V–I (360; 33), V–I–IV–I (353; 69), I–♭VII–I–♭VII (261; 9 canciones).

**Ritmo armónico (duración de cada acorde, en compases):** **mediana de 1 compás**; **37-40 % de los acordes dura un compás** y **36 %, medio compás**; 11 % dura dos; 5-6,5 % dura un cuarto de compás. **No hay patrón de "I–V–vi–IV" dominante en este corpus de 1950-1990**: IV–I–IV–I e I–IV–I–IV aparecen en 59-69 canciones y la progresión I–♭VII–I–♭VII, en solo 9.

**Contraste con lo leído:** la cifra de Hooktheory (tras I, V es el acorde siguiente el 31 %) no es comparable (otra muestra y otra definición). Los esquemas "de cuatro acordes" I–V–vi–IV del Open Music Theory (§3 de `09`) describen el pop posterior; este corpus muestra lo que dominó antes: **I–IV–V más ♭VII**. **Conclusión de diseño [D]:** el programa debe tener **perfiles de armonía por época y estilo medidos**, no una única lista de "progresiones pop".

### 6.3 Prosodia real del inglés cantado: acento frente a tiempo del compás (80 canciones, 22.024 sílabas) [M]

**Corpus:** archivos de acentos del *Rock Corpus* (De Clercq y Temperley): por cada sílaba, su posición en el compás, su altura, su acento (diccionario de pronunciación de la Universidad Carnegie Mellon: 0 átona, 1 acento primario, 2 secundario; las palabras funcionales de una sílaba se tratan como átonas) y su palabra. Solo canciones en 4/4 o con 2/4 ocasional. **Código y resultados:** `analisis_corpus/prosody.py` y `analisis_corpus/prosody_summary.json` (no se reproduce ninguna letra). **Límites:** son 80 canciones de rock y pop de 1950-1990 en **inglés**; el acento viene de un diccionario, no de la interpretación; **no sirve para otros idiomas**, que necesitan su propio estudio.

**Notación:** T1-T4 = los cuatro tiempos; Y1-Y4 = el "y" (contratiempo) posterior a cada tiempo; "otro" = posiciones de semicorchea.

**Cuántas sílabas hay en cada posición** (% de las sílabas): T1 12,0 %; T2 10,5 %; T3 9,5 %; T4 10,7 %; Y1 9,0 %; Y2 10,6 %; Y3 9,1 %; Y4 12,3 %; otro 16,2 %. Es decir, **la mitad de las sílabas caen en contratiempo o en subdivisiones menores**.

**Tasa de sílabas con acento primario según la posición:**
| Posición | % acentuadas | % átonas |
|---|---|---|
| **T1** | **79,1** | 19,7 |
| **T3** | **73,8** | 25,0 |
| Y4 | 48,2 | 51,0 |
| Y2 | 42,3 | 55,4 |
| T2 | 41,6 | 56,1 |
| T4 | 36,1 | 60,8 |
| Y1 | 28,7 | 69,0 |
| Y3 | 22,4 | 75,9 |
(Línea de base: el 45,4 % de todas las sílabas tiene acento primario.)

**Dónde cae cada tipo de sílaba:**
- **Acentuadas (primarias):** T1 20,8 %; T3 15,4 %; Y4 13,1 %; otro 12,5 %; Y2 9,9 %; T2 9,6 %; T4 8,5 %; Y1 5,7 %; Y3 4,5 %. **Solo el 36,3 % cae en los tiempos 1 o 3; el 54,4 % cae en alguno de los cuatro tiempos.**
- **Átonas:** otro 19,3 %; Y3 13,2 %; T4 12,4 %; Y4 11,9 %; Y1 11,8 %; T2 11,2 %; Y2 11,2 %; **T3 y T1 solo 4,5 % cada una** (el 9,0 % en total).

**Duración (en compases):** la sílaba acentuada dura de media **0,233** (mediana 0,188) y la átona **0,169** (mediana 0,125). **El 45,8 % de las acentuadas dura una negra o más, frente al 23,9 % de las átonas.**

**Altura:** una sílaba es **más aguda que ambas vecinas** en el **18,8 %** de las acentuadas y solo en el **8,3 %** de las átonas.

**Qué dice esto para componer [D]:**
1. La regla "sílaba fuerte en tiempo fuerte" **se cumple como tendencia fuerte, no como ley**: el 79 % de las sílabas en el tiempo 1 y el 74 % en el tiempo 3 son acentuadas, pero **uno de cada cinco** no lo es.
2. **Lo más infrecuente (y lo que más "suena mal")** es una sílaba átona en tiempo 1 o 3 (9 % de las átonas) y una acentuada en Y1 o Y3 (22-29 % de esas posiciones).
3. El acento también se marca por **duración** (casi el doble de probabilidad de ser larga) y, en menor medida, por **altura** (picos melódicos).
4. Más de la mitad de las sílabas acentuadas **no están en tiempo 1 ni en tiempo 3**: la prosodia se cuida en la melodía, no solo en el compás.
5. **Umbrales iniciales para un comprobador [D]**, a calibrar por idioma y estilo: señalar como sospechosa una línea donde una sílaba átona recibe un tiempo 1 o 3 *y* una nota larga; o una acentuada va en Y1/Y3 con una nota corta. Estas cifras sirven solo para **inglés de rock y pop 1950-1990**.

### 6.4 Melodías vocales de pop-rock medidas: 194 canciones, 59.591 notas (Rock Corpus) [M]

**Corpus:** transcripciones de la melodía vocal en grados de escala con el momento de inicio de cada nota (solo inicios; la duración se infiere de la nota siguiente), hechas a oído por De Clercq y Temperley, cada uno la mitad de las canciones. **Código y resultados:** `analisis_corpus/melody_rock.py` y `analisis_corpus/melody_rock_summary.json`. **Límites:** rock y pop de 1950-1990 en inglés; la posición en el compás viene redondeada a dos decimales y se cuadra en una rejilla de 16 posiciones (distorsiona las canciones en 6/8 y 12/8); una frase se define como una secuencia de notas sin silencio mayor de medio compás (definición mía, no del corpus).

**Comparación con las melodías populares tradicionales (§6.1):**
| Medida | Pop-rock (vocal) | Canciones populares |
|---|---|---|
| Nota repetida | **31,4 %** | 19,2 % |
| Grado conjunto (1-2 st) | 41,7 % | 47,4 % |
| Tercera (3-4 st) | 18,2 % | 19,9 % |
| Cuarta a quinta (5-7 st) | 6,7 % | 10,1 % |
| Salto 8-12 st | 1,8 % | 3,2 % |
| Intervalos ascendentes (de los que se mueven) | 43,6 % | 46,3 % |
| Ámbito mediano | **17 semitonos** | 13 semitonos |
| Ámbito dentro de una octava | **16,0 %** | 46,6 % |
- La melodía de pop-rock es **más "hablada"** (casi un tercio de notas repetidas) y tiene **más ámbito** (mediana de una cuarta por encima de la octava; el 63 % cabe en una duodécima).
- **Registro habitual de la voz:** nota más grave mediana, MIDI 52 (Mi3); nota más aguda mediana, MIDI 69,5 (entre La4 y Si♭4). Mezcla voces masculinas y femeninas, sin separar.

**Tras un intervalo:** después de un paso por grado, **la dirección cambia el 41,4 %**, sigue el 38,4 % y se repite nota el 20,2 %. Después de un salto de ≥ 5 semitonos, **cambia de dirección el 56,6 %**, se repite nota el 28,7 % y solo sigue en la misma dirección el 14,7 %. Es decir, también en pop-rock **se compensa el salto**, como en las canciones tradicionales.

**Frases (≥ 4 notas; 4.729 frases):** mediana de **8 notas** y **1,25 compases** (rango intercuartílico 0,83-2,26 compases). **La nota más aguda de la frase** cae en el **interior** (54,2 %), en la **primera nota** (33,9 %) o en la **última** (11,9 %). **La segunda mitad de la frase es más grave que la primera en el 59,1 %** de las frases (tendencia descendente).
- **Última nota de la frase (grado sobre la tónica):** tónica **38,4 %**, quinta (7 st) 15,7 %, tercera mayor (4 st) 11,8 %, sexta (9 st) 10,6 %, segunda (2 st) 9,6 %, tercera menor (3 st) 4,9 %. **Primera nota de la frase:** tónica 26,3 %, quinta 16,9 %, tercera 16,5 %, sexta 8,8 %.
- **Notas de la escala (% de todas las notas):** tónica **26,5 %**, quinta 15,3 %, tercera mayor 12,7 %, segunda 12,6 %, cuarta 8,4 %, sexta 8,6 %, tercera menor 7,9 %, séptima menor 4,5 %, séptima mayor 2,3 %.

**Ritmo (rejilla de 16 posiciones por compás, 4/4 asumido):**
- Inicios de nota en **los cuatro tiempos: 42,3 %** (posición 1: 12,1 %; tiempos 2-4: 10,0-10,2 % cada uno); en **el "y" de cada tiempo (corcheas débiles): 35,7 %**; en **posiciones de semicorchea: 22,1 %**.
- Intervalo entre notas sucesivas (en semicorcheas): **2 (corchea) 41,9 %**, **1 (semicorchea) 20,6 %**, **4 (negra) 19,2 %**, 3 (corchea con puntillo) 8,2 %, 6 (negra con puntillo) 3,9 %, 8 (blanca) 3,1 %.
- Es decir, la mayoría de la melodía se mueve en **corcheas**, con negras y semicorcheas como segundo plano.

**Uso para el programa [D]:** estas distribuciones sirven como **a priori** de un generador de melodías vocales de pop-rock en inglés (mezcla de intervalos con mucho de nota repetida, ámbito de ~una duodécima, finales de frase sobre tónica/quinta/tercera, compensación tras saltos, ritmo de corcheas). **Para otros estilos e idiomas hay que medir con corpus propios.**

### 6.5 Cómo se relaciona la melodía con los acordes: 191 canciones, 58.604 notas (Rock Corpus) [M]

**Método:** para cada nota de la melodía se buscó el acorde vigente en ese instante (las armonías y las melodías usan la misma rejilla de compases y se emparejaron por autor de la transcripción) y se comprobó si la nota pertenece al acorde (triada según mayúscula o minúscula del número romano; se añade la séptima si el símbolo la indica; se tratan aparte los acordes disminuidos, aumentados y con cuarta suspendida). **Código y resultados:** `analisis_corpus/melody_harmony.py` y `analisis_corpus/melody_harmony_summary.json`. **Límites:** la clasificación de notas del acorde es una aproximación (las extensiones como novena o sexta cuentan solo cuando el símbolo las incluye); rock y pop de 1950-1990 en inglés.

- **El 61,6 % de las notas de la melodía son notas del acorde vigente.** Por tanto, **casi cuatro de cada diez notas son ajenas al acorde**, mucho más que en la música clásica.
- **Según la posición:** **tiempo 1: 69,2 %**; tiempos 2-4: 62,8 %; corcheas débiles: 60,2 %; semicorcheas: 58,1 %. La probabilidad de nota de acorde sube en los tiempos fuertes, pero **la diferencia es de ~10 puntos**, no un salto.
- **Fin de frase:** la **última nota de la frase es nota del acorde en el 73,2 %** de los casos.
- **Notas ajenas al acorde:** solo el **33,9 %** son "de paso o bordadura" (llegan y salen por grado conjunto); el **39,0 %** cae en un tiempo (no en subdivisión débil). Es decir, en pop-rock **abundan las notas ajenas al acorde que no son de paso**, algo que las reglas clásicas de notas de paso no describen.
- **Notas respecto de la raíz del acorde** (% de todas las notas): **raíz 22,5 %**, **quinta 21,4 %**, **tercera mayor 12,2 %**, segunda 9,4 %, cuarta 8,0 %, sexta 7,7 %, **séptima menor 7,0 %**, **tercera menor 7,0 %**, séptima mayor 2,2 %, sexta menor 1,2 %, cuarta aumentada 1,2 %. La **tercera menor sobre acordes mayores** (nota "azul") y la **séptima menor** (blues y mixolidio) pesan cada una un ~7 % de las notas.

**Uso para el programa [D]:** una melodía creíble de pop-rock **no puede forzar que todas las notas sean notas del acorde** (en este corpus lo es el 62 %); conviene que el generador mantenga **~70 % de notas del acorde en el tiempo 1 y en el final de frase**, permita ~40 % de notas ajenas, y acepte **notas ajenas en tiempo** y notas "azules". Para otros géneros hay que medir de nuevo.

### 6.6 Notas por sílaba y estructura de las letras (rock en inglés) [M]

**Corpus:** (a) transcripciones con melismas marcados entre paréntesis (96 canciones; 27.590 sílabas); (b) letras de 80 canciones del mismo corpus (3.202 líneas; 19.120 palabras), tal como las recogieron los autores de internet, con la pronunciación del diccionario de Carnegie Mellon para contar sílabas y rimas. **Código y resultados:** `analisis_corpus/lyrics_melisma.py` y `analisis_corpus/lyrics_melisma_summary.json`. **No se reproduce ninguna letra;** solo se publican totales. **Límites:** 80 canciones de rock y pop de 1950-1990 en inglés; los saltos de línea de las letras son los de la transcripción de internet, no necesariamente los del autor; el diccionario toma la primera pronunciación y las palabras ausentes no entran en la rima; una rima por palabra final **idéntica** (repetir la palabra) se cuenta como relación de rima en los esquemas.

**Notas por sílaba (melismas):**
- **1,128 notas por sílaba** de media: el canto es **casi silábico**.
- **El 8,4 % de las sílabas es melismática** (una sílaba sobre varias notas); aun así, **el 18,8 % de las notas** está dentro de un melisma.
- Longitud del melisma: **2 notas 70,5 %**, 3 notas 18,4 %, 4 notas 6,3 %, 5 notas 2,7 %, 6 notas 0,8 %; media 2,53.

**Longitud de línea:** mediana de **7 sílabas** (rango intercuartílico 5-9) y **6 palabras**. Distribución de sílabas por línea: 3 → 5,2 %; 4 → 8,2 %; 5 → 10,6 %; **6 → 14,9 %**; 7 → 13,2 %; 8 → 12,9 %; 9 → 10,1 %; 10 → 6,9 %; 11 → 5,7 %; 12 → 4,2 %. Es decir, **cerca del 51 % de las líneas tiene entre 6 y 8 sílabas.**

**Estrofas:** mediana de **38 líneas por canción**. Por número de líneas: **4 líneas 31,0 %**, 6 líneas 12,2 %, 3 líneas 10,6 %, 5 líneas 7,9 %, 2 líneas 7,0 %, 8 líneas 6,7 %, 7 líneas 6,0 %.

**Repetición y vocabulario:** la **mediana de líneas repetidas en la canción es del 41,3 %** (hay líneas idénticas a otras); la razón de líneas distintas sobre totales es 0,73; **la razón entre palabras distintas y palabras totales (TTR) es 0,386**, muy baja (mucha repetición de palabras).

**Pronombres (% de todas las palabras):** **"yo" (I, me, my…) 8,2 %**; **"tú" (you…) 4,1 %**; nosotros 1,2 %; él/ella 1,2 %; ellos 0,5 %. **En el 62,5 % de las canciones el pronombre más frecuente es el de primera persona del singular** y en el 20,0 % el de segunda persona; en el 8,8 % el de tercera singular, en el 7,5 % el de "nosotros".

**Rima final de línea:**
- Entre **líneas adyacentes:** ninguna relación 64,2 %; **palabra final idéntica 15,1 %**; **rima perfecta 10,5 %**; asonante 9,0 %; consonante 1,2 %. Entre **líneas alternas:** ninguna 61,4 %; idéntica 17,0 %; asonante 10,8 %; perfecta 9,7 %; consonante 1,1 %.
- **El 53,3 % de las líneas rima (o repite la palabra final) con otra línea de su estrofa.**
- **Esquemas de las 185 estrofas de 4 líneas** (letra igual = misma rima o misma palabra): **ABCD 23,2 %** (sin rima), **ABCB 13,5 %**, **ABAB 11,4 %**, AABC 8,1 %, AAAA 8,1 %, **AABB 6,5 %**, ABCC 5,9 %, AABA 5,9 %, ABAC 5,9 %, AAAB 4,9 %.

**Qué dice esto para componer [D]:**
1. **La rima de final de verso en el rock inglés es mucho menos regular que lo que enseñan los manuales**: casi una cuarta parte de las estrofas de 4 líneas no rima y **ABCB** (rima solo la 2.ª y la 4.ª) supera a **AABB** (13,5 % frente a 6,5 %).
2. **Repetir la palabra final** es casi tan frecuente (15 %) como una rima perfecta (10,5 %): es un recurso real, no una falta.
3. Un generador debería producir **líneas de 5-9 sílabas** (con la mitad en 6-8), **cuatro líneas por estrofa en un tercio de los casos** y **bastante repetición literal (~40 % de las líneas)**.
4. El **"yo"** domina las letras de esta muestra (~8 % de las palabras): conviene controlar el punto de vista (ver §3 de `10` y Pattison) y **no fijar la persona por defecto**.
5. **Cerca de una nota por sílaba**: salvo canciones concretas, el texto y la melodía se escriben **sílaba a nota**; los melismas suelen ser de dos notas.
6. Estas cifras valen **solo para este corpus en inglés**; en español, portugués, árabe, japonés, etc. la rima, la longitud y la repetición deben medirse con corpus propios.

---

## 7. Lo que sigue sin cubrir

1. **Compresión narrativa en la balada** y su fuente académica (Gummere, *The Popular Ballad*; no leído).
2. **Pedagogía vocal rigurosa** más allá de Wikipedia (Miller, Sundberg): solo secundaria.
3. **Tempo y tonalidad en pop actual con datos abiertos:** no hay fuente abierta leída con muestra y fecha; habría que medir sobre un corpus propio de pop con licencia de análisis.
4. **BMI** (siete artículos), **Hooktheory**, **Soundfly:** inaccesibles.
5. **Libros primarios** de Webb, Perricone, Davis, Blume.
6. **Prueba ciega con compositores profesionales** para medir "nivel de experto".

<!-- ======================= FIN DE 10_voz_ritmo_letra_balada_y_datos.md ======================= -->

---


<!-- ======================= INICIO DE 11_datos_medidos_espanol_y_otras_fuentes.md ======================= -->

# ▶ ARCHIVO 11_datos_medidos_espanol_y_otras_fuentes.md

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

<!-- ======================= FIN DE 11_datos_medidos_espanol_y_otras_fuentes.md ======================= -->

---


<!-- ======================= INICIO DE 12_letras_y_poesia_medidas_por_idioma_y_genero.md ======================= -->

# ▶ ARCHIVO 12_letras_y_poesia_medidas_por_idioma_y_genero.md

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

<!-- ======================= FIN DE 12_letras_y_poesia_medidas_por_idioma_y_genero.md ======================= -->

---


<!-- ======================= INICIO DE 13_datos_medidos_pop909_mpb_gtsinger.md ======================= -->

# ▶ ARCHIVO 13_datos_medidos_pop909_mpb_gtsinger.md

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

<!-- ======================= FIN DE 13_datos_medidos_pop909_mpb_gtsinger.md ======================= -->

---
