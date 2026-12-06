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
