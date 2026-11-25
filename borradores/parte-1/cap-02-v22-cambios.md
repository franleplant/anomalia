# cap-02 v22: cambios (modo 2, revisión dirigida)

Base: v21 (copia en v22). Edición pasaje por pasaje, sin reescribir escenas. `libro.py diff cap-02 v21 v22`: 16 % de palabras cambiadas, 2.946 → 2.701 palabras (ficha: 2.600; 104 %).

## Pendientes de `informes/pendientes.md` que resuelve esta versión

- **«cap-02: verificación de la alfa, ALTA 3: salen el párrafo que explica la escalera (de «Capitán. Un ladrón le habría dicho señor, o nada.» a «había una lata»), «Ahí paró la cuenta.» y «—Por eso.». La escena ya lo muestra con «Disculpe, capitán». · trama, sin juez»**. En v21 ya no estaban el párrafo ni «—Por eso.». Sale «Ahí paró la cuenta.» (párrafo entero). La cuenta termina en «Malena.» y lo que sigue es el acto: el número de la guardia, que no marca. RESUELTO.
- **«cap-02: CORREGIR sin resolver (2, ver borradores/parte-1/cap-02-v15-mecanico.md) · cerrado-con-pendientes»**. Los dos estaban en la misma oración: «Dio un paso atrás, fuera del alcance de Pedro, y se quedó firme, con la vista en un punto por encima de su cabeza.» → «Dio un paso atrás, fuera del alcance de Pedro, y se puso firme, con la vista al frente.» Salen el posesivo con el cuerpo (1.4) y *se quedó* como pausa (6.2). «Se puso firme» y «vista al frente» son las voces de mando que Pedro conoce; tampoco copian el «Se había cuadrado» de la voz ancla. RESUELTO.
- **«cap-02: CORREGIR sin resolver (2, ver borradores/parte-1/cap-02-v21-mecanico.md) · cerrado-con-pendientes»**. RESUELTO.
  1. «Lo despertó un crujido arriba: la tabla floja, delante del ropero. Sonaba así solo cuando alguien cargaba todo el peso sobre ella.» → «Abrió los ojos con frío en la cara. Arriba había crujido la tabla que de chico salteaba.» Cambian el sujeto, el orden y el acto. La tabla paga la línea de la escena 2 («salteando la tabla que crujía en el cuarto de los abuelos»).
  2. «Pedro dejó los zapatos debajo de la silla y cruzó la cocina en medias hasta el primer escalón.» → los zapatos salen de la acción y pasan a cuando se acomoda para dormir («Se sacó los zapatos y se durmió con la campera puesta.»). En la acción: «Pedro se levantó sin arrastrar la silla y cruzó la cocina en medias hasta el pie de la escalera.» También salen dos ecos que el v15 marcó como DUDA: el teléfono «levantado hacia los escalones de arriba» pasa a «Pedro alumbró los escalones con el teléfono.», y «El teléfono había quedado con la linterna para arriba» pasa a «Desde el piso, la luz del teléfono lo alumbró de abajo».

## Para continuidad: anclas del ledger que cambian (O-16)

Las dos salen por los pendientes de arriba, que lo mandan. Hay que corregir el ledger en el mismo paso:
- **P-152**: el ancla «Ahí paró la cuenta.» ya no está, por la ALTA 3. Queda «Nadie de la Armada se había acordado de esa lata en ochenta años.», que es la otra ancla y sigue igual. La cuenta deja de estar en «La administradora. La inmobiliaria. Malena.» y pasa a «¿Quién sabía que la vendía? La administradora, la inmobiliaria y Malena.»
- **P-141**: el ancla «se quedó firme, con la vista en un punto por encima de su cabeza» pasa a «se puso firme, con la vista al frente» (CORREGIR de v15). La otra ancla, «Disculpe, capitán.», sigue igual.

Comprobé las demás anclas de cap-02 contra v21 con las funciones de `libro.py` (`anclas_de`, `esta_en`). Están todas en v22.

## Cambios por nota, en orden de impacto

**Cierre (thriller 1 y 11.1; literario 1; editorial 27).** «Guardó el teléfono. Lo volvió a sacar…» / «Bajó hasta el párrafo de la investigadora.» / «Se llamaba Lucía Etchart.» → «El número de la guardia estaba entre los favoritos del teléfono, debajo de Malena. Pensó en cómo sonaría el parte leído en voz alta en la Base. En lugar de llamar, abrió la revista de su hija. Leyó la nota entera, parado frente al ropero vacío, hasta el párrafo de una tal Lucía Etchart, la investigadora que no había querido hablar.» Así el capítulo no cierra en una frase hallada, como cap-01: cierra en la mitad de un acto, con el nombre adentro de la oración. Se cumple el gancho de la ficha (la última línea es el acto de leer). También salen el par guardar y sacar (5.3) y el eco *guardia / guardia / Guardó*.

**La cuenta (thriller 3; editorial 26; ALTA 3).** Sale «Ahí paró la cuenta.». La tríada de fragmentos pasa a una sola oración: «La administradora, la inmobiliaria y Malena.»

**La lata en Los Tilos (thriller 5 y 11.2).** «el estante de arriba seguía vacío desde la mañana. El pañuelo con su nudo y el papel doblado en cuatro seguían en la campera.» → «La puerta del ropero estaba abierta y el estante de arriba, vacío: la lata estaba en Los Tilos, en la pieza de su padre. Pedro se tocó la campera. El pañuelo y el papel estaban ahí.» Es el dato de dónde está la lata (beat 11), sin el razonamiento que sacó la alfa. Sale el par *seguía / seguían* (editorial 25) y el tercer «doblado en cuatro» (literario).

**El reloj y la astilla (editorial, peor pasaje 1, marcas 15 y 16).** Sale la mirada al reloj sin motivo justo antes de tocar la astilla. Ahora el reloj entra cuando Pedro apoya la lata, y con un motivo suyo: «…la puso sobre la mesada, debajo del reloj de su madre. Antes de la merienda de Los Tilos le sobraba tiempo: el minutero estaba justo encima de una raya.» Además, la merienda queda sembrada para la transición. Sale «Pedro miró el reloj y después la astilla.» (*X y después Y*, tercer *miró*): el párrafo abre en «Para él habían sido dos segundos.».

**La racionalización del sueño (thriller 6).** «…como en las guardias de cadete, cuando uno cabeceaba de pie contra un mamparo y se despertaba con el cuerpo ya andando. Había dormido mal toda la semana.» → «…como en las guardias de cadete. Había dormido mal toda la semana.» El ancla de P-115 queda.

**El decreto (thriller 2; literario; DUDA del editorial).** Sale la línea del narrador «En febrero un decreto había disuelto la obra social militar…». La TEXTURA de la ficha pasa a la réplica de la administradora: «Nosotros entendemos lo del decreto y la obra social de ustedes, de verdad.»

**La apertura (literario 2; editorial 1).** «Pedro lo leyó con el pelo todavía mojado. Venía del agua. […] el mar estaba más tibio que el viento de la salida. Todavía tenía sal en las cejas.» → «Pedro lo leyó con sal en las cejas. […] en abril el agua estaba menos fría que el viento de la salida.» Lo mojado se dice una vez y *tibio* queda para la astilla. Las anclas de P-039 y P-040 quedan.

**El trámite (literario; editorial 2).** «Firmó el compromiso privado de pago con el poder abrochado atrás, en cada hoja, y ella le dio una copia con el sello de la residencia.» → «Firmó el compromiso de pago con el poder abrochado atrás.» Se queda la corrección del número con la birome de ella. Por eso, en el pasillo, «la copia del compromiso doblada» pasa a «el compromiso doblado».

**La casa en la garantía (literario 3; DUDA del editorial; el thriller pide no cortarla).** Sale «Dos plantas, ladrillo,». Quedan los datos de más que pide la ficha (el abuelo y la cocina al norte), que son el tic de Pedro.

**La puerta de la pieza (editorial 4; literario).** «Pedro miró la puerta de la pieza. Estaba entornada; adentro estaba la tele […] radiador […]» → «La puerta de la pieza estaba entornada. Adentro estaba la tele prendida sin volumen, y su padre, de espaldas, frente a la ventana.» Salen el radiador, la pausa de postura y el eco entre capítulos «con la silla vuelta hacia la ventana» (`informes/repeticiones.md`, citado en el mecánico de v15).

**El cuaderno de Rosa (editorial 3).** La cadena de cuatro gestos pasa a «Rosa le pasó las hojas con el pulgar hasta la última entrada:».

**El día de la escena 2 (thriller, literario, editorial).** «Malena llegó antes que él.» → «El domingo, Malena llegó antes que él.»

**Escena 2, oraciones de más (editorial 5, 6, 7, 8, 9 y 14).** Salen «Adentro olía a encierro y a sal», la persiana que golpea (nadie la usa), «En seguida se le pasó.», «, donde ella no lo siguiera» y «Él tenía el papel doblado en la mano.». «Pedro no la volvió a poner en la bolsa.», que tenía un error de lectura (la olla nunca estuvo en la bolsa), pasa a «Pedro la dejó donde estaba.».

**La lata (editorial 10; DUDA de la foto).** «con el pelo atado y los ojos chicos por el sol. La sacó. Había un pañuelo anudado y, en el fondo, un papel…» → «con el pelo atado. En el fondo, debajo de la foto, había un pañuelo anudado y un papel…». Sale el detalle de catálogo (literario, imagen) y la foto se queda en la lata: así Javier la saca de ahí en el *deck* sin salto de continuidad. Las anclas de P-063 y P-116 no se tocan, así que el molde del inventario se aprieta pero no se rehace.

**La firma (editorial 11 y 12; mecánico de v21, párrafos que empiezan igual).** «Pedro miraba la otra firma, abajo a la izquierda, la del testigo.» → «A la izquierda estaba la firma del testigo.» «con la letra apretada del oficial» → «con la letra del oficial», porque «apretada» es la letra de Raúl en cap-01.

**El papel y la foto (editorial 13; literario).** «De la mochila sacó la regla […]. Levantó el teléfono.» → «Puso al costado la regla de plástico, paralela al borde, y apuntó el teléfono.» Así salen el doble *sacó* y el doble *levantó*. «Lo dobló por sus dobleces, en dos y en cuatro. Su padre le había sacado así un papel de las manos, una tarde, en esa misma casa.» → «Lo dobló por sus dobleces. Así le había sacado su padre un papel de las manos, cuando él era chico.»

**Recibo / papel (literario).** «Pedro se guardó el recibo en la campera» → «el papel», para que no se confunda con el compromiso.

**La casa helada (editorial; literario).** «Se le veía el aliento. Tenía las manos frías desde el agua de la mañana.» → «La casa estaba helada, y se le veía el aliento.» Se dice una vez y con su causa, como pide la ficha («tibia en una casa helada»).

**El *deck* (editorial 17, 18 y 19; literario; mecánico de v15).** «A la hora de la merienda…» se pega al párrafo siguiente, porque ya era un párrafo de una línea. «Seguía mirando por encima del hombro de Pedro…» sale (*seguía* sin cambio, y eco de «por encima del hombro de Pedro» de la escena 2). El mar que no se ve pasa a una cláusula: «que desde ahí no se veía». «Su padre apretó más, con la mano abierta.» → «Su padre apretó más.». «Su padre metió la otra mano en la lata sin mirar, buscó entre los papeles y sacó la foto de Amparo.» → «Su padre buscó con la otra en la lata, sin mirar, y sacó la foto de su madre.»: el nombre de pila era del narrador y no de Pedro (5.2). «Pedro juntó las puntas de la tela por afuera, sin tocar la astilla, hizo el nudo y se guardó el pañuelo.» → «Pedro anudó el pañuelo sin tocar la astilla y se lo guardó.»: sale la fórmula repetida de la cocina.

***Carallo* (DUDA del editorial; `estilo.md` 6.4: réplica que repite tal cual la del otro, 0 en el libro).** «—*Carallo* —dijo su padre» → «—*Carallo*, cabo —dijo su padre». Se queda el momento que los tres lectores marcan como el mejor del capítulo, pero ya no es una réplica copiada: Javier le dice «cabo» a su hijo, como fija `personajes.md`.

**«Cortó.» (literario; editorial).** → «—De prensa del Centro —dijo Malena, y cortó.» Ahora se sabe quién corta y sale un párrafo de una línea. El ancla de P-084 queda.

**La noche (literario; 5.8, gesto de guardia de Pedro uno por capítulo).** Sale «La única salida que le quedaba a la espalda era la escalera, y arriba no había nadie.». Se queda la silla de cara al patio, que prepara «había pasado al lado de su silla».

**La pelea (editorial 20 y 21).** Dos pares de oraciones cortas pasan a una: «Pedro subió, y a mitad de camino oyó los pasos: el otro bajaba a ciegas, a la carrera.». Para que se entienda cómo pasa por una escalera donde no caben dos: «Pedro dio de espaldas contra la pared, y el otro pasó apretándolo contra el revoque, que le raspó la nuca.». Quedan cortas las oraciones del golpe, con «Pedro se plantó en el medio.» (ancla de P-134) y el hombro en el esternón.

**El intruso a la luz (editorial 22; mecánico, dos listas de tres).** «la luz le dio en la cara desde abajo: la cara ancha, el pelo gris cortado al ras, guantes de cuero. Tendría su edad.» → «Desde el piso, la luz del teléfono lo alumbró de abajo: un hombre de su edad, el pelo gris cortado al ras, guantes de cuero.» Salen *cara* dos veces y la oración de la edad. Queda una sola lista de tres en el capítulo, la de la cuenta. El ancla de P-079 queda.

**La persecución y la cerradura (editorial 23 y 24).** «a tiempo de ver una sombra pasar por arriba de la medianera» → «Cuando llegó al fondo, la medianera estaba vacía.» El «pasto helado» de abril pasa a «pasto mojado». «Alumbró la cerradura del patio. El cilindro estaba entero, sin una marca, y la lengüeta entraba y salía.» → «La cerradura del patio no tenía una marca.» (2.4, procedimiento de manos). «Pedro se levantó y lo siguió» → «Pedro se paró y lo siguió», para no repetir el «se levantó» del despertar.

**Administradora.** «—Por eso mismo.» → «—Justamente.» (*Por eso* como réplica, una vez por Parte; ya aparece en cap-03 y cap-05).

## Notas que no atendí, y por qué

- **«De su padre constaba una sola cosa, que había estado ahí, mirando.»** (editorial 12: cortar). Queda. Es ancla de P-003, y el thriller y el literario la ponen entre lo mejor del capítulo («Qué funcionó», «Mejores frases»).
- **«El hombre había abierto con llave.»** (literario y editorial: conclusión explicada). Queda porque es ancla de P-159. Al cortar el procedimiento del cilindro, la oración ya no repite lo anterior: lo cierra.
- **«Alguien se tiene que acordar por él, y yo no doy abasto.»** (literario: Rosa dice la función del cuaderno). Queda porque es ancla de P-056, y el editorial la salva por «no doy abasto».
- **El inventario de la lata en molde** (editorial 10). Lo apreté sin rehacerlo, porque «entre ellos el lomo de un manual. No lo desató.» y «Debajo estaba la foto de su madre a los veinte, en el muelle» son anclas de P-063 y P-116.
- **«torcida, cayéndose hacia la derecha, con la jota más larga que el resto»** (DUDA del editorial: imagen ya usada en cap-00). Queda. Es el pago y el reconocimiento que pide la ficha (beat 5), y el thriller lo marca como el mejor momento de memoria.
- **«Es mi padrino, Pedro.» / «Y es mi casa.» / «Es la casa del abuelo.»** (DUDA: simetría). Queda. Está en diálogo, se tolera, y la primera es ancla de P-153.
- **«Rosa levantó la vista del cuaderno y lo miró a él.»** (mecánico de v15, DUDA). Queda: lo mirado es el dato (Rosa caza la mentira), y el thriller lo pide así.
- **«Su padre lo miró hacerlo con la foto contra la manta.»** (cierre en mirada, uno por Parte). Lo dejo para la cuenta de la Parte; desde este capítulo solo no se puede contar.
- **«Afirmativo»** (uno por Parte). Lo pide la ficha (beat 4) y es ancla de P-040. Lo dejo para la cuenta de la Parte.
- **Cómo pasa el intruso al lado de Pedro dormido** (thriller, «Dónde me perdí»). Sin cambio. La ficha dice que en esta escena el objeto no tiene ninguna regla, así que no pongo una señal de tiempo perdido.
- **Malena: «Para que después no digas que no te pregunté.»** (literario, roza la explicación). Queda: es su manía de anunciar la grabación y sigue a «Te estoy grabando, eh.» (ancla de P-050).
- **Anotar el número de prensa en el dorso del recibo** (cierre que propone el literario). No lo agrego. La ficha pide que la última línea sea el acto de leer, y el número de prensa ya lo dijo Malena en la llamada.

## Problemas

Ninguno de trama. Para continuidad: actualizar en el ledger las anclas de P-141 y P-152 (ver arriba), y anotar que la foto de Amparo ya no sale de la lata en la casa (antes «La sacó.»).
