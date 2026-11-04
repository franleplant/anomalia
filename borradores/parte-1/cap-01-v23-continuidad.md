# Continuidad cap-01 v23

Revisado contra: `escaleta/parte-1/cap-01.md`, `dossiers/cap-01.md`, `.trabajo/contexto-previo-cap-01.md` (estado después de cap-00 y quién sabe qué antes de cap-01), `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md`, `biblia/sistema.md` (§1 y R13) y `biblia/hoja-de-estilo.md`. Para la deriva se miraron las fichas de cap-03 y cap-05. v23 la ensambló el juez (`cap-01-juez-v21-v22.md`): la base es v21, y de v22 entraron diez pasajes. Las uniones se ubicaron con un diff contra v21 y se revisaron una por una en el punto 6.

## Punto 3: reglas del objeto

Usos del objeto: **ninguno**. La única pieza del objeto que aparece en página es la inclusión de S-114, una astilla (R13), y nadie la toca con la piel:
- En el pabellón Lucía trabaja con guantes: «Lucía se quitó el guante derecho» para comer y después «Lucía se puso un guante nuevo»; en la escena 2, «Se quitó los guantes del revés, se puso otros».
- En la sala, «sacó la muestra con guantes de látex». Nadie pierde tiempo y no hay huecos en las horas: el lunes a las 19:00; el martes de 20:20 a 01:40; el miércoles de 10:00 a 22:41. El texto no sugiere que el guante la proteja (R13 sin explicar, como pide la ficha).
- La inclusión no hace nada: «un punto oscuro, opaco, más chico que un grano de arena». El laboratorio ve la estructura isotópica y ninguna radiactividad (`sistema.md` §1). Ninguna regla resuelve nada, y no se revela que el objeto graba ni qué sentido tiene la bitácora.
- Cifras contra el dossier: iridio 191/193; «El litio natural da 12» contra 49; pares de capas de «unos 24 nanómetros»; 0,731, 0,729 y 0,731. La cifra nueva de v22, «191 sobre 193, 0,593», está bien: 0,3723/0,6277 = 0,593 (CIAAW, dossier). Con capas puras, el cociente de espesores 0,731 es comparable con ese 0,593, que coincide con la cuenta del dossier para cap-05 (1/0,73 = 1,37 contra 1,686).
- H-41 no es el objeto. Da fondo en las seis caras y los frotis salen limpios, y Lucía no da por cierto que la caja mienta: «o miente o tiene buen plomo».

## Punto 1: datos

Hay un problema, en la escena del retiro (C-1, abajo, porque está en una unión). Lo demás coincide:
- **Horas y fechas contra la cronología.** Llegada a las 08:30; renglón de H-41 a «las once menos ocho»; S-114 «Cerca de las siete»; detector a las 15:00, frotis a las 16:00 y entrada a las 17:15; renglón del margen a las 17.40; precámara a las 20:20, cámara a las 21:10 y espectro a las 21:40; fin del perfil «a la una y cuarenta»; perfilómetro a las 10:00; 0,729 a las 19:30; tercera corrida a las 20:45; el estudiante se va a las 22:20; «Las diez y cuarenta y uno». La fecha del formulario es «13/04/2026» y Kreimer dice «Lo pedí ayer».
- **Clima.** Coincide con el dossier: helada el lunes, lluvia con ráfagas desde el mediodía del martes y el lago «negro, sin luna».
- **Textos que se repiten idénticos.** La tabla de la hoja de estilo está vacía, así que se comparó con el glosario. Coinciden letra por letra el sello, el renglón del inventario, el renglón del margen, «Asesor del directorio para el lote Huemul», «Retiro sin apertura para tramitar disposición final», «Lo que no se mide dos veces no existe, ¿no decís vos?», «¿A cuántos grados tenés la platina?», «No son grados, son kelvin», la línea del manuscrito, HUEMUL_CATALOGO y LE_S114_IR_01 a _03.
- **Nombres.** Coinciden con el glosario. No aparecen el apellido de Lucía ni el nombre de pila de Kreimer, y el técnico y el estudiante no tienen nombre.

## Punto 2: información y punto de vista

Sin problemas. Hay un solo punto de vista. De Kreimer y del técnico solo se ve lo de afuera («Kreimer la miró escribir», «El técnico miró a Kreimer», la carpeta celeste). Lucía no sabe qué es S.I.N. y no lo pregunta. El cronómetro no nombra a Raúl («el de la tapa con dos iniciales gastadas»). No hay anticipaciones, y no aparece ninguna imagen de la lista de cap-00.

## Punto 4: promesas

Están las siembras de la ficha: P-001, P-004, P-012, P-014, P-015, P-075, P-085, P-086 y P-112, y PF-03/P-109 se sostiene sin que nadie piense en un cuaderno. El capítulo no paga nada. De las anclas del ledger, 19 de 21 están exactas. Las dos que faltan (A-1, abajo) entraron con pasajes de v22.

### A-1. Dos anclas del ledger ya no están en el texto. AJUSTA (cierre)
En los dos casos el contenido sigue en página y solo cambió la redacción, así que un lector no lo nota. `libro.py siembras` sí va a fallar.
- **P-001**: falta "El iridio de la Tierra tenía una sola proporción entre sus dos isótopos, en cualquier roca". Ahora dice: «El iridio de la Tierra tenía una sola proporción entre sus dos isótopos, la misma en cualquier roca: 191 sobre 193, 0,593.» Las otras dos anclas de P-001 siguen.
- **P-015**: falta "Abajo a la derecha, la fecha: 13/04/2026. Ayer.". Ahora dice: «Abajo a la derecha, la fecha: 13/04/2026.» La pista sigue en página («Lo pedí ayer, cuando vi que la numeraste» y «La firma de la gerencia también tenía la fecha de ayer. Lucía no lo dijo.»), pero cae más tarde: en el momento del formulario el lector ya no ve que la fecha es del día anterior. Pasó lo mismo con v18.
- Sugerencia: si v23 se cierra así, en el modo cierre hay que reemplazar las dos anclas por las citas nuevas de arriba.

## Punto 6: costuras

### C-1. La palma de Kreimer se levanta y tres líneas después sigue apoyada. BLOQUEANTE
- Cita: «Ella esperó. Él no levantó la mano hasta que el teléfono volvió al bolsillo.» (base v21) y enseguida, en el pasaje que entró de v22: «—Anotalo en tu planilla. —Kreimer corrió la palma hasta el borde de la hoja, sin levantarla—. Para eso la tenés.»
- Qué pasa: "no levantó la mano hasta que…" dice que la levantó cuando Lucía guardó el teléfono. Dos réplicas después la palma sigue sobre el formulario y se desliza "sin levantarla". El error ya estaba dentro de v22. Un lector atento a ese gesto (que es la pista de RV-05 de la escena) lo nota.
- Sugerencia: que la mano se quede apoyada. Por ejemplo, cambiar la primera oración por "Ella esperó. Él dejó la mano donde estaba, aun con el teléfono otra vez en el bolsillo". La otra opción es que en la segunda Kreimer vuelva a apoyarla.

### Las demás uniones están bien
- «Esas cosas de la Marina las ve otra gente.» (v22) mantiene el «Esas cosas de la Marina» del glosario y lo que pide la ficha.
- «—Anotá también que te avisé» (v22) viene después de que Lucía numera la caja en su cara y prepara «Lo pedí ayer, cuando vi que la numeraste»: sin cruce.
- El sobre (v22): con «tomándolo por los bordes» y «que iban en columnas con algo escrito al lado de cada una», la línea del catálogo (ancla de P-075) y «No se detectó texto» quedan intactas.
- «Siguió con la sesenta y cuatro.» se pegó al párrafo del manuscrito y el párrafo de S-114 se unió con «La guardó en una bolsa con cierre, rotuló la bolsa y anotó la hora.». No se duplica ninguna oración y la hora sigue en «Cerca de las siete».
- «Abajo a la derecha, la fecha: 13/04/2026.» (v22, sin "Ayer."): el «también» de «La firma de la gerencia también tenía la fecha de ayer» ahora se apoya en «Lo pedí ayer» de Kreimer, dos líneas antes, y se lee bien (ver A-1).
- «sin sacar los ojos de la correa del carrito» (v22) conecta con «El técnico desenrolló la correa.»
- El regateo de la medición (v22) entra bien después de la foto negada, salvo C-1. Ver además N-2.
- «Esa noche la S-114 ya estaba lista.» (v22): vuelve a fijar la escena después del corte de las 17.40 y no choca con «la había pulido esa mañana».
- Kelvin (v22): «giró la silla», «Mañana a las ocho la necesito fría.» y «Está en 294. No la toqué.». La pregunta y la corrección son las que fijan el glosario y P-016. La computadora del estudiante sigue estando para «Guardó la computadora en la mochila» del miércoles. Ver N-3.
- «0,593» (v22) se cruza con el final del martes de v21 («Escribió la cifra en el cuaderno.»): no aparece la línea de v22 "En el cuaderno escribió 0,731 y, al lado, la otra: 0,593", así que no hay cifra duplicada.
- «Capas así, cada una de un solo isótopo, pedían separar antes el iridio en cantidad» (v22): ya no dice "tan finas" (el espesor se mide el miércoles) y sigue enlazando con «La caja de rocas tenía una etiqueta de 1952 escrita a máquina.»
- Del cierre quedó entero el de v21 («La mesa vibraba.», «Dejó el cronómetro abierto sobre la mesa», «Lucía no la apagó»), así que siguen las anclas de P-001 y P-085. El cronómetro aparece dos veces en el cierre, como en v20.

## Punto 5: trama (deriva)

Las tres derivas de v20 siguen en el texto, y las fichas todavía no las absorbieron.

### A-2. Tres cráteres, no dos. AJUSTA (cap-03, sigue de v20)
- Cita: «A las nueve menos cuarto lanzó la tercera corrida al lado del primer cráter, sobre el mismo extremo.»
- Qué toca: la ficha de cap-03 todavía dice "sus dos cráteres de cap-01, uno de ellos usado por dos corridas". En página son tres pozos.
- Sugerencia: que cap-03 cuente tres cráteres propios (dos juntos en el punto 1 y uno a cuarenta micrones) más el corte con galio. El de las 03:12 es el cuarto.

### A-3. La sesión «servicio» de febrero. AJUSTA (cap-03 y cierre, sigue de v18)
- Citas: «A fines de febrero, una sesión de seis horas con el usuario «servicio», sin nombre de muestra y sin comentario.» y «cambio de emisor, cañón de Bi».
- Qué toca: en cap-03, la sesión de las 03:12 es la segunda sesión rara que Lucía encuentra en el registro, no la primera. La cronología tiene que sumar la de febrero cuando se cierre.

### A-4. Kreimer se queda con el formulario; no es un remito. AJUSTA (cap-05, cap-10, cap-23, sigue de v18)
- Citas: «La copia queda en Protección —dijo el técnico—. Va al legajo.» y «Kreimer dobló el formulario en tres y lo guardó en el saco.»
- Qué toca: Lucía no tiene ni copia ni foto. La ficha de cap-05 (Emoción, beats 1 y 2) todavía dice "con el remito firmado", pero en página es el formulario de retiro de Protección Radiológica. v23 suma el regateo de la medición atrás del formulario (N-2), una resistencia más que cap-05 decide si cuenta entre "los cinco datos".

## NOTA

- **N-1. El decreto sigue apareciendo dos veces** (viene de v18): «al pie, en negrita, el decreto de mayo de 1951» y «nosotros nacimos por decreto en mayo de 1951, dos meses después de aquel anuncio». Ninguno de los dos pasajes de v22 que lo tocaban entró. Se lee como Kreimer repitiendo el cartel. La ficha pide la TEXTURA una sola vez.
- **N-2. Dos menciones de la carpeta abierta.** El pasaje de v22 dice «Debajo del formulario, la carpeta estaba abierta en la página de H-41, con el margen en blanco.» y, después de cargar la caja, el texto de v21 dice «Abrió la carpeta en la página de H-41». Puede ser que la haya cerrado para levantar la caja, pero el dato queda redundante. Alcanza con "Volvió a la página de H-41" o algo equivalente.
- **N-3. El turno del estudiante, miércoles a las ocho** (dato nuevo de v22). La muestra quedó en la cámara la noche del martes («el fragmento estaba en la cámara, en el vacío») y a las diez del miércoles Lucía ya está con el perfilómetro. Antes del turno de las ocho alguien sacó S-114, y en página no se ve quién. No contradice nada (cap-03: "Nadie del grupo tiene turno a esa hora" habla de las 03:12). Para la cronología del cierre: turno del estudiante con la platina fría, el miércoles 15 a las 08:00.
- **N-4. El manuscrito tiene cifras «en columnas con algo escrito al lado de cada una»** (v22). Los epígrafes de la Parte Dos (extractos del manuscrito) y cap-15 y cap-31 tienen que ser compatibles con hojas que traen columnas de números anotadas, al menos en parte.
- **N-5. Cifras y letras para las masas**: «191 sobre 193» convive con «la masa ciento noventa y uno». No es continuidad. Queda para el corrector (la hoja pide cifras para los datos de laboratorio).

BLOQUEANTES: 1
AJUSTA: 4
