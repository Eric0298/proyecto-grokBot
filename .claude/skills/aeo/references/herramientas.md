# Qué hace falta y qué hacer cuando falta

El programa completo necesita accesos, herramientas y personas. Casi ningún cliente lo tiene todo el primer día. Esta tabla dice para qué sirve cada cosa y qué se puede hacer sin ella; lo que se haga sin ella queda escrito en los límites del informe.

## Accesos y herramientas

| Qué | Para qué | Sin ello |
|---|---|---|
| **API de OpenAI, Anthropic, Google (Gemini) y Perplexity** | Pasar cientos de consultas con búsqueda y guardar respuestas y citas (`medicion.md`). | Medición a mano en las aplicaciones con una lista corta (20 a 40 consultas), o la exportación de una herramienta de seguimiento. Los resultados de un buscador web solo indican qué fuentes existen: no son respuestas de IA y no se presentan como tales. |
| **Pruebas en las aplicaciones de consumo** | Contrastar la API con lo que ve el usuario. | Decir en el informe que solo se midió por API. |
| **Salida a internet desde cada país** (VPN o proxy) | Medir mercados distintos del propio. | Usar el parámetro de ubicación de las API y de los proveedores de datos de buscador donde exista, y declarar desde dónde se midió. |
| **Datos de buscador** (DataForSEO, SerpAPI) | Recoger AI Overviews y AI Mode de Google, que no tienen API, con país y idioma; ver qué páginas posicionan para las búsquedas que lanzan los motores. | Comprobar AI Overviews a mano en el navegador para una muestra. |
| **Herramienta de seguimiento** (Peec AI, Profound, Otterly, Semrush AI Toolkit, Ahrefs Brand Radar) | Medición continua de las aplicaciones de consumo sin montarla. | Recogida propia por API. Si el cliente ya paga una, se usa su exportación. |
| **Rastreador** (Screaming Frog o similar) | Indexación, canónicos, enlaces rotos y contenido sin JavaScript en toda la web. | `check_bots.py` sobre una muestra de plantillas y comprobaciones puntuales con peticiones HTTP. |
| **Enlaces** (Ahrefs, Semrush) | Quién enlaza a los listados y competidores que el motor cita; encontrar más listados. | Búsquedas web manuales; es la herramienta de la que más fácil se prescinde. |
| **Analítica** (GA4, PostHog) | Visitas, registros y demos que llegan desde IA (`impacto.md`). | Campo «¿cómo nos conociste?» y logs del servidor. |
| **Google Search Console y Bing Webmaster Tools** | Indexación, consultas reales, búsquedas de marca. Bing alimenta a varios motores. | Comprobaciones `site:` desde fuera, que son aproximadas. Pedir el acceso: es gratis y rápido. |
| **Logs del servidor o del CDN** | Confirmar bloqueos y ver qué páginas leen los bots (`tecnico.md`). | El bloqueo queda como indicio probado por nombre de agente, pendiente de confirmar. |
| **Llamadas de ventas y tickets de soporte** | Las consultas reales (`consultas.md`). | Pedir a ventas y a soporte sus diez preguntas más frecuentes; Reddit y foros. |
| **Ficha de datos del cliente** | Saber qué es falso en lo que dicen las IA y unificar la descripción (`citas.md`). | No se puede anotar errores con seguridad: es lo primero que hay que acordar. |

## Credenciales

Las claves de API y los accesos no se piden ni se pegan en la conversación. Se toman del gestor de secretos del proyecto (en Billber, `billber-secrets run <id> -- <orden>`, que inyecta la credencial como variable de entorno) y no se escriben en ficheros de la carpeta del cliente. Si falta una, se le pide a la persona que la guarde en el gestor.

## Dónde se guardan las consultas y las respuestas

Miles de consultas y respuestas caben sin problema en ficheros dentro de la carpeta del cliente: `consultas.csv` y `respuestas.jsonl`, que es lo que lee `score.py`. Con decenas de miles de respuestas o varios clientes que cruzar, pásalo a SQLite o DuckDB manteniendo los mismos campos. Lo que no se negocia es guardar el texto completo de cada respuesta y sus citas: es la única forma de volver a anotar con otro criterio o de comprobar una cifra meses después.

Si las respuestas contienen datos de terceros o la carpeta va a un repositorio compartido, decide con el cliente dónde vive.

## Personas

El plan de acción reparte trabajo entre perfiles distintos, y sin alguno de ellos una parte del plan no se mueve:

- **Redacción**: páginas por consulta, comparativas, puesta al día, estudios.
- **Desarrollo**: acceso de los bots, HTML sin JavaScript, datos estructurados, analítica, documentación en el caso de productos para desarrolladores.
- **Relaciones externas**: autores de listados, plataformas de reseñas, correcciones de terceros, comunidad.
- **Coordinación**: alguien que mantenga la lista de consultas, lance las tandas, lleve el plan y decida prioridades con el cliente.

Di en el plan qué acciones dependen de un perfil que el cliente no tiene.

## Coste

Antes de lanzar una tanda, calcula el número de respuestas (`medicion.md`) y da una estimación con los precios vigentes de cada API, que hay que mirar ese día. Las respuestas con búsqueda cuestan bastante más que una respuesta normal. El piloto de 20 consultas sirve también para medir el coste real por respuesta.
