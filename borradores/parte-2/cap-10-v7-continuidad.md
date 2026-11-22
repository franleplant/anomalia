# cap-10 v7: continuidad (modo revisión)

Sobre `borradores/parte-2/cap-10-v7.md`. Según `cap-10-v7-cambios.md`, v7 es v6 sin cambios; lo comprobé con `diff`: v7 es idéntico, letra por letra, a v5, a v6 y a `capitulos/cap-10.md`. Lo comparé con la ficha `escaleta/parte-2/cap-10.md`, en su versión actual: el commit 541ac24 del 2026-11-13 le cambió los beats 4 y 6 (`informes/respuesta-estructura-parte-2.md`, MEDIA-1 y BAJA-3) **después** de que se escribiera y revisara v5. También con `.trabajo/contexto-previo-cap-10.md` (la foto después de cap-09 y lo que cada uno sabe antes de cap-10), `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md`, `biblia/sistema.md`, `dossiers/cap-10.md` y las decisiones de cap-10 de `decisiones.md` (2026-11-13). No es una versión ensamblada, así que no hay costuras que revisar (punto 6).

## 3. Reglas del objeto: lo revisado

1. **Escena 1: sin uso.** La astilla va en el bolsillo de adentro, «envuelta en el pañuelo, tibia contra las costillas». Nadie la toca para pedir algo. La orden no la alcanza: el comisario mira «la copia de la orden, que hablaba del laboratorio y no de ella». Está bien.
2. **Escena 2: sin uso.** R8 aparece solo como hipótesis escrita: «en Constituyentes, la mitad». Las servilletas coinciden con el dossier y con `sistema.md` §4: «Esta es la de 32.000 nanoteslas», «Veinte kilómetros por año», «Dieciocho es el promedio desde 1945», los dos lóbulos («La de allá se ahonda más rápido que la nuestra.»), Bariloche «veinticinco mil», Mar del Plata «veintitrés mil», «Dos mil y pico más adentro». La regla se siembra, no se aprende (`sistema.md` §8, fila R8). Está bien.
3. **Escena 3: un uso, el único del capítulo.** Es en Bariloche, dentro de la Anomalía. Lucía es el foco. Pide «que esa mano dejara de tirar», y «La mano dejó de tirar. Siguió cerrada en la muñeca.»: es R5, la quietud, y nunca «que la suelte». Al soltar, «los dedos se le abrieron adentro del bolsillo», de modo que no queda ninguna mano sobre el material (R17). Ibarra tiene piel contra piel en el momento de soltar («Se sacó el guante derecho con los dientes y lo dejó caer.»), así que entra (R9). El costo se muestra y se mide: las siete y cuarenta y cuatro y las ocho y ocho en el reloj de la entrada, «Veinticuatro minutos. Él también, veinticuatro.», como manda la cadena de menos de siete (R10; `sistema.md` §6, fila «Ibarra agarra la muñeca»). Lo que ven es la muchacha rapada (RV-06), que Lucía ya vio en cap-07 y cap-08: nada nuevo de la historia secreta. Nada dice que el objeto grabe ni que esté vivo; «Mira de frente a los que la miran» es una pista, no una revelación. **Primera Ley:** R9 es nueva, pero no saca a Lucía del apuro, es costo y complicación. Lo que la salva es la quietud, que el lector ya vio en cap-07 y cap-09. Está bien.
4. **Escena 4: sin uso.** La astilla no sale. Se dice la cifra («Veinticuatro») y se discute la hipótesis («Si mi papá midió bien, allá cuesta menos.»). Está bien.

## Problemas

### Datos (punto 1)

**D-1 (no bloqueante, viene de v5 y sigue igual). La isolínea «se comía media Patagonia».**
- Cita: «Encima trazó una línea cerrada que se comía media Patagonia.»
- Contradice: `dossiers/cap-10.md` (tabla de la costa) y `sistema.md` §4. Toda la costa dibujada, de Ushuaia a Buenos Aires, queda dentro de los 32.000 (Ushuaia 31.150). Un geofísico no dejaría afuera la otra mitad.
- Un lector común no lo nota. Sugerencia: «que se comía la Patagonia entera».

Lo demás cierra: el técnico de Protección Radiológica «que en abril había mirado los pozos por el ocular» (cap-05, 30/4), la sesión de las tres y doce del 22 de abril con el usuario de ella (cap-03), la del 3 de mayo (cap-07), la faja «Cero cero treinta y uno, cortada», «trescientas tres (303) cajas», los cuadernos «del 2009 al año pasado», mientras el de este año está en la cabaña (`decisiones.md` 2026-11-13, A-5), «M. Freire, *La Sonda*» copiado exacto del glosario, y las fechas y horas de 13/5 a 16/5 contra la cronología.

### Información y punto de vista (punto 2)

Sin problemas. Todo se percibe desde Lucía, y lo de los demás llega por lo que se ve («Él tenía la boca abierta.», «El hombre miró el reloj y después la mano desnuda.», «Gastón esperó.»). Lucía reconoce a Ibarra como «el de la cabina del camión», que vio en cap-07. «Él vio la misma» lo deduce de «¿Quién es la femenina?». No usa el apellido de Ibarra ni el nombre de Ismael («hombre de la túnica, el del video de Facundo»). Pedro sigue sin saber el apellido Kreimer. «Usted tiene una causa.» se apoya en la denuncia que Pedro oyó en cap-09, y Lucía le agrega el domicilio en la misma réplica, así que no choca con `decisiones.md` 2026-11-13 (cap-11, A-1: el juez y el concurso, en la ruta). No hay anticipaciones.

### Promesas (punto 4)

`libro.py siembras` da 0 perdidas. Comparé con v7 cada ancla de cap-10 que tiene el ledger: P-027, P-028 («Volvieron a la vez.», «Él vio la misma.»), P-035, P-053, P-079 («Tenía la costura abierta en un dedo.», «con el guante en la bolsa del pan»), P-101 («Era de un particular. Se la devolví.», «sin aportar datos de su identidad»), P-107 («¿La tiene encima?»), P-171 («en Constituyentes, la mitad», «y dejó su letra al lado de la de él»), P-508 («para que me acostumbre») y P-015 (progreso). Siguen todas en el texto. Los pagos de la ficha están en página: P-143, P-135, P-139 (depósito judicial), P-146 (la carpeta gris sale con ella) y P-004 («De la H-40 se pasaba a la H-42.»). PF-02, el silencio ante Gastón, también. No hay pagos sin siembra.

### Trama y deriva (punto 5)

Coincide con `facciones.md` 13-16/5 y con la cronología (filas del 12/5 al 16/5, ya escritas sobre este mismo texto). No hay nada que ROMPA.

**AJUSTA**

- **A-1. Beat 4 de la ficha actual: la valija del contador no sale del Centro (BAJA-3).** La ficha pide *sale del Centro con la carpeta y la valija del contador del grupo, que nadie le reclama*. El texto dice solo: «sacó la carpeta gris de la caja 1997-3. Salió del Centro con ella debajo del brazo.» Cap-12 la abre igual (en cap-12: *la valija del contador del grupo, que nadie en el Centro le había reclamado*). El glosario y la cronología (fila del 22/5) ya dicen *la página no dice cómo llegó* (`decisiones.md` 2026-11-13, A-3). El lector no tropieza, pero la ficha quedó por delante del texto. Hay dos caminos. (a) El escritor suma la media cláusula: *Salió del Centro con ella debajo del brazo y la valija del contador del grupo en la otra mano; nadie se la reclamó.* Así cap-12 tiene su siembra, y la fila del glosario y la de la cronología pasan a citar cap-10. (b) El arquitecto devuelve el beat 4 a lo que hay en página. No hay promesa del ledger en juego.
- **A-2. Beat 6 de la ficha actual: la nota aparece por azar, no por un acto (MEDIA-1).** La ficha pide que Lucía busque, con la carpeta gris abierta y *11/97. Ir: 0,62? no cierra. R. E.* (cap-01) delante, que levante el forro a propósito, y que salga la oración «Lucía le daba cuerda a ese cronómetro desde 2004 y nunca había levantado el forro.». v7 conserva la versión anterior: «sacó el cronómetro de su padre del estuche para darle cuerda. El forro de pana se había despegado en una esquina, y debajo crujió algo.», y conserva también la oración que la ficha manda quitar. Para continuidad no rompe nada: las anclas de P-171 sobreviven a los dos textos, y la fila de la cronología del 14/5 dice *al darle cuerda al cronómetro*, así que habría que corregirla si el texto cambia. Es una edición creativa, así que si se hace pasa por el juez. Si no se hace, la ficha y `respuesta-estructura-parte-2.md` dan por corregido algo que no está en página.
- **A-3. La carpeta gris y el bolso del sábado.** La ficha de cap-11 (Recordatorios) pone en el bolso de Lucía *el guante de Ibarra en la bolsa del pan, la planilla, el cuaderno y la carpeta gris*. En página, el bolso lleva «la planilla, los dos papeles y la bolsa del pan». La carpeta gris salió del Centro el miércoles hacia Melipal, y el viernes Lucía va del súper a Los Coihues sin pasar por su casa. Para que la carpeta esté en el bolso tendría que haber andado en el auto de Lucía, y la página no lo dice. No es una contradicción, porque cap-11 «no lo repasa», pero si alguna ficha posterior abre la carpeta gris fuera de Bariloche tiene que darla por llevada fuera de página. Lo mismo vale para la valija (A-1).

**NOTA**

- **N-1. La frase que no sale (beat 10).** Sigue como en v5: la frase sale entera («Cuando yo solté, él también. La chica nos miró a los dos. Él vio la misma.») y Pedro pregunta («¿Quién es él?», «¿Está sola?»), cuando la ficha pide que Pedro no pregunte nada. No contradice datos ni el ledger. Lo decide el editor.
- **N-2. El guante, del asiento a la bolsa del pan,** y **N-3, el baúl abierto con dos bolsas sin cargar,** siguen como en v5. Se leen sin tropiezo.
- **N-4. «Allá».** «Lo mido yo. Allá.» viene después de hablar de Constituyentes. Es «En Mar del Plata está mi padre» lo que fija el destino. Se entiende, porque Mar del Plata está *más adentro* según la servilleta, y la ficha de cap-12 cuenta con Mar del Plata.
- **N-5. Para el cierre (glosario).** La fila «Hermanus» da como primera aparición cap-22, pero en página aparece por primera vez acá: «Lo de Hermanus me lo sigue mandando mi amigo de allá».
- **N-6. Relojes y manos.** El reloj de la entrada aparece cuatro veces y el cronómetro una. Las manos se concentran en la muñeca, como pedía la foto de cap-09. No sobran.

BLOQUEANTES: 0
AJUSTA: 3
