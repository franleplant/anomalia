# cap-05 v1: notas del editor editorial

Lectura a ciegas de `borradores/parte-1/cap-05-v1.md` con `.trabajo/contexto-previo-cap-05.md` como único contexto. No hay informe `-mecanico.md` para esta versión.

**Extensión:** 5.818 palabras (`wc -w`, con encabezados y documentos).

**Ancla de 5, puntuada antes de leer el capítulo:** prosa 5. Limpia, pareja, cada párrafo cerrado con prolijidad, el lago quieto y gris de catálogo. **Referencia:** Borges B1 («Deutsches Requiem»), prosa 9.

## Impresión general

El capítulo tiene más voz que el ancla, y por momentos bastante más: la impresora que «no le debía gratitud a nadie», la tele que «había educado a varias tandas de gendarmes en el pronóstico extendido y los goles de la fecha», los álamos de cuando «eran todavía una opinión», la biblioteca de Kreimer, los cuatrocientos doce correos y «los hermanos mayoristas». Eso no lo escribe una máquina obediente. El problema es lo otro, que una máquina sí escribe: casi cada escena termina con una frase que redondea o explica lo que la escena ya mostró, y el capítulo hace la cuenta dos veces (una en el narrador y otra en boca de alguien, o una al plantar y otra al cobrar). Un editor lo huele a la tercera página.

## Alertas de métricas, miradas en el texto

- **oracion_media↓ / oracion_cv↑ / parrafo_media↓ / parrafo_cv↑ / dialogo↑:** el capítulo tiene tres escenas de diálogo seguido (el pasillo con Kreimer, la reunión, Dina Huapi) y la del porche; eso baja las medias y sube la dispersión. No es un problema: las frases largas de los momentos quietos están (la tele del hall, Dina Huapi, la biblioteca, la lavanda, los correos). Lo que sí es un problema es el ritmo de los finales de párrafo, no el largo (ver marcas).
- **similes_1k↓:** dos símiles («una sierra dibujada por un chico», «como una tribuna») y dos comparaciones de molde. Pocos está bien; los dos símiles son buenos. No hay que agregar.
- **lexico_1k↓:** el léxico de oficio está (tubo de Carius, intercambio aniónico, desecador, sílica, haz de galio, TOF-SIMS, *Privatdozent*, coirón), pero se apoya en documentos; en la narración, el vocabulario se repite («veinte», «hacer falta», «letra»: ver Muletillas). Ahí está la caída, y se arregla quitando repeticiones, no agregando palabras raras.
- **cautelas_1k↑:** en la narración hay «acaso» (una), «No es imposible que» (una) y «parecía» (dos); el «Dicen que» es de Kreimer. Total cuatro, dentro del máximo de ocho y sin dos en un párrafo. No es un problema.
- **mente_1k↓:** cero adverbios en *-mente*. Bien así.

## 1. Marcas de IA

Cada una es una frase que borraría o cambiaría. Las DUDA van aparte y no cuentan para la densidad.

### Primer tercio (el informe, el pasillo, la tele)

1. «Releyó la tabla. La releyó. La relación estaba dada vuelta y era la suya.»
   **Tipo:** cierre de párrafo con frase de efecto (repetición dramática más simetría «dada vuelta / era la suya»). El párrafo ya hizo la cuenta: 0,730 contra 0,731.
   **Corrección:** terminar en *Escribió en el margen, con letra chica: «= 0,730».* y, si hace falta un gesto, «Releyó la tabla.» Sin la tercera oración.

2. «Lo que quería decir lo sabía ella. Que el concurso, si la cifra salía con su nombre, iba a depender de un jurado que leía los diarios.» y lo que sigue: «Que su padre había medido...», «Y que alguien tenía que ponerlo por escrito, con figuras y con incertidumbres, antes de que lo pusiera otro sin ellas.»
   **Tipo:** tríada anafórica (Que… Que… Y que…) y cierre simétrico («con incertidumbres… sin ellas»). Además el juego «quiere decir / quería decir» con la oración anterior.
   **Corrección:** quedarse con una sola consecuencia, la del padre, dicha como hecho: *Su padre había medido esa misma piedra en noviembre de 1997 y había escrito «no cierra».* El concurso ya está en el contexto; el «antes de que lo pusiera otro» lo hace la trama.

3. «En la compartida quedó la versión de la noche, abierta, con el pie de siempre.»
   **Tipo:** planificación visible: el narrador le señala al lector dónde está la pista que va a cobrar en la escena de la noche.
   **Corrección:** borrarla. El lector ya sabe que escribió en la compartida; la diferencia de versiones se descubre con Lucía.

4. «En los veinte la figura era la suya y no lo era.»
   **Tipo:** antítesis de manual («era y no era») como apertura de párrafo.
   **Corrección:** empezar en el hecho: «Le habían sacado la escala de la derecha…».

5. «Lo que sí se leía, en todos, era su apellido.»
   **Tipo:** hendida que retiene el dato para el final (6.2), y cierre de párrafo de efecto.
   **Corrección:** *Su apellido se leía en todos.*, sin cerrar el párrafo, o integrarlo antes: *…una franja gris debajo de las curvas, y encima, en todos, su apellido.*

6. «lo bastante para que Lucía reconociera las dos curvas y no lo bastante para que nadie leyera los ejes»
   **Tipo:** simetría de dos miembros (la del capítulo, gastada fuera de una ventana).
   **Corrección:** *durante cuatro segundos, sin que nadie llegara a leer los ejes*.

### Segundo tercio (el precinto, la reunión, la noche, Dina Huapi)

7. «venía porque el lote tenía rótulo de material nuclear, no porque hiciera falta»
   **Tipo:** contraste negado en la narración.
   **Corrección:** *venía porque el lote tenía rótulo de material nuclear.* La ironía la hace «como estaba previsto que se quedara».

8. «El de la Gerencia no contestó, porque no hacía falta: el tema estaba en la tele del hall.»
   **Tipo:** explicación redundante: el lector viene de la tele.
   **Corrección:** «El de la Gerencia no contestó.»

9. «la caja volvió al desecador con su faja, que era lo único nuevo que tenía»
   **Tipo:** cierre de escena con frase de efecto.
   **Corrección:** terminar en *y la caja volvió al desecador con su faja.*

10. «Cortar le costó menos que lo que venía después de ese»
    **Tipo:** emoción explicada; interpreta lo que el corte ya mostró, y cierra la escena.
    **Corrección:** terminar en «Cortó.» o en *Cortó, y el teléfono no volvió a sonar.*

11. «Las bombas de apoyo hacían su trabajo, que no dependía de ninguna revisión.»
    **Tipo:** cierre de párrafo sentencioso; es la tercera ironía sobre la revisión en dos páginas.
    **Corrección:** *Las bombas de apoyo seguían andando.*

12. «Esa caja la había puesto ella el miércoles a las once, en el visor de su oficina, en el PDF que había mandado a una sola dirección.»
    **Tipo:** recapitulación para el lector: es exactamente lo que el primer tercio contó. Aislada en su párrafo, además, subraya.
    **Corrección:** borrarla. El correo de «Para: O. Kreimer» dice todo; que Lucía lo busque «aunque no hacía falta» ya muestra que sabe.

13. «Se lo había mandado así, sin una línea, porque entre ellos dos nunca había hecho falta una línea.»
    **Tipo:** explicación y simetría de cierre (línea / línea); cuarto «hacer falta».
    **Corrección:** «Ni una palabra en el cuerpo del mensaje.» y seguir con el teléfono que se apaga.

14. «Lucía había preparado en el auto, durante veinte kilómetros, tres maneras de que él lo negara y una respuesta para cada una. No tenía ninguna para esto.»
    **Tipo:** fórmula de manual (tenía preparado X; no tenía nada para esto).
    **Corrección:** dejar la confesión sin comentario y pasar directo a «—¿Por qué?». Si se quiere el dato del viaje, que sea un acto: el teléfono todavía en la mano, la figura del portal encendida.

15. «Kreimer se sacó los anteojos y les pasó el borde del pulóver, primero a un vidrio y después al otro, sin apuro, y se los volvió a poner antes de contestar.»
    **Tipo:** gesto de manual (limpiar los anteojos para ganar tiempo) con muletilla de calma.
    **Corrección:** borrarlo. Kreimer ya tiene sus gestos propios en la escena (la medialuna, la estufa); con uno alcanza.

16. Todo el parlamento de Hollerung («En Gotinga, en 1911, había un *Privatdozent* que se llamaba Wendelin Hollerung…»), unas doscientas palabras seguidas.
    **Tipo:** antagonista que explica: más de 120 palabras sin interrupción, con fechas, cifras y nombres (1911, siete partes en diez millones, cuarenta y un números, Stettin, 1932). La falsa erudición está bien buscada y el «no merecía más» es bueno; el largo es de conferencia.
    **Corrección:** cortar la oración de los «Dos colegas de Berlín» a la mitad o partir el parlamento con una acción de Lucía (que no se sienta, que mira el portarretratos de Raúl) entre el semanario y el final. Mantener «con veinte cuadernos que nadie le pidió» y «Nunca pude averiguarlo».

17. «—Kreimer no levantó la voz—.»
    **Tipo:** muletilla de calma, y redundante: el parlamento entero ya juega con «voz baja / voz alta».
    **Corrección:** borrar el inciso.

18. «La casa estaba fría. Lucía lo notó recién entonces, con el cuerpo, por la nariz»
    **Tipo:** subrayado del motivo (tercera vez: «En la casa no había calor que se fuera», la estufa armada y sin prender, y ahora esto) y contradicción interna: el narrador, desde Lucía, ya lo había notado al entrar.
    **Corrección:** borrar las dos primeras oraciones y dejar solo lo nuevo, en acto: *Kreimer, setenta y un años, en pantuflas, a un metro de una estufa armada que nadie había prendido.* O mejor, que lo note ella en las manos sin nombrarlo.

19. «En el Centro, Kreimer sabía las cosas antes que los interesados, y eso, en veinte años, nunca le había parecido otra cosa que una virtud.»
    **Tipo:** cierre de párrafo con ironía que le explica al lector la pista del topo (planificación visible).
    **Corrección:** quedarse con «No le preguntó cómo sabía lo de Gastón.» El lector hace el resto.

20. «Había una pregunta más, la que en cualquier medición que importa viene después de la primera, y Lucía no la hizo. Tenía en el bolsillo del pantalón el cronómetro de su padre. No lo sacó.»
    **Tipo:** vaguedad elegante («la que en cualquier medición que importa viene después») y doble negación de acto como remate («no la hizo», «No lo sacó»).
    **Corrección:** decir cuál es la pregunta, en indirecto libre y concreta (a quién, desde cuándo, si también fue él la noche del 22), o borrar el párrafo. El cronómetro, si queda, sin «No lo sacó.»

### Último tercio (Melipal, los correos, el porche)

21. «Facundo esperó lo que se espera en una cocina a que algo levante hervor, y como no levantó, se fue.»
    **Tipo:** comparación de molde; con «Los leyó como se mira el fondo de un espectro» son dos, y el máximo es una. La del espectro es de oficio y se queda.
    **Corrección:** *Facundo esperó un rato en la puerta y se fue.*

22. «no le sacaba nada: ni un reflejo, ni un grano, ni una arista que devolviera luz»
    **Tipo:** tríada de negaciones (6.2, nombrada como tal).
    **Corrección:** una sola, la más rara: *no le sacaba ni una arista.*

23. «Abajo, en la costa, ladró un perro y otro le contestó desde más lejos.»
    **Tipo:** detalle genérico: está en cualquier novela con una espera de noche.
    **Corrección:** un sonido que solo esté en Melipal en mayo: la helada que empieza a crujir en el pasto del vecino, el colectivo de la línea del Catedral subiendo vacío, el lago contra la piedra.

24. «Le dolían los dedos de frío, y la astilla seguía en el pañuelo, a la luz de la luna, sin brillo, tres grados y medio por encima de la madera en la que estaba apoyada.»
    **Tipo:** recapitulación: las lecturas («5,5», «2,0») ya lo mostraron, y el «sin brillo» ya se dijo.
    **Corrección:** *Lucía bajó el termómetro. Le dolían los dedos de frío.* y pasar a la réplica.

25. «Se pone a la temperatura de lo que tiene alrededor, siempre, sin excepciones, en diez minutos si es así de chica.» con su inciso «—dijo, en voz alta, más para ella que para él—».
    **Tipo:** el razonamiento dos veces (6.5.1): el narrador ya lo dijo («diez era el plazo que la física concedía a cualquier piedra para ponerse de acuerdo con la noche»); «siempre, sin excepciones» es redundante; «más para ella que para él» es frase de manual.
    **Corrección:** elegir un canal. O se va la oración del narrador del párrafo del cronómetro, o la réplica queda en *—Una piedra no tiene de dónde sacar calor —dijo—. Y usted me dice que estuvo ochenta años en una caja.* y la última línea. Lo segundo es mejor: el cierre gana.

### Muletillas que cuentan como marca (una por patrón)

26. **«veinte»**, ocho veces en sentido propio: «estaba en veinte», «escrito veinte veces», «la revisión tenía veinte días», «en veinte años de visitas», «durante veinte kilómetros», «con veinte cuadernos que nadie le pidió», «en veinte lugares a la vez», «en veinte años, nunca». **Corrección:** dejar los veinte portales (es el chiste) y los veinte cuadernos; el resto, otra cifra o ninguna.

27. **«hacer falta»**, cinco: «no porque hiciera falta», «porque no hacía falta», «aunque no hacía falta», «nunca había hecho falta una línea», «leña que no hacía falta partir». **Corrección:** quedarse con la de la leña; las otras ya están cubiertas arriba o se borran.

28. **El molde *con la letra más X que tenía/pudo***: «con la letra más chica que tenía» y «con la letra más clara que pudo», más «con letra chica», «en la única letra que el visor tenía», «en otra letra», «en la misma letra». La letra es una pista de la trama (la caja del pie) y por eso mismo no puede ser también el gesto de Lucía cada vez que escribe. **Corrección:** las dos de Lucía en el cuaderno y el acta se escriben sin la letra: *escribió en el margen*.

### DUDA (no cuentan)

- «Lucía pensó que no había un solo dato en esa historia que ella pudiera buscar, y que él lo sabía, y que la contaba igual.» Polisíndeton de tres; funciona como respuesta a la falsa erudición, pero roza la tríada. Probar con dos miembros.
- «—Eso no es una razón. Es una teoría.» y, en el porche, «—Eso no es una respuesta.»: el mismo molde en boca de Lucía dos veces. En diálogo se tolera; una de las dos tendría que cambiar.
- «Cada uno se hace famoso con lo que tiene.» La réplica es buena y es humor (se protege), pero cierra con forma de sentencia; «sobrios» ya era el golpe.
- «Lucía se miró las manos. Estaban quietas sobre el cuaderno, una a cada lado del renglón.» Cierre en imagen de control; la mano quieta de Lucía ya apareció en cap-01. Es un gesto firma: vigilarlo en la Parte.
- La medialuna de Kreimer, dos veces («la miró y la volvió a dejar», «acomodar una medialuna que no se había movido»). La segunda es mejor; la primera sobra.

## Densidad

28 marcas claras en 5.818 palabras: **4,8 por cada 1.000**. Más de dos cada 1.000: `prosa` no pasa de 5.

## 2. Tres peores pasajes

1. **El cierre del porche**, de «Lucía bajó el termómetro» a «sin excepciones, en diez minutos si es así de chica». El capítulo construyó la mejor escena de la Parte hasta acá (el termómetro comprado para la estufa de la madre, las lecturas, «Le pregunté en minutos.») y en el último párrafo la explica dos veces: el narrador ya había dado la física, Lucía la repite «más para ella que para él» y el resumen recapitula las cifras. La última oración es un gran final; las tres anteriores le roban la mitad.
2. **La noche en la sala del TOF-SIMS**, de «Las bombas de apoyo hacían su trabajo» a «nunca había hecho falta una línea». Es el descubrimiento del topo y está contado tres veces: la caja en el pie, la oración que recuerda quién la puso y cuándo, y el correo a Kreimer. Con el correo alcanzaba. Más el cierre sentencioso de las bombas y la simetría de la línea.
3. **El párrafo del concurso**, «Lo que quería decir lo sabía ella. Que el concurso…», con su tríada anafórica y el cierre «con figuras y con incertidumbres, antes de que lo pusiera otro sin ellas». Es el párrafo donde el capítulo deja de narrar y se pone a resumir lo que está en juego, en el molde que un editor reconoce de lejos.

## 3. Muletillas (conteo)

| palabra o giro | veces | dónde se queda |
|---|---|---|
| «veinte» (sin contar «tres y veinte») | 8 | los portales y los cuadernos |
| «hacer falta» | 5 | la leña |
| «letra» como gesto de escritura | 6 (más una del visor) | las del pie, que son trama |
| «miró» | 10 | los que hacen algo (el contador, el acta) |
| «dos veces» | 4 | el locutor |
| «dio vuelta / se dio vuelta» | 3 | la hoja del acta |
| «quedó / se quedó» | 8 | revisar los de pausa (6.5.2) |
| «cajón de los cubiertos» | 3 | dos (el teléfono escondido y el hallazgo de Facundo) |
| «el Estado» como sujeto irónico | 2 en la narración | uno (el del papel engomado) |
| «que importa» («una cifra que importa», «medición que importa») | 2 | ninguno, o el primero |

## 4. ¿Lo publicarías?

Todavía no, y lo lamento, porque el material lo merece. Hay páginas que no tienen nada de máquina: la biblioteca de Kreimer, el hall con la tele, los correos de los cuatrocientos doce, «Te venden la nave por bulto.», «Mil quinientos kilómetros.» y «Le pregunté en minutos.», la lavanda que hay que podar «Con tijera, no con la pala». El autor sabe hacer ironía seca y sabe callar en el diálogo. Lo que lo delata es que no se anima a callar en la narración: casi cada escena tiene una oración final que interpreta, redondea o recuerda, y el capítulo cobra cada pista dos veces. Si se pasa la prueba de tapar la última oración por cada párrafo y se poda la segunda versión de cada razonamiento, el capítulo pierde unas trescientas palabras y gana un punto y medio. Con eso, sí.

## 5. Para las lecciones

- **Terminar la escena en el último hecho, no en la oración que lo comenta.** El capítulo cierra bien cuando cierra en un acto («las cuatro personas se pusieron a mirar el portaaviones», «Kreimer ya había subido la radio») y mal cuando agrega una frase que lo pesa («que era lo único nuevo que tenía», «que no dependía de ninguna revisión»). Antes de entregar, tapar la última oración de cada escena: si no aporta un hecho, se va.
- **Cada razonamiento, por un solo canal.** Si el narrador explica la física, el personaje la usa sin repetirla; si el personaje la va a decir, el narrador no la adelanta. Lo mismo con las pistas: si un documento de la escena ya prueba algo (el correo «Para: O. Kreimer»), no se recuerda en la oración anterior quién hizo qué.
- **Una cifra redonda no puede ser el número por defecto.** Cuando un número aparece sin estar medido (años, kilómetros, días), que sea el que la escena necesita y distinto cada vez; las cifras exactas del capítulo («2,1», «5,6», «cuatrocientos doce») son las que suenan a persona.

ANCLAS: 5=5 ref=9
PUNTAJES: prosa=5
VEREDICTO: VUELVE
