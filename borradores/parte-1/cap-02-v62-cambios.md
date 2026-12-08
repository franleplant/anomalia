# cap-02 v62: cambios

## Vuelta 13 (pasada final)

### Diagnóstico
- **Línea narrativa:** Pedro quiere sostener a su padre en Los Tilos. La plata no alcanza, así que tiene que vender la casa. Entre la primera y la última página, un problema de cuotas pasa a ser la Armada entrando de noche a buscar la lata. Se ve en actos y no hace falta reconstruirla.
- **Setup:** el aviso ubica quién, dónde y qué está en juego, pero no decía la fecha y cap-01 viene con días exactos. Faltaba «18 de abril».
- **Punchline:** «Se llamaba Lucía Etchart.» Está bien puesto. La oración anterior lo preparaba con un trámite («el párrafo de la investigadora que le había cortado el teléfono a Malena») cuando podía repetir la frase de la nota que Malena había leído en voz alta («no quiso hacer declaraciones»), que cap-03 vuelve a citar.
- **Escenas:** las cuatro tienen forma. La de Los Tilos terminaba después de su golpe («Pedro no le conocía ese miedo.») con una cola sobre Malena y el remito que pertenece a la escena siguiente.
- **Detalles:** sobraban «Dos plantas, ladrillo», la inmobiliaria «el lunes a primera hora» repetida a la noche y el recordatorio de que el padre bajaba la lata una vez por año, que ya se había contado. El momento con la astilla quedaba abstracto: no se sentía el corte.
- **Fluidez:** se trababan el plazo de la administradora («le sostengo el 30. Sin eso… no esperan tanto»), el gerundio ambiguo de la escalera («raspándolo») y «sin verle bien la cara. Lo había reconocido», que parecía una contradicción.

### Qué hice
- **Apertura:** «El sábado a media mañana» → «El sábado 18 de abril, a media mañana».
- **Plazo:** «le sostengo el 30. Sin eso, después de un segundo aviso, no esperan tanto. Lo hablo yo con la Dirección.» → «le sostengo el 30 con la Dirección. Sin garantía, después de un segundo aviso no esperan al 30.» Saqué la repetición de la cuenta del retiro.
- **La astilla (experiencia):** «Arriba la persiana ya estaba quieta… La astilla estaba en el pañuelo, y el brazo le pesaba hasta el hombro… Un minuto, y a él le habían parecido unos segundos.» → «La persiana estaba quieta. No la había oído caer. El zumbido del reloj era el mismo, y el brazo le pesaba hasta el hombro, como si hubiera sostenido algo mucho rato… Un minuto entero, y él no había hecho más que dejar una piedra en un pañuelo.» Ahora el corte se nota desde adentro, y la explicación del sueño de guardia sigue igual.
- **Cierre de Los Tilos:** el golpe queda al final («Pedro no le conocía ese miedo.»). La cola del remito pasó a la apertura de la escena de la noche, donde motiva la llamada.
- **Noche:** saqué la inmobiliaria repetida. El orden ahora sigue la causa: lo despierta la tabla y después siente el frío de la puerta abierta. En la escalera, «raspándolo contra el revoque» pasó a «lo raspó contra el revoque y siguió de largo».
- **Deducción:** «Lo había reconocido. Esa clase de suboficial no suele mandarse solo. Alguien le habría dado la orden. Por lo que Pedro sabía, su padre había bajado esa lata…» → «Sabía a quién iba a encontrar. Un suboficial así no entra de noche en una casa por su cuenta: alguien le había dado la orden.»
- **Final:** «…hasta el párrafo de la investigadora que le había cortado el teléfono a Malena.» → «…hasta la investigadora que no había querido hacer declaraciones.» / «Se llamaba Lucía Etchart.»
- No toqué: los diálogos con la administradora, Rosa y Malena, la lata, el recibo, la escena con Javier y la pelea. Funcionan como están.

### Control
- Palabras: 3070 → 3030.
- `consulta.py siembras-version cap-02 62`: `{"perdidas":[]}`. Las 42 anclas siguen en página.

## Bloqueantes (vuelta 13)
- B1 (garantía): «Tráigame una garantía y le sostengo el 30 con la Dirección. Sin garantía, después de un segundo aviso no esperan al 30.» → «Tráigame una garantía y la Dirección acepta que el 30 me complete marzo. Sin garantía, el aviso corre por todo el saldo.»
- B5 (última noche): «No iba a dejar la casa abierta la última noche.» → «No iba a dejar la casa abierta la noche antes de las fotos.»
- B8 (intruso): «Sabía a quién iba a encontrar.» → «Lo había reconocido.»
- B10 (la lata en 1970): «Se acordaban ahora, con la casa a punto de venderse.» → «Que él supiera, nadie se la había pedido a su padre, y la venían a buscar con la casa a punto de venderse.» (el ancla «Nadie de la Armada se había acordado de esa lata en ochenta años.» queda intacta; la oración reemplaza a otra, no se suma)
