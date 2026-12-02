# Fase 4 · Acceso técnico

Si el motor no puede leer la página, nada de lo demás sirve. Es la fase más barata y la que antes se arregla, así que va primero en una auditoría aunque en el ciclo aparezca después de medir.

## 1. ¿Pueden entrar los rastreadores?

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/check_bots.py \
  https://cliente.com/ https://cliente.com/precios https://cliente.com/producto https://cliente.com/blog/una-entrada \
  --expect "49 €" --json <cliente>/informe/acceso.json
```

Pásalo por la página de inicio y por tres a cinco páginas de plantillas distintas (precios, producto, una entrada del blog, documentación): las reglas de un cortafuegos a veces cambian por ruta.

### Cómo leer la tabla

Cada operador tiene varios bots con usos distintos, y bloquear uno no equivale a bloquear otro:

| Uso | Bots | Si se bloquea |
|---|---|---|
| **índice** | OAI-SearchBot, Claude-SearchBot, PerplexityBot | La web deja de estar en el índice del que salen las respuestas con búsqueda. Es el bloqueo que más daño hace. |
| **visita** | ChatGPT-User, Claude-User, Perplexity-User | El motor no puede abrir la página cuando alguien pregunta por ella en ese momento. |
| **entrenamiento** | GPTBot, ClaudeBot, Google-Extended, CCBot | La web no entra en el entrenamiento de modelos futuros. Bloquearlo es una decisión legítima del cliente y no saca a la marca de las respuestas con búsqueda, aunque a largo plazo el modelo sabrá menos de ella. |
| **buscador** | Googlebot, bingbot | Gemini y la IA de Google beben del índice de Google; ChatGPT y otros, en parte, del de Bing. |

Columna `robots.txt`: lo que el fichero permite. Columna `Servidor`: lo que pasa de verdad al pedir la página con ese nombre. El caso más traicionero es un robots.txt que invita a todos mientras el servidor o el CDN corta la conexión: el cliente cree que está abierto.

### Dónde se esconde un bloqueo

- **robots.txt**: reglas `Disallow` por bot o un `User-agent: *` restrictivo. Algunos CDN reescriben el fichero por su cuenta.
- **CDN y cortafuegos**: en Cloudflare, el ajuste de bloqueo de bots de IA (activado por defecto en muchas cuentas nuevas), el robots.txt gestionado, el modo de lucha contra bots y las reglas del WAF. Equivalentes en Akamai, Fastly, Vercel, Sucuri.
- **Servidor**: reglas de nginx o Apache por nombre de agente, fail2ban, plugins de seguridad de WordPress, el propio hosting.
- **Límites de frecuencia** que devuelven 429 a quien pide muchas páginas seguidas.

### Lo que esta prueba no demuestra

La prueba cambia solo el nombre de agente y sale desde este equipo. Un cortafuegos que comprueba la IP real de cada bot puede rechazar la prueba y dejar pasar al bot auténtico (pasa mucho con Googlebot, y por eso el guion lo marca «revisar» y no «bloqueado»), o al contrario. Un bloqueo que salga aquí es un indicio serio, no una prueba. Se confirma en los logs (punto 3) o en el panel del CDN, y hasta entonces el informe lo dice así.

## 2. ¿Se lee sin JavaScript?

La mayoría de los rastreadores de IA no ejecutan JavaScript: ven el HTML tal como llega. El guion da las palabras de texto que hay en ese HTML y avisa por debajo de 200.

Con `--expect` se comprueba que un dato concreto está en el HTML: el precio, un límite del plan, el nombre de una integración. Trampas habituales:

- Precios pintados por un widget, o que cambian con un conmutador mensual/anual hecho en JavaScript.
- Pestañas y acordeones que cargan su contenido al hacer clic.
- Tablas comparativas en imagen o en PDF.
- Contenido detrás de un registro o de un «contacta con ventas».
- Aplicaciones de una sola página sin renderizado en servidor.

Si el dato no está en el HTML, para el motor no existe, y lo tomará de un tercero que puede tenerlo mal.

## 3. Logs del servidor

Los logs dicen qué hacen los bots de verdad, desde sus IP reales. Pide 30 días de logs de acceso del servidor o del CDN y saca, por bot:

- Número de peticiones y días con actividad. Ninguna petición de un bot que el robots.txt permite apunta a un bloqueo antes de llegar al servidor.
- Códigos de respuesta. Los 403, 429 y 5xx servidos a bots son el bloqueo confirmado.
- Las URL más pedidas. Las de los bots de **visita** son especialmente valiosas: cada petición es una persona que preguntó algo y el motor fue a leer esa página. Es la lista de páginas que la IA usa para hablar del cliente.
- Peticiones a URL que dan 404. Los motores citan URL antiguas o directamente inventadas; las que se repitan se redirigen a la página correcta.

Busca por el nombre de cada bot de la tabla del guion. Si no hay acceso a los logs, el panel del CDN suele tener un informe de rastreadores de IA.

## 4. Indexación

Las respuestas con búsqueda salen de índices: el de Google para Gemini y la IA de Google, el de Bing entre otros para ChatGPT, y buscadores propios o de terceros para Claude y Perplexity (qué proveedor usa cada uno cambia con el tiempo). Una página que no está indexada en ellos no puede citarse.

- **Google Search Console y Bing Webmaster Tools**: páginas excluidas y por qué. Bing se suele dejar sin configurar y es justo el que alimenta a varios motores; activar IndexNow acelera que recoja los cambios.
- **Canónicos**: cada página apunta a sí misma, no a otra versión de idioma, a un entorno de pruebas ni a una URL con parámetros.
- **URL muertas y redirecciones**: comprueba el código de respuesta de todas las URL propias que aparecen en `citas` de `respuestas.jsonl`. Una página citada que da 404 es una recomendación que acaba en un error.
- **Sitemap** con las páginas importantes y `lastmod` real; **hreflang** coherente si hay varios idiomas.
- Un rastreador (Screaming Frog o similar) para hacer todo esto en la web entera.

## 5. Datos que un rastreador entiende

- **Precios y límites en texto**, en una tabla HTML, con la moneda y el periodo. Si el precio no es público, al menos el modelo de precio y un rango: sin eso el motor lo inventa o cita el de un tercero.
- **Fechas** de publicación y de actualización visibles.
- **Datos estructurados** (`Organization`, `Product` o `SoftwareApplication` con ofertas, `FAQPage`) coherentes con el texto visible. Ayudan a que el dato sea inequívoco; no hacen por sí solos que un motor recomiende.
- **`llms.txt`**: barato de publicar y sin pruebas claras de que los motores de respuesta lo usen. No lo presentes como arreglo importante. Donde sí rinde es en documentación para agentes de código (`devtools.md`).
