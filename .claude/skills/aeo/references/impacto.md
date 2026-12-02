# Fase 6 · Impacto, prioridad y plan

La cuota de voz no paga facturas. Esta fase une la medición con el negocio: qué llega de verdad desde las IA, qué huecos cuestan clientes y en qué orden se arreglan.

## Medir lo que llega desde IA

### Visitas

Los motores envían tráfico con un referente reconocible cuando el usuario pulsa una cita: `chatgpt.com`, `perplexity.ai`, `claude.ai`, `gemini.google.com`, `copilot.microsoft.com`, entre otros. ChatGPT añade además `utm_source=chatgpt.com` a muchos enlaces. La lista cambia: comprueba en la analítica del cliente qué referentes aparecen de verdad antes de fijar el filtro.

- **GA4**: un grupo de canales propio «IA» con una condición sobre la fuente de la sesión que recoja esos dominios, colocado por encima de «Referral» para que no se los quede.
- **PostHog u otra analítica de producto**: una propiedad o cohorte por dominio de referente inicial, para poder seguir a esos usuarios hasta el registro y el uso.
- **Páginas de entrada**: a qué páginas llega ese tráfico. Coinciden con las que más visitan los bots de visita en los logs (`tecnico.md`, punto 3) y son las primeras que hay que tener impecables.

### Registros y demos

Define como conversión lo que el cliente ya cuenta (registro, solicitud de demo, compra) y sepáralo por canal. El tráfico de IA suele ser poco y convertir bien, porque llega con la recomendación hecha: da las dos cifras, visitas y conversiones, no solo la primera.

### Lo que la analítica no ve

Buena parte de la influencia de las IA no deja rastro: las aplicaciones móviles y de escritorio abren enlaces sin referente, y mucha gente lee la recomendación y luego busca la marca en Google o teclea la dirección. Ese tráfico aparece como directo o como búsqueda de marca. Para estimarlo:

- Un campo «¿cómo nos conociste?» en el registro y en el formulario de demo, de texto libre o con «ChatGPT u otra IA» entre las opciones. Es la señal más fiable y la más barata.
- La pregunta en las llamadas de ventas, anotada en el CRM.
- La evolución de las búsquedas de marca en Search Console y del tráfico directo, puesta al lado de la evolución de las recomendaciones.

Dilo en el informe: la cifra de la analítica es un suelo, no el total.

## Priorizar los huecos

La entrada es la lista «Consultas donde se recomienda a otros y nunca a la marca» y la de «donde nadie sale recomendado». Ordénalas por lo que valen, no por lo fácil del arreglo:

| Criterio | Cómo se valora |
|---|---|
| **Cercanía a la compra** | Una comparativa, unas alternativas o un «mejor X para mi caso» valen más que una pregunta de definición. |
| **Encaje** | La consulta describe a un cliente ideal del cliente (perfil, tamaño, presupuesto) o a uno que nunca compraría. |
| **Frecuencia real** | El `origen`: lo que se oye en ventas y en soporte pesa más que lo supuesto. Apoyo: impresiones de consultas parecidas en Search Console. |
| **Quién se lo lleva** | Si el recomendado es el competidor contra el que más se pierde en ventas, el hueco cuesta clientes ya. |
| **Lo que haría falta** | Una página propia (semanas), entrar en un listado (depende de un tercero), reseñas (meses), un cambio en el modelo (fuera de alcance). |

Las consultas donde nadie sale recomendado y que además encajan son la oportunidad más barata: no hay que desplazar a nadie.

Agrupa las consultas por arreglo. Lo habitual es que diez consultas perdidas se deban a tres causas (falta la página de precios, no se está en dos listados, la comparativa con el líder no existe), y el plan se escribe por causa.

## El plan

Cada acción lleva:

- Qué se hace, en concreto, y sobre qué URL.
- Las consultas que debería mover (sus `id`), para poder comprobarlo.
- Quién la hace: **contenido** (redacción), **desarrollo** (acceso, HTML, datos estructurados, analítica), **relaciones externas** (listados, reseñas, correcciones de terceros) o **coordinación**.
- Esfuerzo aproximado y de qué depende (un tercero, una decisión del cliente como publicar precios).

Ordena por fases: primero lo que desbloquea lo demás (acceso de los bots, ficha de datos única, analítica), después los huecos de más valor, después lo que tarda meses (reseñas, estudios propios).

## Ejecutar y comprobar

1. **Escribir** el arreglo: la página, el cambio técnico, el borrador del correo.
2. **Revisar**: los datos contra la ficha del cliente, las afirmaciones sobre competidores contra su fuente, y que el HTML publicado contiene lo que debe (`check_bots.py --expect`).
3. **Publicar**, y pedir la indexación en Search Console y Bing.
4. **Volver a pasar las consultas que motivaron el arreglo** cuando los motores hayan podido rastrear: una o dos semanas para las respuestas con búsqueda. Con las repeticiones suficientes para que el cambio no sea ruido.
5. **Anotar el resultado** junto a la acción: se movió, no se movió, o se movió en unos motores y no en otros. Lo que no se movió vuelve a la fase de citas a buscar el porqué.

El ciclo se repite entero cada vez que cambian los competidores o los modelos, porque ambas cosas pueden deshacer una posición ganada sin que el cliente haya tocado nada.
