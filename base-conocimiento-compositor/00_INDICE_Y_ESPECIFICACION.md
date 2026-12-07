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
