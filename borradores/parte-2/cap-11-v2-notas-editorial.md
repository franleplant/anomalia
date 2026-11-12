# Notas del editor editorial: cap-11 v2 («Cumplió»)

Lectura a ciegas. Leído: `biblia/rubrica.md`, `biblia/referencias-humanas.md`, `biblia/estilo.md` §2, §4 y §6, `.trabajo/contexto-previo-cap-11.md` y `borradores/parte-2/cap-11-v2.md`. No hay informe `-mecanico.md` para esta versión.

**Anclas, antes de leer.** Ancla de 5 limpia: prosa 5 (ritmo parejo, cada oración del mismo molde, *se quedó mirando la pantalla mientras los números empezaban a aparecer, uno por uno* es cierre de catálogo). Ancla de 5 cargada: prosa 5 (el inventario de bolsillos y *una silla resignada* se releen; la frase final se traba). Referencias: Borges B3 (Emma Zunz) prosa 9; Sanderson S3, en la traducción, prosa 8 (*Él ladeó la cabeza, como pensativo* es de manual, también en un humano).

**Extensión y densidad.** 3.686 palabras con el título. Marcas claras: 16 (abajo, numeradas M-1 a M-16; las DUDA no cuentan). Densidad: 16 / 3,69 = **4,3 marcas cada 1.000 palabras**. Pasa de dos cada mil: el techo de `prosa` es 5.

**Alertas de `libro.py metricas`, en el texto.**
- *oracion_media↓, parrafo_media↓, parrafo_cv↑, dialogo↑*: no son un problema. El capítulo es de diálogo y el diálogo es lo mejor que tiene (Rosa, Malena, Olaciregui suenan distintos). Los párrafos cortos alternan con bloques de 80 a 110 palabras; la variación es buena.
- *similes_1k↓, mente_1k↓*: tampoco. Que el narrador no compare ni piense de más es lo que pide la guía; el único símil narrativo («como miraba a los médicos nuevos de la residencia, a ver cuánto duraban») es bueno y de oficio.
- *lexico_1k↓*: sí se nota, y es el problema real del capítulo: la narración entre réplicas se apoya en los mismos cuatro verbos de postura (*se dio vuelta*, *levantó la cabeza*, *se paró*, *dio vuelta la hoja*) y en el viento como transición. Ver Muletillas.

## 1. Marcas de IA

**M-1. Inventario de apertura** (2.3; primer tercio).
«A la izquierda, el cuaderno de tapa azul, abierto, con la birome verde en el lomo. A la derecha, la planilla de Lucía y un lápiz. En el medio, sobre el pañuelo de su padre desatado por las cuatro puntas, la astilla.»
Tres oraciones del mismo molde (lugar, coma, objeto) que ordenan la mesa como un plano. Lo único que la escena usa es la astilla sobre el pañuelo. Corrección: *Rosa había arrimado la mesa a la ventana. En el medio, sobre el pañuelo de su padre desatado por las cuatro puntas, estaba la astilla.* El cuaderno y la planilla entran cuando alguien los toca (ya entran: Rosa le acerca el cuaderno, Lucía acerca la planilla).

**M-2. Sin anclaje de día al abrir** (2.4, claridad; primer tercio).
El capítulo anterior termina el sábado al alba en Bariloche; este abre en Los Tilos y el lector deduce que es domingo recién en «este sábado lo había pasado entero en la ruta», en el cuarto párrafo. Corrección: una frase de tiempo en la primera oración: *El domingo, Rosa había arrimado la mesa a la ventana.*

**M-3. Frase de efecto con negación de remate** (6.2, 6.4; primer tercio).
«Lucía esperó el resto. No había resto.»
La réplica de Pedro («y él me decía señor») ya cierra la cosa; la oración siguiente la subraya con un juego de palabras de molde. Corrección: borrar «No había resto.» y dejar *Lucía esperó.* o pasar directo a «—Póngase el cinturón —dijo Pedro.»

**M-4. El mismo molde, otra vez** (6.2, ritmo; segundo tercio).
«Pedro esperó la pregunta por la escalera. No vino.»
Segunda vez en el capítulo que alguien espera algo y el narrador remata con lo que no llega (y la tercera variante, «Ella no preguntó por qué.», está unas líneas más abajo). Corrección: borrar «No vino.»; si hace falta que Lucía calle, que lo haga con un acto (*Lucía se puso en puntas de pie…* ya es ese acto).

**M-5. Anticipo que le roba el golpe a la escena** (2.6; segundo tercio).
«El cuarto de los abuelos crujió cuando entraron, en el mismo lugar de siempre, delante del ropero.»
El crujido es el descubrimiento de la escena («—Por esto lo oyó.»), y el narrador lo da antes y además le pone «en el mismo lugar de siempre». Corrección: borrar el crujido de la entrada: «Pedro abrió la puerta del ropero. Adentro no había nada. Olía a cedro.» El piso cruje una sola vez, bajo el pie de Lucía.

**M-6. Contraste negado** (6.2; segundo tercio).
«No era el sedán blanco. Era alguien que se había estacionado para ver y para irse rápido.»
Corrección: decir el hecho de una vez, con el ojo de Pedro: *Se había estacionado para mirar y para irse rápido.* (que no es el sedán blanco ya lo dice la patente, más adelante).

**M-7. Frase hecha** (emoción de manual; segundo tercio).
«Lucía se paró en seco en la vereda y le habló a la espalda.»
*Pararse en seco* es de cualquier novela. Corrección: *Lucía se paró en la vereda y le habló a la espalda.* (y ver M-8).

**M-8. Simetría: «le habló a la espalda» dos veces** (simetrías; segundo tercio).
«Lucía se paró en seco en la vereda y le habló a la espalda.» / «Malena le habló a la espalda.»
Las dos mujeres se abordan igual con veinte líneas de diferencia; suena a espejo armado. Corrección: la segunda, *Malena la siguió hasta la puerta del pasillo.* o directamente la réplica.

**M-9. Plan contradictorio** (claridad; segundo tercio).
«Lucía afuera, con él, hasta la tarde. Malena en la cocina, con él solo, el tiempo de mirar los memos.»
Pedro no puede estar afuera con Lucía hasta la tarde y solo con Malena a las once. Un lector lo relee. Corrección: *Lucía afuera hasta la tarde; él con Malena en la cocina, el tiempo de mirar los memos. Antes, la casa del Puerto, con Lucía.* Y la pregunta «—¿No íbamos al puerto?» tiene que tener un antecedente (que él lo haya dicho) o cambiar a *—¿No íbamos a dar una vuelta?*.

**M-10. Explicación del silencio** (explicación redundante; último tercio).
«Pedro conocía ese silencio desde los noventa: era el de los despachos, el que dejaba que el otro llenara el hueco.»
La escena lo muestra en la línea siguiente: Pedro llena el hueco. Corrección: *Pedro conocía ese silencio desde los noventa.* y que el párrafo siguiente haga el resto.

**M-11. Diálogo-recapitulación** (2.6, diálogo-exposición; último tercio).
«Hay una investigadora del Centro Atómico de Bariloche —dijo—. La de la nota de Malena. Un juez federal le allanó el laboratorio por una faja que cortó. La CNEA la suspendió y le pararon el concurso, que lo tenía ganado.»
Cinco hechos que el lector ya vio, en fila, dichos por un personaje que no habla así. Lo que importa de la escena es que Pedro le da a Olaciregui todo eso. Corrección: resumirlo en narración y quedarse con la única línea nueva: *Le contó el allanamiento, la suspensión y el concurso en tres frases. —La siguen. Gente que se viste como Informaciones, o que es de Informaciones. Uno la agarró en el estacionamiento de un supermercado.* Lo de «Pedro frenó ahí» se conserva.

**M-12. Recapitulación del auto** (2.6; último tercio).
«Tenía la misma posición: la trompa hacia su puerta y la avenida libre detrás.»
Repite casi palabra por palabra la descripción del lunes («La trompa miraba a la puerta de la casa, y detrás le quedaba la calle libre hasta la esquina»). Corrección: *Estaba parado como el del lunes.*

**M-13. El acto con su explicación** (6.2; último tercio).
«Pedro la anotó debajo, en la panadería, entre el mostrador y la vidriera, y compró pan para tener la bolsa.»
El pretexto se entiende solo, y además el lector lo cobra cuando Lucía le saca la bolsa de la mano. Corrección: *…y compró pan.*

**M-14. Gesto de manual** (6.2; último tercio).
«Olaciregui lo escuchaba con la cabeza un poco inclinada, sin mirar a otro lado.»
Es *ladeó la cabeza* con otra ropa, y el capítulo ya gastó su cupo de gestos de cabeza («dijo que sí con la cabeza», «negó con la cabeza», «no bajó los ojos»). Corrección: *Olaciregui lo escuchaba sin mirar a otro lado.*

**M-15. Imagen de catálogo en el clímax** (detalle genérico; último tercio).
«La ventana de la cocina era un rectángulo amarillo en la fachada oscura, y adentro, inclinada sobre la mesa, estaba Lucía, con el pelo corto y el lápiz en la boca.»
El rectángulo amarillo en la fachada oscura está en todos los thrillers. El lápiz en la boca es de este libro; el resto no. Corrección: *Arriba, en la única ventana prendida, Lucía estaba inclinada sobre la mesa con el lápiz en la boca.*

**M-16. Paralelismo de remate que el párrafo siguiente ya hace** (cierre con frase de efecto; último tercio).
«Desde la vereda se la veía entera. Desde cualquier auto de enfrente, también.»
El párrafo que sigue («No podía ver adentro de ninguno.») dice lo mismo con un hecho. Corrección: borrar «Desde cualquier auto de enfrente, también.»; el miedo llega por la fila de autos y por «—Apague la luz.»

**Además, en serie (cuenta como una marca dentro de M-14 y Muletillas, no se suma):** el bloque final tiene tres *levantar la cabeza / los ojos* en quince líneas («Levantó los ojos hacia el edificio», «Levantó la cabeza.», «levantó la cabeza»). Corrección: borrar el «Levantó la cabeza.» de Pedro; ya está mirando la ventana.

### DUDA (no cuentan para el techo)
- «Pedro pensó lo mismo. La isla del lago, la del lote, la que la tele había pasado toda la semana con la foto de Lucía al lado.» Tres apósitos en serie; se lee rápido, pero es una tríada. Podría quedar en *La isla del lote, la que la tele había pasado toda la semana con la foto de Lucía al lado.*
- «Pedro sabía adónde: el teléfono del office, la médica de guardia, la planilla de incidentes.» Lista de tres, pero trabaja: Pedro se equivoca y Rosa vuelve con fotocopias. Se queda si nadie la subraya después (nadie lo hace).
- *Le preguntó si comía. Le preguntó si Rosa seguía en el turno de la noche. Le preguntó si al viejo…* Anáfora en tres, pero la del medio es la que da miedo y la serie la esconde. Funciona; se marca para que no se vuelva recurso.
- «Rosa también lo sabía.» Simétrica con la oración anterior; aceptable porque prepara la mirada entre Rosa y Pedro.
- «Desde la vereda de enfrente se veía la ventana del cuarto de los abuelos, arriba, y en la ventana, el ropero abierto y vacío.» Cierre callado sobre un objeto; está bien escrito, pero es el recurso que la Parte solo tiene una vez. Que lo decida quien lleve la cuenta.
- «Lucía le sacó la bolsa del pan de la mano y la abrió.» La bolsa del pan ya fue imagen en cap-10 (el guante). Si es rima, está bien; si no, cambiar el objeto.
- «—Tres domingos —dijo Rosa» no se entiende a la primera (¿tres domingos sin venir? ¿con la astilla?). Una palabra más lo aclara.

## 2. Tres peores pasajes

1. **La recapitulación por teléfono** (M-11): «Hay una investigadora del Centro Atómico de Bariloche —dijo—. La de la nota de Malena. Un juez federal le allanó el laboratorio por una faja que cortó.» Es la escena más peligrosa del capítulo (Pedro le entrega a Lucía al enemigo sin saberlo) y está escrita como un resumen para el lector. El peso dramático tendría que estar en lo que Pedro elige contar y callar, no en la lista.
2. **El tic de lo que no llega** (M-3, M-4): «Lucía esperó el resto. No había resto.» y «Pedro esperó la pregunta por la escalera. No vino.» Dos veces el mismo truco de cierre en el primer tercio y medio; es exactamente la frase que un lector de editorial subraya como de máquina.
3. **El cierre de la vereda** (M-15, M-16): «La ventana de la cocina era un rectángulo amarillo en la fachada oscura» y «Desde cualquier auto de enfrente, también.» El final («—Apague la luz.») es muy bueno, y lo que lo precede lo debilita con una imagen de catálogo y una frase de efecto que dice lo que el lector ya siente.

## 3. Muletillas

| giro | veces | nota |
|---|---|---|
| *(se) dio vuelta* (cuerpo, hoja, teléfono) | 8 | cinco de cuerpo: «Javier no se dio vuelta», «Rosa se dio vuelta primero», «Malena se dio vuelta», «se dio vuelta hacia Lucía», «no se dio vuelta» (el del auto) |
| *levantó la cabeza / la vista / los ojos* | 5 | tres en el último bloque |
| gesto con la cabeza (*dijo que sí*, *negó*, *inclinada*, *giró*) | 4 | uno por capítulo es el cupo de manual |
| *viento* como transición o marco | 6 | «el viento había rotado al sur», «El martes amaneció con viento del sudoeste», «El miércoles llovió de a ratos, con viento del sur, y a la noche rotó», «con el viento del mar en la cara», más dos en diálogo; tres aperturas de tramo seguidas con el parte del viento |
| *se paró* | 4 | |
| esperar algo + remate negado (*No había resto*, *No vino*, *Ella no preguntó por qué*) | 3 | |
| *le habló a la espalda* | 2 | |
| *abajo del brazo* (la carpeta de Malena) | 2 | |
| *al paso* | 2 | |

## 4. ¿Lo publicarías?

Con una vuelta de corrección, sí. El capítulo tiene lo que muchos manuscritos no: personajes que se reconocen por cómo hablan y escenas que giran. Rosa es lo mejor («—No las pidió nadie —dijo Rosa.»; el sobre que le da a Lucía mientras mira a Pedro), Malena suena a Malena («—Esta fotocopiadora agranda. La medí.»), y el humor de Lucía es suyo y corto («—Yo no estoy —dijo.», «—Mide bien su hija —dijo.»). «—Déjela —dijo Pedro.» es una decisión con costo, y el costo llega a la mañana siguiente en una línea («llamando al cabo»). Olaciregui está muy bien dosificado: «Olaciregui se abotonó el último botón del sobretodo, que ya estaba abotonado.» y «Pedro no le había dicho dónde estaba.» hacen el trabajo sin adjetivos. Lo que me haría devolverlo hoy es la capa narrativa entre réplicas: los remates negados, el contraste negado, el resumen por teléfono, las posturas repetidas (*se dio vuelta*, *levantó la cabeza*) y un cierre que se cubre con una imagen de catálogo justo antes de su mejor línea. Son dieciséis arreglos de una frase cada uno; ninguno toca la estructura.

## 5. Para las lecciones

- **Terminar en la réplica.** Cuando un personaje dice algo que cierra («y él me decía señor»), la oración siguiente es un acto o un corte de escena, nunca un comentario sobre lo que no vino después.
- **Entre réplicas, un acto con lo que se tiene en las manos.** En lugar de *se dio vuelta*, *levantó la cabeza*, *se paró*, dar un acto que haga algo (Malena mide con la regla, Rosa busca con el pulgar mojado: esos funcionan).
- **Lo que el lector ya vio, en narración y en una frase.** Si un personaje tiene que contarle a otro lo que pasó, se resume (*Le contó el allanamiento en tres frases*) y la escena se queda con lo que elige callar.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
