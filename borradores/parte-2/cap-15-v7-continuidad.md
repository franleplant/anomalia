# cap-15 v7: continuidad (modo revisión)

Leí completo `borradores/parte-2/cap-15-v7.md` y `cap-15-v7-cambios.md` (corrección sin juez de la B-1 de `cap-15-v5-continuidad.md`). Leí también la ficha `escaleta/parte-2/cap-15.md`, el dossier `dossiers/cap-15.md` y `.trabajo/contexto-previo-cap-15.md`, que trae la foto después de cap-14 (v16) y lo que cada uno sabe antes de cap-15. Consulté las filas de 30/4 y de 1/6 a 21/6 de `biblia/cronologia.md`, el glosario, las filas del ledger de las promesas sembradas en cap-15 y `biblia/sistema.md`. Hice un diff de v5, v6 y v7: entre v5 y v7 cambian solo dos oraciones, las dos del cambio. El contexto previo y `capitulos/cap-14.md` son anteriores a `cap-15-v5-continuidad.md`. Los cambios de la biblia que no están commiteados (facciones, personajes, revelaciones, sistema) no tocan nada de este capítulo. El brief no dice que la versión sea ensamblada, así que el punto 6 no aplica.

## 3. Reglas del objeto: lo que revisé

- **Usos del objeto: ninguno.** La astilla aparece una sola vez: «Se llevó la mano al bolsillo del pantalón, donde tenía la astilla en el pañuelo, y la dejó ahí.» No hay contacto con la piel (pañuelo y ropa no cuentan, `sistema.md`), ni piso de lectura, ni tiempo perdido que mostrar.
- **El uso de Julián es ajeno y de oídas:** «Pedí permiso a los Hermanos, toqué la piedra y me fui, y cuando volví habían pasado horas, horas, y para mí fue nada.» El costo se ve en «la boca tan seca», «las manos heladas» y las horas. Capilla está dentro de la Anomalía. No da cifra, que es justo lo que la pregunta final necesita.
- **Nada se revela antes de tiempo.** «Como que alguien me estaba leyendo.» es la sensación de un creyente, igual que el ‹Me estaban leyendo.› de cap-08. No dice que el objeto esté vivo ni que grabe, y la bitácora no aparece.
- **La deducción** «Si la de Ismael era otro pedazo de lo mismo, la isla no era la única piedra.» va en condicional y queda en la cabeza de Lucía. Coincide con la ficha (‹R10 y R13 de lejos›) y no resuelve nada con una regla que el lector no vio.

## 1, 2 y 4. Datos, punto de vista y promesas

- **Anclas del ledger.** Cotejé con las funciones de `libro.py` las anclas de todas las filas con cap-15 en la columna de siembra, poniendo la v7 en lugar del texto de cap-15. **No se pierde ninguna.** Vuelven las dos de P-177 que faltaban en v5: «ninguna tenía lancha a Huemul en junio» y «Dejó la carta en la otra punta de la mesa larga, lejos de la planilla.». Siguen en su lugar las de P-015 («y los de la Marina, que este año andan más que otros inviernos»), P-055, P-069 (las tres), P-099 (las dos de cap-15), P-107 y P-176. **B-1 de v5 resuelta.**
- **Fechas, la filtración, la figura, la carta y el sobre, Kreimer, Ismael y Julián, el auto, el clima, el punto de vista.** No cambian respecto de v5, y lo que coincidía en `cap-15-v5-continuidad.md` sigue coincidiendo:
  - el sobre, letra por letra con A-5 de la foto de cap-14: «A la física del Centro Atómico, la de la televisión. Bariloche» y «TOMÁS YÁÑEZ. PUESTO DE LA ESTANCIA DÖRR. BRAZO ÚLTIMA ESPERANZA. VILLA LA ANGOSTURA»;
  - «tres corridas; 15/4, 22.41», idéntico a la hoja de estilo;
  - «Desde el allanamiento no se habían visto.»;
  - «dos días antes del garaje» (del jueves 21 al sábado 23);
  - «el domingo 21 a las cinco y veinticuatro».
- **Las dos oraciones corregidas** no traen problemas nuevos. «Cortó. Dejó la carta…» es la misma acción partida en dos. «de las agencias de la costanera ninguna tenía lancha a Huemul en junio» no da número de agencias y no hace llamar a Lucía (ver A-8). Nombrar Huemul en lugar de *la isla* refuerza PF-08 y no contradice nada.
- **Promesas.** Siembra P-055, P-069, P-099 y P-509 («la citaban a prestar declaración indagatoria el martes 4 de agosto»). Paga P-508 y, para Gastón, P-016, y deja eco de P-096. Hace avanzar P-076, P-089, P-119, P-172, P-177, P-176 y P-075. No hay pagos sin siembra.

## Problemas

### BLOQUEANTE

Ninguno.

### AJUSTA

Siguen sin cambios las de `cap-15-v5-continuidad.md`: la v7 no toca ninguno de estos pasajes. Van resumidas para el cierre.

- **A-1. Raúl y el mirador.** «porque era el único de nosotros que tenía auto, uno que en invierno había que empujar hasta la bajada». Ninguna ficha puede darle a Raúl otro auto ni poner a Kreimer manejando en esos años.
- **A-2. Pedro tiene el remitente y una deducción, y la llamada sale del inalámbrico.**
  - Lucía manda «una foto a la carta y otra al sobre, con el remitente para arriba», y Pedro deduce «A esto lo trajo alguien». Cap-16, cap-20 y cap-21 parten de ahí.
  - Lucía lo hace a sabiendas: «Sabía adónde iban: al teléfono desde el que había llamado a su madre aquel jueves, dos días antes del garaje. Las mandó por eso.». Hay que registrar en `quien-sabe-que.md` que Lucía cree leído el teléfono de Pedro.
- **A-3. Las fotos del manuscrito salen del correo.** «en abril se las había mandado a sí misma y nunca las había abierto en el correo. La letra seguía sin dejarse leer.»
  - `escaleta/parte-5/cap-31.md` (beat 7) todavía dice ‹subió a la compartida el mismo día›. Pedido al arquitecto.
  - En el cierre hay que fijar si Wade tiene copia. Eso solo vale si la cuenta quedó abierta en el teléfono que se llevó Hollis, y la página lo insinúa nada más con «vos tendrías que pensar quién lee la tuya».
- **A-4. El apócrifo de Kreimer es Lagerström:** «Erik Lagerström, inspector de minas en Falun, le escribió a su hijo en 1688». El glosario vigente no lo tiene. En el cierre entra como INVENCIÓN NUESTRA.
- **A-5. Filas de la cronología que no son la página.**
  - jue 30/4: ‹cap-15 le da usuario de invitado el 3/6›, contra «Y después cinco semanas sin usuario».
  - vie 5/6: ‹Huemul tachado›, contra «¿Huemul?» escrito y la cláusula de las agencias.
  - jue 4/6: falta la hora («hoy a las cuatro»).
  - jue 4/6 y vie 5/6: faltan la cédula (P-509) y la reacción de Gastón (la tabla del pan contra la estufa, la figura doblada en cuatro).
  - jue 4/6, noche: ‹Facundo oye desde la puerta›. Ver A-9.
- **A-6. La fecha del video del Umbral.** Llega adjunto al correo de Nadia, que es «del miércoles»: se publicó el miércoles 3/6 o antes. Cap-17 no puede fecharlo después.
- **A-7. La ficha de cap-15 contra la página** (manda la página).
  - Beat 7, ‹Gastón no levanta la voz›. En página: «¡yo te tiré la manta, Lucía, y vos sabías!» y «Barrió la tabla del pan con el brazo.».
  - Beat 2, la frase que se queda a la mitad: el parlamento cierra con punto.
  - Beat 9, ‹el teléfono del ahumadero, tres agencias›: no hay llamadas.
  - Beats 11 y 12: el video llega por el correo de Nadia, como pide el apartado *Para la alfa*.
- **A-8. `escaleta/parte-3/cap-22.md`** (línea de PF-08) sigue citando ‹las tres agencias sin lancha a Huemul›. La página no da número: «de las agencias de la costanera ninguna tenía lancha a Huemul en junio». Pedido al arquitecto: que diga ‹las agencias de la costanera, sin lancha a Huemul›.
- **A-9. Qué oye Facundo.**
  - Está «adentro de la cámara de frío» mientras se dicen «¿A quién se lo mandaste?», «A Osvaldo.» y «Lo sé desde el treinta». Sale después de la tabla: «La puerta de la cámara de frío se abrió.».
  - Oye el grito, que no nombra a nadie, y «—No lo digas —dijo ella—. Todavía no. A nadie.».
  - Que oyó el nombre no está en página. Cap-25 y cap-26 no pueden darlo por hecho, y la fila de la cronología tiene que corregirse.
- **A-10. P-509 entra en página en cap-15.** En el cierre: siembra en cap-15 con el ancla «la citaban a prestar declaración indagatoria el martes 4 de agosto», y la fila de Lucía en `quien-sabe-que.md`. Coincide con `escaleta/parte-3/cap-17.md`.
- **A-11. El glosario dice mal de dónde sale el mantel de Ismael.** La fila de Ismael Cejas lo da como texto archivado. Está en `capitulos/cap-08.md` y aquí: «el hombre del mantel de crochet». Se corrige en el cierre.

### NOTA

- **N-1.** «Estaba todo ahí, con su letra.»: la sensación de lectura está en la hoja 31 del cuaderno (cap-08), no en la planilla. Es tolerable.
- **N-2.** ««¿Huemul?», aunque de las agencias de la costanera ninguna tenía lancha a Huemul en junio» repite Huemul en la misma oración. Lo exige el ancla; si molesta, lo decide el editor-estilo, y cualquier cambio tiene que conservar el ancla tal cual.
- **N-3.** Que el sobre llegue sin estampilla y «A esto lo trajo alguien» siguen siendo coherentes (lo trajo el chofer al correo).

BLOQUEANTES: 0
AJUSTA: 11
