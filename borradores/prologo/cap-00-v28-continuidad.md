# Continuidad: cap-00 v28 (ensamblada v26 + v27)

Leídos: `borradores/prologo/cap-00-v28.md`, `escaleta/prologo/cap-00.md`, `.trabajo/contexto-previo-cap-00.md`, `dossiers/cap-00.md` (mareas, cielo, horarios), `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md` (filas de cap-00), `biblia/sistema.md` (tabla de usos y orden de aprendizaje), `biblia/hoja-de-estilo.md`. Para ubicar las costuras: `cap-00-juez-v26-v27.md` y el cotejo de v28 contra v26 y v27.

## Punto 3: usos del objeto

1. **La rompiente (Javier).** Contacto de piel y pedido sin palabras: «Tocó algo tibio en medio del agua helada, mate, sin una junta ni una costura donde enganchar la uña. Quiso que eso se quedara quieto.» Quietud (R5): «El cajón se detuvo en seco.»; el agua lisa (P-103): «el agua quedó lisa como un vidrio». No empuja ni levanta. «Suelte, marinero» llega después del calce de los tablones (R17), como pide la ficha. Ausencia y lo que se le muestra (R7): 152 palabras (tope 200), sin Silesia, sin "Hanna", sin "nazi"; «Es schreibt mit» sin traducir; R13 solo como sensación: «algo le estaba tomando nota a él». Costo visible (R2) con los dos relojes que nadie falsifica: el cielo (la estrella gorda que ya no está, la luz nueva sobre el médano, la uña de luna) y la marea («a esa luz Javier vio que el mar se había ido»), más «Cuatro horas así». R4: «No había forma de despertarlo.» Horarios coherentes con el dossier (pleamar ~21:45, «Pasadas las once» con la marea bajando, «Hacia la una», bajamar al despertar, luna después en la camioneta). Correcto.
2. **La astilla.** En el puño durante la ausencia («La astilla seguía en el puño.»), después envuelta en su pañuelo sin que Javier sepa quién la guardó; «sobre la astilla tibia, envuelta»: no hay piel. Correcto (R17, P-011).
3. **Huemul (el doctor).** Mano desnuda sobre lo que hay en el cajón; la bola quieta; los Geiger en cero (R6). Atención que no parece ausencia: transpira, mueve los labios, «parpadeaba muy despacio». La sirena lo corta: la bola cae y los contadores chasquean en el mismo instante; después la firma de la ausencia: «Tomás contó, para ver cuándo parpadeaba. Llegó a doce.» Correcto.
4. **La galería (Brandt y Tomás).** Brandt va al casco y queda en atención, no ausente: «A la luz del farol que Tomás sostenía, parpadeó despacio. El aliento le salía en vaho corto». Tomás apoya la mano para no caerse: «Estaba tibio. No pidió nada.»; nada se detiene. El padre le separa la mano por encima de la lana (R2, R9 muda). Costo: el reloj del padre («Marcaba las seis y cuarto») contra lo vivido («Para él no había pasado un minuto. El cielo le daba la razón al reloj.»). Las 06:15 caen dentro del margen de la ficha (maniobra de más de una hora: «Tardaron más de una hora en llegar arriba»; despertar a las 06:30 como mucho) y coinciden con la cronología. Correcto.

Nada se revela antes de tiempo (ni que está vivo, ni que graba más allá de la sensación, ni el sentido de la bitácora). El objeto no resuelve trama: salva las piernas de Brandt, como demostración.

## Punto 6: costuras revisadas

Uniones con texto de v27 (o de v26 donde v27 se rechazó), leídas con sus párrafos de alrededor: §9 (sin "y no preguntó"), §15 («Cuando ya no esperaba nada»), §27, §31 («Esta vez»), §37, §45 (el párrafo nuevo del papel), §49, §77, §81, §83, §87–89, §99, §103, §105 («Tampoco sabía cómo se llamaba», que retoma bien el «Javier no sabía cómo se llamaba» de §11), §131, §153, §163, §181, §185, §191, §199, §217, §219, §239–243, §253, §267–271, §281. Sin nombres que aparezcan antes de presentarse. Brandt se nombra después del «¡Brandt!». Zubiría no se nombra después del primer `* * *`. El «castellano de diccionario» aparece dos veces, igual, como pide el glosario. Sin datos duplicados que choquen. La costura de §279–281 mejora la atribución del «—No viste nada.»: con «Era la primera vez en su vida que lo tuteaba» queda claro que lo dice el padre y no el de civil, que acaba de irse. Hay un problema, abajo.

## Problemas

### 1. Ancla perdida de P-008 en la costura de §81–83 (BLOQUEANTE, puntos 4 y 6)

El ledger tiene para P-008 el ancla "Cargaban un ataúd sin mirarlo", que estaba en v26. La v28 tomó el párrafo de v27, que no la tiene:

> «Los otros dos hacían lo mismo desde la proa, con la cara hacia el golfo. Los marineros argentinos tiraban de las cuerdas y miraban los pies.»

En la misma costura, §83 cierra con «Miró la caja.», sin el "porque nadie la miraba" de v26. Las dos piezas juntas eran la escalada 2 de EG-1 (ficha, Escena grande: "Javier es el único que mira"; beat 4: "Mira la caja, porque los demás no la miran"; P-008: «Nicht ansehen»: los alemanes descargan con la cara vuelta; Javier no entiende y mira). Sin ninguna de las dos, el contraste queda implícito y `libro.py siembras` va a fallar en P-008.

**Sugerencia:** reponer la oración de v26 después de «con la cara hacia el golfo.»: "Cargaban un ataúd sin mirarlo.". Si el juez prefiere la versión seca de v27 por ritmo, conviene reponer al menos el ancla. Dejar «Miró la caja.» es aceptable una vez repuesta esa oración, porque el contraste ya queda en página. (Otra salida es mover el ancla del ledger a otra frase, pero ninguna frase de v28 dice "un ataúd sin mirarlo", y la imagen está pedida en la ficha.)

### 2. La estufa: el lector ve el canto de las hojas (AJUSTA, punto 5)

La v28 toma de v27, en §153:

> «Arriba de todo, el hule se encogía con el calor y dejaba ver el canto de las hojas.»

No contradice HS-07 ni la ficha (el hule se quema y las hojas, apretadas, solo se chamuscan en los bordes), y la escena sigue cortando en la rutina («se quedó con el atizador en la mano»). Pero sube un poco la visibilidad de RV-04 / P-108 (la ficha la quiere en vis. 1: "la acción, sin la palabra 'solo'") y deja en página que, mientras Javier está solo, las hojas siguen enteras bajo el hule. PF-03 (P-109: el lector cree que el cuaderno se quemó) sigue en pie, pero con menos fuerza.

**Para las fichas futuras:** cap-24 (el vuelco de RV-04 y el descosido de Pedro: las hojas chamuscadas en los bordes) puede apoyarse en esta imagen como pista ya plantada y no tiene que inventar otra. Cap-04 y cap-23, que sostienen PF-03, no deberían repetir ni subrayar que el cuaderno "ardió entero". Conviene sumar esta frase como segunda ancla de P-108 en el próximo cierre.

## Notas (no cuentan)

- **§77, el caballo humeando.** «como el caballo del cabo cuando había vuelto del rancho» supone que Javier vio humear al caballo. En §15 solo lo oyó irse y vio al cabo desmontar «cerca de los centinelas», en una noche sin luna. Es verosímil, porque estaba cerca. Si el corrector lo quiere más firme, puede ir "como el lomo del caballo del cabo cuando había desmontado al lado de ellos".
- **§269–271 / §281, el contraste de las manos.** Con la costura salió de v27 la línea "La del muchacho había quedado en el casco, y nadie se la había sacado". El beat 12 de la ficha pide que Tomás piense en imágenes la mano de su padre y la de Brandt. La v28 conserva la primera («Todavía sentía en la muñeca, sobre la lana, la mano de su padre») y deja la segunda para el gancho («el muchacho seguía sentado contra el cajón, con la mano en el casco»). Funciona: la certeza sigue siendo de Tomás y el par sigue en página, más separado. P-083 no pierde ancla.
- **§269.** «Tomás se acordaba de la cámara, del tiro» va en singular, después de «Los tres dispararon a la vez» y «le disparó una vez más». Se puede leer como el estampido único que lo ensordeció. Si se quiere evitar la lectura de un error, puede ir "de los tiros".
- **§37.** Se pierde "a sentina", que estaba en el sensorial de la ficha (beat 2). No es un error de continuidad.

Fechas y días verificados: viernes 6/7/1945, martes 10, miércoles 18; sábado 24/3/1951; sábado 15/11/1952. Ocho a bordo, la cuenta da. Textos que se repiten idénticos (el recibo, «Mro. Javier Freire», «Vigía: Marinero Javier Freire», «Lesen —le dijo, bajo—. Jemand soll lesen.», «Muestras de mineral. Yacimiento Huemul (Mendoza)», «Ana Levín, Breslau»): coinciden letra por letra con el glosario. El resto de las anclas del ledger para cap-00 está en el texto.

BLOQUEANTES: 1
AJUSTA: 1
