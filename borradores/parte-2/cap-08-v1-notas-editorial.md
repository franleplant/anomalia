# cap-08 v1: notas del editor editorial

Lectura a ciegas de `borradores/parte-2/cap-08-v1.md`. Contexto: solo `.trabajo/contexto-previo-cap-08.md`. No hay informe `-mecanico.md` para esta versión.

**Anclas, puntuadas antes de leer.** Ancla de 5 limpia: prosa 5 (prolija, cada párrafo cerrado igual, nadie es dueño de una frase). Ancla de 5 cargada: prosa 5 (el inventario de bolsillos y «una silla resignada» se releen). Referencia: B1 («Deutsches Requiem») 9, B3 («Emma Zunz») 9, S1 (prólogo de *El imperio final*) 8. La más baja, 8.

**Extensión y densidad.** 2.242 palabras (`wc -w`). Marcas claras: 21 (las DUDA van aparte y no cuentan). Densidad: 9,4 cada 1.000 palabras, más de dos cada 1.000: `prosa` no pasa de 5.

**Alertas de `libro.py metricas`, miradas en el texto.**
- *oración media ↓, párrafo medio ↓, cv de párrafo ↑, diálogo ↑*: el capítulo es corto de aliento a propósito, y en el diálogo de Pedro y Lucía funciona. El problema no es el largo sino el molde: la pausa entre réplicas es casi siempre un par de actos alternados, «Ella X. Él Y.» (ver marca 15). Eso es lo que la alerta está viendo.
- *símiles ↓, -mente ↓*: no son un problema; está bien que falten. El único símil («como si cada palabra fuera para uno solo») es el más flojo del capítulo.
- *léxico ↓*: se nota en la repetición de *mano* (13), *táper* (7), *columna* (6), *cronómetro* (6). *Táper* y *columna* son objeto de la escena; *mano* no (ver muletillas).

## 1. Marcas de IA

Primer tercio (el registro y el lunes)

1. «El vapor salía de una boca que no era la suya, y ella había visto esa boca desde afuera, a la altura de otros ojos.» **Frase que se traba / contradicción.** Si miraba desde otros ojos, no veía la boca desde afuera; hay que releerla y no cierra. Además gasta la única relativa en *que no era* del capítulo. Corrección: *El aliento era de otro. Ella había mirado desde unos ojos más altos que los suyos.*
2. «La muchacha movía los labios en un tiempo que no corría en ningún reloj de la cocina, y la ola de las manos no tenía costa.» **Vaguedad elegante.** Suena y no dice: el párrafo ya dijo «Ninguno tenía hora ni lugar». Corrección: cortar la oración entera.
3. «Volvió al último renglón. Era el único con ella adentro. En los otros miraba algo; en ese, la cosa medida era ella.» **Explicación redundante + simetría.** «Me estaban leyendo.» ya lo dijo, y mejor; el punto y coma arma un quiasmo de molde. Corrección: dejar «Volvió al último renglón.» y pasar directo a «No tachó las casillas.»
4. «Salvo el renglón del cronómetro, era la primera hoja de su vida sin un número.» **Cierre de escena con frase de efecto.** Tapada, la escena se entiende igual con «No tachó las casillas.» (y la hoja tiene el 31 y la fecha: la frase ni siquiera es exacta, y Lucía lo notaría). Corrección: terminar en «No tachó las casillas.»
5. «Una cosa sin unidad, dicha en voz alta, era una opinión, y de opiniones sobre esa piedra ya estaban llenos los portales.» **Aforismo / cierre sentencioso.** Es la moraleja de por qué calla, después de que ya calló. Corrección: cortar; el párrafo queda en «El resto se quedaba en la hoja.»

Segundo tercio (Facundo, Pedro, el mensaje)

6. «El martes, Facundo estaba en el porche cuando ella abrió para sacar la basura.» **Personaje que entra sin lazo** (estilo §2.3). El lector no sabe quién es Facundo hasta deducirlo de «pedile perdón» y de «La estación»; el capítulo depende de él desde la primera réplica. Corrección: *El martes, Facundo, el marido de Gastón, estaba en el porche…*
7. «No contestó, y no tenía nada para contestar.» **Negación en serie.** Lo que no pasa se dice una vez. Corrección: «No contestó.»
8. «Lucía agarró el táper.» y, dos líneas abajo, «Facundo dejó el táper encima del cuaderno. Ella lo corrió a un costado y puso el cuaderno en la silla.» **Continuidad dentro de la escena y pronombre con dos referentes.** El táper lo tenía ella; y «lo corrió» puede ser el táper o el cuaderno. Corrección: *Lucía dejó el táper encima del cuaderno. Facundo lo corrió a un costado, puso el cuaderno en la silla y sacó una cuchara del cajón sin preguntar en cuál estaban.*
9. «Un hombre de túnica clara, barba corta, sentado detrás de un mantel de crochet, con el mentón bajo y las cejas levantadas.» **Inventario de aspecto**, y enseguida «como si cada palabra fuera para uno solo de los que miraban», **comparación de molde**. El detalle que sí es del libro está en la misma página: «sub marinos», separado. Corrección: *Un hombre de túnica clara, detrás de un mantel de crochet.* y cortar el *como si*.
10. «Apoyó dos dedos en la piedra, el índice y el mayor, nunca la palma.» **El narrador señala la siembra.** «nunca la palma» le dice al lector lo que tiene que guardar. Corrección: «Apoyó dos dedos en la piedra, el índice y el mayor.»
11. «El video terminaba ahí, en el cuadro en que los dedos se separaban de la piedra.» y después «El corte estaba justo después, antes de que el hombre pudiera hacer nada con la cara. Quien lo había editado había elegido ese cuadro.» **Recapitulación.** El corte se cuenta dos veces, y la primera le roba a Lucía su hallazgo. Corrección: en el primer párrafo, *Los levantó, y ahí terminaba el video.*; en el segundo, dejar «Un segundo y algo apoyados.» y «Quien lo había editado había elegido ese cuadro.», y cortar la oración del medio.
12. «Ella comió. Él miró por la ventana hacia el lago.» **Pausa por defecto** (*miró* sin que lo mirado sea dato). Corrección: «Ella comió.» y la réplica de la estación entra sola.
13. «Ningún formulario del Centro la iba a sacar de ahí.» **Cierre sentencioso.** La foto con la letra del gendarme ya dijo todo; la oración lo vuelve frase de contratapa. Corrección: cortar.
14. «Ella fue hasta la mesada y volvió. Pedro no se había movido.» y, en la cabaña, «Pedro no se movió.» **Muletilla de pausa.** La quietud de Pedro como réplica muda, dos veces. Corrección: en la primera, cortar «Pedro no se había movido.»; la segunda queda, porque ahí la quietud es la pregunta que ella no contesta.
15. **Ritmo uniforme: el par alternado de actos cortos como pausa entre réplicas.** «Ella abrió la canilla y llenó la pava. Pedro asintió una vez.», «Él esperó. Ella dio vuelta el lápiz.», «Pedro no se movió. Lucía siguió repasando las columnas con el lápiz, una por una.», «Lo dejó delante de Pedro, sobre la planilla, con el botón para arriba. Pedro retiró la mano.», más el de la marca 12. Cinco veces el mismo molde de dos tiempos, él y ella. Corrección: dejar dos (la pava y el lápiz dado vuelta, que hacen algo); en los otros, una réplica que siga sin pausa o un solo acto.

Último tercio (la cabaña)

16. «La cabaña era de troncos, con una estufa a leña, una mesa larga y dos puertas.» **Inventario + punto de vista ajeno.** Contar las puertas es la manía de Pedro; Lucía «no mira puertas ni salidas». Corrección: *La cabaña era de troncos, con una estufa a leña y una mesa larga.* (si las dos puertas importan, que las cuente Pedro en una réplica).
17. «Lucía se sentó a la mesa con un lápiz y una hoja suelta, porque eso era un plan y no un registro, y el registro iba en lapicera.» **Acto con su explicación + contraste negado.** El lápiz contra la lapicera se entiende solo, con el cuaderno de la primera escena. Corrección: «Lucía se sentó a la mesa con un lápiz y una hoja suelta.»
18. «No sabía leer un perfil en profundidad. Sabía mirar a alguien que no contestaba.» **Contraste negado en simetría, cierre de párrafo.** Es la frase que sale en la contratapa. Corrección: cortar las dos; la brasa soplada y el «Testigo:» en blanco ya lo dicen. Si se quiere el dato, que vaya en un acto: la línea del testigo sigue en blanco cuando él lee la planilla.
19. «—Anoto que no se paró. Eso también es un dato.» **Frase hecha** de laboratorio, réplica con remate de manual. Corrección: «—Anoto que no se paró.»
20. «En la Bustillo el aguanieve se volvía agua sobre el asfalto, y la doble línea amarilla brillaba con los faros.» **Detalle genérico** (la ruta de cualquier novela), y choca con «nevó» en la oración anterior. Corrección: cortar la oración; queda «El viernes nevó por primera vez en el año.» y se pasa al auto.
21. **Colas en *sin* al final de oración: cinco** (máximo tres): «sin un número.», «sin fotografiar.», «sin preguntar en cuál estaban.», «sin el táper.», «sin ponerse los guantes.» Corrección: con la marca 4 se va la primera; cambiar «se fue sin el táper» por *se fue. El táper quedó en la mesa.* Las de la hoja treinta y uno y los guantes quedan, porque son el dato.

**DUDA (no cuentan):**
- «—Sí —dijo.» al de la gerencia. Cinco preguntas y cede en una sílaba; puede ser derrota, pero Lucía, con miedo, se pone «exacta y un poco cruel». Una réplica con la cifra le quedaría mejor que el sí.
- «—El viernes —dijo ella—. Y no le aviso a nadie del Centro.» El conflicto de la mudanza se disuelve en una página. Resiste tres réplicas y el argumento de Pedro es bueno («el de usted está arriba»); lo dejo pasar, pero está al borde del acuerdo fácil.
- «A mi nombre, en efectivo.» contra «No le pidió a nadie un documento.»: si no hay documento, «a mi nombre» es solo lo que él dijo. ¿Es una mentira de Pedro con datos de más? Si lo es, está bien; si no, sobra «A mi nombre».
- «Desde la muerte de su padre, nadie más que ella había apretado ese botón.» Subraya lo que el gesto ya hace, pero es un dato que el lector no tenía. La dejaría.
- «La diferencia entre las dos es el efecto. El tiempo que yo pierdo afuera es el costo.» Simetría, pero en diálogo y es la regla del sistema dicha una vez. Tolerable.

## 2. Tres peores pasajes

1. **El cierre de la primera escena** (líneas 25 a 33): «El vapor salía de una boca que no era la suya…», «en un tiempo que no corría en ningún reloj de la cocina», «En los otros miraba algo; en ese, la cosa medida era ella.» y «era la primera hoja de su vida sin un número.» El registro de arriba es lo mejor del capítulo (seco, raro, exacto, termina en «Me estaban leyendo.»), y los párrafos que siguen lo explican cuatro veces con frases de efecto. Es exactamente el error de máquina: la página buena seguida de su comentario.
2. **La cabaña antes del péndulo** (líneas 171 a 177): «dos puertas», «porque eso era un plan y no un registro», y «No sabía leer un perfil en profundidad. Sabía mirar a alguien que no contestaba.» Tres oraciones seguidas que interpretan en lugar de narrar, una de ellas con la mirada de otro personaje.
3. **El video de Cejas** (líneas 87 a 97): el inventario de la cara, el *como si*, «nunca la palma» y el corte contado dos veces. La escena tiene el mejor detalle del capítulo («sub marinos», separado) enterrado entre andamio.

## 3. Muletillas

| palabra o giro | veces | nota |
|---|---|---|
| *mano* / *manos* | 13 | el capítulo anterior ya cargó las manos y la foto de cap-07 pide rotar; aquí vuelven en el registro, la cuchara, los dedos, el hollín, el pañuelo, el pantalón y el cronómetro. Recortar a las que hacen algo (la mano sobre el pañuelo, la mano retirada) |
| colas en *sin* | 5 | máximo 3 (marca 21) |
| *no se movió* / *no se había movido* | 2 | marca 14 |
| par de actos «Ella X. Él Y.» como pausa | 5 | marca 15 |
| *cronómetro (de su padre)* | 6 | justificado por la escena del blanco; «el cronómetro de su padre» dos veces en el último tramo, una sobra |
| *Centro* | 7 | la mitad en «nadie del Centro»: tres veces la misma idea (marcas 13, la réplica del viernes y el «Testigo:») |

## 4. ¿Lo publicarías?

Todavía no, pero el capítulo está cerca y el problema es localizado. La trama avanza en cada escena: la suspensión, el video, la foto de la planilla, la cabaña, el blanco. Y tiene páginas que no son de nadie más: el registro en bloque que termina en «Me estaban leyendo.», «Mi hermana, de Córdoba. Dice que en el pueblo ya lo vio todo el mundo.», «sub marinos», separado, «—¿Es de confianza?» / «—Me dirigió la tesis.», «Cronometró P. F.» y un final en acto. El diálogo de Pedro y Lucía resiste y se lee de corrido. Lo que lo delata como texto de máquina es el comentario: casi cada escena tiene una oración que interpreta lo que acaba de mostrar (marcas 3, 4, 5, 13, 17, 18), y el narrador le marca al lector lo que tiene que recordar («nunca la palma»). Sacando esas veinte frases, que en su mayoría se cortan sin reemplazo, el capítulo baja unas 200 palabras y sube un punto. Ojo con eso: ya está por debajo de las 2.500 de estilo §2.8, y lo que falte no se rellena con mirar; si hace falta extensión, que la dé un acto (la pick-up vista por Pedro, la llegada a la cabaña).

## 5. Para las lecciones

- **Después de un documento fuerte, no hay párrafo de comentario.** Cuando la escena pone un registro, una carta o una réplica que dice la cosa, la siguiente oración es un acto (cerrar el cuaderno, sonar el teléfono), no su interpretación.
- **La pausa entre réplicas se elige, no se alterna.** En lugar del par «Ella X. Él Y.», dejar que la réplica siga sola o poner un único acto que cambie algo (la pava, el lápiz dado vuelta).
- **El narrador no avisa la siembra.** El detalle que va a volver (los dos dedos) se pone una vez, sin la negación que lo subraya; el lector lo guarda solo.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
