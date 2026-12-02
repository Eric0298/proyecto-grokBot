# Fase 1 · La lista de consultas

La lista de consultas es el instrumento de medida de todo el programa. Si las consultas no son las que hace un comprador, las métricas miden otra cosa y los arreglos se dirigen al sitio equivocado.

## Qué se pregunta a una IA y qué se busca en Google

En Google se escriben tres palabras («software ppm empresa»). A una IA se le cuenta el caso: «Somos una constructora de 300 personas, llevamos los proyectos en Excel y en Project, y necesitamos algo para priorizar y ver la carga de los equipos. ¿Qué nos recomiendas que no cueste más de 30.000 € al año?». La respuesta depende de ese contexto, así que la consulta lo tiene que llevar.

Las herramientas de palabras clave y Search Console sirven para saber de qué temas hay demanda, no para saber cómo se formula la pregunta. Úsalas como apoyo, no como origen.

## De dónde salen

Por orden de valor:

1. **Llamadas de ventas y demos.** Las preguntas literales del comprador en los primeros minutos, las objeciones, los competidores que nombra, las palabras que usa para su problema. Si hay grabaciones o transcripciones, léelas; si no, pide al equipo de ventas las diez preguntas que más oye.
2. **Tickets de soporte y chat.** Lo que preguntan los clientes que ya compraron: límites, integraciones, precios de ampliación. De aquí salen muchas consultas con marca.
3. **Reddit, foros y comunidades del sector.** Hilos del tipo «¿qué usáis para…?». Copia la formulación, no la resumas.
4. **Las preguntas relacionadas de Google** y los propios motores de IA: pregúntales qué suele preguntar alguien que evalúa esta categoría. Sirve para rellenar huecos, no como fuente principal, porque devuelve la versión genérica.
5. **Search Console y Bing Webmaster Tools**: las consultas largas y en forma de pregunta por las que ya llega tráfico.

Anota en la columna `origen` de dónde salió cada consulta. Una consulta que viene de una llamada de ventas pesa más al priorizar que una inventada para rellenar.

## Los ejes

Cruza estos ejes hasta cubrir lo que el cliente vende, sin generar todas las combinaciones:

- **Tipo de pregunta**
  - *mejor*: «¿cuál es el mejor X para…?»
  - *comparativa*: «X o Y para…»
  - *alternativas*: «alternativas a X», sobre todo a los líderes y a los productos que se retiran o suben de precio
  - *precio*: «¿cuánto cuesta…?», «¿hay algo gratis para…?»
  - *caso de uso*: el problema contado sin nombrar la categoría
  - *marca*: qué es, opiniones, precio, seguridad, integraciones de la marca del cliente
- **Perfil**: quién pregunta (dirección, técnico, usuario final). Cambia el vocabulario y lo que valora.
- **Presupuesto y tamaño**: «para una pyme», «para más de 1.000 empleados», «barato», «enterprise».
- **País e idioma**: la misma pregunta en España, México y Estados Unidos da respuestas distintas, y no solo por el idioma: cambian los proveedores locales y las fuentes.
- **Lenguaje**: la misma intención dicha con la jerga del sector («software PPM») y dicha como la diría el comprador («programa para llevar todos los proyectos de la empresa»). Empareja las dos versiones: si la marca sale con la jerga y no con el lenguaje llano, el contenido está escrito para quien ya conoce la categoría.

## Con marca y sin marca

Una consulta es *con marca* si nombra la marca del cliente en la pregunta. Márcalo en `con_marca`. Van separadas porque miden cosas distintas:

- **Sin marca (descubrimiento)**: si la marca llega a quien no la conoce. Es la nota que importa para captar clientes.
- **Con marca (exactitud)**: si lo que la IA dice de la marca es verdad. Aquí se cazan precios equivocados, funciones que no existen, integraciones retiradas y confusiones con otra empresa.

Una consulta que nombra solo a un competidor («alternativas a Planview») es sin marca.

## Tamaño

- **Piloto**: 20 a 30 consultas para comprobar que el montaje funciona y que las consultas dan respuestas con recomendaciones.
- **Programa**: de 100 a varios cientos. Hace falta volumen porque cada corte (tipo, perfil, país) necesita muestra propia: con 5 consultas por corte no se puede decir nada.
- Entre un 10 % y un 20 % con marca.

## Formato

`consultas.csv`, una fila por consulta. Ejemplo en `${CLAUDE_SKILL_DIR}/assets/ejemplo/consultas.csv`.

| Columna | Contenido |
|---|---|
| `id` | Estable para siempre. Prefijo por grupo (`c` categoría, `m` marca…) y número. |
| `consulta` | El texto exacto que se envía al motor. |
| `tipo` | mejor, comparativa, alternativas, precio, caso de uso, marca. |
| `con_marca` | `si` o `no`. |
| `persona`, `presupuesto` | El perfil y el tramo. |
| `pais`, `idioma` | Mercado en el que se pasa. |
| `lenguaje` | `comprador` o `jerga`. |
| `origen` | De dónde salió. |

## Mantenimiento

- No reescribas una consulta que ya tiene tandas: retírala y añade otra con id nuevo. Si no, las tandas dejan de ser comparables.
- Añade consultas cuando ventas oiga preguntas nuevas, cuando aparezca un competidor nuevo en la cuota de voz, o cuando el cliente lance algo.
- Cuida las fechas dentro del texto («mejores X en 2027»): caducan. O se evitan, o se renuevan cada año con id nuevo.
