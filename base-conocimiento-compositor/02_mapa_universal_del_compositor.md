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
