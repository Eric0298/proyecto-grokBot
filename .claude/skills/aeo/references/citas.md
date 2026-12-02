# Fase 3 · Citas y presencia en terceros

El motor recomienda lo que encuentra recomendado en las páginas que lee. Esta fase averigua cuáles son esas páginas y trabaja sobre ellas. Parte de `score.py`: «Dominios más citados» y «URL más citadas».

## Quién domina las citas

Clasifica los dominios más citados del nicho:

- **Listados y comparativas** («los 10 mejores X»): medios del sector, blogs de afiliación, y muy a menudo blogs de los propios competidores.
- **Plataformas de reseñas**: G2, Capterra, TrustRadius, Gartner Peer Insights, Trustpilot.
- **Comunidad**: Reddit, foros, Stack Overflow, YouTube, LinkedIn.
- **Referencia**: Wikipedia, documentación, GitHub, informes de analistas.
- **Webs de competidores** y **web propia**.

El reparto dice dónde hay que estar. Si la mitad de las citas son tres listados, el trabajo es entrar en esos tres listados, no escribir veinte entradas de blog.

## Por qué confía en esas páginas y no en las del cliente

Abre las diez o quince URL más citadas y compáralas con la página propia que debería competir por la misma consulta. Mira:

- **Si responde a la consulta de forma directa**, en los primeros párrafos, o hay que buscar la respuesta.
- **Si compara varias opciones** con criterios, tabla y un veredicto por caso («la mejor para pymes es…»). El motor necesita justamente eso para recomendar.
- **Datos concretos**: precios, límites, cifras, fechas.
- **Fecha de actualización** visible y reciente, y autor.
- **Que la firma un tercero.** Lo que una marca dice de sí misma pesa menos que lo que dicen otros de ella.
- **Que se puede leer**: HTML sin JavaScript, sin muro de registro.

Escribe la diferencia en concreto, página contra página. Esa lista es el encargo para `contenido.md`.

## Entrar en los listados que el motor cita

1. Ordena los listados por las veces que se citan en la tanda, no por autoridad de dominio ni por tráfico: lo que importa es que el motor los use.
2. Para cada uno: si el cliente está o no, cómo se le describe, si los datos están al día, quién lo firma, cuándo se actualizó.
3. Prepara un correo por autor. Funciona mejor cuando le da algo que mejora su artículo: un dato caducado que corregir, una categoría que le falta, acceso al producto para probarlo, cifras propias que pueda citar. Corto, con el cambio concreto que se pide y los datos listos para copiar.
4. Los correos son borradores: los envía una persona del cliente o de la agencia. Muchos no contestan; lleva la cuenta de enviados, respondidos y conseguidos, y vuelve a intentarlo cuando el artículo se actualice.

Los listados de pago y los de afiliación existen; si la inclusión se paga, que lo decida el cliente sabiendo cuántas veces se cita ese listado.

## Reddit y YouTube

Anota qué hilos y qué vídeos concretos aparecen en las respuestas, y qué dicen de la marca y de los competidores.

- **Reddit**: participar con una cuenta identificada como de la empresa, respondiendo a la pregunta que se hizo. Las cuentas falsas y los comentarios sembrados se detectan, se borran y dejan un rastro en contra que el motor también lee. Prepara las respuestas como borrador para que las publique alguien del cliente.
- **YouTube**: los motores leen títulos, descripciones y transcripciones. Si los vídeos que salen son de terceros, se trata como un listado (contactar al autor); si no hay ninguno del cliente para las consultas principales, es una pieza de contenido que proponer.

## Fichas desactualizadas

Revisa lo que dicen del cliente las fichas que el motor cita o puede citar: G2, Capterra, TrustRadius, Gartner Peer Insights, Crunchbase, LinkedIn, Wikipedia y Wikidata, directorios del sector, tiendas de aplicaciones e integraciones, y en GitHub el README, la descripción y los temas del repositorio.

Busca: precios y planes antiguos, funciones retiradas, categoría equivocada, capturas de versiones viejas, descripción de hace años, número de empleados y sede. Varias de estas webs no se dejan leer por un script y lo que se ve en un fragmento de búsqueda puede estar anticuado: lo que no se haya leído en la página misma se marca como pendiente de comprobar a mano.

Las reseñas pesan por número y por fecha. Si el cliente tiene 12 y sus competidores cientos, hace falta un programa de petición de reseñas a clientes reales; no se escriben ni se incentivan a cambio de una nota.

## La ficha de datos única

Cuando el año de fundación, el número de clientes o la descripción cambian de una página a otra, el motor elige una versión al azar o mezcla varias. Acuerda con el cliente una ficha y aplícala en todas partes:

- Nombre exacto de la empresa y del producto.
- Una frase que diga qué es y para quién (la misma en todas partes), y un párrafo.
- Categoría con el nombre que usa el comprador.
- Año de fundación, sede, países, tamaño.
- Cifras públicas: clientes, usuarios, valoraciones (con fecha).
- Precio o modelo de precio y rango.
- Integraciones y certificaciones.

Se aplica en: página de inicio y «quiénes somos», datos estructurados `Organization` con `sameAs` a los perfiles oficiales, pie de las notas de prensa, y todas las fichas de terceros de arriba. Las discrepancias que se encuentren al auditar van en una tabla: dato, valor en cada sitio, valor correcto.

## Confusión con otra empresa

En las consultas con marca, comprueba si el motor mezcla al cliente con otra empresa de nombre igual o parecido, con un producto antiguo o con una empresa matriz o adquirida. Señales: sede o sector que no corresponden, funciones de otro producto, citas de un dominio ajeno.

Para deshacerlo: usar siempre el nombre junto a lo que lo distingue («Acme PPM, software de gestión de cartera»), una página «quiénes somos» inequívoca, `Organization` con `sameAs`, una entrada en Wikidata si cumple sus criterios, y la misma descripción en todos los perfiles. Después se vuelven a pasar las consultas con marca.

## Enlaces

Una herramienta de enlaces (Ahrefs, Semrush) sirve aquí para dos cosas: ver qué páginas enlazan a los listados y a los competidores que el motor cita y no al cliente, y encontrar más listados del mismo tipo. No es el centro del trabajo: una mención en una página que el motor cita vale más que un enlace en una que no cita.
