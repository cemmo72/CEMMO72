# Base de conocimiento para un programa compositor de canciones y letras

Documento de investigación. Fecha de elaboración: 2026-12-06.

## 0. Regla de honestidad de este documento

Cada afirmación lleva una etiqueta de certeza. Nada se rellena de memoria sin decirlo.

| Etiqueta | Significado |
|---|---|
| **[F]** | Fuente: la afirmación sale de una página consultada en esta investigación. Se enlaza la URL. Son resúmenes de búsqueda, no lectura de la obra completa, salvo que se indique. |
| **[M]** | Manual: conocimiento estándar de teoría musical y métrica. Es consenso de cualquier manual, pero **no se contrastó con un enlace en esta sesión**. Hay que citar un manual concreto antes de darlo por cerrado. |
| **[P]** | Por medir: dato numérico o estadístico que **no** se afirma aquí. El programa debe calcularlo desde datasets reales (sección 9), no hardcodearlo. |

Lo que NO está en este documento a propósito: BPM "típicos" por género, porcentajes de uso de progresiones, "fórmulas secretas de hits" sin fuente. Los BPM y las estadísticas se tratan como [P].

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
Estos son principios de oficio de la tradición (escena concreta, detalle específico, evitar cliché, "mostrar y no explicar"). **[M]**: son consenso de práctica, no hallazgos empíricos. Cada uno debe convertirse en un chequeo medible (sección 8).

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
- Este es el punto donde un LLM falla más: **no fiarse de su intuición de sílabas ni de rima**. Usar código determinista (sección 8).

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

## 7. Derechos de autor y ética (riesgo real para un programa)

- **Autoría de obras con IA (EE. UU.)**: la Oficina de Copyright (Parte 2, 29 enero 2025) concluye que las salidas de IA generativa solo se protegen si una persona determinó suficientes elementos expresivos; los prompts por sí solos no bastan. Usar IA como ayuda no descalifica una obra, y selección/arreglo humano puede protegerse. No recomendó cambiar la ley. [F] [copyright.gov](https://www.copyright.gov/newsnet/2025/1060.html) · [Library of Congress](https://blogs.loc.gov/copyright/2025/02/inside-the-copyright-offices-report-copyright-and-artificial-intelligence-part-2-copyrightability/) · [Reed Smith](https://www.reedsmith.com/en/perspectives/2025/02/copyright-office-anticipated-part-two-report-ai-addressing-copyrightability)
  - Implicación: si el usuario quiere derechos sobre la canción, debe haber **intervención humana demostrable** (editar, arreglar, elegir). El programa debería registrar qué decidió el humano.
  - Esto es jurisdicción de EE. UU. Otras jurisdicciones difieren: **no verificado aquí**.
- **Plagio por progresiones**: en "Thinking Out Loud" (Sheeran), el Segundo Circuito (nov. 2024) halló que los elementos compartidos eran demasiado comunes para proteger, y el Tribunal Supremo se negó a revisar el caso el 16 jun. 2025 sin dar razones, es decir, **no falló sobre el fondo**. [F] [CTV](https://www.ctvnews.ca/entertainment/article/supreme-court-declines-to-hear-copyright-appeal-that-alleged-ed-sheeran-copied-marvin-gaye-song/) · [RouteNote](https://routenote.com/blog/u-s-supreme-court-ends-thinking-out-loud-copyright-battle/)
  - Implicación: las progresiones comunes son de uso libre en la práctica, pero **melodía y letra específicas no**. El programa necesita un comprobador de similitud contra corpus.
- **Entrenamiento con obras protegidas**: UMG y Warner resolvieron con Udio (oct./nov. 2025) y Warner con Suno; Sony sigue litigando contra ambos; UMG contra Suno, y GEMA y Koda tienen reclamaciones contra Suno. Suno planea modelos con licencia en 2026. Estado a fecha de las fuentes; **no se confirmó el estado actual en diciembre de 2026**. [F] [MBW (UMG-Udio)](https://www.musicbusinessworldwide.com/universal-music-settles-udio-lawsuit-strikes-deal-for-licensed-ai-music-platform) · [MBW (WMG-Suno)](https://www.musicbusinessworldwide.com/warner-music-group-settles-with-suno/) · [Rolling Stone](https://www.rollingstone.com/music/music-features/suno-warner-music-group-AI-music-settlement-lawsuit-1235472868/)
  - Implicación: **elegir datasets de entrenamiento con licencia clara**. Esto es un riesgo del proyecto, no un detalle.

---

## 8. Cómo debe ser el programa (diseño a partir de lo anterior)

Esto es una propuesta de ingeniería, no un hecho de investigación.

### 8.1 Principio central
Un LLM solo **no** compone a nivel experto: falla en conteo de sílabas, acento y rima en español (§5), y tiende a la media estadística, es decir, al cliché. La arquitectura debe combinar:
1. **LLM** para ideación, imagen, narrativa y reescritura.
2. **Código determinista** para sílabas, acento, rima, métrica contra notas, similitud y cumplimiento de forma.
3. **Datos reales** para progresiones, contornos y estadísticas de género.
4. **Bucle de crítica y revisión** con rúbrica.
5. **Humano en el bucle** (también necesario para derechos, §7).

### 8.2 Flujo
1. **Entrevista (brief)**: género, subgénero, idioma, tema, emoción, intensidad 1-10, público, referencias, tipo, duración, perspectiva, estructura. Es el flujo que pide el usuario: no escribir sin completarlo.
2. **Plan interno**: conflicto, objetivo emocional, hook principal y secundario, imágenes, metáfora dominante, arco emocional, estabilidad por sección (§1.1).
3. **Forma**: secciones con función (§1.2), duración objetivo.
4. **Armonía y melodía** (simbólico, MIDI/MusicXML), guiadas por transiciones reales de datos (§2.2) y contornos (§2.3).
5. **Letra contra la melodía**: asignar sílabas a notas con el detector de acento; acentos fuertes sobre tiempos fuertes.
6. **Críticos**: prosodia, rima, clichés, imágenes concretas, coherencia emocional, similitud con obras existentes.
7. **Revisión iterativa** hasta cumplir umbrales; salida solo del resultado final, como pide el usuario.

### 8.3 Chequeos medibles (convertir el oficio en pruebas)
- Cada línea: conteo de sílabas cantadas = notas asignadas; acento tónico sobre pulso fuerte.
- Rima: tipo (consonante/asonante) coherente con la estabilidad pretendida.
- Lista de frases-cliché por idioma (se construye con corpus, no de memoria).
- Concreción: proporción de sustantivos concretos y detalles sensoriales vs. abstractos.
- Hook: aparece en título y estribillo; repetición controlada.
- Emoción: valencia/activación objetivo vs. medida, por separado en música y letra (§3).
- Similitud: comparación contra corpus con umbral; nunca copiar melodía ni versos.

### 8.4 Herramientas y datasets (existencia verificada; licencias a revisar)
- **POP909**: 909 canciones pop, melodía vocal, instrumento principal y acompañamiento de piano en MIDI alineados con el audio; anotaciones de tempo, pulso, tonalidad y acordes. [F] [GitHub](https://www.github.com/music-x-lab/POP909-Dataset) · [arXiv 2008.07142](https://arxiv.org/abs/2008.07142)
- **Lakh MIDI**: cerca de 176.000 MIDIs (las cifras varían por fuente), **sin metadatos**. [F] [Anticipatory Music Transformer](https://arxiv.org/pdf/2306.08620)
- **Hooktheory** (TheoryTab/Trends): ver §2.2. Revisar sus términos de uso antes de entrenar o raspar datos. **[no verificado]**
- music21 (toolkit de musicología computacional): la búsqueda no devolvió fuente. **No verificado en esta sesión.**
- Licencias de estos datasets para uso comercial: **no verificadas**. Son un punto crítico (§7).

---

## 9. Lagunas pendientes (qué falta para que el documento sea completo y contrastado)

1. **Teoría base** [M]: cerrar con un manual concreto citado (armonía tonal, escalas/modos, ritmo).
2. **Fichas por género**: investigar cada género de la lista del §6 con fuentes específicas y estadísticas desde datasets, sin cifras de memoria.
3. **Estadísticas de forma y tempo por género y año**: calcularlas desde datos reales ([P]).
4. **Letra en español**: corpus de letras con licencia para listar clichés y medir concreción; verificar reglas de sílaba tónica y monosílabos átonos.
5. **Lectura primaria**: leer los libros citados (Pattison, Webb, Huron, Margulis) en lugar de resúmenes. Los hallazgos de este documento son de segunda mano.
6. **Derecho fuera de EE. UU.** (UE, España, México, Latinoamérica) y estado de los litigios a fecha actual.
7. **Datasets**: licencias exactas y términos de uso.
8. **Evaluación humana**: diseñar una prueba ciega con compositores profesionales para medir "calidad de experto". Sin esa prueba, la afirmación "nivel de compositor humano" no se puede demostrar.

---

## 10. Bibliografía y enlaces consultados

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
- Copyright IA: https://www.copyright.gov/newsnet/2025/1060.html · https://blogs.loc.gov/copyright/2025/02/inside-the-copyright-offices-report-copyright-and-artificial-intelligence-part-2-copyrightability/
- Sheeran: https://www.ctvnews.ca/entertainment/article/supreme-court-declines-to-hear-copyright-appeal-that-alleged-ed-sheeran-copied-marvin-gaye-song/
- Suno/Udio: https://www.musicbusinessworldwide.com/universal-music-settles-udio-lawsuit-strikes-deal-for-licensed-ai-music-platform · https://www.musicbusinessworldwide.com/warner-music-group-settles-with-suno/
- Datasets: https://www.github.com/music-x-lab/POP909-Dataset · https://arxiv.org/abs/2008.07142 · https://arxiv.org/pdf/2306.08620
