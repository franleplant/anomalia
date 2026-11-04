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
