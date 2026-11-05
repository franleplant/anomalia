# cap-07 v1: notas del editor editorial

Lectura a ciegas de `borradores/parte-1/cap-07-v1.md`, con `.trabajo/contexto-previo-cap-07.md` como único contexto. No había informe mecánico de esta versión.

**Anclas, antes de leer el capítulo.** Ancla de 5 limpia (el laboratorio y el lago gris): prosa 5. Ritmo parejo, cada oración en el mismo molde de sujeto, verbo y objeto, y el cierre prolijo en «uno por uno». Ancla de 5 cargada (los bolsillos y la «silla resignada»): prosa 5. Tiene inventario, adjetivo personificador y relativas encadenadas. Referencia B2 (Borges, *El jardín de senderos que se bifurcan*): prosa 9. El documento enmarca la historia en un párrafo y la persecución arranca en la segunda frase de la declaración.

**Extensión y densidad.** El capítulo tiene unas 3.190 palabras. Encontré 11 marcas claras, o sea 3,4 cada 1.000 palabras. Como pasa de dos cada 1.000, `prosa` no puede superar 5. Las DUDA van aparte y no entran en la cuenta.

## Alertas de `libro.py metricas`, vistas en el texto
- **oracion_media↓, parrafo_media↓, parrafo_cv↑.** Son reales y en general son una virtud. El capítulo es de diálogo seco y de párrafos cortos, y casi todos los cortes llevan acción («Pasaron.», «Lo tomó.»). El único tramo donde lo corto se vuelve tic es la serie de párrafos que abren con «Después» (ver Muletillas). No es un problema de ritmo.
- **similes_1k↓.** No es un problema. Los dos símiles que hay salen del oficio de Pedro. Uno sobra por molde (marca 4).
- **lexico_1k↓, mente_1k↓.** No es un problema. El léxico es llano a propósito, y la falta de adverbios en *-mente* ayuda. El riesgo es la página chata, y el capítulo lo esquiva gracias a la ironía de los diálogos.

## 1. Marcas de IA

1. **Explicación redundante (el narrador traduce el subtexto).** «Había llamado para que Pedro supiera que Punta Alta estaba vista, y para no tener que decirlo.» El corte en el andador y el «Cuidate, Pedro.» ya dicen todo. Además, la oración anterior recita la ficha del personaje («preguntaba por la gente por el nombre y escuchaba la respuesta hasta el final»). **Corrección:** borrar la oración. El párrafo queda en «Esta vez lo había cortado en el andador.», o mejor, solo en «Lo había cortado en el andador.» (ver marca 11).
2. **Explicación redundante (el narrador delata la mentira).** «El sobrino no existía.» El tic de Pedro es mentir con datos de más («El hijo de mi hermana, que estudia acá y no tiene auto»), y el lector tiene que descubrirlo solo. **Corrección:** borrar la oración. El párrafo empieza en «Subió a la pieza con la campera mojada y no se la sacó.»
3. **Acto con su explicación.** «Pedro lo miró y habló sin pensarlo.» **Corrección:** «Pedro lo miró.» El diálogo que sigue muestra solo que le salió sin querer, y el «Ajá» de Lucía lo cobra.
4. **Comparación de molde, con un salto de tiempo verbal.** «llevaba el grado como lo llevan los que lo estrenaron hace poco» es la segunda comparación de molde del capítulo (la primera, «como se golpea la puerta de un camarote», es buena y se queda). Además pasa al presente. **Corrección:** *Era joven, y el grado se le notaba nuevo.*
5. **Recapitulación dentro del párrafo.** «Hacía la barrera y hacía la ronda. Si hacía las dos cosas, un domingo a la noche el Centro tenía un solo gendarme despierto». Afirma algo y lo vuelve a condicionar. **Corrección:** *Hacía la barrera y hacía la ronda: un domingo a la noche, el Centro tenía un solo gendarme despierto, y ese ya tenía el nombre de Pedro en una tabla.*
6. **Acto con su explicación.** «—Lo primero que va a salir es la mano de su padre —dijo, sin que él preguntara—.» **Corrección:** borrar «sin que él preguntara». Que ella hable sin que le pregunten se ve igual.
7. **Simetría y frase armada para el oído (en diálogo).** «Le saco lo que tiene encima, no lo que es.» Es un contraste negado redondeado en forma de aforismo. Lucía no habla así: cuando algo la toca, se pone técnica. **Corrección:** *—Sigue siendo. Le saco la grasa, nomás.*, o cualquier cosa con unidades.
8. **Frase de contratapa.** «Después hizo lo que sabía hacer.» Anuncia lo que el párrafo va a mostrar. **Corrección:** borrarla, y que el párrafo empiece en «Una salida, y la ronda iba a volver.»
9. **Emoción de manual.** «Tardó en encontrar la voz, y cuando la encontró le salió la de Rosa leyendo en el pasillo.» La segunda mitad es buena, pero la primera es la reacción de catálogo. **Corrección:** *Pedro se quedó con la tapa del termo en la mano. Le salió la voz de Rosa leyendo en el pasillo.*
10. **Acuerdo fácil.** «Lucía no preguntó nada más.» Una física acaba de perder casi tres horas y vuelve con un nombre, y un desconocido le dice ese mismo nombre de una residencia de Neuquén. Ella lo acepta sin una sola pregunta, y la coincidencia extraordinaria se cierra en una línea. **Corrección:** una pregunta exacta y de ella, del tipo «—¿Desde cuándo lo dice?», con una respuesta corta de Pedro, y recién después devolver la campera. Otra opción es que lo anote con fecha antes de devolverla, para que el silencio sea un acto y no una aceptación.
11. **Muletilla con cierre de efecto.** «Esta vez» aparece tres veces y siempre hace lo mismo: compara con un antes que el narrador ata por el lector. Las tres son «Esta vez lo había cortado en el andador.», «Esta vez ella se levantó.» y la última oración del capítulo, «Esta vez no se cuadró.» El cierre funciona, pero con la tercera repetición pierde el golpe. **Corrección:** dejar solo la del cierre. Quedan «Lo había cortado en el andador.» y «Ella se levantó.»

### DUDA (no cuentan para la densidad)
- «Lo mandó con el punto, como mandaba los partes. Era la primera vez que le mentía por escrito.» La segunda oración puede ser dato (que es la primera vez) o el narrador señalando la siembra. Me inclino a dejarla.
- «Para seguir un teléfono hacía falta un juez, un pedido por escrito y una firma; eso lo sabía cualquiera que hubiera servido en Informaciones.» Es una tríada de procedimiento. Es verosímil en Pedro, pero «eso lo sabía cualquiera» generaliza. Bastaría con «Para seguir un teléfono hacía falta un juez.»
- La anécdota del amarre, «que hay que entrar con más máquina de la que uno quisiera, que el primer cabo que llega a tierra es el que importa, y que el marinero que lo pasa tarde lo paga con la mano.», es una tríada de «que» con remate sentencioso. Como charla resumida para distraer al gendarme cumple, pero con dos cláusulas alcanza.
- «La mesa se calló. La lapicera quedó quieta en el renglón, con la punta sobre la última letra. En la tapa del termo, el café dejó de temblar». Son tres imágenes seguidas de quietud. Es el momento del objeto y paga dos siembras (la lapicera y el café), así que la dejaría. Si hay que cortar, se va la luz «redonda».
- «A la mañana llovía de costado y el viento empezaba a golpear los vidrios del pabellón.» Es la segunda apertura de escena con lluvia (la primera es «la lluvia caía a chaparrones y se hacía hielo en los parabrisas»). Si el frente lo pide la cronología, vale. Si no, es clima de fondo.

## 2. Tres peores pasajes
1. **El final de la visión.** «Lucía no preguntó nada más. Se sacó la campera de los hombros y se la devolvió.» Es el giro del capítulo: el nombre de la chica coincide con el cuaderno de Rosa, y se disuelve en un acuerdo mudo. Un lector de thriller siente que le escamotearon la escena.
2. **La llamada de Olaciregui explicada.** «Olaciregui preguntaba por la gente por el nombre y escuchaba la respuesta hasta el final; a la mujer del Tito la conocía de los bailes de la promoción. Esta vez lo había cortado en el andador. Había llamado para que Pedro supiera que Punta Alta estaba vista, y para no tener que decirlo.» La apertura es excelente y el narrador la desarma. Primero recita la ficha, después interpreta la amenaza.
3. **El aforismo de Lucía.** «—Sigue siendo. Le saco lo que tiene encima, no lo que es.» Es la única frase del capítulo que suena a modelo en boca de un personaje: redonda, simétrica, para citar.

## 3. Muletillas
- «Esta vez»: 3 (marca 11).
- «Después» como arranque de oración narrativa: 5 («Después escribió algo», «Después aparecieron curvas», «Después se sacó el guante», «Después hizo lo que sabía hacer», «Después Lucía señaló la lámina»). Dos de ellas abren párrafo. Hay que cambiar al menos dos por el acto a secas.
- «se quedó»: 5, tres con Pedro como sujeto («Pedro se quedó en el medio de la calle», «Pedro se quedó con la tapa del termo», «Pedro se quedó en la puerta»). Es la manera por defecto de dejarlo quieto. Conviene variar una.
- «bolsillo de adentro»: 3. Es la ruta de la astilla, así que es repetición funcional y no hay que tocarla.
- «la mano»: 14. Es en parte el motivo del capítulo (la palma cerrada, la mano desnuda sobre la astilla, «la mano de su padre»), pero en «Se quedó con la mano en la llave» y en «con la mano levantada» es relleno.

## 4. ¿Lo publicarías?
Casi. Es el capítulo más vivo que leí de este narrador: los diálogos de Lucía tienen filo («Usted también me siguió a mí.», «Y yo que le echaba la culpa a un reactivo.», «—Hoy.»), Pedro miente como dice la ficha y lo vemos sin que nadie lo diga («Era de larga duración; si se movía, se perdía la corrida. Baje esa linterna.»), y la escena del gendarme con el café es tensión real sostenida con un tema de conversación cualquiera. El problema no es la voz: es el narrador que no confía en ella. Explica la llamada, delata al sobrino, anuncia «lo que sabía hacer» y le pone tres veces «Esta vez» a lo que el lector ya comparó solo. Además, el giro mayor, el nombre que coincide, se cierra con un silencio que parece acuerdo y no decisión. Con las once correcciones, que son casi todas borrar media oración, este capítulo está en 7.

## 5. Para las lecciones
- **Cuando un personaje miente con datos de más, el narrador se calla.** No hace falta «El sobrino no existía.»: la mentira se delata sola, o la delata otro personaje («Ajá.»).
- **Después de la amenaza velada, cortar en el acto.** La llamada que se interrumpe en el andador es la escena entera. La oración que explica para qué llamó le quita el miedo.
- **Una coincidencia extraordinaria pide una reacción del personaje racional**: una pregunta exacta o una anotación, no un «no preguntó nada más». El silencio sirve cuando es un acto, no un permiso para pasar a otra cosa.

ANCLAS: 5=5 ref=9
PUNTAJES: prosa=5
VEREDICTO: VUELVE
