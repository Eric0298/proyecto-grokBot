# Fase 5 · Contenido propio

Qué escribir y qué corregir en la web del cliente. Cada pieza nace de una consulta de la lista o de un dato de la medición; si no se puede decir qué consultas debería mover, no entra en el plan.

## Páginas alrededor de las consultas

Toma las consultas prioritarias (`impacto.md`) y asigna a cada una la URL del cliente que la responde. Saldrán tres casos: hay una página y responde bien; hay una página que toca el tema sin responder; no hay nada. Los dos últimos son el trabajo.

Una página que un motor puede usar:

- **Responde en las primeras líneas.** Dos o tres frases que contesten la pregunta, y después el detalle. El motor extrae pasajes, no lee el artículo como una persona.
- **Cada sección se entiende sola**, sin depender de lo dicho tres párrafos antes, y con un título que es la pregunta o la afirmación.
- **Dice para quién es el producto y para quién no.** «Pensado para PMO de más de 200 personas; para un equipo de 10 es demasiado» le da al motor el criterio que necesita para recomendar en el caso correcto.
- **Lleva datos concretos**: precios, límites, plazos, cifras de clientes, con fecha.
- **Usa las palabras del comprador**, no solo la jerga (ver el corte por lenguaje de `score.py`).
- **Tiene fecha de actualización y autor** con nombre y cargo.
- **Está en HTML**, tablas incluidas (`tecnico.md`, punto 2).

Una página por pregunta importante rinde más que una página larga que las toca todas de pasada.

## Comparativas honestas

Las consultas «X frente a Y» y «alternativas a X» se responden con páginas comparativas, y el motor prefiere las de terceros porque las de las marcas suelen ser publicidad. Una comparativa propia se gana la cita cuando es de fiar:

- Dice en qué gana el competidor y a quién le conviene más. Una tabla en la que el cliente gana todas las filas no la cree nadie, tampoco un motor.
- Criterios que le importan al comprador (precio, implantación, integraciones, soporte), no los elegidos para ganar.
- Datos del competidor con su fuente y la fecha en que se comprobaron. Un dato falso sobre un competidor es además un riesgo legal.
- Un veredicto por caso: «si necesitas A, X; si necesitas B, Y».
- Se revisa cuando cualquiera de los dos cambia precios o funciones.

## Datos y estudios propios

Lo que solo tiene el cliente es lo que los demás tienen que citar: cifras de uso agregadas, una encuesta al sector, un banco de pruebas con el método publicado, plazos reales de implantación. Publica el método y los datos de forma que se puedan comprobar, pon las cifras en el texto (no solo en un gráfico o un PDF) y dales una URL estable. Una cifra original bien presentada acaba en los listados que el motor cita.

## Puesta al día

Los datos caducados de la web propia son la primera fuente de errores de la IA sobre la marca. Recorre:

- Precios y planes, también en entradas antiguas del blog, páginas de aterrizaje viejas y PDF.
- Funciones retiradas o cambiadas de nombre.
- Integraciones que ya no existen y las nuevas que faltan.
- Capturas, cifras de clientes, certificaciones.
- **Documentación y registro de cambios**: los motores los leen como la fuente más fiable sobre qué hace el producto hoy. Un registro de cambios al día con fechas, y una documentación sin versiones antiguas indexadas mezcladas con la actual, evitan muchas respuestas caducadas.

Las páginas viejas que no se van a mantener se redirigen o se marcan con claridad como archivadas, con enlace a la versión vigente.

## Páginas citadas que no consiguen la recomendación

`score.py` las lista en «Páginas propias citadas en respuestas que no recomiendan a la marca». El motor usó la página para informarse y después recomendó a otro. Lee la respuesta completa junto a la página y busca el motivo:

- La página explica la categoría sin decir qué hace el producto del cliente ni para quién es. Enseña al motor y no se vende.
- La página nombra a los competidores, y el motor los saca de ahí.
- No tiene los datos que la consulta pide (precio, tamaño de empresa, integración), y el motor los encuentra en la página de un competidor.
- Lo que afirma no lleva prueba: ni cifras, ni casos, ni reseñas enlazadas.
- Los terceros citados en la misma respuesta dicen otra cosa, y pesan más.

El arreglo suele ser añadir, en esa misma página, un bloque que conteste a la consulta con el producto: qué hace, para quién, con qué prueba, y un enlace a la comparativa.

## Seguir un dato falso hasta su origen

Para cada error de «Consultas con marca: exactitud»:

1. **Mira las citas de esa respuesta.** Si una de ellas contiene el dato falso, ya está la fuente.
2. Si no, **busca el dato literal** («29 € por usuario») junto a la marca en un buscador. Orígenes típicos: una página antigua de precios del propio cliente, una entrada de blog de hace años, un listado sin actualizar, una ficha de reseñas, una nota de prensa, la web de un competidor, un PDF.
3. **Si la fuente es del cliente**, corrígela o redirígela. Es lo más frecuente y lo más rápido.
4. **Si es de un tercero**, prepara la petición de corrección: la URL, la frase equivocada, el dato correcto y una fuente oficial donde comprobarlo. Es un borrador que envía una persona (`citas.md`). Algunos no contestan nunca; entonces se compensa publicando el dato correcto de forma clara en la web propia y en las fichas que sí se controlan.
5. **Si no aparece ninguna fuente**, el motor responde de memoria o está inventando. No hay nada que corregir fuera: publica el dato correcto en una página rastreable, con el formato pregunta y respuesta, y cuenta con que la versión con búsqueda se corrige en días y la de memoria no cambia hasta el siguiente modelo.
6. **Vuelve a pasar esa consulta** y anota el resultado junto al error.

Lleva una tabla de errores con su estado: dato falso, motores en los que sale, fuente, acción, fecha, resultado al repetir.
