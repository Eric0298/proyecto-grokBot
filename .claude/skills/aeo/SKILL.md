---
name: aeo
description: "Programa de AEO/GEO: conseguir que ChatGPT, Claude, Gemini, Perplexity y la IA de Google nombren, citen y recomienden una marca, y medirlo. Úsala siempre que se hable de AEO, GEO, visibilidad o posicionamiento en IA, «salir en ChatGPT», «qué dice la IA de nosotros», cuota de voz en respuestas de IA, auditoría o seguimiento de menciones y citas, rastreadores de IA bloqueados (robots.txt, Cloudflare, logs), datos falsos que una IA da sobre una empresa, o si los agentes de código (Claude Code, Cursor) recomiendan e instalan bien un SDK o una API. Cubre la lista de consultas de comprador, la medición por motor y país, el análisis de citas y competidores, el acceso técnico, el contenido propio y de terceros, el tráfico y las conversiones que llegan desde IA, y la repetición de la medición tras cada cambio. No es para SEO clásico sin componente de IA."
---

# AEO: que las IA recomienden la marca

AEO (answer engine optimization; también se le llama GEO) es el trabajo de que una marca aparezca cuando un comprador pregunta por su categoría a ChatGPT, Claude, Gemini, Perplexity o la IA de Google. Se diferencia del SEO en tres cosas que condicionan todo lo demás:

- **La respuesta no es estable.** Cambia de una ejecución a otra, con el país, con el motor y con la forma de preguntar. Una sola respuesta no dice nada; hace falta una muestra.
- **El motor decide leyendo sobre todo a terceros.** Listados de «los mejores X», reseñas, Reddit, YouTube, documentación. La web propia es una fuente entre muchas.
- **Aparecer no es que te recomienden.** Una marca puede salir nombrada, o su página citada como fuente, en una respuesta que recomienda a un competidor.

Por eso el trabajo es un ciclo de medición y no una lista de tareas:

```
consultas → medición → citas → arreglos (técnico, contenido, terceros) → impacto → medición otra vez
```

Un cambio cuenta como mejora cuando las mismas consultas, pasadas de nuevo, lo muestran. Hasta entonces es una hipótesis.

## Vocabulario

- **Consulta**: la pregunta que se le hace al motor, escrita como la escribiría el comprador.
- **Motor**: ChatGPT, Claude, Gemini, Perplexity, Google (AI Overviews y AI Mode). **Superficie**: la API o la aplicación de consumo del mismo motor; no responden igual.
- **Tanda**: una pasada completa de la lista de consultas por los motores, con fecha.
- **Mención**: la respuesta nombra la marca. **Cita**: la respuesta enlaza una página de la marca como fuente. **Recomendación**: la respuesta aconseja la marca para el caso de quien pregunta. Son tres medidas y se llevan por separado.
- **Descubrimiento**: las consultas sin marca. **Con marca**: las que nombran la marca en la propia pregunta.

## Antes de empezar

Averigua qué parte del ciclo se pide: una auditoría completa, una fase suelta (por ejemplo, «¿nos bloquea Cloudflare?») o repetir una tanda de un programa que ya existe. Busca primero una carpeta del cliente con `aeo.json`; si existe, hay historia y la tanda nueva tiene que ser comparable con las anteriores.

Lo que hace falta saber, y que no suele estar escrito en ningún sitio: marca y dominios, competidores que el cliente ya vigila, mercados (país e idioma), quién compra (perfiles y presupuesto), y a qué hay acceso: llamadas de ventas, tickets de soporte, analítica, Search Console, logs del servidor, claves de API de los motores. Pregunta todo eso de una vez. Lo que se pueda averiguar mirando la web o buscando, se averigua y no se pregunta.

Mira en `references/herramientas.md` qué hace falta para cada fase y qué hacer cuando no se tiene. Casi nunca se tiene todo, y eso no impide empezar: impide afirmar ciertas cosas (ver «Qué se puede afirmar»).

## Carpeta de trabajo

Una carpeta por cliente, que se conserva entre tandas:

```
<cliente>/
  aeo.json            marca, alias, dominios, competidores, mercados, motores
  consultas.csv       la lista de consultas; los id no cambian nunca
  respuestas.jsonl    una línea por respuesta, de todas las tandas; no se borra
  informe/            los documentos para el cliente
```

`${CLAUDE_SKILL_DIR}/assets/ejemplo/` tiene los tres ficheros de datos con el formato exacto. Las respuestas completas se guardan siempre, aunque ocupen: con el texto guardado se puede volver a anotar mañana con un criterio mejor; sin él, la tanda se pierde.

## Las fases

Cada fase tiene su referencia. Lee la de la fase en la que estés, no todas.

### 1. Consultas → `references/consultas.md`

Construir la lista de lo que los compradores preguntan de verdad a una IA, que no es lo que buscan en Google: son frases largas, con contexto («somos 40, usamos Jira, presupuesto de…»). Salen de llamadas de ventas, tickets de soporte y Reddit antes que de una herramienta de palabras clave. La lista cruza tipo de pregunta (mejor X, X frente a Y, alternativas, precio, caso de uso), perfil, presupuesto, país, y lenguaje del comprador frente a jerga del sector. Las consultas con marca van en la misma lista pero marcadas aparte.

### 2. Medición → `references/medicion.md`

Pasar la lista por los motores, varias veces cada consulta, por país, guardando respuesta y citas; anotar en cada respuesta qué marcas salen, en qué posición y cuáles se recomiendan; y calcular las métricas:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/score.py --dir <cliente>
```

Da menciones, citas y recomendaciones por motor y por corte, cuota de voz frente a cada competidor (incluidos los que nadie vigilaba), consultas donde nadie sale recomendado, consultas donde se recomienda a otros y nunca a la marca, dominios y URL más citados, páginas propias citadas sin recomendación, datos falsos en las consultas con marca, y el cambio frente a la tanda anterior con su margen de ruido.

### 3. Citas y terceros → `references/citas.md`

Entender por qué el motor confía en las páginas que cita: qué dominios dominan el nicho, qué listados de «los mejores X» se repiten, qué hilos de Reddit y vídeos de YouTube aparecen. Después, actuar fuera de la web propia: entrar en esos listados, corregir fichas desactualizadas (G2, Capterra, GitHub, directorios), dejar una descripción de la empresa que diga lo mismo en todas partes, y deshacer la confusión con otra empresa de nombre parecido.

### 4. Acceso técnico → `references/tecnico.md`

Comprobar que los rastreadores de IA pueden leer la web:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/check_bots.py <url> <url de precios> --expect "<precio o límite que debe leerse>"
```

Prueba cada bot por su nombre de agente, lee el robots.txt y mide cuánto texto hay sin JavaScript. La referencia explica cómo leer el resultado y sigue con los logs del servidor, la indexación, los canónicos, las URL muertas, y que precios y límites estén en el HTML.

### 5. Contenido propio → `references/contenido.md`

Páginas construidas alrededor de las consultas que se pierden, comparativas honestas con los competidores, datos y estudios propios, y puesta al día de precios, funciones e integraciones. Incluye dos trabajos de detective: arreglar las páginas que el motor cita sin recomendar el producto, y seguir un dato falso hasta la página de la que salió.

### 6. Impacto y prioridad → `references/impacto.md`

Medir lo que llega desde IA (visitas, registros, demos) y ordenar los huecos por lo que cuestan en clientes, no por lo fáciles que son. De ahí sale el plan: cada arreglo con responsable y esfuerzo, se escribe, se revisa, se publica, y se vuelven a pasar las consultas que motivaron el arreglo.

### Si el cliente vende a desarrolladores → `references/devtools.md`

Hay un segundo público: los agentes de código (Claude Code, Cursor y similares), que eligen librerías e instalan SDK leyendo la documentación. La referencia cubre si los agentes recomiendan el producto, si consiguen instalarlo y usarlo con la documentación como única guía, y cómo arreglar la documentación donde fallan.

## Cuándo se repite

- De forma periódica: mensual es un buen punto de partida.
- Cuando cambia algo que mueve las respuestas: un modelo nuevo en cualquier motor, un lanzamiento o cambio de precios de un competidor, un lanzamiento propio, una migración de la web.
- Después de publicar un arreglo: solo las consultas que lo motivaron, dando tiempo a que los motores vuelvan a rastrear (días para las respuestas con búsqueda; lo que el modelo sabe de memoria no cambia hasta el modelo siguiente).

Para que las tandas sean comparables, una consulta no se reescribe: se retira y se añade otra con un id nuevo.

## Qué se puede afirmar

Estas mediciones se le enseñan a un cliente que toma decisiones con ellas, y es fácil hacerlas decir más de lo que dicen. Deja escrito en cada informe:

- **Qué se midió exactamente.** Motor, superficie (API o aplicación), modelo, con o sin búsqueda, país, fecha y cuántas respuestas. Los resultados de un buscador web no son respuestas de IA: como mucho son un indicio de las fuentes que la IA consulta, y hay que llamarlo así.
- **La API no es la aplicación.** La aplicación de consumo lleva su propio prompt de sistema, su buscador y la ubicación del usuario. Si solo se midió por API, se dice, y se contrasta una muestra a mano (ver `references/medicion.md`).
- **Las consultas con marca no entran en la nota de descubrimiento.** Quien pregunta «¿cuánto cuesta Acme?» ya conoce Acme; mezclarlas infla la visibilidad. Sirven para otra cosa: detectar precios falsos y funciones inventadas.
- **Menciones, citas y recomendaciones no se suman en una sola nota.** La que se parece a un cliente ganado es la recomendación.
- **La posición importa.** Salir el sexto de una lista de ocho no es lo mismo que salir el primero; se registra dónde aparece, no solo si aparece.
- **Los cambios pequeños son ruido.** `score.py` marca como «ruido» los cambios menores que el margen de error de la muestra. No presentes como mejora un cambio marcado así.
- **Lo que no se pudo comprobar.** Un bloqueo probado solo por nombre de agente, cifras de reseñas sacadas de fragmentos de búsqueda, tráfico de IA que llega sin referente. Va en un apartado de límites, con cómo comprobarlo.

## Acciones hacia fuera

Parte del trabajo sale de la web del cliente: correos a autores de listados, peticiones de corrección a un directorio, respuestas en Reddit, cambios en fichas de G2 o Capterra. Todo eso lo prepara la skill como borrador y lo envía una persona, o se envía con su aprobación expresa para ese envío. Un correo mal dirigido o un comentario que parece publicidad encubierta daña la marca que se intenta ayudar, y no se puede retirar.

## Entregable

Para una auditoría, una carpeta `informe/` con un `README.md` de una página y un documento por área. El README lleva: resumen en una frase, los hallazgos numerados por importancia, una tabla de estado por área, qué hacer primero, cómo se hizo y los límites.

```
informe/
  README.md
  01-acceso-tecnico.md         bots, sin JavaScript, logs, indexación
  02-contenido.md              páginas frente a consultas, datos contradictorios, carencias
  03-presencia-externa.md      listados, reseñas, comunidad, ficha de datos única
  04-medicion.md               métricas de la tanda, cuota de voz, huecos, citas
  05-plan-de-accion.md         arreglos con responsable, esfuerzo y consultas que los motivan
  06-consultas.md              la lista de consultas y cómo se repite la medición
```

Para una tanda de seguimiento basta un documento: qué cambió frente a la anterior (sin el ruido), qué arreglos se publicaron entre medias y si las consultas que los motivaron se movieron, y qué toca ahora.

Escribe para quien decide, no para quien audita: cada hallazgo con su prueba (la consulta, el motor, la cita textual o la URL) y con lo que hay que hacer. El plan de acción reparte el trabajo entre contenido, desarrollo, relaciones externas y quien coordina, porque esto no lo saca adelante un solo perfil.

## Trabajo en paralelo

Las fases 3, 4 y 5 no dependen entre sí una vez hecha la medición, y la anotación de respuestas se reparte bien por lotes. Si la sesión puede lanzar subagentes, repártelas así y junta aquí las conclusiones; cada encargo necesita la carpeta del cliente, la referencia de su fase y qué debe devolver.
