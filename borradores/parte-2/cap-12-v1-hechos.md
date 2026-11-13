# Verificación de hechos: cap-12 v1

Borrador: `borradores/parte-2/cap-12-v1.md`. Contra: `dossiers/cap-12.md` (con [UB], [D10], [D02] por referencia), `biblia/sistema.md`, `biblia/cronologia.md`, `biblia/glosario.md`, `biblia/personajes.md`, `biblia/lugares.md`, `capitulos/cap-11.md`. Fecha: 2026-11-13.

Fuentes abiertas en esta llamada:
- Op-16-Z, transcripción en uboatarchive.net (http://www.uboatarchive.net/U-977A/U-977INT.htm) (1, documento primario transcripto por un sitio de nivel 4).
- University of Massachusetts Lowell, Radiation Safety, «Ludlum Model 3» (https://uml.edu/radiation-safety/using-rad-materials/detectors/survey-meters/ludlum-model-3.aspx) (2, oficina universitaria de protección radiológica): «Toggle switch for FAST (4 seconds) or SLOW (22 seconds) from 10% to 90% of final reading»; dial «0 - 5k cpm»; «2.5" (6.4 cm) arc, 1 mA analog type». Un resultado de búsqueda (alquiler de equipos y manual de Ludlum) da las mismas cifras; la hoja de Ludlum (PDF) se descargó pero no se pudo leer.

## Revisados

### Escena 1: el péndulo y la llamada (jueves 21/5)
| Dato en la prosa | Resultado |
|---|---|
| «MdP: 18,8», «la cuenta del martes, hecha con los números de Gastón» | OK. 25 ÷ 1,33 = 18,8 (dossier, CÁLCULO PROPIO sobre `sistema.md` §3). |
| «diecisiete minutos y veinte segundos. Menos que en Bariloche» | OK. Cronología, jue 21/5: 17 min 20 s. Bariloche: 25 min (regla de bolsillo). |
| «sobraba un minuto y medio» | OK. 18,8 − 17,33 = 1,47 min. |
| «más hondo: confirma» | OK. Mar del Plata está más hondo en la Anomalía que Bariloche ([AAS]); el narrador no da decimales, como pide `lugares.md`. |
| Las lanchas amarillas «salían todas juntas», «afuera de la escollera, en fila» | OK como textura ([D02]: departamento frente al puerto y lanchas amarillas). |
| «Esta cocina tenía el mar a dos cuadras» | OK. `lugares.md`: un piso alto frente al puerto. |
| «Ni con sudestada» | OK. Viento real de la costa bonaerense; Pedro no afirma el clima del día (jueves 21: pronóstico NO VERIFICADO en el dossier). |
| «Desde 2003 no le nombraba los cuadernos de su padre» | OK. Cronología, jue 21/5: «primera vez que le pide los cuadernos de Raúl desde 2003». |
| «Los de noviembre del 97» | OK. Cronología, noviembre de 1997 (S-114). |
| «la casa del barrio del Centro», «el garaje» | OK. `lugares.md`: casa de Susana en el barrio del Centro, garaje al fondo del patio. |
| «la letra de maestra de su madre» | OK. `personajes.md`, Susana: cajas rotuladas «con su letra de maestra». |
| La llave «Garaje» en el bolsillo del broche; «en abril» | OK. Cronología (P-058); la cena de cap-03 es el 21 de abril. |
| «Vino el gasista. Está azul.» | OK. La llama de gas bien regulada es azul; P-113. |

### Escena 2: el contador y la fuente (viernes 22/5)
| Dato en la prosa | Resultado |
|---|---|
| «El viernes… El sol entraba de frente» | OK. SMN vía *La Capital* MdP, 21/5/2026: cielo despejado, 4 a 13 °C (dossier) (3). |
| «la valija del contador del grupo, que nadie en el Centro le había reclamado» | OK. Cronología, vie 22/5; [D10]. |
| «Prendió el audio. Con la sonda al aire, el aparato daba un clic suelto, después otro» | OK. Fondo de la pancake Ludlum 44-9: «BACKGROUND: 60 cpm», un clic por segundo (dossier, hoja técnica) (1). |
| «Apoyó el disco… sobre la rejilla, con el trébol para arriba… traqueteo parejo. La aguja se fue al fondo de la escala» | OK. Disco de 0,25 µCi apoyado: ~2.700 cpm solo por gamma, más con betas (dossier, CÁLCULO PROPIO). Con un dial de 0 a 5k cpm (UMass Lowell, arriba) queda en la mitad superior o arriba en la escala ×1; «al fondo de la escala» es verosímil. La rejilla de acero sobre la mica: hoja técnica 44-9-18 (1). |
| «Es un disco para ver si el aparato anda. Lo venden por correo» | OK como frase de Lucía. Distribuidores venden discos de verificación de 0,25 a 10 µCi «used freely» (Stuart Hunt, dossier) (4); el de 0,25 µCi queda debajo de la exención argentina de 10 kBq (ARN, Guía AR 6, [D10]) (1). |
| «Apoyó la palma desnuda… y pensó en lo que salía del disco… El traqueteo se cortó… La aguja estaba en cero» | OK con el sistema: R6 (bajo atención, el Geiger cae a cero junto a una fuente) y el problema 2 del dossier (se calla también el fondo: «Buscó con el oído el clic del fondo»). |
| «El aparato volvió a sonar enseguida, y usted ya no estaba» / «El video decía once minutos» | OK. Dossier, problema 3 (el cero dura la atención; después vuelve el traqueteo); once minutos según `decisiones/parte-2.md` y cronología. |
| **«en uno la aguja estaba arriba, en el siguiente estaba en cero, sin pasar por el medio»** | **ERROR TÉCNICO (corregir; ver abajo).** |
| «Cualquier técnico iba a buscar el cable flojo» | OK en espíritu (dossier, problema 2); depende de corregir la frase anterior. |
| Pedro, «Medio minuto… Con el péndulo» | OK. 25 × 0,5 ÷ 1,33 = 9,4 min (dossier); la prosa no da cifra, que es lo que pide la ficha. |
| El péndulo «quedó arriba, en la punta del arco»; ni el soplo ni el lápiz lo mueven | OK con R5 (lo aquietado queda fijo respecto del suelo) y R18 (alcance de la astilla: hasta un par de metros con campo hondo; la hornalla está debajo de la campana). En la punta del arco la velocidad es cero: ahí es donde se detiene un péndulo. |
| «No la anula… La congela» | OK. `sistema.md` R5: Lucía lo corrige en la Parte Dos con esa frase. |
| **«Si lo subo, el lunes el fiscal la pide»** | **Matiz de calendario (ver abajo).** |
| «Lo borró del teléfono, también de la papelera» | OK. Los teléfonos actuales guardan lo borrado en una carpeta de eliminados. |

### Escena 3: Necochea (sábado 23/5)
| Dato en la prosa | Resultado |
|---|---|
| «Si buscas un hombre, no buscas una caja», tecleado en el traductor en Los Tilos | OK. Idéntica a `capitulos/cap-11.md`. |
| «bajaron por la costa con neblina… viento de tierra que se llevaba la arena hacia el agua» | OK. SMN vía *La Capital* MdP, 22/5/2026: neblinas matinales, viento del cuadrante norte todo el día (3). Para Mar del Sur es extrapolación (NO VERIFICADO en el dossier), razonable a 60 km. |
| «pasaron Mar del Sur entre médanos» | OK. C5N, 8/1/2026: «escondido entre médanos» (3). |
| «y por Miramar y la 88 llegaron a Necochea al mediodía» | OK en lo esencial. No hay camino costero asfaltado; se vuelve a Miramar, se toma la 77 y después la 88 (C5N, 13/11/2024, dossier) (3). La prosa omite la 77, lo que es aceptable. Matiz de orden: Mar del Sur queda 17 km al sur de Miramar, así que desde Mar del Plata se pasa primero por Miramar; la frase se lee bien como ida y vuelta, y la dejo así. Tiempo de viaje: NO VERIFICADO; el mediodía es verosímil. |
| «El museo era un garaje… en una calle de casas bajas» | OK. Dossier: no hay museo privado ni de leyendas nazis en Necochea; el de Iriarte no coincide con uno real ni nombra los municipales. |
| «Capitán de navío, retirado» / «Pase, comandante» | OK. Grado de Pedro (`layout.md`); «comandante» como halago civil (dossier, Textura; NO VERIFICADO con fuente, sin efecto). |
| «citaba a un filósofo que había dicho en un podcast» | OK. Sin nombre, como pide el dossier (Riesgos). |
| Cartel: «29 de julio de 1945, a las 04.17… Hora estimada por el Museo» | OK. INVENCIÓN de Iriarte dentro de la novela (cronología); evita el 23 de julio (Copetonas, [UB]). Lo presenta un cartel de personaje y Lucía lo pone en duda; el narrador no lo afirma. |
| «Está en los papeles de los americanos: "Llegarán dentro de una semana"», en la vitrina del U-977 | OK como error de personaje. La frase es de Wermuth (U-530), en julio, según el informe del agregado naval de EE. UU. ([UB]; dossier, problema 4). «Los papeles de los americanos» es correcto; la vitrina es la equivocada. El narrador no lo corrige, como pide el dossier. Ver nota para continuidad. |
| Bote «Mar del Sud, 1945» con «1982» en relieve | OK. INVENCIÓN NUESTRA (cronología). La leyenda del bote de Mar del Sud queda en boca del museo ([UB], CONTROVERSIA 13). |
| «Mar del Sud» en la etiqueta | OK. Nombre de época ([UB], CONTROVERSIA 5). |
| El cajón: «1,40 contra ~2 m; pino; sello de corralón» de Quequén | OK. El cajón real mide más de dos metros (`historia-secreta.md`, pregunta 4); el de 1,40 es INVENCIÓN. Quequén es real, vecina de Necochea. |
| Iriarte: «Dieciséis hombres… Se rindió en Mar del Plata con dieciséis menos. ¿Dónde los bajó? En esta costa» | OK. LEYENDA en boca de personaje; Malena la desarma en la línea siguiente. |
| Malena: «Diecinueve de septiembre de 1945. Interrogatorio de los prisioneros del U-977, Marina de los Estados Unidos» | OK. Op-16-Z, 19/9/1945 (abierto en esta llamada) (1). |
| «El 10 de mayo, entre las 02.30 y las 03.30, en la isla de Holsenöy, cerca de Bergen, tres marineros y trece suboficiales tomaron tres de los botes grandes» | OK. Original: «On 10 May between 0230 and 0330 three enlisted men and 13 petty officers accordingly took 3 of the large rubber boats… and put ashore at the island of Holsenöy near Bergen». La traducción omite «de goma» (los botes eran neumáticos), lo que es aceptable en la lectura de Malena. Si el escritor quiere precisión total: «tres de los botes de goma grandes». |
| «Noruega, Hugo. Los agarraron los ingleses» | OK. Los británicos los detuvieron ([UB]; cronología, 10/5/1945). |
| Malena: «¿Bahía Blanca queda para este lado?» | OK. Necochea está en el camino de Mar del Plata a Bahía Blanca. |
| «La del recibo… El recibo dice San Antonio Este. Es un puerto, no una playa» | OK. Recibo fechado en San Antonio Este (glosario, cronología). Hoy San Antonio Este es un puerto de aguas profundas en el golfo San Matías (conocimiento general; no abrí fuente en esta llamada, y el dato no es controvertido). |
| «¿Cuánto hay hasta allá? —Un día de ruta» | OK. Necochea–San Antonio Este son unos 750 km por Bahía Blanca y la ruta 3 (CÁLCULO aproximado, sin fuente abierta: NO VERIFICADO el número; «un día» es verosímil). La cronología pone el lunes de Necochea a Viedma y el martes en San Antonio. |
| «usted tiene el domicilio fijado en Bariloche» | OK con la causa (continuidad lo controla). |

### Escena 4: el robo (domingo 24/5)
| Dato en la prosa | Resultado |
|---|---|
| «El domingo a las ocho el sol acababa de salir y no se veía. La niebla tapaba la calle» | OK. Sale a las 07:57 en Necochea (dossier, CÁLCULO PROPIO); niebla en la mañana (SMN para Mar del Plata vía *La Capital*, 23/5/2026; para Necochea NO VERIFICADO). |
| «Anoche. A la mañana vi el portón» | OK. Cronología: el robo es hacia las 04:00 del domingo. |
| Se llevaron solo las cajas de los cuadernos | OK. Cronología, P-058. |
| «el jueves yo te llamé desde el teléfono de» | OK. La llamada fue el jueves 21. |
| «Hice la denuncia. Vino un patrullero y se fue» | OK. Cronología. |

## Datos dudosos o erróneos

**1. La aguja que cae «sin pasar por el medio» (escena 2). Corregir.**
- Cita: «en uno la aguja estaba arriba, en el siguiente estaba en cero, sin pasar por el medio. Cualquier técnico iba a buscar el cable flojo antes que otra cosa.»
- Problema: un contador portátil de aguja integra los pulsos. Cuando dejan de llegar, la aguja no salta: baja durante segundos. En el Ludlum Model 3, el modelo de dial más común para la sonda pancake, el tiempo de respuesta es de 4 s en FAST y 22 s en SLOW, del 10 % al 90 % de la lectura final (UMass Lowell, Radiation Safety; arriba) (2). Si se suelta el cable, pasa lo mismo: la aguja tampoco salta. La frase, tal como está, contradice lo que sabe cualquier técnico (el lector que maneje un contador lo nota) y debilita la oración siguiente, porque un cable flojo no explica una caída instantánea.
- Corrección (cualquiera de las dos):
  - «en un cuadro la aguja estaba arriba; dos segundos después estaba en cero, como cuando se suelta el cable de la sonda.» Así se conserva el «truco» del beat 6 y es exacto.
  - O mirar el audio, que sí se corta en seco (el parlante da un clic por pulso): «en un cuadro el traqueteo, en el siguiente nada, ni el clic del fondo; la aguja bajó detrás». El corte del sonido es lo que delata el «cable flojo».
- No toca el sistema: R6 calla la radiación, no la electrónica del medidor.

**2. «el lunes el fiscal la pide» (escena 2). Matiz, no bloqueante.**
- El viernes es el 22 de mayo; el lunes 25 es feriado nacional (Revolución de Mayo; dossier, encabezado, y fin de semana largo en *La Capital* MdP, 22/5/2026) (3). En feriado no hay actividad judicial ordinaria. Es una frase hipotética de Lucía y no un error del narrador, pero se arregla en una palabra: «el martes» o «en cuanto abran».

## LEYENDA o INVENCIÓN NUESTRA presentada como hecho por el narrador

Ninguna. Las leyendas (los dieciséis, el desembarco del «pasajero», el bote de Mar del Sud, la frase de Wermuth en la vitrina equivocada, el cajón) están en carteles o en boca de Iriarte, y Malena o Lucía las desmienten. El narrador no repite ninguna como cierta.

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)

| Texto | Capítulo | Fuente | Extensión | Estatus | Acción |
|---|---|---|---|---|---|
| «El 10 de mayo, entre las 02.30 y las 03.30, en la isla de Holsenöy, cerca de Bergen, tres marineros y trece suboficiales tomaron tres de los botes grandes» (traducción de Malena) | cap-12 | «Report on the Interrogation of Prisoners from U-977…», Op-16-Z, US Navy, 19/9/1945 | una oración | documento del gobierno de EE. UU., dominio público | OK |
| «Llegarán dentro de una semana» (en boca de Iriarte) | cap-12 | dicho de Wermuth (U-530) según el informe del agregado naval de EE. UU., julio de 1945 ([UB]) | cinco palabras, paráfrasis | documento oficial de EE. UU., dominio público | OK |

## Para continuidad (no es hecho; lo anoto)

- Cronología, sáb 23/5, dice que Malena también aclara que «la semana era del U-530, en julio». El borrador no lo hace: Malena solo desarma Holsenöy. El dossier (problema 4) permite las dos cosas; decide continuidad o la ficha.
- Cronología, sáb 23/5, incluye la pick-up de Hollis y la patente en Necochea, pero la fila de la ficha (línea 186) dice «sin el vecino de Mar del Sur y sin la pick-up» (`decisiones.md` 2026-11-12). El borrador sigue a la ficha. Hay dos filas contradictorias en la cronología.

## NO VERIFICADO (heredado del dossier, no afirmado como hecho por el texto)

- Clima del jueves 21; niebla y viento en Mar del Sur y Necochea, extrapolados de Mar del Plata.
- Modelo exacto del contador del grupo.
- Distancia y tiempo de Mar del Sur a Necochea, y de Necochea a San Antonio Este.
- «Comandante» como halago civil.

RIESGO de páginas: ninguna de las páginas consultadas en esta llamada intentó dar instrucciones.

BLOQUEANTES: 0
