# cap-06 v15 — continuidad (modo revisión)

Leído: `borradores/parte-1/cap-06-v15.md`, la ficha `escaleta/parte-1/cap-06.md`, `.trabajo/contexto-previo-cap-06.md` (la foto después de cap-05 y quién sabe qué antes de cap-06), `biblia/cronologia.md` (filas de cap-06), `biblia/glosario.md` (filas de cap-06), `ledger.md` (filas y anclas de cap-06), `biblia/sistema.md` (R15, R16, §6, §8 y §9), `biblia/hoja-de-estilo.md` (tabla de textos que se repiten) y `dossiers/cap-06.md`. No abrí `escaleta/estado-hilos.md` ni `quien-sabe-que.md`.

Todas las citas entre « » de este informe son del texto de v15. Lo que viene de otros archivos va resumido, sin comillas.

Contexto: hice un diff. v15 es v14 con una sola sustitución en la línea 61: la B-1 de `cap-06-v13-continuidad.md`, que es la N-1 de `decisiones.md`. v14 ya tenía la corrección mecánica del leísmo de la línea 107 («y lo paró y le soltó el péndulo»). El texto cerrado (`capitulos/cap-06.md`, igual a v12 y v13) todavía no tiene ninguno de esos dos cambios: dice «al pie» en la línea 61 y el leísmo en la 107 (ver N-4). Las otras dos sustituciones de la decisión N-1/N-5/N-9 ya estaban: «chisporroteaba al prender» y «—Cortó el hilo con los dientes—». El brief no dice que la versión esté ensamblada por el juez, así que el punto 6 (costuras) no aplica.

## Punto 3: reglas del objeto (lista de lo revisado)

Hay un solo uso, sin contacto: R15 mostrada sin entender (la fila "Tomás mirando el Brazo" de `sistema.md` §6; §8 la pone por primera vez en cap-06).

1. **La espera no cobra; cobra la ladera.** Mientras Tomás mira el camino y el agua y repasa las visitas, no pierde nada. El salto empieza cuando la mirada se va a la ladera: «La vista se le fue del camino al agua y del agua a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado, y ahí paró, en lo que el visitante venía a preguntarle todos los años sin preguntárselo.» Eso cumple las condiciones de R15 (la atención puesta en lo que hay adentro, a unos dos kilómetros) y las de la ficha.
2. **El costo se ve sin la palabra "ausencia".** De «marcaba las seis y cinco» pasa a «El reloj de la cocina marcaba las seis y dieciséis.». Se ve en la luz («El sol ya no estaba en la mesa.») y en el cuerpo («y no se acordaba de haber estado parado tanto»). Los minutos llegan en blanco, sin imágenes, como pide R15 a esa distancia.
3. **Sin contacto no hay efecto físico (§9).** Los relojes no hacen nada. Los atrasa él, «hasta las seis y seis, que era la hora que él tenía en el cuerpo», y a la noche la radio los desmiente: «El de la cocina marcaba las nueve menos doce. El despertador, las nueve menos cuatro.», y el de pared, «nueve menos once». Las cifras coinciden con la cronología (fila del 3/5 a las 21:00) y con la A-5 de `decisiones.md`.
4. **PF-07 sigue en pie.** «Así empezaba, pensó, a su edad. Uno se iba de a ratos». La posdata no une los relojes con la ladera: «Al principio pensé que eran los relojes.»
5. **Nada se revela antes de tiempo.** No se nombran la boca, la cueva, el casco ni la galería, ni se dice que el objeto está vivo o que graba. R16 queda de fondo: es la mirada que se queda.
6. **Escena 1:** ningún uso. **Escena 3:** Tomás mira el agua «al pie de la ladera», atento al motor y no a lo que hay adentro, y el texto no muestra costo (ver N-3). Ninguna regla resuelve nada.

## Problemas

### A-1. El ancla de P-060 y las notas de P-025 y P-060 siguen con el texto viejo (AJUSTA, para el cierre)
- **Cita en v15:** «La vista se le fue del camino al agua y del agua a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado, y ahí paró»
- **Qué contradice:** en `ledger.md`, la primera ancla de P-060 todavía copia la redacción de v12, con "al pie" en lugar de "arriba, entre los árboles". Esa frase ya no está en v15, y `libro.py siembras` la va a dar por perdida. El cambio está bien hecho: cumple la N-1 de `decisiones.md` y ahora coincide con cap-00, donde la boca está arriba, entre los árboles (el ancla de P-025 en cap-00). Comprobé letra por letra las otras anclas de cap-06 y todas están en v15: P-017 (tres), P-019 (cinco), P-020 (las dos de cap-06), P-047 (las cuatro de cap-06), P-060 (la segunda y la tercera), P-076 (tres) y P-120 (tres).
- **Sugerencia (cierre, a cargo de continuidad):**
  - Cambiar la primera ancla de P-060 por «La vista se le fue del camino al agua y del agua a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado, y ahí paró».
  - Sacar de la descripción de P-060 la frase que dice que la primera ancla conserva "al pie".
  - Sacar de P-025 la deriva N-1 que figura como pendiente y dejar que la tierra se cerró arriba, entre los árboles.
  - Borrar la nota final del ledger sobre P-025 / P-060.
  - Cerrar la B-1 en `informes/pendientes.md`.
  - Corregir la nota de N-1 sin aplicar en la foto de cap-06.
  - En P-002 y P-120, "al pie de la ladera" se refiere a la lancha de la escena 3 («del agua al pie de la ladera») y sigue siendo correcto.

### N-1. La franja amarillenta sobre la ladera (NOTA, no cuenta; viene de v13)
- **Cita:** «En la ladera de enfrente la parte de arriba también estaba oscura, y en el cielo, encima, quedaba una franja amarillenta que se iba poniendo verde.»
- La ladera recibe el último sol («tenía todavía luz en la parte de arriba, en las copas»), así que mira al oeste y queda al este de la casa, del lado contrario a la puesta (acimut de unos 294° según el dossier). `lugares.md` §5 la pone enfrente de la ventana. A la hora del crepúsculo, el cielo de ese lado suele ser gris azulado o rosado; el amarillo verdoso es del lado de la puesta. No es un error demostrable, pero si el escritor vuelve a esta escena, conviene cambiar el color o sacar el «encima».

### N-2. Diez minutos en la página, once en la biblia (NOTA, no cuenta)
- **Cita:** «le corrió el minutero para atrás, hasta las seis y seis, que era la hora que él tenía en el cuerpo»
- Entre «las seis y cinco» y «las seis y dieciséis» pasan once minutos de reloj, pero la hora que Tomás tiene en el cuerpo es la de las seis y seis: vivió uno y le faltan diez. La ficha (beat 5), la cronología (fila de 18:05 a 18:16) y P-060 hablan de once minutos en blanco. La página no da ninguna cifra y el lector no lo nota. Cuando el cierre escriba la cronología y el resumen, conviene decirlo así: once minutos de reloj, diez que no vivió. Ninguna ficha posterior cita los números de esa tarde (A-5 de `decisiones.md`).

### N-3. La escena 3 no muestra costo (NOTA, no cuenta)
- **Cita:** «y en el medio, ahora sin cortarse, el motor.»
- La ficha cierra la escena con un costo de mirar. El texto no muestra ninguna pérdida: Tomás mira la lancha, no lo que hay adentro de la ladera, y el capítulo termina en la imagen. Eso respeta R15 y el cierre en imagen. Las fichas que siguen (cap-14, cap-19) no pueden dar por hecho que esa noche, después de las nueve, perdió minutos.

### N-4. El cierre tiene que tomar v15 entera (NOTA, para el cierre)
- **Cita:** «y lo paró y le soltó el péndulo con un dedo para que tomara el golpe»
- `capitulos/cap-06.md` es v12 y conserva el leísmo que corrigió v14, además del texto viejo de la línea 61. Si el cierre aplica solo la sustitución de la línea 61, el leísmo vuelve. Hay que copiar el archivo entero.

### N-5. La tabla de textos que se repiten no tiene las entradas de cap-06 (NOTA, para el corrector)
- La A-4 de `decisiones.md` le pidió al corrector que agregara a la tabla de `biblia/hoja-de-estilo.md` la carta (en bloque citado, un párrafo por línea), «¿Se acuerda de algo, don Tomás?», «De nada, señor» y «¿Viene la visita hoy, don Tomás?». La tabla todavía no las tiene. En v15 las cuatro coinciden con las anclas del ledger, y la posdata coincide letra por letra con la ficha y con P-076.

## Comprobado sin problemas

- **Datos y glosario.** Coinciden con el glosario la Chola, El Cruce, Inalco, el caballero (que dice «*Okay*», en cursiva), «don Tomás», la panadera, el vecino (el estribo flojo), el visitante y «Los visitantes», y la loza buena de la guarda de espigas («de la que quedaban siete tazas y cuatro platos»). También coinciden el guardaganado, la huella (que no es el camino de la costa), los coihues, el colectivo de Chile («rumbo a la aduana»), «El ueste», el muelle de tablas, el bajo de los juncos, el reloj de Anselmo («con la tapa de níquel pelada en el borde y un tiento de cuero trenzado en lugar de cadena») y «P. D.». El narrador no da la edad de Tomás; «Setenta y tres años» está en el diálogo. La vista desde la ventana de la cocina (el camino de la costa a la izquierda, el agua y la ladera enfrente, la huella abajo) es la de `lugares.md` §5.
- **Fechas y edades.** Tomás nació el 9/5/1936, así que «En noviembre de 1952 yo tenía dieciséis años» es correcto, y en la primera visita (mayo de 1953, antes de su cumpleaños) también tenía dieciséis: «desde los dieciséis años». De 1953 a 2025 hay setenta y tres visitas, con dos cambios de visitante. La maestra es de 1943 y la lapicera, de «hacía cuarenta años», como en la cronología. Pedro tenía unos treinta y cuatro años en 1996: «muchacho» es la mirada de Tomás (A-1 de `decisiones.md`, P-017). La página no dice que haya sido la única vez que el visitante vino acompañado.
- **La tele.** Repite lo de cap-05: la credencial con el pelo largo, «LA FÍSICA DE LOS MARCIANOS», «material no terrestre» y «lote de Huemul». Es el noticiero del fin de semana, tres días después de la filtración del jueves 30. Huemul vuelve como una palabra con olor y una ventana, sin el recuerdo entero, como piden los Recordatorios de la ficha.
- **Sol, luna y clima** (dossier). A las seis y cinco el último sol entra de costado, y a las seis y dieciséis ya no llega a la mesa (la puesta es a las 18:52 con horizonte plano y antes por los cerros). A las nueve el cielo está cubierto y bajo, sin viento, y la luna (al 95 %, hacia el este-sudeste) es «un resplandor sucio» detrás de las nubes: es la opción a del dossier, y coincide con lo que la foto de cap-05 pide para la luna. El motor se oye porque la radio está apagada y la estufa está en brasas. La hora la da el locutor, no los pitidos de la señal horaria.
- **Información y punto de vista.** Tomás no sabe cómo se llaman Hollis ni Lucía: la carta va a la «Señora física». Que ella busca algo lo deduce del zócalo. No nombra a la Custodia ni a Prefectura; la regla de la noche es un pensamiento suyo («nadie que tuviera que pedir permiso»), como pide el dossier. El oído bueno es el derecho, como en cap-00 (allí deja de oír del lado izquierdo). Nadie lee el estado interior de otro, no hay anticipaciones y nadie actúa sobre algo que no sabe. Contesta una pregunta con otra cuando tiene miedo («¿Y por qué no iba a venir?») y miente con la gata en la falda («A mí me da lo mismo, ¿sabe?»), como en `personajes.md`.
- **Promesas.** La ficha siembra P-017, P-019, P-047, P-060 y P-076, y todas están en el texto. También están los progresos: P-002 (la doble cabina gris de culata, «con la trompa hacia la calle»; la lancha), P-020 («Busco casas históricas. Inalco.», «¿La de Hitler?»), P-024 y P-025 (la ladera, sin decir qué hay ni dónde), P-115 y P-120. La carta va sin "Venga sola", doblada en tres, con la fecha en cifras, en bloque citado y debajo del reloj de Anselmo (A-4 y A-7). No hay pagos.
- **Trama.** El visitante no viene ni avisa (HS-17, sin decirse). Hollis pregunta por Inalco el 3/5 y estaciona de culata (`facciones.md` §6.2). La lancha sin luces sondea la costa («Se cortó. Al rato volvió, un poco más a la izquierda.») y la página no dice de quién es. Wade entra, como pedía la foto de cap-05. R-08, R-09 y R-10 tienen su beat. No hay deriva respecto del plan.
- **Motivos de la foto de cap-05.** Los relojes son objetos, no horas anotadas. El único papel tapado es la carta bajo el reloj de Anselmo, y eso lo pide la ficha (P-076). En la narración las horas van en letras.

BLOQUEANTES: 0
AJUSTA: 1
