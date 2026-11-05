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
| Lucía Etchart | Hay en el lote una caja de plomo, H-41, con el lacre «S.I.N. C.C. A. Zubiría. NO ABRIR. MATERIAL ACTIVO», que da fondo normal en las seis caras y frotis limpio | cap-01 | la fotografió y la midió con un contador calibrado; no sabe qué es S.I.N. ni quién es Zubiría («un capitán de corbeta») |
| Lucía Etchart | H-41 salió del pabellón sin abrir por una orden de retiro con el sello de la gerencia («material de la Armada; no es catálogo; disposición final»), con Kreimer como custodia; ella firmó al lado y sus mediciones no constan | cap-01 | estuvo; buscó la casilla de las mediciones y no la hay; no sabe quién firmó por la gerencia |
| Lucía Etchart | El directorio quiere el lote catalogado y en disposición final antes del 29 de mayo, y la gerencia lo quiere cerrado antes del jurado del concurso; uno de Buenos Aires en el jurado se acuerda de su doctorado | cap-01 | se lo dice Kreimer («Cerrás esto limpio y el concurso es tuyo.») |
| Lucía Etchart | Las tres cajas con el estarcido «DISPOSICIÓN FINAL» son de 1997, de una disposición que nunca se hizo, y las tiene que catalogar | cap-01 | Kreimer, desde la puerta: «ya que estás»; no pregunta de qué disposición eran |
| Lucía Etchart | El inventario de 1953 registra en el asiento 88 «H-9», una piedra «tibia al tacto», y en el 89 papeles entre los portamuestras con una planilla anexa que no está | cap-01 | lo lee; toma la tibieza por un error de estufa y no une H-9 con nada |
| Lucía Etchart | Entre los portamuestras hay un manuscrito alemán de once hojas que ella no puede leer | cap-01 | lo fotografía hoja por hoja; el traductor no detecta texto |
| Lucía Etchart | El litio de la superficie de S-114 era contaminación de reactivo y se fue al limpiar | cap-01 | blanco antes y después |
| Lucía Etchart | S-114 (bandeja 2, caja 1997-3) tiene un grano de iridio en capas alternadas de 191 y 193; el cociente da 0,731 contra 0,593 de cualquier iridio terrestre, y fabricarlo exige técnicas de fines de los sesenta | cap-01 | tres corridas en tres puntos, la tercera con oxígeno, el 15/4 a las 22.41; la cuenta a mano |
| Lucía Etchart | Su padre midió esa misma piedra en noviembre de 1997 y escribió en el sobre «11/97. Ir: 0,62? no cierra. R. E.» | cap-01 | reconoce la letra de las listas de la heladera de Melipal; el rótulo a máquina «H-9» lo toma por un número de inventario |
| Osvaldo Kreimer | Lucía va a medir cada bandeja de rocas en el TOF-SIMS y mide todo dos veces | cap-01 | ella se lo dice en el pabellón |
| Osvaldo Kreimer | Lucía midió H-41 por fuera antes del retiro: fondo normal en las seis caras y frotis | cap-01 | ella lo dice delante del técnico; él: «Lo anotaste. Vos anotás todo.» |
| Osvaldo Kreimer | La orden de retiro de H-41 lo pone a él como responsable del lote, en la custodia | cap-01 | el técnico se lo señala; firma «Asesor del directorio para el lote Huemul» |
| el estudiante del Balseiro | Lucía midió S-114 tres veces y salió igual; el perfil tiene una estructura que se repite («escalones», «una señal de reloj») | cap-01 | el miércoles a la noche se para detrás de ella a mirar el perfil de la mañana en la pantalla de al lado; Lucía le dice «Igual» y «A la de anoche. Y a la de esta mañana.»; la página no dice que lea el 0,731 |
