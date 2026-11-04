# Quién sabe qué

Registro que solo crece: una fila por cada dato importante que un personaje aprende. Lo escribe solo `continuidad`, en su modo cierre.

- La columna **lo aprende en** lleva exactamente un ID de capítulo (`cap-07`, `cap-17b`): nunca "Prólogo", un rango ni una nota. Lo que el personaje ya sospechaba antes va en la columna **cómo**.
- Nadie lee este archivo entero para saber qué sabe un personaje en un punto del libro: `python3 herramientas/libro.py sabe ID [personaje]` filtra por esa columna, en el orden de `escaleta/orden.md`, y devuelve lo que sabe **antes** del capítulo ID. `libro.py contexto ID` ya incluye esa salida.

| personaje | dato | lo aprende en | cómo |
|---|---|---|---|
| Javier Freire | Un submarino desembarcó de noche en la caleta, a espaldas de los centinelas, un cajón largo, alemanes y un paquete en hule (1945) | cap-00 | lo vio al darse vuelta contra la orden; sujetó el bote con el farol |
| Javier Freire | Firmó «De testigo» una hoja de Zubiría escrita a lápiz que no pudo leer; Zubiría escribió algo corto debajo y se la guardó | cap-00 | firmó a la luz tapada del farol; no sabe qué dice |
| Javier Freire | El de la barba le dijo «Jemand soll lesen» a él, después de que Zubiría no abrió el paquete | cap-00 | no entiende el alemán; entendió que era para él |
| Javier Freire | Lo que había en el cajón estaba tibio, liso, sin borde, y el cajón se paró cuando él quiso que no cayera | cap-00 | lo tocó por la rajadura en la rompiente; no se lo dice a nadie |
| Javier Freire | Le falta un pedazo de la noche: despertó con el mar en bajamar, una luz nueva en el cielo y el cajón ya ido | cap-00 | lo ve en la marea y en el cielo; no sabe cuánto tiempo pasó |
| Javier Freire | Tiene en el bolsillo algo duro, del largo de un dedo, tibio, envuelto en su propio pañuelo, y no se acuerda de haberlo guardado | cap-00 | lo palpa por afuera; no lo saca |
| Javier Freire | Zubiría le ordena que no vio nada | cap-00 | «Usted no vio nada, marinero.»; contesta «Sí, señor» |
| Montiel | Javier estuvo horas sin responder después de tocar el cajón | cap-00 | se quedó a su lado mirándolo; no dice nada en página |
| Montiel | Zubiría le dijo algo al oído al alba que Javier no oyó | cap-00 | contesta «Sí, señor»; el contenido no está en página |
| Tomás Yáñez | En el Laboratorio 2 de Huemul hay un cajón largo con una tabla rajada y una bola de acero que se queda quieta en el aire mientras el doctor apoya la mano adentro | cap-00 | lo espió por la ventana en marzo de 1951; el doctor lo vio |
| Tomás Yáñez | De la isla no se habla | cap-00 | el padre apaga la radio el 24/3/1951: «De la isla, usted no habla.» |
| Tomás Yáñez | La obra de la ladera de enfrente («un cateo») era una galería para enterrar el cajón de Huemul | cap-00 | lo entiende en la lancha, la noche de noviembre de 1952 |
| Tomás Yáñez | En el cajón hay algo curvo, gris oscuro, mate, más grande que un hombre | cap-00 | lo alumbró con el farol en la cámara |
| Tomás Yáñez | Los hombres del de civil mataron al alemán viejo; el joven quedó vivo, con la mano en el casco, y lo enterraron así | cap-00 | lo vio; «Déjelo. Ese ya no está.»; él retrocedió cuando le pidió «Hilfe» |
| Tomás Yáñez | Le falta un pedazo de la noche: tropezó contra el cajón y despertó al alba en la playa, con la boca cerrada | cap-00 | el reloj del padre marca las cinco y media; no se acuerda de ningún estruendo |
| Tomás Yáñez | El de civil los cita a él y al padre el lunes en el muelle de la isla | cap-00 | lo oye dicho al padre, sin que lo miren |
| Anselmo Yáñez | El cajón de Huemul quedó enterrado en la galería frente a su casa y la boca se cerró | cap-00 | estuvo arriba, en el malacate; al alba tiene las manos negras de tierra y una raspadura (qué más sabe, fuera de página) |
| Lucía Etchart | La caja de plomo H-41 tiene un sello lacrado «S.I.N. C.C. A. Zubiría. NO ABRIR. MATERIAL ACTIVO»; no sabe qué es S.I.N. | cap-01 | lo fotografía antes de tocarlo; anota «S.I.N.: ?» en la planilla |
| Lucía Etchart | El catálogo del lote Huemul tiene que estar cerrado antes del 29 de mayo, porque después va todo a disposición final; el jurado del concurso se reúne en junio | cap-01 | se lo dice Kreimer: «Cerrás esto limpio y el concurso es tuyo.» |
| Lucía Etchart | Las tres cajas de cartón del fondo (1997-1 a 1997-3) se separaron en 1997 para una disposición final que nunca se hizo; Kreimer se las agrega al catálogo | cap-01 | Kreimer, desde la puerta: «Catalogalas también, ya que estás.»; no pregunta de qué disposición eran; anota «Motivo: s/d» |
| Lucía Etchart | El inventario de 1953 registra en el Laboratorio 2 una estufa a querosén sin mecha y una piedra «tibia al tacto» (asiento 88) | cap-01 | lo lee en voz alta y se ríe; el inventario no da la temperatura |
| Lucía Etchart | Entre los portamuestras de 1952 hay un sobre con once hojas manuscritas en letra alemana antigua, con columnas de cifras | cap-01 | no sabe leer la letra; fotografía frente y dorso; lo cataloga «Manuscrito, alemán, sin traducir» |
| Lucía Etchart | H-41 da fondo normal (0,09 µSv/h) en las seis caras, y el frotis dio limpio | cap-01 | lo mide ella con el contador calibrado; el frotis lo contó Protección Radiológica |
| Lucía Etchart | H-41 se va sin abrir, por una orden de retiro de Protección Radiológica firmada por la gerencia («Material de la Armada. No es catálogo. Disposición final»; «Destino: Depósito transitorio»), con la firma de Kreimer como custodia y la suya | cap-01 | el técnico trae el formulario; Kreimer protesta y firma; el formulario no tiene dónde poner sus mediciones |
| Lucía Etchart | El litio de la superficie de S-114 (7/6 de 49) era contaminación de un reactivo y se va al limpiar | cap-01 | lo mide, limpia, mide el blanco antes y después |
| Lucía Etchart | Debajo, la inclusión de S-114 tiene capas alternadas de iridio 191 y 193, de unos 24 nm de período, con un cociente de espesores de 0,731; la Tierra da 0,593 y algo así no se podía fabricar antes de fines de los sesenta | cap-01 | tres corridas idénticas: dos el martes 14 en dos puntos, la tercera el miércoles 15 a las 22.41 con otro haz y la muestra girada |
| Lucía Etchart | Sus sesiones en el TOF-SIMS quedan en el registro del equipo con su usuario y la hora | cap-01 | lo piensa al conseguir la sala del miércoles |
| Lucía Etchart | Su padre midió S-114 en noviembre de 1997 y escribió en el sobre «11/97. Ir: 0,62? no cierra. R. E.» | cap-01 | reconoce la letra en el sobre de la posición 14 de la carpeta de 1997-3, el miércoles 15 de noche |
| Kreimer | La gerencia mandó retirar H-41 sin abrir, como material de la Armada, y él firmó la custodia como asesor responsable del lote | cap-01 | en página lo lee en el folio que trae el técnico y protesta; lo que sabía antes, fuera de página |
| el técnico (de Protección Radiológica) | Lucía pidió abrir H-41 con testigo y midió fondo en las seis caras antes del retiro | cap-01 | se lo dice ella en el pabellón; él empuja el carrito |
| el gendarme | Lucía cruzó al pabellón viejo el miércoles 15 de noche, después de la tercera corrida | cap-01 | sale de la garita con la linterna; la acompaña hasta la mitad del patio |
