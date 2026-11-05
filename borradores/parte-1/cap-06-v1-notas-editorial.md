# cap-06 v1: notas del editor editorial

Lectura a ciegas de `borradores/parte-1/cap-06-v1.md`. Contexto: solo `.trabajo/contexto-previo-cap-06.md`. No hay informe `-mecanico.md` de la v1.

**Extensión**: 2.225 palabras (sin el título).
**Marcas claras**: 13 (las DUDA no cuentan). **Densidad**: 5,8 cada 1.000 palabras. Supera las dos cada 1.000, así que `prosa` no pasa de 5.

**Anclas, puntuadas antes de leer.** Ancla de 5 limpia: prosa 5 (ritmo parejo, cada oración un acto de catálogo, «uno por uno» de cierre). Ancla de 5 cargada: prosa 5 (inventario de bolsillos, adjetivos personificadores, relativas encadenadas). Referencia: B3, «Emma Zunz», prosa 9 (las fechas y los actos cargan la emoción; «ya era la que sería» es la única frase que interpreta, y se la gana).

## Alertas de `libro.py metricas`
- **oracion_media↓ y parrafo_media↓**: oraciones y párrafos más cortos que la referencia. En las escenas 1 y 2 no es un problema: es la voz lenta de Tomás y la escena de la gata gana con eso. En la escena 3 sí lo es: hay tramos de molde fijo, sujeto + verbo + objeto, que se alinean («Entró y colgó la linterna.», «Cerró la cortina.», «Apagó la radio.», «Fue a cerrar la cortina.»), y «Tomás» abre o encabeza la oración 24 veces en el capítulo. Ritmo uniforme leve, no grave.
- **similes_1k↓ y ref:similes_1k↓**: pocos símiles, y los que hay salen del oficio y la casa («con el peso de una bolsa de harina», «como en la libreta del almacén»). No es un problema; es una virtud.
- **ref:lexico_1k↓**: léxico repetido. Se explica en parte por los objetos de la trama (loza 5, taza/tazas 14, ladera 8), que se repiten a propósito. Lo que no es a propósito es el campo de *venir a preguntar* (pregunt- 10, venía/venían/venir/viniera 10) y de la negación (*nada* 10, *nadie* 7): ver Muletillas.
- **ref:mente_1k↓**: casi sin adverbios en *-mente*. No es un problema.

## 1. Marcas de IA

1. **Narrador que ata lo que la escena ya juntó + simetría de cierre.** «El caballero había preguntado por la casa, y la casa había salido en la tele al lado de la isla. Una cosa no tenía que ver con la otra. Las dos le habían dejado el mismo frío en las manos.» La escena ya puso juntos al caballero y la tele; el lector los ató solo. Las tres oraciones le resuelven al lector la coincidencia (estilo §2.6) y cierran con un par simétrico (una cosa / las dos). Además, *manos* está alta desde cap-04 y había que rotarla. **Corrección**: cortar las tres oraciones; el párrafo termina en «Él miró la bolsa de papel que la panadera ya le estaba llenando con las masas de siempre, y no la tele.», que ya dice todo con un acto.

2. **Vaguedad elegante y recapitulación.** «De pie junto al marco, se dijo que si no venían iba a pasar algo. No sabía qué. Era la primera vez que no venían». *Iba a pasar algo* / *No sabía qué* es una frase que suena a presagio y no dice nada; *Era la primera vez* repite lo que el segundo párrafo del capítulo ya fijó con «Setenta y tres veces […] y ninguna vez había faltado». **Corrección**: dejar solo la deducción de Tomás, que es buena y suya: «Un hombre que venía a preguntar si uno se acordaba no dejaba de venir porque sí.»

3. **Recapitulación.** «Le preguntaban, y él no se acordaba de nada, y el año pasaba. Este año nadie había venido a preguntar.» La última oración es la tercera vez que el capítulo dice que no vino nadie (después de «Después no golpeó nadie.» y de la marca 2). **Corrección**: cortar «Este año nadie había venido a preguntar.»; el párrafo cierra mejor en «y el año pasaba».

4. **Negación en serie.** «No se acordaba de haber pensado nada, ni de haber tenido frío, ni de que la luz se moviera.» Tres negaciones de molde, y la escena 2 ya mostró los cuarenta minutos con la luz «más baja y más naranja». **Corrección**: cortar la oración; «Él no los tenía en ninguna parte del cuerpo.» alcanza.

5. **Aforismo sobre el personaje al cierre del párrafo.** «Quien paga lo que debe no debe nada, decía su padre en el mostrador. Tomás pagaba, y la cuenta no se cerraba nunca.» El refrán del padre es la ironía de una línea; la oración siguiente la explica y la convierte en moraleja. Prueba de tapar: sin ella se entiende igual, y mejor. **Corrección**: terminar el párrafo en el refrán.

6. **Negación en serie, segunda vez en tres párrafos.** «Ni de su padre con las manos negras al alba, ni del hombre que pedía ayuda en una lengua que el chico no sabía, ni del chico, que había dado un paso para atrás.» El mismo molde *ni… ni… ni* de la marca 4, y otra vez *manos*. El contenido es lo mejor del tramo (Tomás que se nombra «el chico»); el molde no. **Corrección**: decirlo en positivo y sin manos: *La tierra que se cerró tenía esa noche entera: a su padre negro de tierra al alba, al hombre que pedía ayuda en una lengua que el chico no sabía, y al chico, que había dado un paso para atrás.*

7. **Contraste negado.** «Esa tierra no le hablaba a nadie, y no estaba ahí para acusar ni para perdonar. Se acordaba.» Es el *No X ni Y. Z.* de manual, armado para el oído, con remate de una palabra. **Corrección**: cortar «Esa tierra no le hablaba a nadie, y no estaba ahí para acusar ni para perdonar.»; el párrafo termina en «Abajo, eso estaba igual.»

8. **Tramo de pensar de más (§2.5).** Los párrafos que empiezan «Durante unos años había creído que era la muerte» (104 palabras) y «La tierra que se cerró no se había olvidado de nada de esa noche» (92) son dos párrafos seguidos de reflexión sin acto: 196 palabras, más que las 150 del máximo, y vienen después de dos párrafos de reloj (89 y 91) que tampoco tienen presión. Con las marcas 5, 6 y 7 aplicadas, el tramo queda en unas 150 y se sostiene; si no, hay que fundir los dos párrafos en uno.

9. **Explicación redundante.** «No era la visita. La visita bajaba por la huella, de día, y hacía sonar el guardaganado.» El lector sabe desde la escena 2 cómo llega la visita (el guardaganado que suena, la huella). **Corrección**: dejar «No era la visita.» y cortar la segunda oración.

10. **Recapitulación, cuarta vez.** «Todos esos años habían venido a preguntarle a él.» Es la idea del segundo párrafo, de la marca 2 y de la marca 3. **Corrección**: empezar el razonamiento en el acto nuevo: *Entró y colgó la linterna. El que estaba ahora al pie de la ladera no le iba a preguntar nada.*

11. **Frase que se traba (referente doble).** «Su padre había cruzado ese Brazo sin luces una noche, con él en la proa, y sabía por dónde.» ¿Quién sabía, el padre o Tomás? Lo que importa es que lo sabe Tomás. **Corrección**: *Su padre había cruzado ese Brazo sin luces una noche, con él en la proa. Tomás sabía por dónde.*

12. **Comas apiladas que se traban.** «También atrasaba, menos, pero más que otras noches.» Hay que releerla para ver contra qué se compara cada término. **Corrección**: *También atrasaba, menos que el de la cocina y más que otras noches.*

13. **Cierre igual al del capítulo anterior.** «En el cajón, al fondo, estaba el reloj de bolsillo de su padre, el de tapa de níquel, el único de la casa que Tomás no ponía en hora. Levantó el reloj, puso la carta debajo y lo dejó otra vez encima, con el tiento enrollado. Después cerró el cajón.» Cap-05 cerró con Lucía y el cronómetro del padre en el bolsillo, sin sacar (contexto previo, «Apertura y cierre»). Dos capítulos seguidos cierran en el reloj del padre guardado y sin usar, y este además cierra en guardar un objeto (máximo uno por Parte). El paralelo puede ser buscado, pero leído así parece un tic del libro. **Corrección**: cerrar antes, en la carta sin mandar: *Esperó a que se secara la tinta, la dobló en tres y la dejó sobre la mesa, al lado de la taza del visitante.* El reloj de níquel puede volver en otro capítulo, en otra función.

**DUDA (no cuentan para el techo)**
- «Una voz de Buenos Aires decía «la física del Centro Atómico», decía «Huemul» y decía «marcianos».» Tríada en anáfora. Se defiende porque es lo que un viejo oye de una tele con el volumen bajo, a pedazos. Si se deja, que sea la única tríada del capítulo.
- «Tomás corrió la aguja hasta la hora de la radio. —Usted no tiene la culpa —le dijo al reloj, y cerró la puertita.» La réplica va metida en un párrafo de narración; la raya abre párrafo (hoja de estilo, para el corrector).
- «con la letra inclinada que le habían enseñado en la escuela del pueblo» roza el molde *como le habían enseñado*. Queda porque el dato (la letra de la escuela del pueblo) es de Tomás.
- «Y si buscaban sin preguntarle, lo que él callaba ya no le cuidaba la vida a nadie, ni siquiera a él.» Está cerca de la sentencia, pero es el razonamiento que termina en la decisión de escribir: se queda.

## 2. Tres peores pasajes

1. **El tramo de reflexión de la escena 3**, de «Durante unos años había creído que era la muerte» a «Se acordaba.» Casi doscientas palabras sin acto, con dos series de *ni*, un contraste negado y una moraleja («Tomás pagaba, y la cuenta no se cerraba nunca.»). Tiene la mejor idea del capítulo (la muerte que se lleva las cosas para gastarlas, el tiempo que la ladera guarda) y la entierra en molde. Es lo que haría que un editor marque la página con lápiz.
2. **La panadería, final**: «El caballero había preguntado por la casa, y la casa había salido en la tele al lado de la isla. Una cosa no tenía que ver con la otra. Las dos le habían dejado el mismo frío en las manos.» La escena era limpia y con humor (la panadera, «¿La de Hitler? Esa es la casa de los folletos.»); el narrador entra a explicar la coincidencia y la cierra con una simetría.
3. **El cierre en el reloj de níquel**, porque repite el cierre de cap-05 (el reloj del padre guardado, sin usar) y porque la carta bajo el reloj subraya lo que la P. D. ya dijo con gracia.

## 3. Muletillas

| palabra o giro | conteo | nota |
|---|---|---|
| *venir* (venía, venían, venir, viniera) | 10 | casi todas para decir que el visitante viene o no viene; la idea se repite cuatro veces (marcas 2, 3, 10 y el segundo párrafo) |
| *pregunt-* | 10 | mismo campo; «a preguntar» cierra dos párrafos |
| *nada* / *nadie* | 10 / 7 | negación como remate: «Después no golpeó nadie.», «y nada más.», «Tomás no levantó nada.», «ya no le cuidaba la vida a nadie» |
| *Después* | 8 | abre dos párrafos («Después no golpeó nadie.», «Después fue al de pared.») y cierra el capítulo («Después cerró el cajón.»); dejar uno |
| *mano* / *manos* | 6 | el motivo venía alto y había que rotarlo: «el mismo frío en las manos», «las manos negras al alba», «con las dos manos contra la luz de la cocina», «con un sobre en la mano» |
| serie *ni… ni… ni* | 2 | marcas 4 y 6, a tres párrafos de distancia |
| «Tomás» como sujeto inicial | 24 | ritmo parejo en la escena 3; alternar con oraciones que empiecen por el objeto o el lugar |

## 4. ¿Lo publicarías?

Casi. El capítulo tiene dueño: Tomás mira como lanchero («Su padre atracaba la lancha así. En tierra, Tomás no se lo había visto hacer a nadie.»), oye como un viejo de pueblo («Hablaba un castellano de sílabas enteras, sin comerse ninguna.»), y la escena de la gata es la mejor del capítulo: Tomás que tutea a la gata por primera vez («—¡Salí de ahí!») y después le pide perdón en usted, la taza que tintinea contra el plato sin que nadie nombre el temblor, «—Tiene razón. Son de ayer.». El reloj que corrige para atrás «hasta donde sentía la tarde» y que después resulta cuarenta minutos atrasado es el sistema del objeto mostrado en el cuerpo, sin explicación, a la manera del pasaje S2. Y la P. D. («Al principio pensé que eran los relojes.») es una ironía de una línea que aguanta al lado de Borges. Lo que no publicaría así es lo de alrededor: el narrador no confía en lo que ya mostró y vuelve cuatro veces a decir que el visitante no vino, ata la coincidencia de la panadería, y en la escena 3 se pone a pensar en moldes (*ni… ni… ni*, *no X. Z.*, la moraleja). Son trece cortes, casi todos de una oración; hechos, el capítulo pasa a 7 sin cambiar una escena.

## 5. Para las lecciones

- **Decir una vez lo que la escena ya fijó.** Si el párrafo de apertura establece un hecho («Setenta y tres veces […] y ninguna vez había faltado»), las escenas siguientes lo usan con un acto (la taza servida, el guardaganado), no lo repiten. Antes de cerrar un capítulo, rastrear la idea central y dejar una sola formulación.
- **La reflexión de un viejo, en positivo y terminada en el refrán.** Cuando el personaje piensa, se dice lo que la cosa es («Lo que la ladera le cobraba se lo guardaba.»), no lo que no es; y si el pensamiento llega a un refrán o a una ironía, el párrafo termina ahí, sin la oración que lo explica.
- **Rotar el cierre entre capítulos.** Si el capítulo anterior cerró en un objeto guardado, este cierra en un acto, una réplica o un sonido; el reloj del padre no es la firma de todos los finales.

ANCLAS: 5=5 ref=9
PUNTAJES: prosa=5
VEREDICTO: VUELVE
