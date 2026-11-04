# Informe mecánico: cap-00 v17

Texto revisado: `borradores/prologo/cap-00-v17.md`, entero, párrafo por párrafo. Lista de líneas según la versión corregida.

## Correcciones hechas

- L62 (recibo, bloque citado): la fecha y el cuerpo del recibo estaban en una sola línea de render. Se separaron con una línea `>` vacía.
  - Antes: `> San Antonio Este, 7 de julio de 1945.` / `> Recibí del suboficial…`
  - Después: `> San Antonio Este, 7 de julio de 1945.` / `>` / `> Recibí del suboficial…`

Sin otras correcciones de tipografía: raya de apertura, verbos de habla, comillas « » y “ ”, signos de apertura, espacios, separadores `* * *`, encabezado único y nombres del glosario están bien.

## Hallazgos

CORREGIR:

- L31, narración, contraste negado: «y no el golpe parejo de una dotación sino un chapoteo desordenado». Sugerencia: decir solo lo que se oyó, sin la comparación negada, por ejemplo «Después oyó remos en un chapoteo desordenado, de gente que remaba con lo que tenía».
- L43 y L45, párrafos seguidos que empiezan igual: «El primero que pisó la arena…» / «El de civil bajó último…». Sugerencia: cambiar el arranque de uno de los dos (por ejemplo, «Último bajó el de civil…»).
- L139 y L141, párrafos seguidos que empiezan igual: «El martes 10, en el puesto…» / «El cabo radiotelegrafista copió…». Sugerencia: empezar el segundo por el cabo o por la señal.
- L249, L251 y L253, tres párrafos seguidos que empiezan con «El»: «El farol le temblaba…» / «El alemán viejo pidió el pasaje…» / «El de civil miró a sus hombres…». Sugerencia: variar el arranque de al menos dos (por ejemplo, «Pidió el pasaje…» con el sujeto ya dicho, o «Sus hombres…»).
- L131, segunda comparación de molde en el capítulo (`como se + verbo`, L-05 de `biblia/lecciones.md`; la primera, «como se calla una máquina…» en L21, es la que la lección elige): «de arriba abajo, como se revisa un cabo después de una maniobra». Sugerencia: cambiarla por lo que hace el cuerpo o el objeto, por ejemplo «lo miró de arriba abajo y le señaló el barro de las botas».
- L271, paralelo de dos miembros al cierre de escena («Nada X y nada Y», L-02): «Nada se detuvo y nada se levantó.» Sugerencia: borrar la oración; el párrafo termina en «apoyó la mano adentro, en el casco. Estaba tibio. No pidió nada.».

DUDA:

- L105, L111, L159 (nexos de 6.0 usados tres veces): «Recién entonces Zubiría se dirigió a él.» / «Zubiría lo miró entonces a él» (L131) / «Entonces, desde la casilla…». Es un aviso, no una prohibición (6.0: uno por capítulo es normal, tres son un tic). Decisión del autor: cuál se queda.
- L85, L89 y L111 (cursiva de palabras alemanas): «Nicht ansehen», «Mann» / «Kiste» entre « », «Es schreibt mit» entre « ». `biblia/hoja-de-estilo.md` y 6.1 piden cursiva para palabras extranjeras no adaptadas; `biblia/glosario.md` dice «sin cursiva» para las tres y deja «Mann» / «Kiste» como «criterio pendiente». Hace falta decidir una regla y aplicarla igual en todo el libro.
- L165, *Mendoza* en la narración («El *Mendoza* buscaba del otro lado del golfo…»): el glosario dice «solo en boca de Zubiría». Confirmar si el buque puede aparecer en la narración.
- L247 frente a L45: «en su castellano de diccionario» (alemán viejo, 1952) / «en un castellano de diccionario» (Vogel, 1945). El glosario registra la frase de Vogel como «las dos veces igual». O se unifica la frase o se corrige el glosario.
- L295, cierre en el lago («A sus espaldas, el lago estaba quieto y no tenía una marca.»): L-02 de `biblia/lecciones.md` pide probar terminar en el párrafo anterior cuando el último párrafo es el lago. Decisión del autor (6.5, punto 1).
- L15, L19, L25 y L29 (escena 1), y L227, L261 y L293 (escena 3): párrafos de una sola línea para dramatismo, varios por escena. 6.2 pide como mucho uno por escena. Decisión del autor: cuáles se quedan.
- L43 y L231: «se llevó dos dedos a los labios y los separó» (el alemán que pide cigarrillo, 1945 y 1952). Repetición idéntica de un gesto. Puede ser deliberada (la misma persona); confirmar.
- L191, L195, L263 y L271: «parpadear» cuatro veces en el capítulo, en la escena del cajón. No es gesto de manual, pero es una manía visible. Confirmar si es motivo deliberado.
- L201: «ni en el muelle ni en la lancha ni en las cuatro horas de lago hasta el Brazo», tríada de «ni». Confirmar si la enumeración tiene los elementos que necesita.
- L-05 (símiles): seis comparaciones con «como» en el capítulo (L21, L83, L89, L95, L97, L131). Dos son «liso/lisa como» en párrafos seguidos (L95 y L97): repiten el molde. Revisar si conviene dejar una. `libro.py metricas` no se corrió (el promedio del libro no está a mano en esta pasada).

## Hoja: propuestas

- Cursiva de palabras alemanas en diálogo y en comillas de página: decidir entre cursiva (hoja, 6.1) y sin cursiva (glosario). Ejemplos: L85 «Nicht ansehen», L111 «Es schreibt mit». Capítulo: cap-00.
- Documentos de varias líneas en bloque citado: cada línea del documento va en su propio párrafo `>` (fecha y cuerpo del recibo, L61–63). Ejemplo: recibo de San Antonio Este.
- Clases de conscripción en cifras («clase 24», L5). Ya en el glosario; falta en la hoja.
- Textos que se repiten iguales (la tabla de la hoja está vacía). Propuesta de registrarlos la primera vez: recibo de San Antonio Este (L61–63), «Mro. Javier Freire» (L69), «Vigía: Marinero Javier Freire» (L143), «Muestras de mineral. Yacimiento Huemul (Mendoza)» (L213), «Explosivo» (L217), *Nicht ansehen* (L85), «Es schreibt mit» (L111), «Ana Levín, Breslau» (L111).

## Nombres nuevos

Ninguno. Todos los nombres propios de la versión están en el glosario o en las notas de cap-00 (Vogel, Brandt, Montiel, Zubiría, Freire, Yáñez, Dörr, Levín, Mauser, Mendoza). «El cabo» sin nombre (el de la radio y el del caballo) sigue como en el glosario.

## Citas reales

Ninguna. Los documentos del capítulo (recibo, parte de vigía, rótulos, planilla) son ficticios.

CORREGIR: 6
