# Fase 2 · Medición

Tres pasos: recoger las respuestas, anotarlas y calcular. El primero cuesta dinero y tiempo; antes de lanzarlo, calcula cuántas respuestas son y dilo.

```
respuestas = consultas × motores × repeticiones × países
100 consultas × 5 motores × 3 repeticiones × 1 país = 1.500 respuestas por tanda
```

Empieza por un piloto de 20 consultas para comprobar que todo el montaje funciona antes de pasar la lista entera.

## Recoger

### Motores y vías

| Motor | Por API | Aplicación de consumo |
|---|---|---|
| ChatGPT | API de OpenAI con la herramienta de búsqueda web | chatgpt.com |
| Claude | API de Anthropic con la herramienta de búsqueda web | claude.ai |
| Gemini | API de Gemini con la búsqueda de Google activada (grounding) | gemini.google.com |
| Perplexity | API Sonar | perplexity.ai |
| Google AI Overviews y AI Mode | No hay API propia. Los proveedores de datos de buscador (DataForSEO, SerpAPI) devuelven el bloque de IA de la página de resultados | google.com |

Los nombres de las herramientas, los parámetros y los identificadores de modelo de estas API cambian a menudo. Lee la documentación vigente de cada una antes de escribir el código que las llama (para Anthropic, la skill `claude-api` si está disponible) y prueba una consulta por motor antes de lanzar el resto. No hay un guion de recogida incluido en la skill por ese motivo: escríbelo en la carpeta del cliente contra la documentación de ese día.

Si el cliente ya paga una herramienta de seguimiento (Peec AI, Profound, Otterly, Semrush AI Toolkit, Ahrefs Brand Radar), parte de su exportación en vez de recoger por tu cuenta, y conviértela al formato de `respuestas.jsonl`.

### Cómo se pregunta

- **Una conversación nueva por consulta**, sin memoria, sin historial y sin instrucciones de sistema que nombren la marca o el sector. Cualquier contexto previo contamina la respuesta.
- **El texto exacto de `consultas.csv`**, sin añadir «responde con una lista» ni nada parecido: el formato de la respuesta también es un dato.
- **Con búsqueda activada**, que es como responde la aplicación a este tipo de preguntas. Una tanda aparte *sin* búsqueda mide otra cosa, lo que el modelo recuerda de su entrenamiento: es útil una vez por modelo, porque ese recuerdo no cambia hasta el modelo siguiente. Márcalo en el campo `busqueda`.
- **Tres repeticiones como mínimo** por consulta y motor. Con una sola no se distingue una recomendación firme de una casualidad.
- **Guarda las búsquedas que hizo el motor** cuando la API las devuelva. El motor no busca la consulta tal cual: la descompone en varias búsquedas, y esas son las búsquedas en las que hay que estar bien posicionado. Es de lo más útil que sale de la medición.
- **Guarda todas las URL citadas**, en el orden en que las da.

### API frente a aplicación

La API y la aplicación del mismo motor no dan la misma respuesta: la aplicación tiene sus propias instrucciones, su propia forma de buscar, la ubicación del usuario y a veces otro modelo. La API es la única vía para pasar cientos de consultas, así que se usa, pero hay que saber cuánto se parece:

1. Elige de 20 a 30 consultas de descubrimiento repartidas por tipo.
2. Pásalas a mano por cada aplicación: sesión sin iniciar o chat temporal, memoria desactivada, desde el país que se mide.
3. Guárdalas en el mismo fichero con `superficie: "app"`.
4. Compara, consulta a consulta, qué marcas se recomiendan en una vía y en la otra.

Si coinciden en lo esencial, la medición por API vale como referencia. Si no, dilo en el informe y da más peso a la muestra de la aplicación. No automatices las aplicaciones de consumo con una cuenta: sus condiciones de uso no suelen permitirlo; para medirlas a escala están las herramientas de seguimiento.

### Países

La respuesta cambia con el país porque cambian las fuentes que encuentra el buscador del motor. Cada país es una medición aparte y no se mezclan en una misma nota.

- **Por API**: varias herramientas de búsqueda aceptan una ubicación aproximada del usuario; compruébalo en la documentación de cada una. Los proveedores de datos de buscador aceptan ubicación siempre.
- **En la aplicación**: hace falta salir a internet desde ese país (una VPN o un proxy del cliente) y preguntar en su idioma.
- Si no se pudo fijar el país, el informe dice desde dónde se midió.

## Formato de `respuestas.jsonl`

Una línea JSON por respuesta. Todas las tandas en el mismo fichero. Ejemplo en `${CLAUDE_SKILL_DIR}/assets/ejemplo/respuestas.jsonl`.

| Campo | Contenido |
|---|---|
| `tanda` | Identificador de la tanda que ordene bien como texto: `2026-11` o `2026-11-28`. |
| `consulta_id` | El `id` de `consultas.csv`. |
| `motor` | chatgpt, claude, gemini, perplexity, google-ai. |
| `superficie` | `api` o `app`. |
| `modelo` | El identificador exacto que respondió. |
| `busqueda` | `true` o `false`. |
| `pais`, `idioma` | Desde dónde y en qué idioma se preguntó. |
| `repeticion` | 1, 2, 3… |
| `respuesta` | El texto completo. |
| `busquedas` | Las búsquedas que lanzó el motor, si se conocen. |
| `citas` | Lista de URL citadas, en orden. |
| `marcas` | Anotación: `[{"nombre", "posicion", "recomendada"}]`. Sin este campo la respuesta cuenta como no anotada. |
| `errores` | Anotación, en consultas con marca: `[{"dato", "correcto", "fuente"}]`. |

## Anotar

La anotación convierte texto en datos. Hazla con un criterio fijo y escrito, porque de ella sale todo lo demás.

Para cada respuesta:

- **`marcas`**: todas las marcas o productos de la categoría que la respuesta nombra, no solo las que se vigilan. Así aparecen los competidores que nadie tenía en la lista.
- **`posicion`**: el orden de primera aparición entre las marcas de esa respuesta (1 es la primera).
- **`recomendada`**: `true` si la respuesta la aconseja para el caso de quien pregunta: está en la lista de opciones que propone, la señala como «la mejor para…» o es la elección final. `false` si solo la nombra de pasada, si la descarta, o si es el producto del que se buscan alternativas (en «alternativas a X», X no está recomendada).
- **`errores`**, en las consultas con marca: cada afirmación sobre la marca que sea falsa o esté caducada (precio, función, integración, sede, a qué se dedica), con el dato correcto y, si la respuesta lo cita, la URL de la que parece salir. Hace falta la ficha de datos del cliente para contrastar (ver `citas.md`); sin ella no se puede saber qué es falso.

Unifica los nombres: en `aeo.json`, los `alias` de cada marca recogen las formas en que aparece escrita.

Con cientos de respuestas, reparte la anotación por lotes entre subagentes dándoles a todos el mismo criterio de arriba, y revisa a mano una muestra de 20: si el criterio de «recomendada» se aplica de forma distinta entre lotes, las métricas no valen.

## Calcular

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/score.py --dir <cliente> [--tanda X] [--anterior Y] [--json metricas.json]
```

Qué sale y para qué sirve:

| Bloque | Lectura |
|---|---|
| Descubrimiento por motor | Las tres tasas (mención, cita, recomendación) y la posición media, solo con consultas sin marca. |
| Cortes por tipo, país, persona y lenguaje | Dónde se gana y dónde se pierde. Jerga frente a comprador y un perfil frente a otro suelen dar las diferencias más útiles. |
| Cuota de voz | Parte de las menciones y de las recomendaciones que se lleva cada marca. «Seguida: NO» son competidores que no estaban en `aeo.json`: decide si se añaden. |
| Consultas donde nadie sale recomendado | Terreno libre: el motor no tiene a quién recomendar. Son las más baratas de ganar con una página que responda bien. |
| Consultas donde se recomienda a otros | Los huecos que cuestan clientes. Entrada principal de la priorización (`impacto.md`). |
| Dominios y URL más citados | A quién cree el motor en este nicho. Entrada de `citas.md`. |
| Páginas propias citadas sin recomendación | La página informa al motor pero no le convence de recomendar. Entrada de `contenido.md`. |
| Consultas con marca: exactitud | Datos falsos y su fuente aparente. Entrada de `contenido.md`, «seguir un dato falso». |

Entre paréntesis sale el cambio frente a la tanda anterior. Cuando pone «ruido», el cambio es menor que el margen de error de esa muestra y no se puede presentar como subida ni como bajada. Con muestras pequeñas casi todo es ruido: es la razón para pasar cientos de consultas y no veinte.
