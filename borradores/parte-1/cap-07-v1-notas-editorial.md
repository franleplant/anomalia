# cap-07 v1: notas del editor editorial

Lectura a ciegas de `borradores/parte-1/cap-07-v1.md`, con contexto solo de `.trabajo/contexto-previo-cap-07.md`. No hay informe `-mecanico.md` de esta versión.

**Palabras del capítulo:** 5.314 (`wc -w`, con el título).
**Marcas claras:** 24 (las DUDA no cuentan). **Densidad:** 4,5 cada 1.000 palabras. Como pasa de dos cada 1.000, `prosa` no puede superar 5.

## Anclas
- Ancla de 5 de la rúbrica (el laboratorio de Lucía), puntuada antes de leer el capítulo: prosa 5. Ritmo parejo, gestos de catálogo, cada oración cerrada con prolijidad.
- Referencias humanas: B1 («Deutsches Requiem») 9; S1 (prólogo de *El imperio final*) 8. Uso el puntaje más bajo, 8.

## Alertas de `libro.py metricas`, revisadas en el texto
- **oracion_media↓ y parrafo_media↓.** El primer tercio es casi todo diálogo, y ahí la frase corta funciona. El problema es la tercera parte, donde se acumulan oraciones cortas y negadas: «No contestó. Tenía los ojos abiertos. No parpadeaba.» y, dos párrafos más abajo, «No parpadeó.» En esos pasajes la alerta acierta.
- **parrafo_cv↑.** Hay párrafos de una línea al lado del párrafo de unas 420 palabras sobre el padre (el que empieza en «Su padre en una playa»). Ese largo se justifica; lo que no se justifica es que la mitad del párrafo repita lo que el lector ya sabe (ver peores pasajes).
- **similes_1k↓.** Que haya pocos símiles no es un problema. El problema es que las comparaciones que hay son de molde («como lo había oído en el *deck*», «como le habían enseñado a mentir en el Servicio»), justo la clase que 6.4 limita a una.
- **lexico_1k↓.** El registro culto existe (la ventana del hotel, el decreto de Gendarmería, el inventario de 1953), pero se concentra en los dos primeros tercios. El último tercio está escrito con un vocabulario llano y repetido: *Pensó* seis veces, *No sabía* cuatro, *lo único que sabía* dos. La alerta tiene sentido.
- **mente_1k↓.** No es un problema.

## 1. Marcas de IA

Cada marca tiene cita exacta, tipo y corrección.

**Primer tercio (cocina de Melipal)**

1. «en la puerta de la heladera no había un imán, ni una foto, ni una lista, nada que dijera de quién era la casa» (tríada negada). La heladera vacía ya dice lo que hace falta. Proponer: *y en la puerta de la heladera, sin un imán, un calendario del Centro que seguía en abril.*
2. «Lucía se tomó un momento.» (gesto de manual, relleno entre parlamentos). Borrar; pasar directo a «Sabía poco alemán, se notaba: lo armó moviendo los labios».
3. «Después se rio. Fue una risa corta, de una sola sílaba.» (explicación redundante: la segunda oración define la primera). Proponer: *Se rio con una sola sílaba.*
4. «Lo pronunció como lo había oído en el *deck*» (comparación de molde: *como* + verbo conjugado que remite a otra escena; 6.4 permite una y el capítulo tiene dos, ver la 6). Proponer: *Lo pronunció con la jota del* deck*, que le raspó la garganta*.
5. «—Un marino —dijo Lucía, a nadie, y por un momento pareció que se iba a reír otra vez.» (muletilla *un momento*, la tercera de cuatro, con una risa anunciada que no llega). Cortar desde «y por un momento»: *—Un marino —dijo Lucía, a nadie.*

**Segundo tercio (hotel, barrera, oficina)**

6. «Le había mentido a su hija como le habían enseñado a mentir en el Servicio» (segunda comparación de molde; es casi el ejemplo de 6.4). Proponer: *Le había mentido a su hija con el método del Servicio: corto, el nombre de una ciudad y el punto*.
7. «y una mentira hecha con el material de otro se cae con una llamada a Punta Alta. Eso lo entendía. Lo que no entendía era el sedán:» (un aforismo y después un contraste armado para el oído). Proponer: *y la mentira se caía con una llamada a Punta Alta. Pero para saber que estaba acá hacía falta otra cosa que el Tito.*
8. «y esa era la parte que le dolía, que le había salido bien.» (nombra la emoción y la retiene hasta el final con una hendida). Borrar; el punto final del mensaje ya lo muestra.
9. «Pedro había creído toda la vida que el silencio de su padre los cuidaba a ellos. Ahora era él el que callaba, y la que quedaba afuera era su hija» (simetría padre e hijo explicada; el tema de *hablar o callar* dicho por el narrador). Borrar las dos oraciones y la anterior, «A su padre le habían hecho firmar...». La escena de la lata vuelve en la tercera parte y ahí rinde.
10. «Si ella llamaba a Punta Alta, el Tito le iba a decir que hacía años que no lo veía. Si no llamaba, era que ya no hacía falta.» (simetría de dos miembros, la segunda del capítulo). Dejar solo la primera, que es un hecho.
11. «No preguntó nada. La perra era verdad.» (cierre de escena con frase de efecto y giro final; el *tapar la última oración* de 6.2 lo saca). La mezcla de mentira y verdad se ve sola si la perra vuelve en otro capítulo. Proponer que la escena termine en «después miró la barrera.»
12. «con la confianza de toda planilla en que el que entra sale.» (ventana del narrador al final del párrafo; 6.2 la quiere en el medio). Es una buena ironía y la quiero: moverla antes de «En "Ingreso" puso la hora» o terminar el párrafo en «la dejó en blanco.» Además, el cierre del capítulo la retoma (ver la 24).
13. «Después nada.» y «Sin mayúscula, sin signos.» (dos fragmentos para efecto; el máximo es uno). Proponer: *y después el edificio se calló.* La segunda se queda.

**Tercer tercio (la sala)**

14. «La planilla de la barrera, la faja y ahora el registro: todo lo que habían hecho esa noche estaba escrito en algún lado, con letra de otro.» (tríada que recapitula y cierra con un aforismo; además, el registro del equipo no es *letra*). Borrar la oración. Al lector le alcanza el registro que se ve aparecer en la pantalla.
15. «sentía el corazón en el lugar de siempre, sin apuro, haciendo su trabajo.» (muletilla de calma y el corazón personificado; además, «Tenía los pies fríos dentro de los zapatos» repite la imagen de «le llegaba el frío a los pies, adentro de los zapatos» de la llamada). Sacar los pies de una de las dos escenas y dejar: *el frío que el cardiólogo le había prohibido con una lista.*
16. «Alguien, un escribiente con una máquina y una estufa, había agarrado una piedra con la mano, había escrito lo que sintió y le había echado la culpa a la estufa.» (explicación redundante: el asiento 88 ya hace el chiste, y la réplica de Lucía, «En el cincuenta y tres la midieron con la mano», lo vuelve a decir). Borrar la oración. Queda «Leyó "tibia al tacto" y volvió a leer "el suscripto".»
17. «No contestó. Tenía los ojos abiertos. No parpadeaba.» y, dos párrafos después, «No parpadeó.» (negación en serie y repetición). Proponer: *Tenía los ojos abiertos y fijos en un punto vacío de la pantalla.* y borrar el segundo «No parpadeó.»
18. «una respiración de alguien dormido que no estaba dormido» (contraste armado). Proponer: *una respiración de dormida, con los ojos puestos en un lugar de la pantalla donde no había nada.*
19. «Pensó en una ambulancia y pensó en lo que traía la ambulancia» (seguido de «Pensó en bajarla al piso» y «Pensó que si ella se moría»: anáfora de cuatro *Pensó* en un párrafo). Dejar la ambulancia con su enumeración, que es buena, y escribir el resto como actos: *Se agachó para bajarla al piso y no la tocó.*
20. «porque lo único que sabía era que había apoyado la mano sobre algo que su padre había guardado toda la vida en una lata y que su padre, con la mano encima, le había pedido que no mirara.» (recapitulación: la lata y el *Nicht ansehen* ya están en la cocina). Cortar desde «porque».
21. «y entendió, mirándola a ella, que una parte de su padre no había vuelto nunca, que era la parte que le hablaba a la ventana de noche» (la epifanía dicha por el narrador, con el verbo *entendió*). Mostrarla sin anunciarla: la imagen del muchacho en la arena, que ya está en el párrafo, alcanza. Borrar desde «y entendió» hasta «con el silencio de los gallegos».
22. «Esto no sabía qué era. No sabía cuánto llevaba ella así. No sabía si eran minutos o si ya era tarde para algo.» (tríada negada en anáfora). Proponer una sola: *No sabía cuánto llevaba ella así.*
23. «La piedra cobraba, fuera lo que fuera, y cobraba por adelantado, en una moneda que no se veía, sin recibo;» (frase armada con un juego de palabras: el *recibo* contable contra el recibo de 1945; el narrador enuncia la regla del objeto). Borrar hasta el punto. La regla se aprende con la lapicera quieta y el tiempo perdido, no con una sentencia.
24. «El que había escrito esa planilla, letra por letra, con la boca un poco abierta, era el mismo que hacía la ronda.» (recapitulación con las mismas palabras de la escena de la barrera, «letra por letra, con la boca un poco abierta», y cierre que paga la ironía del *el que entra sale* de forma simétrica: planificación visible). Proponer un cierre que no repita: *Contó las salidas. Había una, y estaba al lado de su mano. Arriba, en el pasillo, una linterna barría los zócalos.* La planilla en blanco la sabe el lector.

**Muletillas con efecto de tic (se cuentan aparte, en la sección 3; no suman a las 24):** *se quedó* como verbo de pausa, *un rato*, *Después* al principio de oración, y la serie de remates negados (ver abajo).

**Remate en negación de un acto** (6.4 permite uno): «y no la movió.» / «Por el espejo, el sedán no se movió.» / «y no lo dio vuelta.» / «y no la movía.» / «Cortó el haz. El zumbido no cambió.» / «y la cara, que tampoco.» Son seis. Dejar «El zumbido no cambió.», que es el dato (las bombas siguen y la mesa se calla), y reescribir los otros como actos.

**DUDA (no cuentan):**
- «Eso tampoco es una respuesta, capitán. Es una dirección.» repite el molde de «Eso no es una respuesta. Es un verbo.» Las dos son humor de Lucía y cada una funciona sola, pero la segunda suena a callback planeado. Si se deja una, que sea la primera.
- «Lo había aceptado el domingo. Se quedó al lado igual.» devuelve el «Me quedo al lado» de la cocina con las mismas palabras.
- «Ahora se lo daba a una mujer que conocía desde anoche.» queda en el límite del cierre interpretativo.
- «Leyó las letras de la libreta y leyó las de la chapa. Eran las mismas.» retiene el dato, pero es breve y de procedimiento.
- «acaso» en el párrafo del padre: no puedo comprobar si cap-06 lo usa (el tope por Parte prohíbe dos capítulos seguidos). El contexto dice que las pasadas sacaron el «Acaso» de cap-06, así que probablemente no hay conflicto.

**Fuera de la lista (forma, para el corrector):** «—En la estación de servicio de la Bustillo —dijo Pedro—. El sábado a la tarde. Pregunté por la de la tele.» va seguido de otro párrafo de diálogo de Pedro («—El playero me dijo Melipal...») sin acotación, y se lee como si hablara Lucía. Lo mismo pasa con «—Lucía.» y «—Lucía. Doctora.», dos párrafos seguidos del mismo hablante. Hay que unirlos.

## 2. Tres peores pasajes

1. **La cama del hotel**: el párrafo que empieza con «Después se quedó sentado en la cama con el teléfono boca arriba sobre la colcha.» La escena del mensaje («Bahía Blanca.» con el punto) es excelente y se basta. Después el narrador la explica: nombra el dolor, arma la simetría padre e hijo («Ahora era él el que callaba») y la cierra con otra simetría de dos condicionales. Un editor que lee eso entiende que el texto no confía en su escena. Por este párrafo dejaría de leer con buena voluntad.
2. **La espera junto a Lucía en trance** (de «No sabía qué hacer» al final del párrafo largo). Tiene lo mejor del capítulo (el muchacho en la arena, «Que volviera. No pedía otra cosa y no sabía a quién se lo pedía») metido entre recapitulaciones («lo único que sabía era que...»), una epifanía con *entendió*, una anáfora de *No sabía* y la sentencia de la moneda «sin recibo». Si se corta un tercio, el pasaje queda muy bueno.
3. **El cierre**: «El que había escrito esa planilla, letra por letra, con la boca un poco abierta, era el mismo que hacía la ronda.» y la última oración, que devuelve con exactitud la ironía de la planilla («el que entra sale»). El peligro es real y está bien elegido, pero llega explicado: la ronda, la planilla y el egreso en blanco se recapitulan uno por uno, como un parte. Que sea un parte encaja con la voz de Pedro; que repita las mismas palabras de la escena de la barrera lo hace andamio.

## 3. Muletillas (conteo)

| giro | veces | nota |
|---|---|---|
| *Después* al principio de oración | 10 | Cinco abren párrafo. Es el conector por defecto del capítulo. |
| *Pensó* | 6 | Cuatro en el mismo párrafo. |
| *se quedó* (pausa) | 6 | «se quedó con el teléfono», «se quedó sentado», «se quedó de pie» (dos), «se quedó mirándola», «empezó a moverse y se quedó». |
| *un rato* | 5 | «lo miró un rato» (dos), «Estuvieron un rato», «un rato que él no había visto pasar», «un rato largo». |
| *no sabía* / *No sabía* | 9 | Siete en las dos páginas del trance. |
| remate en negación | 6 | El máximo es 1. |
| *un momento* | 4 | «se tomó un momento», «por un momento», «se paró un momento», «un momento abierta». |
| *enseguida* | 3 | Dos en la misma oración, a propósito y con función («Lo dijo enseguida, y enseguida»). |
| *en ese momento*, *lo único que sabía* | 2 cada uno | |
| comparación de molde | 2 | El máximo es 1. |
| pies fríos adentro de los zapatos | 2 | La misma imagen en dos escenas. |

## 4. ¿Lo publicarías?

Todavía no, pero no lo rechazaría: lo devolvería con este informe. La cocina de Melipal está viva. Lucía es mordaz con cifras («Diecinueve portales», «Es una astilla, no un sobrino») y Pedro miente con datos de más (la ruta 226, Piedra del Águila), sin que nadie lo explique. La ironía de la ventana del hotel con vista a la medianera, el decreto de Gendarmería reducido a «un muchacho de gorra» y el asiento 88 del inventario tienen la clase de voz que pide el libro. La lapicera que deja de temblar y el café que se alisa bajo la mano de Lucía son la mejor imagen de la Parte hasta ahora, y está contada como un trámite. El problema está en el último tercio y en el hotel. Cuando la escena es fuerte, el narrador entra a explicarla: recapitula la lata, el padre, la planilla y la ronda, y anuda con simetrías lo que el lector ya ató. En esas páginas se nota la mano de una máquina. Con veinte o treinta frases menos, el capítulo pasa.

## 5. Para las lecciones

- **Cuando la escena ya mostró el sentimiento, la página termina ahí.** «Bahía Blanca.» con el punto final y «Lo mandó con el punto final.» dicen todo. Lo que viene después es lo que hay que borrar. Probar cada párrafo tapando las oraciones que siguen al acto más fuerte.
- **Terminar en el acto que sí pasa.** En lugar de «y no la movió», «no se movió», «no lo dio vuelta», escribir qué hace la mano, el auto o el teléfono. La negación queda para la única vez en que lo que no pasa es el dato, como «El zumbido no cambió».
- **Una siembra del mismo capítulo vuelve con otras palabras o con otro sentido.** La planilla, el «Me quedo al lado» y el «Es un verbo» vuelven calcados, y eso hace visible el plan. Si la ronda va a ser el peligro, que entre por un sonido o una luz, no por el resumen de la escena de la barrera.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
