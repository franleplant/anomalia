# cap-00 v40: continuidad (modo revisión)

Leídos: `borradores/prologo/cap-00-v40.md` completo, `escaleta/prologo/cap-00.md`, `.trabajo/contexto-previo-cap-00.md` (primer capítulo: sin estado previo), `dossiers/cap-00.md` (marea, cielo, viento, travesía), `biblia/cronologia.md` (filas de 1927, 1945, 1950-1952), `biblia/sistema.md` (R1, R2, R5, R6), `biblia/historia-secreta.md` (HS-09 a HS-12), las anclas de `ledger.md` sembradas en cap-00 (todas, comprobadas una por una contra v40), `borradores/prologo/cap-00-juez-v38-v39.md` y `cap-00-v37-continuidad.md`. Para las costuras comparé v40 con v38, párrafo por párrafo: los pasajes que vienen de v39 tocan los párrafos 19, 29, 37, 61, 63, 83-87 (el despertar se parte en tres párrafos), 95, 125, 191 y 227.

Convención de este informe: entre « » va solo texto copiado de v40. Lo que viene de otros archivos (ledger, ficha, biblia, versiones anteriores) va en cursiva y sin comillas.

## Punto 3: usos del objeto

1. **Javier en la rompiente** (R1, R5). Lo usa con la mano desnuda: «Los dedos se le fueron por la rajadura y dieron con algo liso, sin brillo», y lo quiere quieto: «Javier apretó la palma contra aquello y no lo dejó seguir cayendo.» El efecto es solo quietud y es local: «El cajón se paró. Quedó inclinado sobre la tosca, en un ángulo en que nada se sostiene solo.» y «Alrededor de la muñeca de Javier un palmo de agua se había alisado, quieta como la dársena a las cinco de la mañana» (la palabra *vidrio*, que es de cap-32, no aparece). La salvación tiene autor: Montiel y los tablones van antes de «—Suelte, marinero.» (O-03, P-083). Al soltar, «el agua alrededor de la muñeca volvió a moverse». El costo (R2) no lleva cifra: se ve en la marea («el mar ya no se oía», la planicie de limo), en el cielo (la luz de la meseta ya no está y hay una luz nueva sobre el médano) y en la manta ajena. OK.
2. **El pañuelo** (P-011): «algo duro, del largo de un dedo, envuelto en un trapo», que «le calentaba la palma» y «seguía tibio». La palabra *astilla* no aparece. OK.
3. **El doctor en el Laboratorio 2** (R5, R6): la mano «desnuda apoyada en el borde de lo que había dentro del cajón», la bola quieta «A un palmo de la tapa corrida, en el aire», «las agujas estaban caídas a cero, todas». Cuando la mano se despega, primero tabletean las cajitas y después cae la bola. El texto no muestra que el doctor quede ausente, como pide el rediseño, y tampoco lo contradice: «La cara del hombre no se movió de la ventana.» es compatible con R2, porque un susto corta la atención y el ausente queda con la postura que tenía. OK.
4. **Brandt en la galería** (P-024): «se agarró del borde de la tabla y apoyó la mano en el casco», «parpadeaba muy de tanto en tanto». OK (HS-12).
5. **Tomás**: la escena corta en «tropezó contra la punta del cajón». No se ven la mano que busca apoyo ni la tibieza. El costo aparece solo en el cielo y en «Marcaba las cinco y media». OK.

Nada se revela antes de tiempo: no se dice que el objeto esté vivo ni que grabe. Ninguna regla resuelve algo que el lector no vea en el mismo momento.

## Problemas

### B-1. Ancla perdida de P-111 en la costura del despertar (puntos 4 y 6). BLOQUEANTE
El ancla de P-111 en el ledger lleva, entre *Donde había estado parado* y *había una planicie de limo*, las palabras *con el agua a los muslos*. El pasaje de v39 que entró las saca: «Donde había estado parado había una planicie de limo y charcos que se extendía hacia el sur cientos de metros». La siembra sigue en la página, pero sin el contraste que la hace legible: el lector ya no tiene la medida del agua junto a la planicie. Además, en v40 también salió del párrafo de la rompiente la oración de v38 que decía que era julio, de noche, y que tenía el agua a los muslos, así que la única medida del agua que queda está veinte párrafos atrás: «Le llegaba a los muslos.» Al cerrar sobre este texto, `libro.py siembras` va a marcar el ancla como perdida.
**Sugerencia (corrección):** devolver las cinco palabras (*con el agua a los muslos*) después de «Donde había estado parado». No toca nada más del pasaje que eligió el juez. Si se prefiere el texto de v39 tal como está, en el cierre hay que cambiar el ancla por «Donde había estado parado había una planicie de limo» y dejarlo anotado.

### B-2. Ancla perdida de P-062 en la misma costura (puntos 4 y 6). BLOQUEANTE
El ancla de P-062 en el ledger sigue a *con los flancos abiertos a cuchillo* con *en tres tajos largos*. En v40 queda «aplastado, con los flancos abiertos a cuchillo, y en la popa colgaban las ataduras cortadas». La siembra (el bote cortado, sin la caja de la manivela) sigue, y la segunda ancla («en la popa colgaban las ataduras cortadas de lo que había sido la caja de la manivela») está. Ningún capítulo posterior cita los tres tajos.
**Sugerencia (corrección):** devolver *en tres tajos largos*, o actualizar el ancla en el cierre a «con los flancos abiertos a cuchillo».

### N-1. La noche de julio salió del párrafo de la rompiente (punto 6). NOTA
Con el pasaje H de v39, el párrafo queda así: «dieron con algo liso, sin brillo, que guardaba el sol como las piedras del muelle al final de la tarde. La mano no encontró ningún lugar que fuera un borde.» La tibieza se sigue entendiendo por la comparación, y el pañuelo la confirma después («le calentaba la palma»), así que el lector no pierde el dato. Pero la foto `escaleta/estado-hilos/cap-00.md` (A-13) dice que la tibieza queda en la comparación y en el contraste con la noche de julio, y ese contraste ya no está en página. Hay que corregirlo en el cierre (foto y, si la menciona, la fila de quien-sabe-qué).

### N-2. Las otras costuras: sin daño (punto 6). NOTA
- El despertar, partido en tres párrafos. «El cajón no estaba, ni los alemanes.» reemplaza la enumeración de v38 (el de civil y el muchacho del cigarrillo). Vale para todos los alemanes, Vogel incluido, y coincide con la fila de la cronología, que dice que el camión, el cajón, la lancha y Vogel ya no están. El olor de la bajamar de v38 ya no está, y nada posterior lo cita. En v38 Montiel callaba antes de ofrecer la caramañola; ahora pasa directo a «Montiel desenroscó la caramañola y se la alcanzó», y su «—Sí, señor» sigue siendo lo primero que dice en la escena.
- El párrafo 19 (sale la oración de v38 sobre la orden de la tarde) y el 37 (sale la comparación de v38 sobre abrir el paquete ahí mismo) no dejan transiciones rotas. La intención de Dalldorf se lee en «no le sacó los ojos de la cara, ni soltó el paquete enseguida» (P-109 intacta).
- Párrafo 191: los «puntales de ciprés verde» no contradicen nada. La ficha describe la ladera de coihues y cipreses, y ningún capítulo posterior describe los puntales de 1952. El entibado de cap-21, cap-22 y cap-28 no los nombra.
- Párrafos 125, 227, 29, 61 y 95: son cambios de sintaxis y no tocan datos.

### N-3. Biblia: las horas de HS-12 no coinciden con la ficha, la cronología ni el texto (punto 5). NOTA para el arquitecto
`historia-secreta.md` HS-12 pone los tiros hacia las 03:15, la dinamita hacia las 05:45 y el despertar de Tomás a las 06:15. La ficha (escena 3: tiros hacia las 02:30, Tomás vuelve en sí hacia las 05:30), la cronología (domingo 16/11/1952, 05:30) y el texto («Marcaba las cinco y media», con la boca ya cerrada) dicen otra cosa, y con las horas de HS-12 a las cinco y media la boca todavía no estaría tapada. El capítulo sigue a la ficha, y HS-12 dice que la ficha de cap-00 manda en el detalle, así que no es deriva del texto. Conviene corregir la línea de HS-12 con una entrada en `decisiones.md`.

### N-4. Los tablones (punto 1). NOTA
La lancha llega y «tendieron dos tablones de la proa a la arena». El cajón resbala sobre ellos, y Javier tiene «las manos en uno de los tablones». Después, «Montiel y otros dos vinieron chapoteando con los tablones de la lancha». Se puede leer como si fueran los mismos dos tablones que están debajo del cajón. Es un detalle chico que viene de v38.
**Sugerencia:** opcional, nombrar los segundos como tablas del fondo de la lancha u otra fórmula que los distinga.

### N-5. La luna detrás (punto 1). NOTA
«Cuando trepaban la cuesta hacia la meseta, del lado del golfo, detrás, salió una uña de luna finísima». El dossier da la salida de la luna a las 06:37, con acimut de 62° (ENE): para una camioneta que sube hacia la meseta, al norte, queda más bien adelante a la derecha que atrás. La ficha dice que sale sobre el golfo, y casi ningún lector lo va a notar. Si se toca: ubicarla a la derecha, sobre el médano, o sacar «detrás».

### N-6. Viene de v37 (N-1 a N-3), sin cambios. NOTA
Vogel tiene dos rótulos en 1945 («El de civil», «el del sobretodo»). La «joroba de bordes rectos» pasa a «submarino» sin un momento de reconocimiento. Y «El viento venía de la meseta, de frente», cuando el dossier da viento del oeste y el sudoeste. Ninguna de las tres es obligatoria.

## Revisado sin problemas

- **Datos.** Javier: «dieciocho años cumplidos en marzo» (n. 2/3/1927). Montiel: «un conscripto correntino de la clase 24», de Goya. Tomás: catorce años en marzo de 1951 y dieciséis en noviembre de 1952 (n. 9/5/1936). Brandt: «Veintiséis.» en 1952 (diecinueve en julio de 1945) y «tres marineros de su edad» en 1945. Días de la semana: el 6/7/1945 cae viernes, el 24/3/1951 sábado y el 15/11/1952 sábado. Marea y cielo coinciden con el dossier: el agua sube al llegar el diésel, «el agua dejó de subir y dudó» durante la espera (pleamar de las 21:45), la tosca aparece con la bajante, la luz de la meseta (Júpiter) baja hacia la barranca, al despertar está la luz nueva sobre el médano (Venus) y la luna sale con la camioneta ya en marcha. La travesía de 1952 va contra el viento del oeste, con ola corta, como en el dossier. Los textos que se repiten coinciden letra por letra: el rótulo del cajón, *Lesen* / *Jemand soll lesen*, «Mann», «Kiste», *Hilfe*, «Explosivo». El nombre del capitán con grado aparece una sola vez (P-012).
- **Punto de vista.** No hay anticipaciones. Lo que Zubiría le dice a Montiel no llega a la página («unas pocas palabras que no llegaron hasta la manta»). Javier no nombra a Júpiter ni a Venus, ni traduce el alemán. Tomás no sabe quién es el doctor ni qué lleva el cajón, y a Zubiría lo llama «el de civil». Vogel, «más flaco que en invierno», es compatible con HS-10: Vogel y Brandt están en Huemul, y Tomás va al muelle desde 1949.
- **Promesas.** Están todas las siembras de la ficha. De las anclas de cap-00 en el ledger, están en página las de P-003, P-008, P-011, P-012, P-024, P-025, P-026, P-032, P-033, P-047, P-063, P-064, P-065, P-082, P-083, P-093, P-094, P-103, P-109, P-110 y P-137, la de P-523 y la segunda de P-062 y de P-111. Faltan las dos de B-1 y B-2. El capítulo no paga ninguna promesa.
- **Trama.** No hay deriva respecto de HS-07, HS-09, HS-10, HS-11 ni HS-12 (salvo la nota de biblia N-3).

BLOQUEANTES: 2
AJUSTA: 0
