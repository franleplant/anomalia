# cap-18 v27: cambios

## Vuelta 10
Fuentes: `informes/refinado/escenas-cap-18.md`, `informes/refinado/plan-v10-global.md` (cap-18 no tiene fila propia: sin ensayo, quiebre ni experiencia asignados). Modo 2, edición mínima.

1. GRAVE E1 (motivo del pedido): «Del Brazo traía el cajón que Tomás había cruzado para la Marina en el 52, y Zubiría era el único nombre que podía atarlo a la firma de su padre.» Cose el salto desde cap-16.
2. E1→E2: el café abre orientado («donde pasaba las mañanas Basualdo, que había sido archivero de la Base hasta el 98»); salen «—Usted fue archivero de la Base. / —Hasta el 98.», que le recordaba a Basualdo lo que los dos sabían, y «sin abrocharse la campera». La pregunta pasa a «¿Le quedó la llave?».
3. Diálogo: «La Custodia, un grupo de Informaciones, lo guardaba aparte» (glosa) → «Lo guardaban aparte los de la Custodia, en el Especial 45.»
4. Micro-detalle: «giró la llave en dos tiempos» → «giró»; el reenvío de cajas en una oración («el apellido Zubiría lo llevó de la 12 a la 31»); «la cortó con la llave del departamento» → «cortó la cinta».
5. MENOR (dos partes): «este a máquina» → «este a máquina y once días anterior», para separar el periscopio del 18 de la ausencia del 7.
6. GRAVE E4 (la ausencia): «Dónde había estado el suscripto… alguien había mirado el reloj al irse y al volver.» → «El parte fijaba dos horas, la de la orden y la de encontrarlo, y nada en el medio. Su padre, a los dieciocho, había pasado esas cuatro horas ido en una playa. Quién había estado a su lado mientras tanto, el parte no lo decía.» Distingue lo que el papel fecha de lo que nadie firmó y lo deja como pregunta.
7. GRAVE E4 (Clausura): antes de «La ladera dibujada…» entra «En el 52 Tomás había cruzado el cajón largo de noche, y a uno lo habían dejado vivo. Adónde, el viejo no quiso decirlo.» «Con lo que haya adentro» queda como amenaza concreta, sin ubicación confirmada.
8. Micro-detalle: fuera «Pedro devolvió la ficha a su lugar, al fondo.»; «Sostuvo el teléfono sobre la hoja y le sacó la foto» → «Esa hoja también la fotografió, con su renglón en el medio.»; «Pedro fotografió la tapa con todo lo demás y se enderezó.» → «Fotografió la tapa.»
9. Medina: «—Esto es material del Especial 45 en reorganización. No tenés acceso.» → «—No tenés acceso a este material.» (la fórmula queda para la nota y el comunicado).
10. Pedro ante Medina: tres excusas → dos («La puerta estaba abierta. Esa cerradura cede si uno se apoya.»).
11. Registro E6: «Lo escribió así y le dio vuelta el formulario.» → «Lo escribió y le pasó el formulario.» Quedan «21.08», «Sin elementos» y las anclas de P-051. El teléfono boca abajo de Medina queda (gesto-firma suyo).
12. E10: «con el sobre de la cuota de mayo, que todavía debía» (por qué la lleva en junio). La administradora reparte el dato: reconoce al hombre por el abrigo, Pedro pregunta «¿Cómo entró a la casa?» y ella da las llaves, el sábado 18 y el lunes. La orden y el asiento se funden: «Anótelo en el legajo, por favor.» y «Ella lo escribió en el legajo de Javier, con su letra redonda, y Pedro firmó al lado.»; sale «—Claro, don Pedro.» y el «Yo firmo al lado» dicho.
13. E11: las dos cucharadas → «se lo fue dando a cucharadas».

No atendido:
- Las tres explicaciones al cabo de la barrera quedan: son el tic de Pedro cuando miente (datos de más).
- Montiel en la ausencia de 1945: Pedro no lo conoce; la pregunta queda abierta sin nombre.
- El final con Malena queda sin réplica de Pedro: «Pa» y las fotos pasadas sin cortar alcanzan.

Siembras: `consulta.py siembras-version cap-18 27` sin pérdidas.

## Arreglos de verificación (vuelta 10)
- BLOQUEANTE · «Del Brazo traía el cajón que Tomás había cruzado … y Zubiría era el único nombre que podía atarlo a la firma de su padre.» → «Del Brazo traía la historia del cajón que Tomás había cruzado para la Marina en el 52. Zubiría había firmado el recibo de su padre y el remito del lote Huemul.» (remito de cap-02).
- BLOQUEANTE · «Su padre, a los dieciocho, había pasado esas cuatro horas ido en una playa.» → «la de la orden y la de encontrarlo consciente, y nada en el medio. Su padre, a los dieciocho, se había quedado ido en una playa.»
- AJUSTA · «Estaba en la mesa de siempre» → «Basualdo estaba en la mesa de siempre».
- AJUSTA · «Lo guardaban aparte los de la Custodia, en el Especial 45.» → «La Custodia, un grupo del servicio, lo guardaba aparte en el Especial 45.»
- AJUSTA · «y el apellido Zubiría lo llevó de la 12 a la 31.» → «. Por el apellido Zubiría encontró la caja 12. La bajó, y el índice de adentro lo mandó a la 31.»
- AJUSTA · «este a máquina y once días anterior» → «a máquina, fechado once días antes».
- AJUSTA · «y a uno lo habían dejado vivo. Adónde, el viejo no quiso decirlo.» → «. A uno de los dos alemanes lo habían dejado vivo. Tomás no le había dicho dónde.»
- AJUSTA · «con el sobre de la cuota de mayo, que todavía debía» → «con el sobre para pagar la cuota de mayo, que creía pendiente».
- AJUSTA · «es el mismo que en abril le trajo a don Javier el abrigo del ropero.» + «—¿Cómo entró a la casa? / —Con las llaves … Se las llevó el sábado 18 y las devolvió el lunes.» → se restaura el ancla del ledger palabra por palabra: «es el mismo que en abril vino por las llaves de la casa de don Javier, el sábado 18, para traerle el abrigo del ropero. Las devolvió el lunes». La pregunta de Pedro se quita porque el ancla ya trae cuándo tuvo las llaves; repetirla duplicaba el dato.
- AJUSTA · «y se lo fue dando a cucharadas» → «y le fue dando el caldo a Javier a cucharadas».
