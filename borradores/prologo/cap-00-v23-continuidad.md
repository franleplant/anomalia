# Continuidad: cap-00 v23 (modo revisión)

Leídos: `borradores/prologo/cap-00-v23.md`, `borradores/prologo/cap-00-v23-cambios.md`, `escaleta/prologo/cap-00.md`, `.trabajo/contexto-previo-cap-00.md` (primer capítulo: sin foto previa ni saberes), `dossiers/cap-00.md`, `ledger.md` (todas las anclas, cotejadas por script contra la v23), `biblia/cronologia.md`, `biblia/glosario.md`, `biblia/sistema.md` y el informe anterior `cap-00-v17-continuidad.md`. Diff de la v23 contra la v22, contra el canónico `capitulos/cap-00.md` (idéntico a la v22) y contra la v17 (último informe de continuidad).

Convención: entre « » va solo texto copiado de `cap-00-v23.md`; lo que viene de otros archivos va entre comillas simples.

La v23 es una corrección sin juez sobre la v22. Toca dos oraciones: l. 35 («Tenía el mismo frío que los otros y pidió un papel antes que pan. El capitán no lo miró.») y l. 49 («Javier se acercó al papel.»). Los cambios v18 a v22 (l. 7, 13, 29, 65, 67, 83, 85, 123, 161, 187, 219) ya están en el canónico cerrado; los revisé contra la ficha y el dossier: ninguno toca datos, punto de vista ni el objeto.

## 1. Reglas del objeto: usos revisados

1. **Javier en la rompiente (R1, R5).** «dieron con algo liso, sin brillo, que guardaba el sol como las piedras del muelle al final de la tarde», «Apretó la palma contra aquello y no lo dejó seguir cayendo.», «Quedó inclinado sobre la tosca, en un ángulo en que nada se sostiene solo.», «el agua alrededor de la muñeca volvió a moverse.» Sin cambios. Cumple.
2. **El costo de Javier (R2, P-111), sin cifra.** «Lo segundo fue el silencio: el mar ya no se oía.» y la luz nueva sobre el médano. Cumple.
3. **El pañuelo (P-011).** «conoció su propio pañuelo, aunque no se acordaba de haberlo guardado», «lo que había adentro seguía tibio». La palabra astilla no aparece. Cumple.
4. **El doctor en el Laboratorio 2 (R1, R5, R6).** «Primero tabletearon las cajitas, todas a la vez, con las agujas en el tope; después sonó la bola contra la madera»; el doctor no queda ausente. Cumple.
5. **Tomás en la galería (R2, P-137).** Ningún contacto en página: «tropezó contra la punta del cajón.», corte `* * *`, «Marcaba las cinco y media.» Cumple.
6. **Brandt en el casco (R1).** «apoyó la mano en el casco», «parpadeaba muy de tanto en tanto». Cumple.
7. **Revelación prematura.** Nada dice que el objeto está vivo o graba, ni nombra la bitácora. Cumple.

## 2. Controles

- **Anclas del ledger.** De las 122 citas del ledger presentes en el canónico, 121 están letra por letra en la v23. Falta una (ver A-1).
- **Textos que se repiten.** «Mann», «Kiste», «su castellano de diccionario», «Muestras de mineral. Yacimiento Huemul (Mendoza)», «Explosivo», idénticos.
- **Datos.** Javier «dieciocho años cumplidos en marzo»; Tomás, catorce en 1951 y «un chico de dieciséis años» en 1952; Brandt «Veintiséis»; Montiel «de la clase 24». Sin cambios.
- **Punto de vista.** Sin nombres que el punto de vista no sabe; sin anticipaciones. La l. 35 nueva saca la generalización del narrador («quien pasó por una oficina…») y el «quizá» sobre lo que sentía el capitán, que eran lo más lejano a Javier del pasaje.
- **Respiro de la ficha.** Vogel pide 'un comprobante antes que un plato de comida': «pidió un papel antes que pan» lo conserva.
- **Ecos.** Ningún resumen, foto, ficha ni capítulo posterior cita las dos oraciones viejas (grep), salvo el ledger y la nota histórica de `escaleta/estado-hilos/cap-00.md` l. 157.

## 3. Problemas

### AJUSTA
- **A-1. Ancla de P-003 cambiada en el texto.** El ledger (P-003, columna ancla) tiene 'Javier inclinó la cabeza hacia el papel. El capitán no movió la rodilla.'; la v23 dice «Javier se acercó al papel. El capitán no movió la rodilla.» La siembra sigue entera (la hoja, «Firme acá. De testigo.», la firma torcida, «se la guardó en el bolsillo del capote, del otro lado del hule», y estas dos anclas siguen en el texto), así que un lector no nota nada, pero `libro.py siembras` la va a contar como perdida hasta que se cambie el ledger. **Sugerencia:** no revertir la corrección (es un CORREGIR del corrector, 6.2). En el cierre, continuidad cambia el ancla del ledger por «Javier se acercó al papel. El capitán no movió la rodilla.», igual que se hizo antes con esta misma ancla (`escaleta/estado-hilos/cap-00.md` l. 157). Si el script exige que el texto la restaure antes del cierre, la otra salida es usar solo «El capitán no movió la rodilla.» como ancla.

### Notas (no bloquean)
- **N-1.** «Tenía el mismo frío que los otros» le da a Javier lo que siente otro. Se puede leer como algo que se ve (la cara gris del párrafo anterior); no hace falta tocarlo.
- **N-2.** La ficha (beat 9) sigue pidiendo que Brandt pida el cigarrillo 'con dos dedos en los labios' en la travesía de 1952; la página no lo hace desde la v15 (ya registrado como A-13 en `escaleta/estado-hilos/cap-00.md`).

BLOQUEANTES: 0
AJUSTA: 1
