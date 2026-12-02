# Productos para desarrolladores: los agentes de código

Quien vende un SDK, una API o una herramienta para desarrolladores tiene un segundo público: los agentes de código (Claude Code, Cursor, Codex, Copilot y similares). Cada vez más, es el agente quien elige la librería, lee la documentación, escribe la integración y la instala. Si el agente no propone el producto, o lo propone y luego se atasca instalándolo, el desarrollador acaba con otro.

Son dos preguntas distintas y se miden por separado: **¿lo recomienda?** y **¿consigue usarlo?**

## 1. ¿Lo recomiendan los agentes?

Es la medición de descubrimiento (`medicion.md`) hecha dentro de un agente de código y con tareas en vez de preguntas:

- La tarea describe la necesidad sin nombrar el producto: «añade autenticación con enlace mágico a esta aplicación Next.js», «necesito enviar correos transaccionales desde este servicio en Python».
- Se lanza en un proyecto de ejemplo realista (el agente mira el `package.json` y adapta su elección a lo que ya hay) y también en una carpeta vacía.
- Se anota qué librería o servicio elige, cuáles menciona como alternativa y por qué dice que elige esa.
- Varias repeticiones por tarea y por agente, como con los motores.

Las consultas salen de los mismos sitios que en `consultas.md`, más los foros de desarrolladores, las incidencias de GitHub y las preguntas de Stack Overflow.

Los agentes eligen sobre todo por lo que el modelo recuerda (lo que más aparece en código público y documentación) y por lo que hay instalado en el proyecto. Por eso aquí pesan más que en ningún otro sitio los ejemplos en repositorios públicos, las plantillas de inicio, la presencia en los `create-*` y las guías de frameworks.

## 2. ¿Puede instalarlo con la documentación como única guía?

La prueba central. Reproduce lo que le pasa a un desarrollador que le dice a su agente «integra esto»:

1. **Entorno limpio**: una carpeta temporal o un contenedor, sin el SDK instalado, sin configuración previa y sin instrucciones de proyecto que ayuden.
2. **Una tarea real y comprobable**: «instala el SDK de Acme y envía un evento de prueba», «crea un cliente y lista los recursos de la cuenta». Con una credencial de pruebas de verdad.
3. **Al agente se le da la URL de la documentación y nada más.** Ninguna pista de quien ya conoce el producto.
4. **Se ejecuta lo que el agente escribe.** El resultado es que el código funciona contra el servicio real (instala, compila, la llamada devuelve lo esperado), no que el código parezca correcto. El código generado que nadie ejecutó no prueba nada.
5. **Se guarda la sesión entera**: qué páginas leyó, qué órdenes lanzó, cada error y cómo intentó salir de él.

Hazlo en los agentes que usen los clientes del cliente, como mínimo Claude Code y Cursor, y por cada lenguaje o framework que la documentación diga soportar. Los agentes con modo sin interfaz se pueden lanzar desde un guion y repetir sin esfuerzo; mira cuáles hay instalados y cómo se invocan en su versión actual.

## 3. Dónde fallan

Lee las sesiones buscando el punto exacto en que el agente se desvía. Los fallos se repiten:

- **Ejemplos caducados.** La documentación, el blog, el README o un repositorio de ejemplos enseñan la API de una versión anterior y el agente la copia. Busca también fuera de la web propia: respuestas de Stack Overflow, tutoriales de terceros y ejemplos antiguos en GitHub que el modelo aprendió.
- **Llamadas retiradas y versiones equivocadas.** El agente instala una versión mayor antigua, usa un método que ya no existe o un nombre de paquete que cambió. A veces se inventa el nombre del paquete: comprueba que cualquier nombre parecido al oficial no esté registrado por otro, porque es además una vía de ataque.
- **Autenticación y configuración que exigen un humano.** «Ve al panel y copia la clave» sin decir dónde, nombres de variables de entorno que no se dan, pasos que solo aparecen en una captura o en un vídeo.
- **Documentación que el agente no puede leer.** Contenido pintado con JavaScript, ejemplos tras pestañas que cargan al hacer clic, páginas tras registro, un buscador como única forma de navegar. Pásale `check_bots.py` a la documentación.
- **Ejemplos incompletos.** Fragmentos sin los `import`, sin la inicialización o con `...` donde va lo difícil.
- **Errores mudos.** La API devuelve un 400 sin decir qué falta, y el agente entra en un bucle de intentos.
- **Varias formas de hacer lo mismo** sin decir cuál es la vigente, o documentación de v1 y v2 mezcladas en el buscador.

Para cada fallo, anota: tarea, agente, paso, qué leyó, qué hizo mal y qué página lo llevó a hacerlo.

## 4. Arreglar la documentación

- **Un inicio rápido por lenguaje o framework** que se pueda seguir de principio a fin copiando: instalación con la versión, variables de entorno con su nombre exacto, un ejemplo completo que se ejecuta, y la salida esperada para que el agente pueda comprobar que funcionó.
- **Ejemplos completos y probados.** Lo ideal es que los ejemplos de la documentación se ejecuten en la integración continua: así no caducan sin que nadie lo note.
- **Versión explícita** en cada página y en cada orden de instalación; guías de migración entre versiones mayores; las páginas de versiones antiguas, marcadas como tales y enlazadas a la vigente.
- **Autenticación descrita en texto**: dónde se obtiene la credencial, cómo se llama la variable, qué permisos necesita, cómo se comprueba que es válida.
- **Mensajes de error que dicen qué hacer**: qué campo falta, qué valor se esperaba y un enlace a la página que lo explica.
- **Formatos que un agente lee bien**: versión en Markdown de cada página, `llms.txt` con el índice y `llms-full.txt` o similar con el contenido, y la especificación OpenAPI publicada. Aquí sí compensa, a diferencia de en los motores de respuesta.
- **Registro de cambios al día**, con los cambios que rompen compatibilidad señalados.
- Según el producto, un servidor MCP o una guía específica para agentes en el repositorio.

Corrige también lo que no es del cliente y el agente copia: una respuesta aceptada en Stack Overflow que quedó vieja, un tutorial muy enlazado. Se pide la corrección igual que en `citas.md`.

## 5. Volver a probar

Después de cada arreglo, se repite la misma tarea en el mismo agente desde un entorno limpio. El arreglo vale cuando el agente termina la tarea sin ayuda.

Deja las tareas montadas para repetirlas tras cada versión mayor del SDK o de la API, y cuando salga una versión nueva de un agente o de su modelo: cualquiera de las dos cosas puede romper lo que funcionaba. Si el cliente tiene integración continua, una ejecución periódica de la tarea de inicio rápido con un agente detecta la documentación rota antes que los usuarios.

## Qué se entrega

Una tabla de tareas por agente (lo recomienda o no; completa la tarea, se atasca o falla; en qué paso), los fallos agrupados por causa con la página responsable, y los arreglos de documentación ordenados por cuántas tareas desbloquean.
