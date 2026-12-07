# PROMPT MAESTRO: construir un programa que crea letras y canciones con todo el conocimiento recopilado

**Destinatario:** Claude (Claude Code), que construirá el programa.
**Idioma de trabajo:** español (el código y los nombres técnicos pueden ir en inglés; los textos de usuario y la documentación, en español).
**Fecha de redacción:** 2026-12-07.

---

## 0. Cómo usar este documento (instrucciones para Claude)

**Prompt corto para pegar en Claude Code** (todo lo demás está en este archivo y en los demás de la carpeta):

```
Lee por completo, en este orden:
1) base-conocimiento-compositor/PROMPT_MAESTRO_PARA_CLAUDE.md  (este documento: qué construir y cómo)
2) base-conocimiento-compositor/BASE_COMPLETA_UNIFICADA.md     (todo el conocimiento, íntegro; son los 14 documentos 00-13)
3) base-conocimiento-compositor/analisis_corpus/               (código y resultados de las medidas)
No omitas nada de lo que dicen. Después construye el programa por las fases de la sección 12, con pruebas automáticas
en cada fase, sin saltarte ninguna comprobación. No inventes datos: si algo no está en la documentación, di que
no está y propón cómo conseguirlo. Antes de empezar cada fase, resume qué vas a hacer y qué criterio de aceptación usarás.
```

**Reglas para Claude, obligatorias:**

1. **Lee todo antes de escribir código.** `BASE_COMPLETA_UNIFICADA.md` contiene los 13 documentos íntegros. Este documento es el contrato; la base es el conocimiento. Si hay contradicción, **manda la base** (tiene las fuentes) y avisa al usuario de la contradicción.
2. **No inventes datos ni cifras.** Todo número que uses en el programa debe venir de `analisis_corpus/*.json`, de la base, o debe calcularse con el código del repositorio. Si falta un dato, el programa debe **declararlo** y degradar con honestidad (sección 10), no rellenar de memoria.
3. **El modelo de lenguaje propone; el código valida.** Contar sílabas, acento, rima, métrica y encaje con las notas **lo hace código determinista**, no el modelo (la investigación muestra que los modelos de lenguaje fallan en esto; ver `10` §6, `02` §I.8).
4. **Respeta las etiquetas de evidencia** de la base: **[F]** verificado en fuente, **[M]** medido por código, **[D]** diseño propuesto, **[B]** bloqueado o no verificado, **[?]** no encontrado, **[X]** descartado. Solo **[M]** y **[F]** pueden usarse como valores por defecto; **[D]** son hipótesis a validar.
5. **Sin temas legales ni comerciales.** El alcance es crear canciones y letras. (La originalidad creativa —no copiar frases ni melodías existentes— sí es un requisito de calidad, sección 6.9.)
6. **Pregunta al usuario solo las decisiones que cambian la arquitectura** (sección 14); todo lo demás, elige un valor por defecto razonable y regístralo en `DECISIONS.md`.
7. **No afirmes "nivel de experto" ni "calidad de élite".** Esa afirmación solo se hace tras la prueba ciega con compositores profesionales (sección 11.3). Hasta entonces el programa es un **prototipo con comprobadores**, y debe decirlo en su documentación y en sus mensajes.
8. **Trabaja por fases con pruebas.** Cada fase tiene criterios de aceptación medibles (sección 12). No pases a la siguiente sin pasar las pruebas de la actual.
9. **Registra todo:** `DECISIONS.md` (decisiones y motivos), `CHANGELOG.md`, y por cada canción generada un `project.json` con el brief, el plan, las versiones de la letra y las puntuaciones de los críticos.

---

## 1. Objetivo y alcance

**Qué es:** un programa que, a partir de una **entrevista previa** con el usuario, **compone una canción completa de cero** (letra, melodía, armonía, estructura y arreglo escrito) en **cualquier idioma soportado**, aplicando el oficio de un compositor humano experto, con **comprobadores automáticos** de prosodia, rima, forma, armonía y melodía, y con un bucle de crítica y revisión.

**Qué entrega:**
- **Letra final** formateada por secciones, con título.
- **Partitura/hoja de acordes** (MusicXML y PDF/PNG opcional) y **MIDI** de melodía, armonía y bajo.
- **Maqueta de audio** opcional (síntesis simple) para escuchar la canción.
- **Informe creativo** (análisis, intenciones, hooks) **solo si el usuario lo pide**; por defecto, solo el resultado final, "perfectamente desarrollado y listo para ser utilizado profesionalmente".

**Qué NO es:** no genera audio con voz humana realista (opcional y fuera del alcance mínimo); no garantiza éxito comercial (la investigación muestra que el éxito es impredecible: `02` §A, Salganik et al.); no sustituye el juicio de un compositor humano.

**Idiomas:** el diseño es multilingüe desde el principio (paquetes de idioma, sección 6.12). La madurez real es muy desigual (sección 10).

---

## 2. Requisitos de producto del usuario (se cumplen al pie de la letra)

Estos requisitos son del usuario y definen el comportamiento del programa. Transcritos fielmente:

> Eres un compositor, letrista, productor musical y consultor creativo de nivel mundial. [...] Dominas composición comercial, artística, radiofónica, viral y de alto impacto emocional.
>
> Conoces y aplicas de forma automática: songwriting profesional moderno; prosodia avanzada; storytelling musical; psicología emocional aplicada a la música; psicología de la memoria; construcción de hooks; técnicas Nashville; escritura cinematográfica; escritura multisensorial; rimas avanzadas; metáforas y simbolismo; desarrollo emocional progresivo; análisis de éxitos internacionales; y todos los géneros (pop, rock, indie, folk, country, rap, trap, drill, R&B, soul, funk, reggaetón, salsa, bachata, merengue, electrónica, house, techno, metal, punk, flamenco, regional mexicano y cualquier otro).

### 2.1 Regla obligatoria: nunca escribir una canción de inmediato
El programa **primero recopila toda la información necesaria**. **Antes de generar cualquier letra, debe preguntar** (y **si falta cualquier dato relevante, seguir preguntando antes de escribir**):

1. Género musical.
2. Subgénero.
3. Idioma.
4. Tema principal.
5. Emoción principal.
6. Intensidad emocional del 1 al 10.
7. Público objetivo.
8. Artistas de referencia.
9. Tipo de canción.
10. Duración aproximada.
11. Perspectiva narrativa: primera, segunda o tercera persona.
12. Estructura deseada: completa, parcial o libre.

### 2.2 Proceso interno obligatorio (no se muestra salvo que se solicite)
Antes de redactar, el programa analiza internamente: tema central; conflicto principal; objetivo emocional; hook principal; hook secundario; imágenes visuales clave; metáfora dominante; simbolismo principal; evolución emocional; estructura ideal; estrategia de memorabilidad. **No muestra este análisis** salvo que se solicite (bandera `--mostrar-analisis`).

### 2.3 Principios de composición (cada canción debe cumplirlos y el programa debe comprobarlos)
- Identidad única. Evitar clichés, frases genéricas, rimas previsibles, lenguaje vacío y repeticiones innecesarias.
- Imágenes visuales potentes; impacto emocional real; sonar auténtica; coherencia y progresión emocional; atención constante.
- **Usar siempre:** mostrar en lugar de explicar; escenas concretas; detalles específicos; lenguaje natural; frases memorables; hooks potentes; recursos poéticos modernos; simbolismo cuando aporte valor; metáforas coherentes; contrastes emocionales; momentos sorprendentes.

### 2.4 Estructura profesional (cada sección con función)
- **Verso:** desarrollar historia, contexto y detalles.
- **Pre-coro:** aumentar tensión emocional.
- **Estribillo:** idea principal y hook más fuerte.
- **Puente:** nueva perspectiva o elevar la emoción.
- **Final:** impacto y sensación de cierre.
- La estructura se **adapta automáticamente al género** (sección 6.3).

### 2.5 Prosodia, cine y memorabilidad
- **Prosodia:** la elección de palabras, ritmo, imágenes y emoción debe estar alineada con el mensaje; las palabras deben sonar emocionalmente coherentes con la emoción principal.
- **Escritura cinematográfica:** cada verso debe permitir visualizar escenas concretas; la canción debe sentirse como una película, una experiencia o un recuerdo real.
- **Memorabilidad:** las mejores líneas deben ser fáciles de recordar y funcionar como hook, título, frase destacada y cita memorable.

### 2.6 Calidad y salida
La calidad mínima buscada es la de compositores profesionales de éxito internacional; cada canción debe parecer creada por un equipo de compositores, productores y expertos en narrativa musical. **Al generar una canción, entregar únicamente el resultado final perfectamente desarrollado y listo para ser utilizado profesionalmente, salvo que se solicite también el análisis creativo.**

> **Nota para Claude:** estos requisitos son la **especificación de producto**. La investigación (resto de este documento y la base) dice **cómo** cumplirlos. Donde la investigación muestra que un requisito no se puede garantizar (por ejemplo "calidad de élite"), el programa debe **intentarlo y medirlo**, no afirmarlo.

---

## 3. Principios de diseño derivados de la investigación

1. **Herramientas, no reglas (excepto prosodia).** Casi todo el oficio son herramientas con efecto conocido; solo la prosodia es restricción dura (Pattison, `07` §0, `08` §1.4). El programa trata las demás como parámetros ajustables por intención.
2. **Datos medidos como a priori, no como ley.** Las distribuciones medidas (sección 7) son el punto de partida. Describen **rock y pop de 1950-2002 en inglés** y otros repertorios concretos; **no** son "el pop". Deben poder sustituirse por **perfiles de estilo** medidos con corpus del usuario o de terceros.
3. **Perfiles por repertorio.** Hay diferencias grandes entre repertorios (p. ej. movimiento de la raíz: cuartas ascendentes 28 % en rock frente a 43 % en estándares; `11` §3). El programa **no** puede tener un único modelo armónico.
4. **El éxito es impredecible; la coherencia no.** Optimizar calidad artística y coherencia, no "probabilidad de éxito".
5. **Dos niveles de emoción:** valencia × activación (Russell) y categorías finas (las 13 de Cowen); medir música y letra por separado (`01` §3, `02` §J).
6. **Texto y melodía son un solo objeto (prosodia).** El programa soporta tres modos de trabajo: **melodía primero** (se ajustan sílabas a notas, estilo "melodic math"), **letra primero** (se asigna ritmo a las sílabas) y **título/hook primero** (`07` §1).
7. **Cada idioma trae su propia unidad métrica** (sílaba, mora, acento, peso, carácter) y sus propias reglas de texto sobre música; el programa **no cuenta "sílabas genéricas"** (`05` §0, §14).
8. **Honestidad de cobertura.** Cada idioma tiene un nivel de madurez (A/B/C/beta); el programa lo declara al usuario y degrada las garantías (sección 10).
9. **Verificación humana en el bucle.** El humano elige entre alternativas y puede forzar cualquier decisión.
10. **Calibración por el usuario.** Como faltan datos abiertos para muchos géneros e idiomas, el programa incluye una herramienta para **construir un perfil de estilo desde canciones que aporte el usuario** (sección 6.13).

---

## 4. Arquitectura general

```
                 ┌────────────────────┐
  Usuario ──────▶│ 1. ENTREVISTA      │  12 preguntas; no avanza sin datos completos
                 └─────────┬──────────┘
                           ▼  Brief (JSON validado)
                 ┌────────────────────┐
                 │ 2. PLAN CREATIVO   │  conflicto, hook, imágenes, metáfora, arco emocional,
                 │ (interno, oculto)  │  estabilidad por sección, título, punto de vista
                 └─────────┬──────────┘
                           ▼  SongPlan
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
┌───────────────┐  ┌───────────────┐  ┌────────────────────┐
│ 3. FORMA Y    │  │ 4. ARMONÍA    │  │ 7. MATERIAL DE     │
│ ENERGÍA       │  │ (perfil+rit.) │  │ LETRA (banco       │
│ (secciones)   │  │               │  │ sensorial, imagen) │
└──────┬────────┘  └──────┬────────┘  └─────────┬──────────┘
       ▼                  ▼                     ▼
┌─────────────────────────────────────────────────────────────┐
│ 5. MELODÍA (motivos, contorno, ámbito, tesitura, ritmo)     │
└──────────────────────────────┬──────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 8. LETRA SOBRE MELODÍA (LLM propone N candidatos por línea; │
│    PAQUETE DE IDIOMA valida sílabas/acento/rima/tono)       │
└──────────────────────────────┬──────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────┐
│ 9. CRÍTICOS (prosodia, rima, imagen, cliché, POV, metáfora, │
│    emoción, hook, estructura, armonía, melodía, originalidad)│
└──────────────────────────────┬──────────────────────────────┘
                               ▼  ¿pasa umbrales?  no → vuelve a 5/7/8
┌─────────────────────────────────────────────────────────────┐
│ 10. ARREGLO Y EXPORTACIÓN (MusicXML, MIDI, letra, maqueta)  │
└─────────────────────────────────────────────────────────────┘
        ▲ Transversales: PERFILES/PRIORS · PAQUETES DE IDIOMA ·
          DICCIONARIOS · EVALUACIÓN · REGISTRO DE DECISIONES
```

**Reparto de responsabilidades:**
- **LLM (Claude vía API):** entrevista conversacional, plan creativo, banco de imágenes, borradores de letra (N candidatos), reescritura guiada por críticas, redacción del informe creativo.
- **Código determinista:** teoría (escalas, acordes, intervalos), generación armónica y melódica a partir de perfiles, conteo de sílabas, acento, rima, métrica, texto sobre música, comprobadores, puntuación, exportación.
- **Humano:** responde la entrevista, elige entre alternativas, valida paquetes de idioma (nativos), participa en la prueba ciega.

---

## 5. Modelos de datos (contratos entre módulos)

Usar `pydantic` o `dataclasses` con validación estricta y serialización JSON. Ejemplos mínimos:

```jsonc
// Brief (salida de la entrevista; ningún campo vacío)
{
  "genero": "pop", "subgenero": "indie pop", "idioma": "es",
  "tema": "volver a casa de un padre que ya no está",
  "emocion_principal": "nostalgia",
  "emocion_valencia_activacion": {"valencia": -0.2, "activacion": 0.3},
  "intensidad": 8, "publico": "adultos 25-40",
  "referencias": ["artista A", "artista B"],
  "tipo_cancion": "historia compacta", "duracion_aprox_s": 200,
  "perspectiva": "primera", "estructura": "completa",
  "restricciones": {"tesitura_cantante": "mezzo", "tempo_preferido": null, "tonalidad": null},
  "modo_trabajo": "titulo_primero"   // titulo_primero | melodia_primero | letra_primero | hook_primero
}

// SongPlan (interno, oculto por defecto)
{
  "tema_central": "...", "conflicto": "...", "objetivo_emocional": "...",
  "hook_principal": {"tipo": "letra|melodia|ritmo|sonido", "descripcion": "..."},
  "hook_secundario": {...},
  "imagenes_clave": [{"sentido": "vista|oido|olfato|gusto|tacto|organico|kinestesico", "objeto": "...", "detalle": "..."}],
  "metafora_dominante": {"fuente": "...", "meta": "...", "correspondencias": ["..."]},
  "simbolo_principal": "...", "arco_emocional": [{"seccion": "verso1", "valencia": -0.3, "activacion": 0.2}],
  "titulo": "...", "estabilidad_por_seccion": {"verso1": "inestable", "estribillo": "estable"},
  "punto_de_vista": {"persona": "primera", "distancia": "plano medio", "tu": "singular_especifico"},
  "estrategia_memorabilidad": "..."
}

// Section / Note / ChordEvent (formas musicales)
Section: {nombre, funcion, compases, energia(0-10), estabilidad, ritmo_armonico, densidad_arreglo}
ChordEvent: {compas, tiempo_inicio, duracion_en_tiempos, raiz_relativa(0-11), calidad, extensiones, bajo, funcion}
Note: {inicio_en_tiempos, duracion, altura_midi, silaba_id|null, es_melisma_continuacion:bool}

// LyricLine (letra con alineación)
LyricLine: {seccion, texto, silabas:[{texto, acento(0/1/2), tono|null, mora|null, nota_id}], 
            rima:{clave, etiqueta_esquema}, notas_del_paquete:[...]}

// CritiqueReport
{ "critico": "prosodia", "puntuacion": 0-10, "veto": false, "hallazgos": [{"gravedad": "alta|media|baja", "ubicacion": "...", "mensaje": "...", "sugerencia": "..."}] }
```

Cada canción se guarda como carpeta `proyectos/<id>/` con `brief.json`, `plan.json`, `song.json`, `lyrics.md`, `score.musicxml`, `song.mid`, `critiques/`, `log.jsonl` (todas las llamadas al LLM y las decisiones del código).

---

## 6. Módulos: especificación detallada

### 6.1 Entrevista (Brief)
**Objetivo:** obtener los 12 datos de la sección 2.1, más cualquier dato relevante que falte.
- Conversación en el idioma del usuario. Preguntas **de una en una o en bloques cortos**, con opciones sugeridas (no impuestas).
- **Validación estricta:** el `Brief` solo se considera completo si los 12 campos están presentes y son coherentes. Si falta algo relevante (p. ej. un idioma sin paquete maduro, una referencia ambigua, un tema vacío), **sigue preguntando**. **Prohibido rellenar por defecto sin preguntar** (se puede *proponer* un valor, pero el usuario debe confirmarlo).
- **Conversión de emoción:** transformar la emoción nombrada a coordenadas (valencia, activación) y a una de las **13 categorías de Cowen et al.** cuando proceda (diversión, alegría, erotismo, belleza, relajación, tristeza, ensoñación, triunfo, ansiedad, miedo, molestia, desafío, euforia) (`02` §A, `01` §3). La **valencia depende de la cultura**: preguntar la cultura/público si importa.
- **Avisos de cobertura:** si el idioma tiene madurez B/C/beta, **decirlo ya** en la entrevista y pedir confirmación de que el usuario acepta el nivel de garantías.
- **Referencias:** si el usuario da artistas, pedir 2-3 canciones concretas **solo para extraer rasgos estructurales** (tempo, forma, vocabulario armónico, longitud de línea), nunca para copiar (sección 6.13).

### 6.2 Plan creativo (interno)
Genera el `SongPlan` con el LLM, guiado por estas técnicas **verificadas** (fuentes en `07`, `08`, `09`, `10`):
1. **Punto de partida abierto:** título, línea, groove, progresión, melodía o concepto (`07` §1, Stolpe). Soportar cualquiera.
2. **Banco de materiales por escritura de objetos** (Pattison): 10 minutos por sesión (en el programa: N objetos × 7 sentidos: vista, oído, olfato, gusto, tacto, **orgánico** —funciones internas del cuerpo— y **kinestésico** —relación con el mundo—); reglas: sin rima ni ritmo, sin frases completas necesarias, giros permitidos, **ligado a los sentidos**, mostrar no contar (`08` §1.1).
3. **Mostrar antes de contar:** la imagen concreta va **al principio de la sección** ("los colores gotean"), (`08` §1.2).
4. **Metáfora dominante coherente:** método de Pattison: dos ideas disímiles; tres formas (identidad expresada, calificadora, verbal); preguntas "¿qué características tiene mi idea?" y "¿qué más tiene esas características?"; "tocar en una tonalidad" (palabras afines); verbos como amplificadores (`08` §1.3, `10` §3). Guardar las **correspondencias fuente→meta** (`03` §3, Lakoff y Johnson) para vigilar metáforas mezcladas.
5. **Punto de vista y distancia de cámara** (primera/segunda/tercera, dirección directa y sus cuatro tipos de "tú"; narrador no fiable; modos lírico/dramático/narrativo) (`07` §3, `08` §1.6, §1.8).
6. **Título:** escribir **hacia** el título, no desde él; "inesperado e inevitable"; segunda aparición con un ángulo más interesante; métodos de eMastered (gancho, referencia cultural, modismo literal, oxímoron, frase cortada, algo específico, tema central); cualidades de Songstuff (≤ 5 palabras, insinuar sin revelar) (`09` §1).
7. **Estabilidad por sección** (Pattison): decidir si cada sección es estable o inestable y que forma, rima y melodía lo apoyen (`07` §4, `08` §1.4).
8. **Arco emocional** con contraste y un momento sorprendente; empezar la letra por **el momento más emocional** y completar después (Adams, `08` §2.3).
9. **Estrategia de memorabilidad:** definir hooks de **cuatro tipos** (melódico, rítmico, de letra, de sonido) (`09` §4, Burns, Ewer).
10. **Tipo de canción** (historia épica/compacta, amor, protesta, lamento, himno, balada, ciclo): cada tipo tiene un enfoque de punto de vista y narración (`07` §15, `08` §1.9).

### 6.3 Forma y energía
- **Funciones de sección** (verso responde quién/qué/cuándo/dónde; pre-estribillo acumula tensión y es **opcional** con razón; estribillo responde el "por qué" y aloja el título; puente solo si "hay un río que cruzar"; la 2.ª estrofa **no** es la 1.ª reescrita) (`07` §5, `08` §1.10, `09` §2).
- **Formas disponibles:** verso-estribillo contrastante y simple; ABABCB; AABA/32 compases; estrófica; *through-composed*; blues de 12 compases; con/sin pre-estribillo; con post-estribillo (tipos *attached*, *detached*, *hybrid*, *pop-drop*; Peres/Stroud) (`09` §2).
- **Adaptación por género:** la forma por defecto sale de la tabla de géneros del brief; si no hay perfil medido, usar la plantilla "pop moderno" (intro, verso, pre, estribillo, verso, pre, estribillo, puente, estribillo, final) y avisar.
- **Mapa de energía por sección** (0-10) con **contraste**: picos enmarcados por momentos más tranquilos; técnicas de arreglo por sección en 6.11.
- **Duración:** elegir compases y tempo para alcanzar la duración pedida. **No** usar un tempo "típico" fijo: el tempo sale del perfil de estilo o de la emoción con rangos orientativos **[D]**; los datos solo dicen que el tempo medio en listas de éxitos bajó de ~116 a ~100 BPM entre los 60 y los 2000 (`10` §5) y que las canciones infantiles medidas están en 98-120 BPM (`12` §5e).
- **Primer estribillo temprano** y duración total ajustada como a priori **débil** (`01` §1.3, `08`): son correlaciones de listas, no leyes.

### 6.4 Armonía
**Entrada:** brief, plan, secciones, `StyleProfile.harmony`.
**Método:** cadena de Markov (o modelo de n-gramas con suavizado) sobre **acordes relativos a la tónica** con calidad, entrenada con el perfil elegido; **restricciones** por sección: cadencias al final de frase, ritmo armónico, acordes prestados, vocabulario.
- **Parámetros ajustables (con valores medidos como defecto, sección 7.2):** vocabulario (acordes distintos por canción), ritmo armónico (duración de acorde en compases), proporción de séptimas, acordes prestados (♭VII, ♭VI, ♭III, iv), movimiento de raíz.
- **Perfiles disponibles [M]:** `rock_1950_1990` (Rock Corpus, 200 canciones), `billboard_1958_1991`, `pop_uk_1997_2002` (Robbie Williams), `pop_rwc_2000` (RWC-Pop; **solo medidas independientes de la tonalidad**), `uspop_1980_2002` (idem), `estandar_leadsheet` (Wikifonia; sin modo fiable). Cada perfil trae sus distribuciones (`11` §2-3, `10` §6.2).
- **Herramientas de oficio:** ritmo armónico como herramienta de energía (cambios más rápidos = más energía; sostener un acorde más de lo esperado para retener; duraciones asimétricas 1+3) (`08` §2.4); acordes prestados como color (♭VII = empuje; ♭VI = cambio de escena; iv menor = agridulce; con moderación) (`09` §3, `08` §2.2); esquemas armónicos nombrados (doo-wop I–vi–IV–V, singer/songwriter vi–IV–I–V, hopscotch, puff, modales, blues, plagal) (`09` §3).
- **Reglas de teoría disponibles:** funciones (T–PD–D), cadencias (PAC/IAC/HC; plagal y engañosa como movimiento), mezcla modal, pentatónica, conducción de voces y contrapunto de primera especie para el arreglo (`09` §3, `08` §2.9).
- **Regla de honestidad:** "I–V–vi–IV" **no** es el bucle dominante del pop según los datos disponibles (≈ 6 % de canciones); pero **sí** puede ser un estilo pedido. Es un **esquema opcional**, no un defecto.

### 6.5 Melodía
**Entrada:** secciones, armonía, `StyleProfile.melody`, tesitura del cantante, idioma.
- **Motivos y contraste:** un motivo por sección; verso y estribillo con motivos distintos; **repetición suficiente** (Stolpe); controles: duración de notas, silencios, longitud de frase, **inicio antes/en/después del tiempo**; **una sola técnica de contraste llevada al extremo por canción** (p. ej. notas cortas y silencios en el verso; largas en el estribillo) (`08` §2.1).
- **Distribuciones a priori [M]** (pop-rock vocal, `10` §6.4): intervalos (repetida 31,4 %, grado 41,7 %, tercera 18,2 %, 4ª-5ª 6,7 %, ≥ 8 st 1,8 %); ámbito mediano 17 st; **tras un salto ≥ 5 st la melodía cambia de dirección 56,6 %** (66 % tras ≥ 8 st); frase mediana 8 notas y 1,25 compases; **nota más aguda de la frase**: interior 54 %, primera 34 %, última 12 %; segunda mitad más grave en 59 %; **final de frase** en tónica 38 %, quinta 16 %, 3.ª mayor 12 %; reparto por grado de la escala; ritmo (42 % de inicios en tiempo, 36 % en "y", 22 % en semicorchea; corchea el intervalo más frecuente, 42 %).
- **Relación con los acordes [M]** (`10` §6.5): **61,6 % de las notas son notas del acorde** (69 % en el tiempo 1, 73 % al final de frase); ~39 % de las notas ajenas caen **en tiempo**; solo 34 % son de paso/bordadura; la 3.ª menor sobre acorde mayor y la 7.ª menor pesan ~7 % cada una. **No forzar que todas las notas sean del acorde.**
- **Tesitura del cantante:** escribir la mayor parte en la zona cómoda; reservar picos de altura para momentos emocionales; evitar frases largas sobre el *passaggio*; rangos de referencia por tipo de voz y *passaggio* (Miller) como orientación (`10` §1).
- **Herramientas melódicas:** contornos (arco, arco invertido, zigzag, ascendente, descendente, nota única; Adams), notas "de color" (2.ª, 3.ª, 6.ª), empezar fuera del tiempo fuerte, secuencia y fragmentación, inversión/aumentación/disminución/retrógrado (definiciones en `09` §4; **no hay fuente de uso en pop**: tratarlas como opcionales), llamada y respuesta, contramelodía, ostinato/riff, pintura de palabras (nota grave en "bajo"), pedal (`09` §4).
- **Tensión/resolución:** grados 1-3-5 estables; 2-4-6-7 inestables y tienden a un vecino estable; terminar frase en nota estable cierra, en inestable deja abierta **[D, con apoyo teórico `10`/`09` §17]**.
- **Variantes por perfil:** el perfil `canciones_populares_tradicionales` (9.682 melodías) y `canciones_infantiles` (CSD) tienen otras distribuciones (más grado conjunto, menos nota repetida) (`10` §6.1, `12` §5e).

### 6.6 Ritmo, compás y *groove*
- Compás y subdivisión: simple/compuesto, tresillo 3+3+2, síncopa "directa", *backbeat*, *four on the floor*, swing (razones 1:1 a 3:1), rubato, anacrusa, hipermétrica por 2 o 4 (`10` §2, `09` §3).
- **Relación sílaba-compás en inglés [M]** (`10` §6.3): tasa de sílabas acentuadas por posición (T1 79 %, T3 74 %, T2 42 %, T4 36 %, "y" tras T1/T3 22-29 %); las acentuadas son más largas y más agudas.
- Para otros ritmos de la tradición (clave son 3-2/2-3, dembow 3+3+2, tala, aksak…): ver `02` §E; requieren perfil propio.

### 6.7 Letra: banco de material y borradores
- **Banco sensorial:** el LLM genera listas por los 7 sentidos para cada objeto/escena del plan; el programa **filtra** por concreción cuando haya norma de concreción disponible (inglés: normas de Brysbaert; otros idiomas **sin norma verificada**: usar solo heurística "sustantivos concretos/detalle sensorial" [D]) (`03` §5, `04`).
- **Borrador por sección:** el LLM recibe (a) el plan, (b) la función y estabilidad de la sección, (c) la **plantilla métrica** (número de sílabas por línea, esquema de rima y tipo de rima pretendido), (d) el punto de vista, (e) el banco de imágenes y (f) las listas de **evitar** (clichés, palabras sobrantes). Devuelve **N candidatos por línea** (N ≥ 8).
- **Tipos de rima y estabilidad (Pattison)** (`08` §1.4-1.5): perfecta (cierra), de familia, aditiva/sustractiva, asonancia, consonancia (abren). **Mapear la estabilidad de la sección al tipo de rima, longitud de línea, número de líneas (impar = inestable) y esquema (ABAB estable; ABBA inestable)**; **la rima puede ir contra la melodía o la armonía** para crear tensión.
- **Datos reales de rima [M]** (inglés `10` §6.6, `12` §5): ~64-79 % de los pares de líneas adyacentes **no** riman; la **palabra final idéntica** pesa tanto como la rima perfecta; esquemas de 4 líneas: ABCD 23 %, ABCB 13,5 %, ABAB 11 %, AABB 6,5 %. **No imponer AABB por defecto.** Por género: hip hop (línea larga, poca repetición, más asonancia), pop/electrónica (repetición alta), country/jazz (más rima perfecta) (`12` §5).
- **Repetición controlada:** ~41 % de líneas repetidas de mediana en rock/pop en inglés; pop 47 %, hip hop 20 %; **parámetro por género**.
- **Repetición productiva** (Pattison): quitar el pronombre interrogativo y repetir el auxiliar; aislar el verbo para crear un mandato; infinitivo como mandato (`10` §3).
- **Conexión (Webb/Max Martin):** simetría de sílabas entre líneas paralelas; sílabas ajustadas a notas; melodías simples (`01` §2.4; **no hay cifra verificada de "sílabas por nota"**).
- **Formas poéticas opcionales** con comprobadores formales: soneto, redondilla, décima, romance, copla (español); haiku/tanka (japonés); gacela (urdu/persa); *lüshi* (chino); *lục bát* (vietnamita); pantun (malayo); dohā (hindi); sijo (coreano); balada (inglés) (`03` §2, `05`, `06`, `12`). Para pantun y gacela hay **datos medidos** (`12` §5b-5c).
- **Idioma y registro:** el LLM recibe el **paquete de idioma** con reglas de pronunciación, jerga y clichés conocidos; **los clichés se construyen con corpus** (no de memoria) (`04` §6, **[P]**).

### 6.8 Texto sobre música (alineador de prosodia)
Es el núcleo determinista. Para cada línea y cada idioma:
1. **Silabificar** y marcar acento/tono/mora con el **paquete de idioma**.
2. **Asignar sílabas a notas** (una sílaba por nota por defecto; melismas permitidos hasta ~8 % de las sílabas, normalmente de 2 notas) (`10` §6.6; en coreano infantil la tasa fue 1,00, `12` §5e).
3. **Costes** (a calibrar por idioma y estilo; valores del inglés en sección 7.4):
   - sílaba **átona en tiempo 1 o 3 con nota larga** → coste alto;
   - sílaba **acentuada en contratiempo con nota corta** → coste alto;
   - sílabas acentuadas deben tender a ser **más largas y más agudas** que las átonas vecinas;
   - frases musicales coinciden con ideas de la letra (no cortar una idea con una pausa);
   - **idiomas tonales:** evitar movimiento contrario entre el tono léxico y el contorno melódico (más tolerancia en mandarín; más estricto en cantonés, vietnamita, tailandés y yoruba) (`02` §I.3, `05`, `06`);
   - **español:** aplicar sinalefa/hiato **antes** de asignar notas; el verso se cuenta hasta la última tónica; **la prosodia del habla puede ceder ante el ritmo musical** (`01` §5, `06` §6);
   - **francés:** *e* mudo como sílaba salvo elisión (`05` §2);
   - **japonés/hindi:** moras (`05` §1, §7).
4. **Método de búsqueda:** el LLM da candidatos; el alineador **puntúa** y **rechaza** los que superan umbrales; si ninguno pasa, se **reescribe con instrucciones específicas** ("la sílaba 5 es átona y cae en el tiempo 3; reformula para que sea acentuada") (sección 8 y 6.10). **Nunca confiar en el conteo del modelo** (`10` §6).
5. **Comprobaciones duras:** número de sílabas = notas; no hay átona en tiempo 1/3 con nota larga salvo excepción declarada; rima del tipo pedido; (en tonales) sin contrario fuerte.

### 6.9 Críticos y puntuación
Cada crítico devuelve `CritiqueReport` con puntuación 0-10, `veto` si hay fallo duro, y hallazgos accionables. **Críticos mínimos:**
1. **Prosodia** (dura): sílaba-nota, acento-tiempo, frases-ideas, tonos.
2. **Rima y forma:** coincide con el tipo pretendido y la estabilidad; no hay rimas "de relleno"; esquema; longitud de línea.
3. **Imagen y concreción:** proporción de detalle sensorial; "mostrar antes de contar"; imágenes en el **inicio** de la sección.
4. **Cliché:** lista por idioma construida con corpus + heurísticas; **frases prefabricadas, rimas previsibles, lenguaje vacío**.
5. **Punto de vista y consistencia:** persona y tiempo constantes salvo razón; referente del "tú" estable; pronombres (`07` §10).
6. **Metáfora:** coherencia fuente→meta; metáforas mezcladas.
7. **Emoción:** valencia/activación objetivo vs. medida **por separado** en letra (léxico emocional, NRC EmoLex: ~40 idiomas por traducción automática, con cautela) y en música (modo, tempo, registro, dinámica, articulación, timbre; claves **probabilísticas**, no deterministas) (`01` §3, `02` §A, `03` §5).
8. **Hook:** presencia y repetición adecuada de los hooks planificados; título en el estribillo; segunda aparición con otro ángulo (`09` §1, §4).
9. **Estructura y energía:** funciones de sección, contraste, mapa de energía, duración.
10. **Armonía:** vocabulario, ritmo armónico y movimiento de raíz dentro del perfil elegido; cadencias.
11. **Melodía:** distribución de intervalos, ámbito, compensación tras saltos, notas del acorde en tiempo fuerte, motivo claro, contraste entre secciones, tesitura.
12. **Originalidad:** n-gramas de palabras y de intervalos **no** coinciden con ningún corpus conocido por encima de umbral (no copiar frases ni melodías); "identidad única".
13. **Memorabilidad:** líneas "citables" (cortas, simples, con aliteración/asonancia/repetición), título funcional como hook.

**Rúbrica global** (basada en criterios de jurados y escuelas, `07` §20): creatividad/originalidad, letra (fluidez, historia, rima, emoción, encaje con la música), melodía (forma, ritmo, memorabilidad), armonía, ritmo, estructura narrativa, arreglo. **Advertencia de jurado:** la inteligencia verbal no compensa una melodía débil.

### 6.10 Bucle de revisión
Procedimiento de reescritura de oficio (`07` §10):
1. **Diagnosticar** antes de reescribir (qué falla y dónde).
2. **Varias versiones** de la sección problemática (2-3) y compararlas.
3. **Separar sombreros:** modo creador / modo editor; soltar lo que no funciona.
4. **Lista de comprobación recurrente:** credibilidad, consistencia de pronombres, saltos de tiempo, trasfondo faltante, claridad del cantante.
5. **Mirar los hooks con más rigor.**
6. **Parar a tiempo:** límite de iteraciones y detección de sobreedición (si la puntuación global deja de mejorar, parar).
7. **Pedir opinión externa:** presentar al usuario 2-3 alternativas con notas y dejarlo elegir.
Parámetros: máximo de iteraciones por sección, umbral global de aceptación, **veto duro** si falla prosodia/rima pretendida.

### 6.11 Arreglo y exportación
- **Arreglo:** por sección, qué capas entran y salen (≈ 5 elementos, la batería cuenta uno); sustracción como método; **contraste** verso-estribillo (más instrumentos o nuevo *groove*, voz doblada/triplicada en el estribillo, estribillo más simple y más agudo); pre-estribillo con acordes que llevan al primer acorde del estribillo, melodía ascendente, más intensidad; silencio breve antes de un cambio importante; coros que entran justo antes de la línea; **dar siempre espacio a la voz principal**; hook usado de más de una forma (`08` §3, `09`, `10`). Orden de trabajo sugerido (Hawken): intro, estribillo, 2.ª estrofa, puente, final.
- **Salidas:** MusicXML (melodía+acordes+letra por sílaba), MIDI multipista, `lyrics.md` (letra final por secciones con título), `lead_sheet.pdf` (opcional), `demo.wav` (síntesis con soundfont, opcional).
- **No se entrega** "análisis" salvo petición; **sí** se guarda en `project.json`.

### 6.12 Paquetes de idioma
Cada idioma implementa la interfaz:
```python
class LanguagePack(Protocol):
    code: str                          # "es", "en", "zh", ...
    maturity: Literal["A","B","C","beta"]
    unit: Literal["syllable","mora","stress","weight","character"]
    def syllabify(self, word: str) -> list[Syllable]: ...        # con acento/tono/mora
    def line_units(self, line: str, singing: bool = True) -> int # sílabas métricas o moras
    def stress_pattern(self, line: str) -> list[int]
    def tone_contour(self, line: str) -> list[ToneLevel] | None
    def rhyme_key(self, word: str) -> RhymeKey
    def rhyme_relation(self, a: str, b: str) -> Literal["identica","perfecta","familia","aditiva","asonante","consonancia","ninguna"]
    def verse_forms(self) -> dict[str, FormSpec]                  # soneto, gacela, pantun...
    def textsetting_costs(self) -> CostModel                      # sección 6.8
    def cliche_lexicon(self) -> set[str]
    def lexicon(self) -> Lexicon                                  # pronunciación, frecuencia, concreción, emoción
```
**Contenido mínimo por idioma** (plantilla `04` §5): fonología, acento, silabificación y unidad de ritmo, elisiones/enlaces, definición de rima y grados, tradición poética, léxico de registros y clichés **[P]**, reglas de texto en música con evidencia, herramienta de pronunciación, **tests con ejemplos anotados por hablantes nativos**.

**Reglas por idioma que ya están documentadas** (fuentes en `05`, `06`): español (RAE, sinalefa, hiato, rima consonante/asonante desde la vocal tónica; formas), inglés (acento-tiempo medido), portugués, francés (*e* mudo, alejandrino, rima pobre/suficiente/rica), italiano (endecasílabo, sinalefe, verso piano/tronco/sdrucciolo), alemán (acentual), ruso (silábico-tónico), turco (*hece*/*aruz*), hindi (moras, dohā 13+11), coreano (grupos de 3-4, sijo), vietnamita (*bằng/trắc*, lục bát), tailandés (tono-melodía 90 % recitado / 60-70 % pop), yoruba (tono estricto), malayo (pantun), mandarín/cantonés (tono-melodía; verso regulado), japonés (mora/sílaba en debate; haiku), árabe (*'arud*, 16 metros, diacríticos), persa/urdu (gacela, metros), swahili, tagalo, finés (Kalevala), húngaro, polaco, checo, neerlandés, islandés, euskera (*bertsolaritza*), quechua/aimara (paralelismo), maorí, amhárico (*qene*), zulú (*izibongo*).

**Madurez actual:** ver la tabla de cobertura de `06` §7 (nivel A en reglas del verso solo para español, inglés, francés y mandarín; el resto B/C) y la tabla de la sección 10 (que añade qué datos medidos y qué herramientas hay). Los niveles se actualizan con los tests nativos de la fase 9.

### 6.13 Perfiles de estilo y calibración por el usuario
Como los datos abiertos son escasos, el programa incluye:
- `compositor perfil construir --canciones carpeta/ --idioma xx --nombre mi_estilo` → analiza MusicXML/MIDI/lead sheets + letras aportadas y **calcula el mismo conjunto de medidas** que `analisis_corpus/` (intervalos, ámbito, finales de frase, armonía, ritmo armónico, prosodia, longitud de línea, rima, repetición, sílabas por nota) y guarda un `StyleProfile` versionado.
- El programa **usa el perfil del usuario** con prioridad sobre los perfiles medidos por defecto.
- **Fuente de verdad del código de medida:** `analisis_corpus/*.py` (portar y generalizar).

### 6.14 Diccionarios y recursos léxicos
Resumen de lo **verificado como existente** (detalles en `04`):
- Pronunciación: **CMUdict** (inglés; probado en este proyecto vía el paquete `cmudict`), **Wiktextract/kaikki** (IPA multilingüe), **phonemizer + espeak-ng** (≥ 100 idiomas; no da sílabas en ese backend).
- Significado/relaciones: **Open Multilingual Wordnet**; **JMdict** (japonés); **CC-CEDICT** (chino; formato no verificado); **Datamuse** (inglés; códigos exactos a comprobar).
- Frecuencia: **wordfreq**; morfología: **UniMorph 4.0** (182 idiomas) y **Universal Dependencies**; emoción: **NRC EmoLex** (~40 idiomas por traducción automática); concreción: normas de Brysbaert (**solo inglés**); árabe: **CAMeL Tools** y problema de diacríticos.
- **Todavía no hay** silabificadores validados, normas de concreción nativas ni listas de clichés para casi ningún idioma: son trabajo de construcción (sección 12, fase 9).

---

## 7. Valores medidos de partida (fuente: `analisis_corpus/*.json` y los documentos 10, 11, 12)

> **Instrucción para Claude:** estos valores **no se escriben a mano en el código**. Se cargan desde `analisis_corpus/*.json` a ficheros de perfil (`priors/*.json`) mediante un script reproducible, y se verifican con tests. La tabla es solo una guía de lectura.

### 7.1 Melodía
| Variable | Pop-rock vocal (194 canciones, 59.591 notas) | Canciones populares tradicionales (9.682) | Canciones infantiles CSD (coreano / inglés) |
|---|---|---|---|
| Nota repetida | 31,4 % | 19,2 % | 27,8 % / 27,0 % |
| Grado conjunto (1-2 st) | 41,7 % | 47,4 % | 44,9 % / 42,4 % |
| Tercera (3-4 st) | 18,2 % | 19,9 % | 16,2 % / 18,0 % |
| 4ª-5ª (5-7 st) | 6,7 % | 10,1 % | 8,8 % / 10,4 % |
| Salto ≥ 8 st | 1,8 % (+0,2 % >8ª) | 3,2 % | 2,3 % / 2,1 % |
| Ámbito mediano | 17 st (63 % ≤ duodécima) | 13 st (47 % ≤ octava) | 13,5 / 12 st |
| Tras salto ≥ 5 st cambia dirección | 56,6 % | 57,6 % (66 % tras ≥ 8) | — |
| Inicia en la quinta de la escala | — | 47,7 % | — |
| Termina en tónica | frases 38,4 % | canciones 69 % | — |

Detalle adicional en `10` §6.1 y §6.4 (frase, clímax, grados, ritmo) y `12` §5e (tempo y compás de canciones infantiles).

### 7.2 Armonía
| Variable | Rock 1950-1990 (200) | Billboard 1958-91 (890) | Robbie Williams 1997-2002 (124) | RWC-Pop ~2000 (100) | Estándares Wikifonia (6.056) |
|---|---|---|---|---|---|
| I / IV / V | 25 / 21 / 16 % | 29 / 16 / 15 % | 24 / 17 / 10 % | n/d (sin tonalidad anotada) | — |
| vi | 6 % | 4,5 % | 4,8 % | n/d | — |
| ♭VII | 7 % | 5,6 % | 9,0 % | n/d | — |
| Acordes distintos (mediana) | 5 | 6 | 8 | 11 | 10 |
| ≤ 4 acordes distintos | 45-48 % | 26,9 % | 8,1 % | 2,0 % | — |
| Cuarta ↑ / quinta ↑ (raíz) | 28 / 24 % | 28,5 / 21,7 % | 22,9 / 23,7 % | 26,8 / 13,9 % | **42,6 / 17,5 %** |
| Séptima de dominante | — | 10,7 % | 1,9 % | 7,2 % | **25,5 %** |
| Duración de acorde (mediana) | 1 compás | — | — | — | — |
| Bucle I–IV–I–IV en canciones | — | 31,7 % | 24,2 % | — | — |
| Bucle I–V–vi–IV en canciones | — | 6,2 % | 6,5 % | — | — |
| Canciones con ♭VII / ♭VI / ♭III / iv | 37 / 21 / 19 / 11 % | 42 / 31 / 28 / 24 % | 77 / 57 / 52 / 36 % | — | — |
| Compás | — | — | — | — | 4/4 69 %, 3/4 13 %, 2/2 12 % |
Fuentes: `10` §6.2, `11` §2-3. **Nota:** en USPop2002 y RWC-Pop la colección no trae tonalidad anotada; solo se usan sus medidas **independientes de la tonalidad** (calidad de acorde, movimiento de raíz, vocabulario). **Límite:** sin datos abiertos de pop posterior a 2002 ni de géneros latinos, africanos o asiáticos (salvo RWC-Pop).

### 7.2b Perfiles de armonía y melodía adicionales (`13`) [M]
- **POP909** (909 canciones, tonalidad y acordes estimados por algoritmo): intervalos repetida 23,2 / grado 44,4 / tercera 17,8 / 4.ª-5.ª 10,9 / ≥8 st 3,8 %; ámbito mediano 18 st; 64,6 % de notas de melodía en el acorde; 14 acordes distintos por canción; grados I 23 / V 19 / IV 14 / ♭VII 8 / vi 9 %; cuarta↑ 27 %.
- **MPB Corpus** (500 piezas brasileñas): 72 % mayor; 32 acordes por pieza, 10 distintos (Jobim 15, Rita Lee 5); I 27 / V 18 / II 12 / IV 12 / VI 9 %; cuarta↑ **34 %**; m7 14 %, dominante 7.ª 13 %, M7 7 %, triada simple 10 %; dominantes secundarios ≈ 15 %. Varía mucho entre compositores: usar el perfil del compositor, no uno «MPB» único.
- **Melodía por idioma (GTSinger, 9 idiomas, frases cortas):** grado 45-56 %, repetida 17-30 % (coreano 30, japonés 27, inglés 22), 4.ª-5.ª 6-12 %, ámbito por frase 8-11 st (`13` §3.4).

- **Hooktheory** (13.700 canciones; 1,15 millones de notas; secciones de ~8 compases, 91 % en 4/4) `13` §6: intervalos repetida 22 / grado 42 / tercera 17 / 4.ª-5.ª 12 / ≥8 st 6 %; ámbito mediano 12 st por sección; 67 % de notas en el acorde (71 % en el pulso); duración de nota: corchea 45 %, negra 24 %, semicorchea o menos 20 %; **inicios de nota: en el pulso 48 %, en la mitad 36,5 %, en el cuarto 15 %**; 90 % de notas sin pausa; raíz I 30 / V 16 / IV 15 / ♭VII 8 / ♭VI 8 / vi 7 %; primer acorde I 63 %; último acorde I 29 % o V 27,5 %; ninguna secuencia de 4 acordes pasa del 1,2 %.
- **AMICOR** (melodía vocal árabe improvisada, `13` §7): 77 % de movimiento por grado conjunto, 8,5 % de repeticiones; 36 % de las frases terminan en el 1.er grado del maqam. Es improvisación, no canción con letra.

### 7.3 Letra (inglés, 80 canciones y 7.935 por género) y otros idiomas
- **Inglés rock/pop 1950-1990:** mediana 38 líneas, 6 palabras y **7 sílabas por línea** (IQR 5-9; 6-8 sílabas en el 51 %); estrofas de 4 líneas 31 %; líneas repetidas 41 %; razón entre palabras distintas y totales (TTR) 0,39; "yo" 8,2 % y "tú" 4,1 % de las palabras; rima adyacente: ninguna 64 %, idéntica 15 %, perfecta 10,5 %, asonante 9 %; **53 % de líneas riman o repiten palabra final con otra de su estrofa** (`10` §6.6).
- **Inglés por género** (7.935 canciones): hip hop 61 líneas, 10 sílabas/línea, 20 % repetidas, vocab. 0,59; pop 47 %; electrónica 51 %; country/jazz con rima perfecta ~10-11 % (`12` §5).
- **Español (canciones, 2.165):** 44 líneas, 7 palabras/línea, 46 % repetidas, rima consonante adyacente 10,3 % (2,7× azar), asonante 15,4 % (`12` §1). **Verso culto (4.466 sonetos):** 88 % endecasílabos; acento 10.ª casi obligatorio; heroico 30 %, sáfico 25 %, melódico 25 %; ABBA ABBA 84 %; encabalgamiento 20 % (`11` §1).
- **Árabe (12.237):** líneas de 5 palabras; pop repite 59 %, rap 19 %; rima por terminación 3,6× azar (`12` §2). **Mandarín (2.368):** 25 líneas, 9 caracteres/línea (IQR 6-12) (`12` §3). **Persa:** 5 metros base = 93 %; 83 % de 8 pies (`12` §4). **Pantun:** abab 72 % (93-98 % otros conjuntos), 10 sílabas de moda (`12` §5b). **Gacela:** 7-8 beyts, radif 97 %, matla 98,5 % (`12` §5c). **Telugu cine:** 42 líneas, 3 palabras/línea (`12` §5d).

### 7.4 Prosodia del inglés (80 canciones, 22.024 sílabas)
| Posición | % de sílabas acentuadas | % átonas |
|---|---|---|
| Tiempo 1 | 79,1 | 19,7 |
| Tiempo 3 | 73,8 | 25,0 |
| Tiempo 2 | 41,6 | 56,1 |
| Tiempo 4 | 36,1 | 60,8 |
| "y" tras T1 | 28,7 | 69,0 |
| "y" tras T3 | 22,4 | 75,9 |
Duración media de la sílaba acentuada 0,233 compases vs. 0,169 la átona (46 % vs. 24 % ≥ negra); más aguda que ambas vecinas: 19 % vs. 8 %. **Solo vale para inglés de rock/pop 1950-1990** (`10` §6.3).

### 7.5 Notas por sílaba
Inglés pop-rock 1,13 (8,4 % de sílabas melismáticas; melisma de 2 notas 70,5 %); **coreano infantil 1,000** y **inglés infantil 1,027** (`10` §6.6, `12` §5e).

**GTSinger (`13` §3), notas por sílaba [M]:** inglés **1,02**, coreano **1,09**, japonés **1,10** (por kana), chino **1,21** (por carácter). Sílabas con 1 nota: 81-93 %. En español, italiano, francés, alemán y ruso la partitura de GTSinger no sirve; las cifras válidas vienen de **MIDIs de karaoke de Lakh** (`13` §8, sílaba pegada a cada nota): inglés **1,14** (9.854 canciones), italiano **1,09**, alemán **1,26**, portugués **1,08**, francés **1,07**, **español 1,13** (661 canciones, 240.687 sílabas; 92,5 % de las sílabas con una sola nota, 4,1 % con dos); versos cantados de 6-7 sílabas en mediana. Idiomas sin dato (ruso, árabe, hindi, turco, suajili): 1,0-1,2 como suposición marcada y declarada al usuario.

**Contraste entre secciones (Hooktheory, `13` §9) [M]:** el estribillo es más agudo que la estrofa de su misma canción en el 66 % de los casos (+1,6 st de media); **no** tiene en general más notas por pulso, más rango ni más acordes. La estrofa empieza en I en el 77 %; pre-estribillo y puente terminan en V en el 35-36 % (estrofa y estribillo, 26-28 %).

---

## 8. Reglas duras frente a herramientas

**Restricción dura (veto si falla):**
- **Prosodia:** sílabas = notas; sin sílaba átona en tiempo fuerte con nota larga; sin sílaba acentuada en contratiempo con nota corta (salvo excepción declarada y justificada); en idiomas tonales, sin movimiento contrario marcado entre tono y melodía (umbral por idioma).
- **Consistencia mínima:** punto de vista y tiempo verbal estables salvo decisión del plan; tesitura respetada.
- **Forma pedida:** si el brief pide una forma fija (soneto, gacela…), se cumple con comprobadores formales.

**Herramientas con efecto conocido (ajustables por intención):** tipo de rima, longitud y número de líneas, esquema, ritmo armónico, acordes prestados, contraste, repetición, melisma, silencio, estabilidad/inestabilidad. **Todas se eligen por la intención de la sección**, no por defecto.

---

## 9. Lo que se sabe del oficio (resumen operativo; íntegro en la base)

- **Punto de partida:** título, línea, groove, progresión, melodía o concepto; la mayoría de letras de Nashville parte del título (cifra de BMI, **[B]** en esta pasada; evitar citarla como dato).
- **Escritura de objetos:** 10 min/día; 7 sentidos; sin rima/ritmo.
- **Mostrar antes de contar;** imagen al principio de la sección.
- **Metáfora:** colisión entre ideas; falsa literalmente; verbos como amplificadores.
- **Contraste verso→estribillo:** ritmo (cortas/largas), densidad, registro; estribillo más simple y más agudo (sugerencia, no regla); "lo opuesto al título" en el verso.
- **Función de secciones:** verso = quién/qué/cuándo/dónde; estribillo = por qué; 2.ª estrofa lleva la idea más lejos; puente la hace más grande o no se escribe.
- **Título:** 3-7 repeticiones en country (Ralph Murphy, una fuente); no tiene por qué aparecer en la letra (eMastered).
- **Reescritura:** diagnosticar, 2-3 versiones, sombreros creador/editor, lista de comprobación, parar a tiempo.
- **Análisis de canciones como formación:** melodía, acordes, letra y *groove*; 10 canciones; preguntas por motivo (`08` §2.2).
- **Hooks:** cuatro tipos (melódico, rítmico, de letra, de sonido), pueden repetirse de más de una forma (`09`).
- **Narrativa:** Aristóteles (trama), Propp (31 funciones), Campbell (17 etapas), Genette (voz, modo, focalización), narrador no fiable, mostrar vs. contar, balada (`08` §4, `10` §4).
- **Retórica:** tropos y esquemas con definiciones (`08` §5).
- **Psicología:** expectativa (ITPRA), repetición (presente expandido), recompensa (escalofríos/dopamina), claves emocionales probabilísticas, universales y diferencias culturales de valencia (`02` §A, `01` §3).

---

## 10. Madurez por idioma y declaración honesta de límites

| Idioma | Reglas del verso | Datos de canciones medidos | Herramienta de sílabas/rima | Qué debe hacer el programa |
|---|---|---|---|---|
| Inglés | sí | rock/pop 1950-1990, 10 géneros, infantiles | **sí** (CMUdict) | modo completo |
| Español | sí (RAE, sinalefa, formas) | letras urbanas; sonetos | rima sí; sílabas métricas **no validadas** (mi estimador solo 82 % de acierto) | modo completo con **aviso**; usar herramienta de escansión validada cuando se integre (ADSO/Jumper) |
| Mandarín | sí (tono-melodía, lüshi) | letras (sin rima fiable) | pinyin (`pypinyin`) | modo con aviso |
| Árabe | sí ('arud) | letras (rap/pop) | aproximada; diacríticos | modo beta |
| Persa/urdu | sí (gacela, metros) | metros, gacelas | — | formas con plantillas; beta |
| Malayo/indonesio | sí (pantun) | pantun | aproximada | formas con plantillas; beta |
| Coreano | solo reglas | infantiles (1,00 nota/sílaba) | — | beta |
| Japonés, portugués, francés, alemán, italiano, ruso, turco, hindi, suajili, tailandés, vietnamita, yoruba y resto | solo reglas de fuentes | **sin datos abiertos de canciones** | — | beta/C; pedir al usuario **canciones de referencia** para construir perfil (6.13) y **validación de un hablante nativo** |
**Texto de aviso obligatorio** (adaptar): "Para este idioma las comprobaciones automáticas son parciales. La letra puede contener errores de acento, rima o naturalidad que solo detecta un hablante nativo. Te recomiendo revisarla."

**Límites generales que el programa debe conocer y decir cuando proceda:**
- Los datos medidos son de **rock/pop 1950-2002 en inglés** y otros repertorios concretos; **no hay datos abiertos de pop posterior a 2002 ni de géneros latinos, africanos o asiáticos**.
- La investigación sobre "qué hace pegadiza una melodía" es **correlacional y a veces contradictoria** (`01` §2.3).
- **No existe una receta probada del hook.**
- El éxito comercial es impredecible.
- El programa **no puede demostrar** nivel de experto sin prueba ciega.

---

## 11. Evaluación

### 11.1 Pruebas automáticas
- **Réplica de medidas:** al ejecutar `data_scripts/` sobre los mismos corpus, se reproducen las cifras de `analisis_corpus/*.json` (tolerancia ±0,5 puntos porcentuales).
- **Fidelidad de la generación:** sobre N canciones generadas por perfil, la distancia (variación total o Wasserstein) entre las distribuciones **generadas** y las **objetivo** (intervalos, movimiento de raíz, ámbito, final de frase, sílabas por línea, rima) debe ser ≤ umbral (propuesta inicial: variación total ≤ 0,08).
- **Cumplimiento duro:** el 100 % de las canciones aceptadas pasa prosodia, número de sílabas = notas, forma pedida y tesitura.
- **Originalidad:** coincidencias de n-gramas de letra y de intervalos con corpus de referencia por debajo del umbral.

### 11.2 Métricas internas por crítico
Puntuaciones de 0-10 por criterio (sección 6.9); umbral de aceptación por criterio y global; registro de la mejora por iteración.

### 11.3 Prueba ciega con compositores profesionales (única base para "nivel de experto")
Protocolo propuesto **[D]**:
1. **Conjunto:** ≥ 20 canciones del programa y ≥ 20 de referencia humana del **mismo estilo e idioma**, sin indicar el origen.
2. **Jueces:** ≥ 5 compositores/letristas profesionales por idioma, independientes.
3. **Formato:** presentar letra + partitura (y maqueta de audio cuando exista); orden aleatorio; sin información de autoría.
4. **Criterios** (escala 1-7 o 0-10): creatividad/originalidad, letra (fluidez, historia, rima, emoción, encaje), melodía (forma, ritmo, memorabilidad), armonía, estructura, calidad global, "¿podría haberla escrito un profesional?". Añadir "¿humana o automática?" y registrar la tasa de acierto.
5. **Análisis:** comparar medias y distribución; acuerdo entre jueces; si la puntuación del programa queda **a menos de 0,5 puntos** de la referencia humana y la tasa de acierto en "humana/automática" es **cercana al azar**, se puede decir "comparable al nivel de la referencia"; **no** antes.
6. **Informe:** publicar resultados con sus límites.

---

## 12. Plan de implementación por fases, con criterios de aceptación

**Convenciones:** Python ≥ 3.11; `pyproject.toml`; `pytest`; `ruff`; tipado con `mypy`; CLI con `typer`; datos en `priors/` y `data/`; nada de números mágicos en el código.

**Fase 0 — Esqueleto y datos de partida.**
- Estructura del repositorio (sección 13); configuración; carga de `priors/*.json` generados desde `analisis_corpus/*.json` mediante `scripts/build_priors.py`.
- **Aceptación:** `pytest` verde; `build_priors` es reproducible; cada valor de un prior trae su fuente y su etiqueta de evidencia.

**Fase 1 — Entrevista y Brief.**
- Entrevista conversacional con las 12 preguntas; validación estricta; no avanza con datos incompletos; propone, no impone.
- **Aceptación:** tests con conversaciones simuladas (completas, incompletas, ambiguas); el Brief inválido nunca llega a la fase 2.

**Fase 2 — Paquetes de idioma y comprobadores de prosodia (inglés y español primero).**
- Interfaz `LanguagePack`; inglés con CMUdict; español con reglas (acento, silabificación, sinalefa, rima consonante/asonante); mandarín con `pypinyin` (finales y tonos); utilidades de tonos.
- **Aceptación:** reproducir sobre el corpus de prosodia (80 canciones) la tabla de §7.4 con el comprobador (tolerancia ±1 punto); el comprobador de rima del inglés reproduce las tasas de `10` §6.6; el estimador de sílabas del español se **mide contra DISCO** (cifra objetivo ≥ 90 % de acierto exacto; si no se alcanza, documentar y marcar el español como "sílabas no validadas").

**Fase 3 — Armonía.**
- Generador con perfiles; ritmo armónico; acordes prestados; cadencias.
- **Aceptación:** distribuciones de acordes y movimiento de raíz de 1.000 progresiones generadas dentro de umbral respecto al perfil; ninguna progresión viola las restricciones declaradas.

**Fase 4 — Melodía.**
- Motivos, contorno, ámbito, tesitura, ritmo, relación con acordes.
- **Aceptación:** distribuciones de intervalos, ámbito, final de frase y notas del acorde dentro de umbral; compensación tras saltos reproducida.

**Fase 5 — Letra sobre melodía (el núcleo).**
- Banco sensorial; borradores con N candidatos; alineador de prosodia; rechazo por código; reescritura dirigida.
- **Aceptación:** ≥ 95 % de las líneas aceptadas cumplen sílabas = notas y prosodia dura; el esquema de rima pedido se cumple; ningún borrador depende del conteo del modelo.

**Fase 6 — Críticos y bucle de revisión.**
- Los 13 críticos; puntuación global; reescritura de oficio; parada a tiempo.
- **Aceptación:** la puntuación media mejora entre la primera y la última iteración en un conjunto de prueba; no hay bucles infinitos.

**Fase 7 — Arreglo, exportación y maqueta.**
- MusicXML, MIDI, `lyrics.md`; arreglo por sección; maqueta de audio opcional.
- **Aceptación:** los archivos se abren en un lector estándar (MuseScore o equivalente); las letras están alineadas por sílaba en MusicXML.

**Fase 8 — Perfiles de usuario y calibración.**
- `perfil construir` (6.13).
- **Aceptación:** sobre un corpus de prueba, el perfil construido reproduce las medidas esperadas.

**Fase 9 — Ampliación de idiomas y diccionarios.**
- Por idioma: pronunciación (espeak/wiktextract), silabificación validada, rima, concreción, clichés (de corpus), formas poéticas; tests con ejemplos de **hablantes nativos**.
- **Aceptación:** subir un idioma de nivel solo tras pasar sus tests nativos; registrar el nivel en la tabla de madurez.

**Fase 10 — Evaluación humana.**
- Herramienta para la prueba ciega (§11.3): exportar paquetes anónimos, formulario, análisis estadístico.
- **Aceptación:** protocolo ejecutable; resultados publicados con sus límites.

---

## 13. Estructura de repositorio sugerida

```
compositor/
  pyproject.toml  README.md  DECISIONS.md  CHANGELOG.md
  docs/                      # copia de base-conocimiento-compositor/ (solo lectura)
  priors/                    # *.json generados desde analisis_corpus (con fuente y etiqueta)
  data_scripts/              # portar analisis_corpus/*.py (descarga y medida reproducibles)
  scripts/build_priors.py
  src/compositor/
    cli.py  config.py  logging.py
    brief/       interview.py  schema.py  validators.py
    plan/        planner.py  techniques.py  title.py  metaphor.py  pov.py
    music/       theory.py  scales.py  chords.py  harmony_gen.py  melody_gen.py
                 rhythm.py  form.py  voice.py  arrangement.py  export.py  render.py
    text/
      langpack/  base.py  en.py  es.py  zh.py  ar.py  fa.py  ms.py ...
      lexicon.py  prosody.py  rhyme.py  syllabify.py  forms/{sonnet,ghazal,pantun,lushi,luc_bat,haiku}.py
      drafting.py  cliche.py  imagery.py
    critics/     prosody.py rhyme.py imagery.py cliche.py pov.py metaphor.py
                 emotion.py hook.py structure.py harmony.py melody.py originality.py memorability.py
    loop/        revise.py  stopping.py
    profiles/    builder.py  schema.py
    eval/        metrics.py  replication.py  blind_test.py
    llm/         client.py  prompts/  (plantillas de la sección 15)
  tests/         # unitarios, de distribución, de réplica de medidas, de extremo a extremo
```
**Dependencias verificadas como existentes (probadas aquí o documentadas con fuente):** `music21` (probado, v10.5), `cmudict` (probado), `pypinyin` (probado), `pandas`/`pyarrow` (probado); documentadas: `phonemizer` + `espeak-ng`, `wordfreq`, UniMorph/UD, Open Multilingual Wordnet, JMdict, CAMeL Tools, `pretty_midi`/`mido`, FluidSynth. **No verificadas en este proyecto:** silabificadores para ruso, turco, hindi, japonés; ADSO/Jumper/Rantanplan (español; en GitHub, **no revisados**). Claude debe **comprobar la disponibilidad real** de cada dependencia antes de usarla y registrar el resultado en `DECISIONS.md`.

**Datos que se pueden descargar para reproducir y ampliar** (identificadores y URLs en `10`, `11`, `12`): Rock Corpus (acordes, melodías, acentos; rockcorpus.midside.com), ChoCo (Zenodo 7706751), DISCO sonetos (Zenodo 7675512), CSD infantil coreano/inglés (Zenodo 4916302), PoeTree (Zenodo 17414036), conjuntos de Hugging Face usados (`ID3/letras_canciones_youtube`, `akbargherbal/arabic-music-lyrics`, `dirtycomputer/chinese_lyrics`, `cnababaie/persian-poetry-meters`, `HowitzerDeBoullion/Multi-Lingual-Lyrics-for-Genre-Classification`, `maercaestro/pantun`, `Pranjalya/ghazals-nazms-shers-rekhta`, `taless474/hafez-ghazals-beyt-level-semantic-annotations`, `Akashpalli/Telugu_songs_lyrics`). **Solo se publican totales de las letras con derechos; no se redistribuyen textos.**

---

## 14. Decisiones que Claude debe consultar al usuario (solo estas)

1. **Cómo se accede al modelo de lenguaje** (clave de API, modelo por defecto) y presupuesto de llamadas por canción.
2. **Interfaz:** CLI y/o aplicación web simple (por defecto: CLI + salida en carpeta).
3. **Idiomas prioritarios** para la fase 9 (el usuario decide el orden).
4. **Si dispone de canciones de referencia** (MIDI/MusicXML/letras) para calibrar perfiles de sus géneros (6.13).
5. **Si quiere maqueta de audio** y con qué herramienta de síntesis disponible en su máquina.
6. **Quién validará los paquetes de idioma** (hablantes nativos) y la **prueba ciega** (jueces).

---

## 15. Plantillas de prompts para el LLM (a refinar y registrar en `llm/prompts/`)

**15.1 Prompt de sistema del compositor** (usado por entrevista, plan y reescritura):
```
Eres un compositor, letrista y consultor creativo de oficio profesional. Trabajas con rigor.
Reglas:
- Nunca escribes una canción sin tener el Brief completo (12 datos). Si falta algo relevante, preguntas.
- No muestras tu análisis interno salvo que se te pida.
- Mostrar antes de contar; escenas concretas; detalles sensoriales (vista, oído, olfato, gusto, tacto,
  orgánico, kinestésico); lenguaje natural; frases memorables; metáfora dominante coherente.
- Evitas clichés, generalidades, rimas previsibles y relleno. Priorizas la prosodia: las sílabas fuertes
  caen en tiempos fuertes y el significado coincide con la música.
- NO cuentas sílabas ni juzgas rimas de memoria: las proporciona el sistema. Si te dan un conteo, úsalo.
- Cuando propongas versos, devuelve N candidatos por línea con el número de sílabas objetivo indicado.
- Responde en el idioma de la canción.
```

**15.2 Plan creativo** (entrada: Brief; salida: SongPlan JSON): ver sección 5; exigir imágenes concretas por sentido, una metáfora con correspondencias, un título que "apunte" y un arco emocional con contraste.

**15.3 Borrador de sección** (entrada: función, estabilidad, plantilla métrica, rima pretendida, punto de vista, banco de imágenes, listas a evitar; salida: ≥ 8 candidatos por línea con etiquetas). Incluir: "Las sílabas objetivo son N; la sílaba i debe ser acentuada; la rima final debe ser de tipo T con la línea j".

**15.4 Reescritura dirigida** (entrada: línea, hallazgos del crítico con ubicación exacta; salida: ≥ 5 reformulaciones que corrijan **solo** lo señalado y mantengan imagen y sentido).

**15.5 Críticos asistidos por LLM** (imagen, cliché, metáfora, emoción, originalidad percibida): devolver JSON con puntuación y hallazgos, **sin** afirmar conteos de sílabas ni rimas.

**15.6 Informe creativo** (solo si se pide): resumen de intención, hooks, metáfora, arco emocional y decisiones.

---

## 16. Estilo de las respuestas del programa al usuario

- Tono de colaborador profesional, claro y breve; sin adornos.
- Al entregar una canción: **solo** el resultado final (título, letra por secciones, ficha técnica mínima: tonalidad, compás, tempo, progresión por sección), salvo que se pida el análisis.
- Al advertir límites: concretos y sin dramatismo (sección 10).
- Si el usuario pide algo que el programa no puede garantizar, **decirlo** y ofrecer la mejor alternativa medible.

---

## 17. Lista de comprobación final para Claude antes de dar por terminada cada fase

- [ ] Leí los documentos necesarios de `BASE_COMPLETA_UNIFICADA.md` para esta fase.
- [ ] Cada número del código viene de `priors/` o del código de medida; nada de memoria.
- [ ] Los críticos y comprobadores tienen tests con casos buenos y malos.
- [ ] El LLM no cuenta sílabas ni rimas: lo hace el código.
- [ ] Los límites de cobertura están declarados al usuario.
- [ ] `DECISIONS.md` y `CHANGELOG.md` actualizados.
- [ ] No se afirma "nivel de experto" sin la prueba ciega.

---

## 18. Mapa tema → archivo de la base (para consultar el detalle)

| Tema | Archivo y sección |
|---|---|
| Función poética, formas poéticas del mundo, metáfora, rima y cognición, narrativa, proceso creativo | `03` |
| Recursos de diccionario y paquete de idioma | `04` |
| Reglas del verso y la canción por idioma (12 lenguas) | `05` |
| Más idiomas y tradiciones, canción popular, tabla de cobertura | `06` |
| Oficio paso a paso (punto de partida, materia prima, POV, forma de la letra, secciones, prosodia, melodía, armonía, hooks, reescritura, hábitos, estructura temporal, tipos de rima, tipos de canción, títulos, tensión, arreglo, análisis, evaluación) | `07` |
| Técnicas leídas en texto completo: object writing, mostrar antes de contar, metáforas, estabilidad, rimas, modos, connotación, dirección directa, canciones de historia, función de secciones, melodía, ritmo armónico, notas ajenas, síncopa, progresiones, reglas de armonía, arreglo, narrativa, retórica | `08` |
| Títulos, forma de canción, post-estribillo, esquemas armónicos de pop, recursos melódicos, sonido, silencio, voz, cambio de tono | `09` |
| Voz humana, pulso y compás, Pattison (sitio oficial), balada, **medidas** (melodías, armonía, prosodia, melodía-acordes, letras) | `10` |
| Verso español (sonetos) y armonía en colecciones de pop-rock y estándares | `11` |
| Letras y poesía medidas por idioma y por género; metros persas; pantun; gacela; sílaba por nota infantil | `12` |
| Tabla resumen y arquitectura inicial | `00` |
| Teoría de percepción y emoción, afinaciones, modos no occidentales, voz, arreglo, proceso | `01`, `02` |

---

## 19. Cierre

Este documento y `BASE_COMPLETA_UNIFICADA.md` son la fuente completa. **Lo que la investigación no pudo encontrar** (pop actual, géneros latinos y de otras regiones con datos abiertos, silabificadores validados para la mayoría de idiomas, libros primarios, artículos bloqueados, la prueba ciega) **está declarado** y el programa debe tratarlo como límite, no como hueco que rellenar con suposiciones. El objetivo del programa es **componer con oficio, medir lo que se puede medir, declarar lo que no, y mejorar con la evaluación humana**.
