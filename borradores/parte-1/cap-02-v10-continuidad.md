# Continuidad: cap-02 v10 (revisión)

Leídos: `borradores/parte-1/cap-02-v10.md`, `borradores/parte-1/cap-02-v10-cambios.md`, `escaleta/parte-1/cap-02.md`, `.trabajo/contexto-previo-cap-02.md`, `dossiers/cap-02.md`, `biblia/hoja-de-estilo.md` (textos que se repiten), `biblia/cronologia.md` (filas de 1945 y de abril de 2026), `ledger.md` (anclas y descripciones cotejadas por script contra la v10 y contra `capitulos/cap-02.md`), las fichas de cap-04, cap-05 y cap-07 (lo que dan por hecho de la escalera), `informes/pendientes.md` (línea 101) y, como referencia, `cap-02-v8-continuidad.md`.

**Qué es la v10.** Corrección sin juez de la v9, que es letra por letra el texto cerrado (`capitulos/cap-02.md`), por la verificación de la alfa, ALTA 3 (`informes/pendientes.md`). El diff contra la v9 da tres cortes y nada más: *—Por eso.* de Rosa; el párrafo *Capitán. Un ladrón le habría dicho señor, o nada. Este le había dado el grado a oscuras y se había cuadrado como los suboficiales viejos. Un suboficial que entra de noche a la casa de un oficial lleva una orden, y el que se la había dado sabía que arriba del ropero había una lata.* (el resto del párrafo queda); y *Ahí paró la cuenta.* El resto es el texto ya revisado y cerrado, así que datos, punto de vista y objeto siguen como en la revisión de la v8. Los vuelvo a comprobar abajo.

Todo lo que va entre « » es copia exacta de la v10. Lo que cito de la ficha, del ledger o de los pasajes cortados (que ya no están en la v10) va en cursiva, nunca entre « ».

## 1. Reglas del objeto (punto 3)

| # | pasaje | qué pasa | regla | veredicto |
|---|---|---|---|---|
| 1 | «Estaba tibia. Lo sintió a través de la tela.» | La astilla, tibia a través del pañuelo | `sistema.md` §1 | OK. No es un uso |
| 2 | «Agarró la astilla con la mano desnuda.» … «El minutero estaba una raya más adelante.» | Único contacto de piel, en la cocina de la casa del Puerto (dentro de la Anomalía), sin pedir nada | R1, R2 en su piso; `sistema.md` §6 | OK. El costo (un minuto) se ve en el reloj de Amparo; Pedro lo achaca al sueño («Se había dormido parado, como en las guardias de cadete»: PF-07). No resuelve nada |
| 3 | «apoyó la mano abierta arriba, firme.» | Javier tapa la astilla con el pañuelo, sin piel | R1; R16 de fondo | OK. Sin efecto ni costo |
| 4 | «Pedro juntó las puntas de la tela por afuera, sin tocar la astilla» | La vuelve a envolver en el *deck* | R1 | OK |
| 5 | «El pañuelo con su nudo y el papel doblado en cuatro seguían en la campera.» | La astilla en el bolsillo durante la pelea | Ficha, escena grande: ninguna regla | OK. No hace nada |

Nada se revela antes de tiempo. Los cortes no tocan ningún pasaje del objeto.

## 2. Datos, punto de vista y promesas (puntos 1, 2 y 4)

Sin problemas que un lector note.

- El recibo, «Mro. Javier Freire» y «A. Zubiría, C.C.» coinciden con la hoja de estilo; la firma torcida con la jota larga, con cap-00. Fechas (sábado 18, domingo 19, madrugada del lunes 20; 12/4, 16.20; corte del 30) coinciden con la cronología.
- Punto de vista: sin cambios. Con el corte, la lectura de que el hombre es de la Armada queda en lo que Pedro ve («Juntó los talones y bajó los brazos, los pulgares sobre la costura del pantalón.», «—Disculpe, capitán.») y la cerradura; «Ochenta años sin que nadie de la Armada preguntara por esa lata» sigue apoyado en eso. La cuenta sigue terminando en el último nombre («Malena.»), como pide la ficha.
- Costura de los cortes: «—Mañana es domingo. Viene siempre el domingo.» pasa a «Rosa cerró el cuaderno…» sin salto; «…seguían en la campera.» pasa a «Ochenta años…» y «…Malena.» a «La guardia de la Base…» sin transición rota ni dato duplicado.
- Anclas del ledger: de las 43 frases de la columna `ancla` que estaban en el texto cerrado, sigue todo salvo una: *Ahí paró la cuenta.* (P-152). Ver A-1. Todas las siembras de la ficha siguen en página (P-003, P-005 a P-008, P-011, P-039, P-040, P-041, P-050, P-056, P-063, P-079, P-081, P-084, P-095, P-115, P-116, P-140, P-141, P-144, P-152, P-153, P-159); P-152 conserva su otra ancla, «Ochenta años sin que nadie de la Armada preguntara por esa lata, y la venían a buscar a días de que la casa cambiara de dueño.». Ningún pago sin siembra.

## 3. Deriva (punto 5)

Nada ROMPE. Los cortes los ordenó la verificación de la alfa, y la ficha ya los anota (*fuera el párrafo final que explica la escalera*, en *Para la alfa*).

- **A-1. P-152 pierde el ancla *Ahí paró la cuenta.*** La frase salió de página; al cierre, la columna `ancla` de P-152 queda solo con «Ochenta años sin que nadie de la Armada preguntara por esa lata, y la venían a buscar a días de que la casa cambiara de dueño.», y la nota de cierre de cap-02 en la descripción de P-152 deja de citarla. No lo cuento como bloqueante: el corte es una decisión registrada en `informes/pendientes.md` (línea 101), el lector no lo nota y la promesa conserva un ancla en página. Hoy `libro.py siembras` no la marca (coteja contra `capitulos/cap-02.md`); si al cierre no se corrige, la marca como perdida.
- **A-2. Sale el razonamiento del suboficial con orden.** Las descripciones de P-141 y P-152 en el ledger citan *Un suboficial que entra de noche a la casa de un oficial lleva una orden*, y la de P-152 dice *el grado, el suboficial que no entra por su cuenta*. Al cierre, esas notas tienen que decir que Pedro lo ve (se cuadra, «capitán») y no lo razona en página. La ficha de cap-02 (escena 4, *Pausa*, y beat 11: *el grado, el suboficial que no entra por su cuenta*) queda desfasada: para el arquitecto. Fichas futuras: cap-04 (el bar de los suboficiales) y cap-05 (*un suboficial, guantes de cuero*, dicho por Pedro a Lucía) siguen cerrando, porque Pedro lo pudo deducir del gesto; ninguna puede citar como dicha en cap-02 la idea de que alguien le dio una orden ni que *sabía que arriba del ropero había una lata*.
- **A-3. Sale *—Por eso.* de Rosa.** La nota de cierre de cap-02 en la descripción de P-041 la cita («Mañana es domingo. Viene siempre el domingo.» / *Por eso.*); al cierre, sale de esa nota. No es ancla. Ninguna ficha posterior la cita.

BLOQUEANTES: 0
AJUSTA: 3
