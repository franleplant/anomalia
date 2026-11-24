# Continuidad: cap-02 v8 (revisión)

Leídos: `borradores/parte-1/cap-02-v8.md`, `escaleta/parte-1/cap-02.md`, `.trabajo/contexto-previo-cap-02.md`, `dossiers/cap-02.md`, `biblia/hoja-de-estilo.md` (última tabla), `biblia/cronologia.md` (filas de 1953 y de abril de 2026), `ledger.md` (anclas, cotejadas por script contra la v8 y contra `capitulos/cap-02.md`), `borradores/parte-1/cap-02-juez-v6-v7.md`, y como referencia `cap-02-v3-continuidad.md` y la foto `escaleta/estado-hilos/cap-02.md` (solo su lista de AJUSTA, que es de este mismo capítulo).

**Qué es la v8.** Según el juez, la v8 es la v6 con un solo pasaje de la v7 (H03). El diff contra `capitulos/cap-02.md`, que es la v6 cerrada, da una sola línea distinta: «—Tengo la casa entera, Malena.» en lugar de *—Después, Malena. Tengo la casa entera.* El resto del capítulo es letra por letra el texto cerrado, así que los datos, el punto de vista, el objeto y las promesas son los ya revisados en la v3 y absorbidos al cierre (A-1 a A-16 de la foto de cap-02). Abajo los vuelvo a comprobar contra la v8.

Todo lo que va entre « » es copia exacta de la v8.

## 1. Reglas del objeto (punto 3)

| # | pasaje | qué pasa | regla | veredicto |
|---|---|---|---|---|
| 1 | «Estaba tibia. Lo sintió a través de la tela.» | La astilla se siente tibia a través del pañuelo | `sistema.md` §1: más tibia que el aire | OK. No es un uso |
| 2 | «Agarró la astilla con la mano desnuda.» … «El minutero estaba una raya más adelante.» | Único contacto de piel: Pedro la levanta y la mira sin pedir nada, en la cocina de la casa del Puerto (dentro de la Anomalía) | R1, R2 en su piso; `sistema.md` §6 (astilla dormida, un minuto) | OK. El costo se ve en el reloj de Amparo; Pedro se lo achaca al sueño («Se había dormido parado, como en las guardias de cadete»: PF-07). No resuelve nada |
| 3 | «apoyó la mano abierta arriba, firme.» | Javier tapa la astilla con el pañuelo y apoya la palma sobre la tela | R1; R16 de fondo | OK. Sin piel, sin efecto ni costo; «*Nicht ansehen*.» queda sin explicar |
| 4 | «Pedro juntó las puntas de la tela por afuera, sin tocar la astilla» | La vuelve a envolver en el *deck* | R1 | OK |
| 5 | «El pañuelo con su nudo y el papel doblado en cuatro seguían en la campera.» | Durante la pelea la astilla está en el bolsillo | Ficha, escena grande: ninguna regla | OK. No hace nada |

Nada se revela antes de tiempo: ni que el objeto está vivo ni que graba.

## 2. Costuras (punto 6)

Una sola unión, la de H03 (escena 2, en la vereda):

> «—Salió esta mañana —dijo, y le puso el teléfono delante de la cara—. Leela.» / «—Después.» / «—Pa. Es sobre la Base.» / «—Tengo la casa entera, Malena.» / «La puerta de calle rozaba el piso…»

Limpia. La v6 repetía el «Después» dos réplicas seguidas; la v8 lo dice una vez. El vocativo «Malena» pasa al final sin cambiar quién habla ni el turno. Ningún nombre aparece antes de presentarse, ningún dato se duplica, la transición a la puerta hinchada sigue igual. Lo que la v7 cambiaba alrededor (la administradora en un párrafo, «¿Marzo lo pagaste?», el razonamiento sin «Capitán. Un ladrón…», sin «Ahí paró la cuenta.») no entró, así que no hay mezcla de versiones en ninguna otra parte.

## 3. Datos, punto de vista y promesas (puntos 1, 2 y 4)

Sin problemas nuevos.

- Recibo (P-003): «San Antonio Este, 7 de julio de 1945.» y «Recibí del suboficial navegante del submarino alemán, cuyo número no consta, un (1) cuaderno de navegación en idioma alemán, para su destrucción.» coinciden letra por letra con la hoja de estilo; «Mro. Javier Freire» y «A. Zubiría, C.C.», también. La firma torcida con la jota larga coincide con cap-00.
- «Centro Atómico Bariloche», con la forma del glosario. «llegaron en 1953» queda como lectura de Malena de su propia nota; la cronología pone el remito de 1953 en el traslado de la isla a un depósito de Buenos Aires (NOTA de la v3, que sigue y no cuenta).
- Anclas del ledger: las 154 frases entre « » del ledger que estaban en `capitulos/cap-02.md` siguen en la v8, salvo una, *Después, Malena.*, que no es ancla (está en la nota de cierre de P-050, columna de descripción). Ver A-1. Todas las siembras de la ficha están en página, con las mismas anclas: P-003, P-005, P-006, P-007, P-008, P-011, P-039, P-040, P-041, P-050, P-056, P-063 (vis. 1 y 2), P-079, P-081, P-084, P-095, P-115, P-116, P-140, P-141, P-144, P-152, P-153, P-159. Pagos: P-003 y P-011 de cap-00; P-116 se siembra y se paga aquí. Ningún pago sin siembra.
- Punto de vista: nadie del lado de Pedro sabe nada de cap-01 salvo lo que trae la nota de Malena; Pedro no nombra a Ibarra ni a Lucía antes de leer su nombre en la última línea.

## 4. Deriva (punto 5)

Nada ROMPE. Los AJUSTA A-1 a A-16 de la foto `escaleta/estado-hilos/cap-02.md` siguen valiendo sin cambios: el texto que los origina es el mismo. Uno nuevo:

- **A-1. Sale *Después, Malena.*** La nota de cierre de P-050 en `ledger.md` cita, entre los toques de la escena 2, *«Pa. Es sobre la Base.»; «Después, Malena.»*. La página dice ahora «—Después.» y «—Tengo la casa entera, Malena.». Al cierre, la nota de P-050 cambia la cita por «Tengo la casa entera, Malena.» (no es ancla: `libro.py siembras` no lo marcaría). Ninguna ficha posterior cita la frase (la coincidencia en `escaleta/parte-3/cap-20.md`, «Después, Malena le cuenta…», es narración de la ficha, no cita).

BLOQUEANTES: 0
AJUSTA: 1
