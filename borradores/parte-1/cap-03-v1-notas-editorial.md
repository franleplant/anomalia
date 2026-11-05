# cap-03 v1 — notas del editor editorial

Lectura a ciegas de `borradores/parte-1/cap-03-v1.md` («El tercer plato»). Contexto: solo `.trabajo/contexto-previo-cap-03.md`. No hay informe `-mecanico.md` para esta versión.

**Ancla de 5, puntuada antes de leer el capítulo**: prosa 5 (limpia, pareja, de nadie; cada oración cierra prolija y el detalle no tiene jerarquía). **Referencias humanas**: B1 (Borges, «Deutsches Requiem») 9; S3 (Sanderson, traducción) 8, por la traducción plana (*Él ladeó la cabeza, como pensativo*). La más baja: 8.

**Palabras del capítulo**: 4.746 (sin el título).
**Marcas claras** (las que borraría o cambiaría; las DUDA no cuentan): 19. **Densidad: 4,0 por cada 1.000 palabras**, por encima de dos cada mil: `prosa` no pasa de 5.

Juicio general antes de la lista: es el capítulo mejor escrito que me tocó leer de este libro por el olfato, no por la cuenta. Hay escenas con dueño (la cena entera, el banco con Gastón, el corte en la sierra) y una ironía que funciona sin pedir permiso. Lo que lo baja es una capa fina y constante de frases de taller: el narrador que explica lo que la escena acaba de mostrar, recapitulaciones para el lector en los momentos de tensión, dos comparaciones de molde que no son del oficio de Lucía y un puñado de cierres armados para el oído.

## Alertas de `libro.py metricas`, miradas en el texto

- **oracion_media↓, oracion_cv↑, parrafo_media↓, parrafo_cv↑, dialogo↑**: el capítulo es de diálogo en tres de sus cinco escenas, y la dispersión la explica casi entera un solo párrafo de 335 palabras (la cena, «Lucía buscó algo para decir sobre la combustión del gas…») rodeado de réplicas de una línea. El contraste está ganado: no es problema. Sí es problema la tirada de declarativas del mismo molde en la última escena («El usuario era el suyo. La muestra era S-114, y el archivo se llamaba S114_perfil_04. El número seguía a los de ella.»), que es donde el ritmo corto se vuelve lista (ver marca 19).
- **similes_1k↓**: correcto para Lucía, que no compara como un poeta. No es problema. Lo que sobra no son símiles sino dos comparaciones de molde *como se* (marcas 5 y 6).
- **lexico_1k↓**: se nota. La palabra culta y el adjetivo inesperado están concentrados en la primera página (la licitación del vasito, «venerable», la chapa «que el óxido había vuelto discreta») y después el registro borgeano se apaga; en la cena y en el laboratorio del miércoles no hay una sola palabra que no diría cualquier narrador. Falta además la cautela erudita (ver «Dosis»).

## 1. Marcas de IA

Primer tercio (escenas 1 y 2)

1. «Lo dijo desde la puerta, y la puerta quedó abierta.» — **Cierre de párrafo con frase de efecto y simetría**: la anadiplosis de *puerta* y la puerta abierta como símbolo cierran la escena de Kreimer; además repite el «Kreimer lo dijo desde la puerta» con que abre el capítulo (y el «desde la puerta» de Kreimer en cap-01). **Corrección**: borrar la oración entera; el párrafo anterior termina en *Bien.*, que es mejor cierre. Si hace falta el portazo, que sea un hecho: *Se fue con el vasito vacío.*
2. «Era una nota correcta, de las que pide cualquier servicio a medida, y lo que callaba lo callaba por método.» — **Explicación redundante y aforismo**: el documento ya dice «Antecedentes: no se informan, para no condicionar la medición.»; el narrador lo repite y lo cierra con un quiasmo sentencioso. **Corrección**: borrar la oración; el párrafo empieza en *La caja entró en la bolsa del correo interno…*, que tiene la ironía del portero y no necesita prólogo.
3. «Si es el instrumento, el instrumento sabe hacer capas. Si es la muestra, la muestra es imposible.» — **Simetría de molde que se repite en el capítulo**: el par condicional *Si X, Y. Si Z, W.* vuelve en Kreimer («Si les escribe alguien de acá… Si te dan lo mismo… Si te dan lo de siempre…») y en Lucía delante de la estufa («Si el caño de afuera está sano, se va al patio. Si tiene una fisura, lo respirás vos»). Tres veces el mismo andamio, en dos bocas. **Corrección**: dejar el de la estufa, que es el que hace trabajo (es Lucía exacta y cruel con miedo). Aquí: *O el instrumento sabe hacer capas, o la muestra es imposible.* En Kreimer, cortar el tercer *si*: *Si te dan lo mismo, ya no es tuyo: es de la naturaleza, que no se presenta a concursos. Si no, lo archivás.*
4. «Lucía miró la hoja que Kreimer había dejado sobre las separatas, con la cifra subrayada dos veces por ella misma, y le preguntó a la hoja:» — **Recurso repetido**: hablarle a un objeto en lugar de a la persona vuelve, con más peso, en la cena («le dijo al plato», «de nuevo para el plato»). Gastado aquí, llega gastado allá. **Corrección**: *Lucía miró la hoja que Kreimer había dejado sobre las separatas, con la cifra subrayada dos veces por ella misma.* y la pregunta sin acotación.
5. «Sin nadie, sin teléfono, sin nadie que me pregunte nada.» — **Tríada automática** (con el «sin nadie» repetido como relleno para completar el tres). **Corrección**: *Una. Sin teléfono. Una cabaña con una estufa y un libro malo.* El *libro malo* es lo bueno de la réplica y se oye mejor sin la escalera.

Segundo tercio (escenas 3 y 4)

6. «porque nada bueno llegaba por esa línea» — **Frase hecha de género**: está en cualquier novela; la oración anterior («en los rótulos había más jubilados que gente en actividad») ya dio lo propio. **Corrección**: decir qué llega por esa línea: *porque por esa línea llamaban los de Patrimonio o los jubilados de los botones*.
7. «había firmado la corrección con una inicial que no figuraba en ninguna otra parte del lote» — **Imagen ya usada**: cap-01 tiene la *firma de la que solo se entiende la inicial* y los «rótulos de tres épocas encimados»; esto es la vecina, y el lector la reconoce. **Corrección**: cambiar el detalle del catálogo por uno que no sea de rótulos ni de firmas (una bandeja con una muestra de menos y el hueco del portamuestras con polvo de otro color, por ejemplo), o cortarlo en *en otro orden*.
8. «con la misma bajada al final de la frase con que se dice una orden que no se va a repetir» — **Comparación de molde** (*con que se dice*: el máximo es uno por capítulo) y **percepción ajena**: oír «una orden» en una voz es mirar como Pedro, no como Lucía, que compara con instrumentos. Además el texto no coincide con lo dicho: escribe «Dijo el grado completo, sin abreviarlo, y lo dijo antes del apellido y después», y en la réplica el apellido va antes y después del grado («¿hay algo firmado por Zubiría? Capitán de corbeta Zubiría.»). **Corrección**: *Dijo el grado completo, sin abreviarlo, y bajó la voz al final de la frase, siempre a la misma altura, como un patrón.* (o, mejor, con una unidad de ella: la voz que cae siempre la misma cantidad, como una señal calibrada).
9. «pronunciado como se nombra a alguien que todavía puede pedir explicaciones» — **Segunda comparación de molde** (*como se* + verbo), sobre el tope, y otra vez sin oficio de Lucía. **Corrección**: *Lo que le quedaba era *Zubiría*, en esa voz.* y punto.
10. «Era el apellido del lacre de H-41, la caja de plomo que había salido del pabellón la semana anterior, sin abrir, debajo de un nailon.» — **Recapitulación para el lector**: el lector vio el lacre en cap-01 y Lucía ya leyó «A. Zubiría, C.C.» en la nota del portal en este mismo capítulo; el nailon es la imagen de cap-01 repetida. Además el enlace llega tarde: tendría que haberle saltado al leer el portal. **Corrección**: borrar la oración; si hace falta el puente, ponerlo donde lee la nota: *“A. Zubiría, C.C.”, el del lacre* y nada más.
11. «—…se caía el barral. Me acuerdo.» — **Simetría y tic transferido**: terminar las frases de los demás es la manía de Susana; aquí Lucía le termina la frase a su madre y en la réplica siguiente la madre le termina la suya («—…a hablar de tu padre.»): el espejo exacto suena a fórmula, y dos personajes comparten el gesto. **Corrección**: que Lucía no complete; que corte con un dato: *—Pesa un kilo y medio el barral, mamá. Mamá, yo vine a comer, no a…*, y que Susana conserve sola el completar.
12. «La cuchara se quedó en el aire, a medio camino entre la fuente y el plato, con la salsa colgando del borde en una gota que tardaba en caer.» — **Momento congelado de manual** (la cuchara suspendida, la gota que no cae) y verbo de pausa *se quedó*. **Corrección**: un acto: *Susana dejó de servir. La salsa goteó sobre el mantel, entre la fuente y el plato, y no la limpió.* La gota que sí cae, sobre el hule, en una mujer que limpia todo, dice más.

Último tercio (el monólogo interior, la estufa y el laboratorio)

13. «había sentido que alguien le ponía una mano en la nuca, una mano que conocía» — **Emoción de manual e imagen de poeta**: la mano en la nuca es reacción física genérica, y Lucía, según su propia regla de percepción, siente como ruido en la medición. Además el capítulo carga el motivo *manos* (la mano en el tubo, la mano de Susana con las migas) y esta lo gasta en abstracto. **Corrección**: *y le había temblado el lápiz, y se había mirado la mano para saber si era la suya*.
14. «y lo dijo tantas veces que se volvió verdad, o ya era verdad, o era verdad después y no antes» — **Tríada y vaguedad elegante**: tres variaciones de *verdad* que suenan profundas y no dicen un hecho; es la única frase floja de un párrafo muy bueno. **Corrección**: *y lo dijo tantas veces que dejó de oírlo*.
15. «La miró. Era un dato. Por fin tenía uno.» — **Explicación redundante**: el párrafo largo ya dijo que buscaba algo «que tuviera unidad»; la respuesta en voz de sala («la voz le salió de dictar valores») lo vuelve a decir. Tres veces la misma idea. **Corrección**: borrar las tres oraciones; el párrafo termina en *la dejaban negra en un borde.* y la réplica técnica hace el resto.
16. «con las puntas anaranjadas que lamían la pantalla» — **Frase hecha** (llamas que lamen). **Corrección**: *con las puntas anaranjadas contra la pantalla, que la dejaban negra en un borde*.
17. «Alguien se había sentado en esa silla mientras ella dormía.» — **Adelanto sin evidencia y explicación**: la silla está «en el lugar de siempre, con el respaldo a la altura de siempre», o sea que no prueba nada, y Lucía todavía no abrió el registro: no sabe que fue de noche. La misma deducción vuelve, con la prueba, dos párrafos después («A las tres y doce había alguien en esa silla»). **Corrección**: borrar la oración; la silla igual a siempre queda como dato que inquieta.
18. «A las tres y doce ella dormía en Melipal.» … «A las tres y doce había alguien en esa silla» … «A las cuatro y cuarenta se había levantado. La lámina había vuelto al desecador, al centro de la placa, con el rótulo para el otro lado.» — **Anáfora de fórmula y recapitulación**: tres arranques «A las…» y la última oración vuelve a contar lo que el lector vio en la primera página de la escena («Tenía el rótulo hacia atrás.»). **Corrección**: dejar una sola hora como pivote (*A esa hora ella dormía en Melipal; había salido de lo de su madre a las once y veinte…*) y la imagen del que baja por el grano *a razón de unas décimas de nanómetro por segundo*, que es lo mejor del párrafo; borrar la oración de la lámina.
19. «La primera fila era de esa madrugada. Empezaba a las tres y doce y terminaba a las cuatro y cuarenta. El usuario era el suyo. La muestra era S-114, y el archivo se llamaba S114_perfil_04.» — **Doble canal**: el narrador lee el registro campo por campo y el capítulo cierra transcribiendo la misma fila («22/04/2026 · 03.12 · 04.40 · letchart · S114_perfil_04»). La imagen fuerte va una vez, en el lugar donde rinde. **Corrección**: en este párrafo, solo lo que el documento no dice: *La primera fila era de esa madrugada, con su usuario. El nombre del archivo lo había escrito otro: ella ponía sus iniciales adelante.*; las horas y el nombre se leen por primera vez en la fila final.

(Las 19 cuentan como claras: la 8 y la 9 por separado, porque son dos comparaciones de molde sobre un tope de una.)

### DUDA (no cuentan en la densidad)
- «la luz de un cielo cubierto que no se comprometía a nada» — personificación simpática pero de taller; no es percepción de Lucía (que mediría la luz). La dejaría si el resto del párrafo no tuviera ya la ironía de la licitación.
- El parlamento de Brüninghaus: 162 palabras de Kreimer sin interrupción, sobre el tope de unas 120. Es anécdota y no exposición, y la falsa erudición es el registro del personaje; aun así, una interrupción de Lucía a la mitad (una pregunta seca, o el lápiz) lo haría escena y no recitado. «Tenía el laboratorio en un sótano donde, decía él, el agua del canal le corregía los termómetros» es de lo mejor del capítulo: no se toca.
- «Vos no querés una cabaña. Vos querés una cabaña con un espectrómetro adentro y que el espectrómetro no te hable.» — contraste negado en boca de un personaje y con gracia; el humor se protege.
- «y él levantó la mano para saludarla y ella levantó la taza.» — simetría de dos miembros en un momento quieto; es la única del capítulo que se permite y además dice algo (ella pasó a mirarlo). Pasa.

## 2. Tres peores pasajes

1. **El cierre de la llamada** (de «Lo que le quedaba era» a «debajo de un nailon.»): comparación de molde, percepción que no es de Lucía y una recapitulación de cap-01 en el momento en que el capítulo debería estar más callado. Es el párrafo que un editor señala con un círculo.
2. **La estufa** («La llama estaba amarilla, alta, con las puntas anaranjadas que lamían la pantalla y la dejaban negra en un borde. La miró. Era un dato. Por fin tenía uno.»): después del mejor párrafo del libro hasta ahora, el narrador explica el mecanismo de defensa de su personaje en tres oraciones de manual y una frase hecha. La réplica técnica que sigue es perfecta y no necesitaba presentación.
3. **El laboratorio del miércoles, segunda mitad** (de «Alguien se había sentado en esa silla mientras ella dormía.» a la fila final): la escena de suspenso cuenta la misma intrusión tres veces (deducción sin prueba, lectura del registro campo por campo, anáfora de las horas) y después la transcribe. La tensión está; la redundancia la desinfla.

## 3. Muletillas

| giro | veces | dónde |
|---|---|---|
| *Después* + verbo como arranque de oración en la narración | 5 | «Después fue hasta el aparador», «Después bajó la cuchara», «Después lo dijo más bajo», «Después pasó el canto de la mano», «Después la sacó con la pinza» |
| *Por eso* | 3 | Kreimer dos veces («Por eso no te lo puedo cerrar yo», «Sí. Por eso te las di.»), Lucía una («Por eso.»): la tercera es un remate con gracia y se queda; las de Kreimer, una sobra |
| *de siempre / como siempre* | 5 | «en el lugar de siempre, con el respaldo a la altura de siempre», «como siempre», «lo de siempre» |
| *desde la puerta* (Kreimer) | 2 | arranque del capítulo y marca 1; más el de cap-01 |
| *bajo el brazo* (Gastón y el termo) | 2 | al llegar y al irse |
| *un rato* | 2 | «y lo estuvo un rato», «La miró un rato sin sacarla» |
| *la voz de* + oficio (Lucía) | 2 | «con la voz de leer un protocolo», «la voz le salió de dictar valores»: el primero se queda |
| condicional en par «Si…, … Si…, …» | 3 escenas | marca 3 |
| hablarle a un objeto | 2 | marca 4 |

## 4. Dosis (2.12) y estructura

- **Cautela erudita: 0** (el único *acaso* es «por si acaso», ficha de Gastón). Mínimo 1: está por debajo, y una falta de mínimo pesa como una frase vetada. Lugar natural: la anécdota de Kreimer o la nota técnica.
- Adjetivo inesperado: unos 3 («venerable», «que el óxido había vuelto discreta», «un libro malo»), todos en el primer tercio de la página o en diálogo. Al límite.
- Ironía seca: cumple holgado (la licitación del vasito, el hilo sisal «desde la primera presidencia de Menem», los botones con más jubilados que activos, el reactor de Richter «con certificado»).
- Ventanas del narrador: tres, y dos son las comparaciones de las marcas 8 y 9; si se corrigen, quedan por debajo del mínimo. Hay que poner otras, con el molde de Lucía.
- Documento: la nota técnica y la fila del registro. Cumple.
- Deseo contra reloj (los doce minutos antes de la gerencia) y temperatura alta (la cena): cumplen.
- **Cierres de escena**: cuatro de las cinco escenas terminan con alguien que se va o pasa de largo (Kreimer desde la puerta; «—Catalogada —dijo ella, y siguió.»; Gastón «se fue con el termo bajo el brazo»; la madre que la acompaña a la puerta con «—Abrigate»). Es ritmo uniforme a escala de escena. El de Gastón y el de «Catalogada» son buenos; el de Kreimer sobra (marca 1).
- El cierre del capítulo en la fila del registro es un cierre en documento con una hora, como el de cap-01 (el sobre transcripto). Es el tope de la Parte para *anotar una cifra o una hora*; lo señalo para el editor estructural.

## 5. ¿Lo publicarías?

Con una pasada más, sí. Este capítulo tiene lo que les faltaba a los anteriores que vi de este pipeline: gente que no se da la razón. Kreimer no cede ni explica, Gastón ve que pasa algo y no insiste, Lucía miente a todos con una broma y la madre la desarma con un plato servido. La cena es una escena de verdad, con un monólogo interior que se gana su largo y una réplica técnica («Mayo tiene treinta y un días.») que es la mejor línea del libro hasta acá. Pero un lector de editorial grande lo marca en tres lugares, siempre los mismos: cuando la tensión sube, el narrador se pone a explicarle al lector lo que ya vio (el lacre de H-41, el dato de la estufa, la silla). Eso es lo que hace un modelo cuando no confía en su escena, y la escena no necesita ayuda. Hoy lo devolvería con estas notas y lo pediría de vuelta en una semana.

## 6. Para las lecciones

- **Cuando la tensión sube, el narrador se calla.** En el pico de una escena (después de colgar, delante de la llama, frente al pozo de más), el texto termina en el hecho y no agrega la oración que interpreta, recapitula o anuncia; si la deducción va a llegar con su prueba dos párrafos después, no se adelanta.
- **Un documento se lee una vez.** Si la escena va a transcribir un registro, una nota o un sobre, el narrador no lo lee antes campo por campo: cuenta solo lo que el documento no dice (quién escribió el nombre del archivo, qué falta).
- **Las comparaciones salen del oficio del punto de vista.** Para Lucía, una voz se compara con una señal, una cifra con un patrón; nunca *con que se dice una orden* ni *como se nombra a alguien*, que son de Pedro o de nadie.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
