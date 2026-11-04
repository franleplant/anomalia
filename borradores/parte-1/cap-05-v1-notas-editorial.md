# cap-05 v1: notas del editor editorial

Lectura a ciegas. Leí la rúbrica, `biblia/referencias-humanas.md`, la sección 6 de `biblia/estilo.md`, `.trabajo/contexto-previo-cap-05.md` y el borrador. No hay informe `-mecanico.md` para esta versión.

**Ancla de 5, puntuada antes de leer:** prosa 5. Limpia, sin una regla rota, y de nadie: cada frase cierra prolija (*Cargó la muestra con cuidado, cerró la tapa y se quedó mirando la pantalla…*).
**Referencia:** Borges B1 9; Sanderson S1 8 (el registro claro que este capítulo busca: *No hacía mucho viento, por suerte: con el parasol debería bastar.*). El más bajo: 8.

**Extensión:** 5.960 palabras (contadas sobre el archivo, con los documentos citados).

## Impresión general

Es el mejor borrador que me llegó de este libro hasta ahora en cuanto a material: los datos del informe de Constituyentes, el acta con «una (1) caja», los subtítulos que escriben «Juan Mul», los correos de los locos, la carpeta sin nombre. El capítulo tiene una idea y la sigue: la pista que el lector ve (la caja de texto con otra letra) y la que Lucía elige ver (la hora de Gastón). Lo que lo delata como texto de máquina no son frases sueltas sino tres hábitos de armado: todo empieza con un día y una hora; varias escenas cierran con el mismo gesto (abrir algo y cerrarlo sin actuar); y el narrador no confía en que el lector junte las pistas y se las junta él en un párrafo de inventario.

## Las alertas de `libro.py metricas`

- **oracion_media↓, parrafo_media↓:** en el texto se ven como registro claro en escenas de presión (el hall, el acta, la confrontación). No son un problema en sí. Sí lo es que los párrafos cortos empiecen casi todos con una hora (ver marca 15).
- **parrafo_cv↑:** la variación sale de alternar los dos párrafos largos de inventario (los correos, el párrafo de las pistas) con diálogos de una línea. Los correos funcionan. El párrafo de las pistas, no (ver «Tres peores pasajes»).
- **dialogo↑:** las escenas 1 y 3 son casi enteras de diálogo y tienen resistencia de verdad (Kreimer que posterga, Gastón que se ofende). No hay acuerdo fácil. Está bien.
- **similes_1k↓:** bien que sean pocos. El problema es que dos de los tres cierran el párrafo (marcas 6 y 13), y la guía lo prohíbe.
- **lexico_1k↓:** viene de la repetición más que de la pobreza: «campera» 17 veces, «pantalla» 16, «teléfono» 13. El registro culto casi no aparece fuera del acta; en un capítulo de presión es razonable, pero la falta de variedad se nota en la ropa y en los aparatos (ver «Muletillas»).

## 1. Marcas de IA

Las marcas **claras** son frases que borraría o cambiaría. Las **DUDA** no cuentan para la densidad.

### Claras

1. «Era lo que ella había pedido en la nota técnica, sin decir por qué, y era lo que le habría pedido a cualquiera que le trajera una cifra suya para confirmar: que no quedara un atajo donde apoyar una duda.»
   *Tipo:* frase de efecto que cierra el párrafo y repite el molde de cap-03 (*Era lo que ella le habría dicho a cualquier doctorando que le trajera una cifra así*). Es el mismo giro dos capítulos después. «un atajo donde apoyar una duda» es vaguedad elegante.
   *Corrección:* *Era lo que ella había pedido en la nota técnica, sin decir por qué.* Si hace falta la idea del método, que la diga el informe: el blanco, el patrón, los dos equipos ya bastan.

2. «un francés que en un congreso le había preguntado delante de doscientas personas si había medido el blanco, y que tenía razón.»
   *Tipo:* paraprosdokian (la oración termina en un giro para el efecto). Es el narrador el que hace el chiste, no Lucía.
   *Corrección:* cortar después de *si había medido el blanco*. O, si se quiere que la anécdota la defina, darle un hecho: *… si había medido el blanco. No lo había medido.*

3. «A cada objeción le tocaba una figura o una tabla, y a ninguna una opinión.»
   *Tipo:* simetría de fórmula y cierre sentencioso. El párrafo ya mostró que cada objeción es técnica; la frase lo resume y lo valora.
   *Corrección:* borrarla. El párrafo termina en «en un laboratorio que no sabía qué estaba buscando.»

4. «Al levantarse, el saco se le quedó un momento abierto sobre la camisa, como colgado de una percha más chica.»
   *Tipo:* símil que cierra el párrafo (6.3), y tercera vez que el traje le queda grande («un traje gris que le sobraba en los hombros», «con la manga hasta los nudillos»). La imagen es buena; la insistencia la subraya.
   *Corrección:* dejar el traje en la primera aparición y la manga en la segunda; borrar esta. Si se conserva, sin símil y no al final: *Al levantarse, el saco se le quedó abierto sobre la camisa.*

5. «En el auto, antes de arrancar, abrió en el teléfono la página de envíos de la revista, que tenía su usuario y su contraseña guardados, y la cerró sin tocar nada.»
   *Tipo:* recurso repetido como cierre. Es la cuarta vez que Lucía abre algo y lo cierra sin actuar: «escribió la actual en el primer casillero y cerró la ventana», «y cerró el correo», «con el casillero de la muestra en blanco. Lo cerró.», y al final del capítulo «Puso el cursor sobre el botón de responder y lo dejó ahí.» El último uso es el que importa (el correo de Freire) y los anteriores lo gastan.
   *Corrección:* cerrar la escena 1 en la puerta que se cierra sola («con el golpe blando del brazo hidráulico») y cortar el teléfono en el auto. Dejar la contraseña (es una pista) y el cursor del final; sacar uno de los otros dos.

6. «como había quedado el miércoles a la mañana en su oficina.»
   *Tipo:* explicación redundante. La caja de texto «con otra letra, un poco corrida hacia la izquierda» ya le dice al lector de qué versión salió la figura; el narrador le hace la cuenta.
   *Corrección:* cortar después de *respecto del renglón*. El lector que leyó la escena 1 lo ve solo.

7. «Se le escapó en voz alta, en medio del hall, una risa corta por la nariz»
   *Tipo:* vecina de «dejó escapar una risa» (6.2, 6.3).
   *Corrección:* *Se rió en voz alta, en medio del hall, una sola vez, por la nariz*.

8. «El teléfono le vibró en la mano. Era Gastón.» / «El teléfono sonó en su mano. Era su madre.»
   *Tipo:* el mismo molde dos veces en la misma escena (ritmo uniforme), y la segunda con posesivo de parte del cuerpo (1.4).
   *Corrección:* variar la segunda entrada, por ejemplo directo a la voz de Susana, con *Era su madre* borrado (la voz y «Tu padre también…» ya la identifican). En todo caso, «en la mano», nunca «en su mano».

9. «Se le oía la respiración, un poco corta, como si hubiera subido una escalera»
   *Tipo:* detalle genérico, símil de catálogo.
   *Corrección:* un detalle que sea de Kreimer o de dónde está: *Se le oía la respiración, corta, y atrás una puerta que alguien cerraba.* O nada.

10. «Hizo una pausa»
    *Tipo:* acotación de relleno entre parlamentos (6.2).
    *Corrección:* borrarla; el punto y aparte ya hace la pausa.

11. «Lucía lo leyó de nuevo, palabra por palabra, como se lee una etiqueta que no coincide con la planilla.»
    *Tipo:* símil de molde «como quien…» que además cierra el párrafo (6.3). El símil del oficio es bueno; el lugar no.
    *Corrección:* *Lucía lo leyó de nuevo, palabra por palabra.* Si se quiere el oficio, que vaya delante de la acción y no al final.

12. «La única que tenía un nombre al lado era»
    *Tipo:* recapitulación como cierre de escena. El lector vio a Lucía escribir «15.20 Gastón» doce párrafos antes; la escena cierra recordándoselo con efecto, y la escena siguiente lo repite dos veces más.
    *Corrección:* cerrar la escena en «Había horas en todo el margen: 09.40, 10.15, 11.00, 11.50, la de la llamada, la del acta.» El lector ya sabe cuál tiene nombre.

13. «con una contraseña que ella nunca había cambiado; el martes tampoco.»
    *Tipo:* explicación redundante. La escena 1 mostró la pantalla de cambio de contraseña cerrada sin cambiarla; aquí el narrador lo traduce.
    *Corrección:* cortar después de *que le había gestionado Kreimer el año en que empezó el doctorado*.

14. «el nombre del lacre de la caja que se había llevado Kreimer.»
    *Tipo:* el narrador hace la cuenta que el capítulo, según el contexto previo, le deja a Lucía sin hacer. Todo el párrafo junta pistas que apuntan a Kreimer y esta frase lo dice.
    *Corrección:* cortar después de «revistaba en el Servicio de Informaciones Navales.» El lector de cap-03 ata el nombre solo.

15. «A la una armó la figura 3», «A las cinco escribía con la campera puesta», «A las diez y cuarto eran cuatro portales.», «A las cinco menos cinco golpearon la puerta.», «A las siete salió por el portón de atrás.», «A la página veinte las vigas habían crujido once veces»
    *Tipo:* ritmo uniforme. Seis párrafos que empiezan con «A las…/A la…», más «Al mediodía bajó al hall», «Kreimer llamó a las cuatro menos diez» y «El miércoles a las ocho y media». La manía de Lucía de anotar horas justifica que las horas estén; no justifica que sean el arranque de cada párrafo.
    *Corrección:* dejar la hora donde Lucía la anota (el margen del cuaderno) y en dos o tres arranques; en los demás, empezar por la acción y meter la hora adentro o sacarla: *Golpearon la puerta cuando faltaban cinco para las cinco* o, mejor, *Golpearon la puerta.* seguido de la gente.

16. «El correo había llegado el martes a las ocho y diez», «El jueves a las nueve y cuarenta un portal publicó la figura 3.», «El desvío a Colonia Suiza era de ripio desde la ruta, y el viernes, por el feriado,», «El sábado a la noche la casa de Melipal empezó a crujir a las nueve»
    *Tipo:* las cuatro escenas se orientan igual: día y hora en la primera oración (3.2 lo advierte: si todas las escenas abren igual, el molde se nota).
    *Corrección:* abrir la escena 2 en la imagen (el título de tres renglones en el teléfono) y dar el jueves después; abrir la escena 4 en los correos que se borran de a cincuenta y dejar el crujido para el segundo párrafo.

17. «Por la ventana, el lago era la parte de la noche donde no había ninguna luz.»
    *Tipo:* imagen ya usada. Cap-02 tiene el mar como *el lugar donde no había faroles* (lista de no repetir). Es el mismo molde cambiado de agua.
    *Corrección:* un detalle del lago de Lucía que no sea la ausencia de luz, o nada: la casa ya está bien puesta con las vigas y la salamandra.

### DUDA (no cuentan)

- «Hacía una semana Kreimer le había dicho que la midiera en otro laboratorio. Este era el otro laboratorio.» Recapitula cap-03, pero Lucía faltó un capítulo y la ironía es de ella. Se puede sostener.
- «once páginas, cuatro figuras, dos tablas» y «La resina, el portamuestras vacío, la roca sin iridio.»: tríadas, pero de inventario. Vigilar que no sea el número fijo de toda enumeración.
- «A los que se ríen se les olvida antes que a nadie.» Sentencia en boca de Kreimer. Es su voz didáctica, y a la vez una manera de calmarla que miente; si se deja, que sea la única.
- «—Lo leés y lo mando.» / «—Lo leo y lo mandás.» Quiasmo, pero hace algo (él se queda con el control). Lo dejaría.
- «Tenía la campera puesta todavía.» Repite «con la campera todavía puesta» del primer párrafo de la escena; puede leerse como tiempo perdido sin que ella lo note. Si se deja, quitar la primera mención.
- «No había foto ni adjunto. Había un punto al final de la oración» Roza el contraste negado, pero es inventario del oficio.
- «y la página veintidós se cerró sobre el hueco que había dejado.» Cierre con un poco de efecto, pero la imagen de la carpeta sin nombre lo sostiene.
- «olía a leña de frutal y a pescado, un olor que se metía en la lana y en el pelo» Algo genérico para una cocina de ahumadero; la leña de frutal lo salva a medias.

**Densidad:** 17 marcas claras en 5.960 palabras, **2,85 cada 1.000**. Más de dos cada 1.000: el techo de `prosa` es 5.

## 2. Tres peores pasajes

1. **El párrafo de las pistas en Colonia Suiza.** «En las fotos tenía la página de la carpeta del inventario, con su renglón en el margen, en la letra más chica que tenía» y todo lo que sigue hasta «en la otra letra, apenas corrida hacia la izquierda.» Son dos párrafos en los que Lucía repasa en el teléfono, una por una, todas las pistas de cuatro capítulos (H-41, la fecha del 13, la sesión de las 03.12, la contraseña, el correo de las 10.04, el mensaje del 15, la nota de *La Sonda*, la figura). Es un volcado del expediente para el lector, con dos frases que hacen la deducción (marcas 13 y 14). Un editor lo lee como la escena en que el autor se asegura de que nadie se pierda. Hay que reducirlo a dos imágenes: el renglón del correo enviado a Kreimer y la figura con la otra letra. Que se vean una al lado de la otra, sin conectores, y que Lucía mire la otra pantalla, la del cuaderno.

2. **Lucía escribe el paper, en resumen.** «Le salió largo. Lo acortó tres veces hasta que no quedó ninguna palabra que un referí pudiera citar entre comillas para burlarse» y el párrafo de las objeciones. Es la única parte del capítulo contada desde arriba, y por eso se le juntan las fórmulas: el chiste del francés con giro final, la lista de objeciones cerrada con «y a ninguna una opinión», la tríada de cifras al final del párrafo siguiente. El material es muy bueno (el litio, los hidruros, el termo en el piso); lo que falla es que cada párrafo termina en una frase que lo valora.

3. **La llamada de Kreimer.** «Se le oía la respiración, un poco corta, como si hubiera subido una escalera» y el parlamento que sigue, con «Hizo una pausa» en el medio y «A los que se ríen se les olvida antes que a nadie.» Es el momento en que el antagonista tiene que mentir con poco, y la escena lo hace bien en el diálogo («Tu usuario no te lo toca nadie.»: amenaza dicha como favor). Las acotaciones son de catálogo y le restan filo. Además viene justo después del mismo molde del teléfono (marca 8).

## 3. Muletillas

| palabra o giro | veces | nota |
|---|---|---|
| campera | 17 (15 de Lucía) | El pendrive vive en ella, pero la ropa se convirtió en el hilo de la continuidad: puesta, sacada, en el brazo, en el respaldo, en el perchero, en el gancho del fondo. Dejar las que mueven el pendrive y el humo del sábado; cortar la mitad. |
| pantalla | 16 | Hay pantallas de computadora, de teléfono, de tele, del instrumento y «la única pantalla es la del ahumador». Variar con el objeto concreto o sacarla. |
| teléfono | 13 | Normal para el capítulo; molesta en el molde de «El teléfono le vibró en la mano.» y «El teléfono sonó en su mano.» |
| todavía | 10 | «todavía tibias», «todavía puesta», «puesta todavía», «abierto todavía», «abierta todavía», «todavía no había llegado», «todavía no había prendido», «todavía se le sentía»… Tic de continuidad: la mitad sobra. |
| cuaderno (con «15.20») | 9; la hora de Gastón citada 4 veces | La insistencia en la hora es el tema de la escena 3, pero el cierre de la escena 2 y «Lo abrió en la página del jueves» la repiten de más. |
| «querida» (Kreimer) | 5 | Es su voz, pero cinco en un capítulo la vuelven etiqueta. Tres alcanzan; la de «No importa quién, querida» es la que más pesa y tiene que quedar. |
| párrafo que empieza con «A las…/A la…» | 6 | Ver marca 15. |
| condicional «habría» de Lucía | 3 | «le habría pedido a cualquiera», «en el orden en que ella las habría hecho», «Ella le habría preguntado de qué». El tercero es humor; los dos primeros son el mismo giro de cap-03. |
| abrir y cerrar sin actuar | 5 | Ver marca 5. |
| «sin escribir nada» / «sin tocar nada» | 3 | «sin escribir nada» dos veces (el chat del grupo, la carpeta). |

## 4. ¿Lo publicarías?

No en esta versión, pero es el borrador más cerca de serlo de todos los que leí de este libro. Los diálogos ya están: Kreimer es amable y controla, Gastón se defiende con datos y se ofende de verdad, Facundo manda como en una cocina, y el capítulo tiene humor propio («Juan Mul», «los marcianos eran peronistas», «en el piso no era la sala»). Lo que me haría sospechar como lector de manuscritos no está en el vocabulario sino en la carpintería: todas las escenas se abren igual, los párrafos se encabezan con horas, el gesto de abrir y cerrar se repite hasta gastarse, y el narrador hace en voz alta la cuenta que el capítulo le pide a Lucía no hacer. Con las diecisiete correcciones y el párrafo de las pistas reducido a dos imágenes, la prosa pasaría el 7.

## 5. Para las lecciones

- **Que la pista la junte el lector.** Cuando una escena siembra una pista visual (la caja de texto con otra letra), la segunda aparición muestra el objeto y nada más; ni «como había quedado» ni «que se había llevado Kreimer». Si el personaje no hace la cuenta, el narrador tampoco.
- **La hora adentro de la frase, no como arranque.** La manía de anotar horas se muestra en el margen del cuaderno; los párrafos empiezan por la acción o por la imagen, y las escenas varían su primera oración (imagen, diálogo, documento, acción en marcha).
- **Un gesto cargado se usa una vez.** Si el cierre del capítulo es no responder un correo, las escenas anteriores no cierran con otra pantalla cerrada sin tocar. Lo mismo con el traje de Kreimer: una imagen buena, una vez.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
