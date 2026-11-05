# Personajes — Anomalía

Capa 4 del diseño (`workflow.md`, Fase 1), junto con `biblia/facciones.md` (las organizaciones, sus planes y la cronología entre bambalinas) y `biblia/lugares.md`. Respeta `biblia/nucleo.md`, `biblia/historia-secreta.md` (piezas `HS-NN`) y `biblia/sistema.md` (reglas `R1`-`R21`). Toma como base el reparto previo y lo revisa con `investigacion/`; cada cambio está en la sección 8 y en `decisiones.md` (2026-11-02, capa 4).

**Cómo se usa.**
- Un personaje por encabezado `###`. Las líneas **Voz** y **Manías** las copia `libro.py contexto` al escritor; por eso dicen cómo habla y qué hace, no qué piensa.
- Lo que cada uno sabe el 13 de abril de 2026 está en `biblia/historia-secreta.md` §3; acá solo se agrega lo que la capa 2 no fijó.
- La línea **Qué oculta** alimenta `escaleta/relaciones.md` (capa 6). **Decisiones por Parte** es la columna de la pregunta moral: cada protagonista decide algo con costo en cada Parte (`nucleo.md`, anclas).
- Lo que un personaje cree del objeto está en `biblia/sistema.md` §7; acá, solo cuando define su arco.
- Personas reales: sección 6. Ningún personaje inventado ocupa un cargo real reconocible.
- **Tics y percepción.** La tabla de tics exclusivos y la percepción por punto de vista de `biblia/estilo.md` §3.1 mandan. Las líneas **Manías** y **Voz interior y percepción** de esta biblia están alineadas con ella (`decisiones.md`, 2026-11-04, alineación de tics): ningún tic, manía ni forma de percibir se repite entre dos personajes. Si una ficha o un borrador le da a alguien un gesto de la tabla que no es suyo, se corrige la ficha o el borrador, salvo que la escena lo use como dato (alguien que lo hace por encargo o imitando a su dueño).

---

## 0. Cambios de nombre de esta capa

Regla del arquitecto: ningún personaje con nombre comparte inicial y sonido con otro ni difiere en una o dos letras, y los que aparecen juntos llevan iniciales distintas. El reparto previo tenía choques (Kessel, Hessler y Kreimer; Marta y Martha; Ramiro, Ramón y Raúl; Soto y Sosa; Ferreyra y Freire; Ibáñez e Ibarra; Brandt y Barría, juntos en la escena de 1952) y uno de riesgo (Barría, apellido posible de familias reales de Villa La Angostura). Renombrar ahora cuesta un reemplazo de texto; después cuesta capítulos. Las capas siguientes, el plan, el ledger y la ficha de `cap-00` se alinean con esta tabla (pendiente registrado en `decisiones.md`).

| antes | ahora | por qué |
|---|---|---|
| Ewald Kessel | **Ewald Vogel** | Kessel, Hessler y Kreimer no pueden convivir (K/H y "-essel/-essler"); Vogel no comparte inicial con nadie de sus escenas (Javier, Zubiría, Brandt, Dalldorf, Tomás) |
| Konrad Hessler | **Konrad Pfister** | Hessler y Hanna aparecen juntos (la operadora y su jefe) con la misma inicial; además, Hessler y Héctor |
| Martha Boois | **Abigail Boois** | Martha y Marta |
| Marta Rivas de Etchart | **Susana Lombardi de Etchart** | Marta y Malena; Rivas y Richter; Elsa, el primer reemplazo, difería de Rosa en dos letras |
| Ramiro Quiroga | **Gastón Quiroga** | Ramiro, Raúl y Ramón; aparece casi siempre junto a Lucía, así que no puede llevar su inicial |
| Ramón "Toro" Gauna | **Sergio Funes** | Ramón y Ramiro; Gauna y Hanna difieren en dos letras; "Toro" y Tomás |
| Ricardo Olaciregui | **Ernesto Olaciregui** | Ricardo y Richter |
| Valeria Soto | **Valeria Medina** | Soto y Sosa |
| Nadia y Julián Sosa | **Nadia y Julián Acosta** | Sosa y Rosa difieren en una letra |
| Ismael Ferreyra | **Ismael Cejas** | Ferreyra y Freire |
| Facundo Ibáñez | **Facundo Tello** | Ibáñez e Ibarra |
| Héctor Ledesma | **Hugo Iriarte** | Héctor y Hessler; Ledesma y Lewin; comparte escena con Pedro, así que no lleva la P |
| Russell Tate | **Glenn Hollis** | Russell y Rosa; Tate y Wade difieren en dos letras |
| Owen Marsh | **Owen Dekker** | Marsh y Malena; un apellido en W chocaba con Wade, con quien trabaja |
| Graciela Ortúzar | **Silvia Ortúzar** | Graciela y Gauna; Inés, el primer reemplazo, difería de Funes en dos letras |
| Carmen Lago | **Amparo Nogueira** | Carmen, Caroline y Cardozo; Lago y Hugo difieren en dos letras |
| Karl Dalldorf | **Ulrich Dalldorf** | Karl y Kreimer; el apellido se mantiene (verificado en `decisiones.md`) |
| Fritz Adler | **Emil Adler** | Fritz y Freire |
| marinero Cardozo | **marinero Montiel** | Cardozo y Caroline; Aquino y Aurelio, Núñez y Yáñez |
| Anselmo y Tomás Barría | **Anselmo y Tomás Yáñez** | Barría y Brandt, juntos en la galería; riesgo de coincidir con familias reales del pueblo (`patagonia-hoy.md`, Riesgos) |
| estanciero sin nombre (HS-08) | **Gottlieb Dörr** | lo pide HS-08 |

En la prosa, a Zubiría se lo llama siempre por el apellido: "Aurelio" aparece solo en documentos (comparte inicial con Anselmo, con quien está en la escena de 1952).

---

## 1. Protagonistas

### Lucía Etchart
- **Datos.** Nacida el 14 de febrero de 1981 en San Carlos de Bariloche (45 años). Secundario en Bariloche; los dos primeros años de física en Córdoba; ingresa al Instituto Balseiro a fines de julio de 2001; licenciada a fines de 2003, con tesis dirigida por Osvaldo Kreimer; doctora en Física por el Balseiro en 2009, también con Kreimer (`fisica.md`, Notas 2). Investigadora del Centro Atómico Bariloche en un grupo de análisis de superficies sin nombre en el libro ("el grupo"), usuaria experta del TOF-SIMS real del CAB (INVENCIÓN el grupo; HECHO el instrumento, `fisica.md`, Notas 1). Divorciada sin hijos de un astrónomo chileno (separación amistosa en 2019). Vive sola en una casa de madera en Melipal, con vista al lago. Concursa, en 2026, un cargo más alto en la carrera de la CNEA (el nombre exacto del escalafón, NO VERIFICADO: la prosa dice "el concurso").
- **Voz.** Frases cortas, sustantivos exactos, unidades siempre. Corrige a los demás en voz baja y sin pedir perdón ("No son grados, son kelvin"). Usa "a ver" para frenar a otro. No dice malas palabras en el laboratorio; afuera, sí, y bien. **Humor propio** (rediseño 2026-11-04): mordaz y de órdenes de magnitud; se burla de lo inflado poniéndole la cifra al lado («Un milagro de cuatro décimas.»), y de sí misma antes que nadie («La hija del borracho, sobria, a las once de la noche, con un espectrómetro. Qué progreso.»). Cuando tiene miedo no se pone seria: se pone exacta y un poco cruel, y después pide perdón con un dato que al otro le sirve (la comida como respuesta a todo es de su madre).
- **Voz interior y percepción** (alineada con `biblia/estilo.md` §3.1, que manda). Mira contra una línea de base: lo primero que ve es lo que no cuadra con lo esperado (el grado de más en una piedra, la décima que no cierra, la vibración de una mesa antes que la cara de quien la apoya), y lo nombra con unidades. Compara con instrumentos y con magnitudes, nunca con imágenes de poeta. Mide el tiempo con el cronómetro de su padre. Un lugar es lo que se puede medir en él (temperatura, luz, el zumbido de una bomba). No mira puertas ni salidas: no se le ocurre que alguien pueda entrar. Lo que siente le llega como ruido en la medición: la mano que tiembla en el micrómetro, la cifra que relee tres veces; se mira las manos para saber si el temblor es suyo. Cabeza rápida, impaciente, irónica: frases cortas que se alargan cuando algo la toca y se vuelven más técnicas cuanto más le duele; el indirecto libre corta la frase en la cifra y deja la emoción en la unidad («Tres grados y medio. Kelvin, para el caso.»). Su deseo (el concurso, saber si su padre tenía razón), su miedo (ser él) y su humor se ven ahí.
- **Aspecto** (fijado en cap-04, por la foto de la credencial en la tele): pelo corto. Ninguna página la muestra con otro largo salvo que una diga que se lo dejó crecer.
- **Manías.** El cronómetro de bolsillo de su padre: lo usa cuando una hora va a decidir algo, una vez por capítulo, y la anota en el margen. Mide el blanco antes y después y pide una segunda medición; fotografía un sello antes de romperlo, sin regla (la regla al costado es de Malena); pide una segunda persona para abrir una caja y le lee en voz alta el número del precinto. Nunca cambia la cifra: cambia el procedimiento. Se mira las manos cuando algo tiembla cerca, para saber si son las suyas (su padre temblaba; ella no). No aguanta el agua fría: en enero de 2026 se metió en el lago, en Melipal, hasta los tobillos, y salió a los diez segundos (cap-03; Gastón se lo recuerda). Medir el blanco, pedir la segunda medición, cronometrar y anotar la hora son solo de ella (§3.1): ningún otro personaje anota la hora en escena (Rosa la escribe en su cuaderno como formato de documento, no como gesto) y Pedro cronometra una sola vez, por encargo de ella (cap-09). No son suyos: las puertas, el pulso, contar gente, la regla al costado.
- **Historia.** Hija de Raúl Etchart y de Susana Lombardi. En 1997, a los dieciséis, vio a su padre volver de noche del Centro sin saber qué hora era, sobrio, y anotar todo en un cuaderno; después lo vio beber. En 2003, alumna de licenciatura y con Kreimer como director de tesis, declaró ante una comisión interna de la CNEA que revisaba la apelación de Raúl: que los cuadernos de su padre mostraban confusión y que lo había visto beber de noche. Su declaración cerró el caso. Raúl murió de un ACV en 2004 sin volver a hablarle de física. Lucía construyó la carrera sobre esa declaración: ser todo lo que su padre no fue.
- **Herida.** Ayudó a que no le creyeran a su padre, y la frase con que se lo justificó ("lo que no se mide dos veces no existe") no es suya: se la enseñó Kreimer.
- **Deseo.** En la superficie, concreto y con fecha: el concurso de junio, la plaza que la saca para siempre de ser "la hija de"; para eso, terminar el catálogo del lote Huemul limpio y antes de la disposición final (fin de mayo). Quiere también algo chico y suyo: una semana de enero sin nadie y sin teléfono; se lo dice en broma a Gastón en cap-03 y no la tiene nunca. En el fondo: saber si su padre tenía razón sin tener que admitir lo que ella hizo. Desde cap-01 ese fondo tiene un objeto: la muestra S-114, que su padre midió en noviembre de 1997, con su letra en el sobre («no cierra»).
- **Miedo.** Terminar como él: que le tiemblen las manos, que la miren como lo miraban, que una cifra la deje sola. Es un miedo del cuerpo, no una idea: se mira las manos (cap-01, la lapicera que tiembla y que no es ella). En la Parte Uno lo que más teme no es equivocarse sino tener razón en lo mismo que él. El segundo miedo es el agua fría, y el libro se lo cobra (cap-29, cap-33).
- **Necesidad.** Pasar de medir a atestiguar. Aprender que lo que no se puede medir dos veces igual existe igual (R16) y que se mide de otra manera.
- **Qué oculta.** 2003, a todos; a Pedro, hasta cap-29. A su madre, que leyó los cuadernos de Raúl en 2003 y entendió más de lo que dijo. **Desde cap-05** (rediseño 2026-11-04): que Kreimer filtró el borrador. Lo descubre el jueves 30 a la noche con la figura 3, lo enfrenta el viernes 1 de mayo en Dina Huapi, él lo admite ("para protegerte") y ella acepta callarlo: deja que Gastón, a quien ya acusó delante del grupo, siga cargando la culpa, para no quedarse sin el único que la defiende adentro. Lo que elige no hacer es la otra mitad de la cuenta: no pregunta por qué él sabía tanto, de quién la protegía, ni si "protegerla" se parecía a lo que le hicieron a su padre. La dice entera en voz alta en cap-25.
- **Qué cree al empezar.** "Una verdad sin prueba vale lo mismo que una mentira, y quien las confunde termina como papá."
- **Qué cree al final.** Hay verdades que existen porque alguien las vio y se hizo cargo de haberlas visto. Medir sirve para que te crean; atestiguar es lo que te pide la verdad.
- **Decisiones por Parte** (la pregunta moral, con su costo).
  - Uno: no borra la cifra de S-114 ni la explica como contaminación, aunque el sobre de su padre le dice que medirla es repetirlo; escribe el borrador que la expone. Costo: la filtración y el ridículo, como su padre. Y la decisión contraria, en la misma Parte: acusa a Gastón en caliente delante del grupo; esa noche la figura 3 le da otro nombre; enfrenta a Kreimer, él lo admite, y ella decide callarlo y dejar a Gastón con la culpa (cap-05). Lealtad o complicidad, en ella. Al cierre de la Parte rompe la faja de S-114 de noche para medir la astilla contra ella antes de la disposición final (cap-07). Costo: la causa que le cae en cap-10.
  - Dos: usa la astilla en ella misma, sin permiso de nadie, y sigue midiendo suspendida; filma el Geiger que cae a cero junto al cesio y decide no publicarlo cuando ve lo que queda en el video (cap-12, ALTA-2). Costo: el laboratorio, la protección del Centro y horas de su vida.
  - Tres: es el foco de la ronda del solsticio y pregunta "quién te tocó" delante de veintitrés desconocidos (cap-19); entra a la galería y pide a su padre entero (cap-22). Costo: Julián, que murió por su pregunta; cinco horas; la casa de Tomás; ver a su padre sobrio.
  - Cuatro: después de leer "P. Freire", vuelve a dejar entrar a Pedro (cap-25) y le cuenta 2003 (cap-29). Costo: perdonar sin que le pidan perdón primero, y ser vista.
  - Cinco: convoca a los peregrinos como testigos con un plan (sentarse en la franja y no dejar cargar hasta las diez, cap-31); en la playa no deja que se hunda y arma el relevo, con los ausentes y los fogones dentro del radio porque leyó el croquis (cap-33); en septiembre, contra la prohibición de la jueza, libera las grabaciones empezando por su propia de 2003 (cap-37). Costo: los que están en el agua porque ella los llamó; Tomás; once días; la carrera; una causa penal; ser para siempre "la que vio".
- **Gana:** la verdad sobre Raúl; los 211 nombres de Hanna Lewin; la amistad de Pedro; su madre. **Paga:** once días de ausencia en septiembre; no se despide de Tomás (estaba ausente cuando murió); su carrera en la CNEA (rechaza volver con retractación); una imputación por la sesión; la exposición pública de 2003.
- **Relación con Pedro.** Amistad entre dos personas heridas por la misma institución desde lados opuestos, sin romance (`decisiones.md`). Desconfianza (Uno-Dos), alianza (Dos-Tres), ruptura (Cuatro, el sobre), reconciliación (Cuatro, 2003), y la astilla en la playa (cap-38).

### Pedro Freire
- **Datos.** Nacido en Mar del Plata el 11 de septiembre de 1961 (64 años en el otoño y el invierno de 2026; cumple 65 el 11 de septiembre). Escuela Naval Militar de 1979 a 1982; guardiamarina en 1983; destinado a la Base Naval Mar del Plata en 1984. Destructores y avisos en los ochenta; Servicio de Inteligencia Naval en los noventa, bajo Ernesto Olaciregui; capitán de corbeta en 1997; capitán de navío; retirado en 2016. Viudo de Silvia Ortúzar (murió de cáncer en 2021). Una hija, Malena (34). Vive en un departamento frente al puerto de Mar del Plata. Infarto en 2019, dos stents, medicación diaria; el cardiólogo le prohibió el frío y los esfuerzos. La obra social militar se disolvió en febrero de 2026 (HECHO, `patagonia-hoy.md`); desde entonces paga de su bolsillo la cuota de la residencia de su padre, con atraso. Físico (cap-05, visto por Lucía): alto, pelo blanco cortado corto (no al ras: el pelo gris al ras es de Ibarra), campera azul cerrada hasta el cuello; respira por la boca cuando se cansa; aparenta unos sesenta y cinco.
- **Voz.** Preciso, con ironía de cámara de oficiales; dice "afirmativo" en broma y "negativo" en serio. Sin malas palabras delante de mujeres mayores. Llama a los lugares por su rumbo ("al sudoeste del muelle"). Algunas palabras en gallego que aprendió de su abuela: "carallo" cuando se le cae algo. A su padre le dice "papá", en castellano ("meu fillo" es de Javier, que se lo dice a él). Cuando miente, da más datos de los necesarios: ese tic es solo suyo.
- **Voz interior y percepción** (alineada con `biblia/estilo.md` §3.1, que manda). Mira el espacio como una carta náutica y un puesto de guardia: rumbos, distancias, salidas, quién está a espaldas de quién, qué grado tiene el que habla y a quién le rinde; un lugar es un fondeadero bueno o malo. Lee los documentos por lo que no consta y a la gente por cómo se para y por lo que no pregunta. El mar y el clima le llegan antes que los objetos (el viento que rola, la marea, el olor del puerto). Compara con el mar, con la Armada y con el puerto de Mar del Plata de su infancia, el de la familia gallega: lo de su abuela y de su madre (el caldo, «carallo», el repollo porque no había grelos) le vuelve con los olores, no con las ideas. Mide el tiempo en guardias y por el cuerpo enfermo: las pastillas que cuenta, el frío que le prohibieron, el cansancio; nunca con el pulso (es de Nadia) ni con cronómetro (es de Lucía, salvo el encargo de cap-09). Ordena lo que ve como una orden de operaciones (situación, misión, ejecución), no como un asiento de bitácora (hora, posición, viento: es de Dalldorf). Su indirecto libre tiene la ironía de la cámara de oficiales cuando tiene miedo y la culpa ordenada como un parte: impersonal cuando algo le duele («Se vendió la casa.»; el «se procede» es de Ibarra). Cuando miente, piensa en datos de más.
- **Manías.** La guardia de cuatro: desde que se retiró se despierta a las cuatro, hace café, mira el puerto por la ventana; se muestra una vez en el libro entero en la Parte Uno (cap-02) y vuelve solo cuando se rompe. Mira salidas y puertas antes que caras, se sienta de cara a la salida y cuenta las salidas: es su manía y de nadie más (§3.1; ni Javier ni Ibarra). Cocina caldo gallego los sábados para llevarle a su padre el domingo. Cuenta las pastillas en la palma, una vez por Parte como mucho, cuando el corazón decide algo (cap-04, en la escalera). El pulso no: es de Nadia.
- **Historia.** Nieto de un pescador gallego de Cangas do Morrazo instalado en el puerto de Mar del Plata. Su padre entró a la Armada para ser "argentino de verdad"; Pedro heredó la carrera, la lealtad y el silencio. Entró a la Escuela Naval en plena dictadura. En 1984, recién destinado a la Base, le tocó una guardia que no contó nunca (ver **La dictadura**). En los noventa sirvió en inteligencia naval bajo Olaciregui, que fue su mentor y es padrino de Malena. En 1996 lo llevó en auto a Villa La Angostura a "tomar el té con un anciano" y esperó afuera. En 1997 llevó un sobre cerrado de Olaciregui al Centro Atómico Bariloche, lo entregó en mano a un tal doctor Kreimer y firmó la constancia de entrega. No preguntó qué había adentro.
- **La dictadura** (requisito de `layout.md`; PU-81). Pedro fue cadete en la Escuela Naval de 1979 a 1982: no participó de la represión ni la vio de cerca. Oyó lo que se decía entre cadetes y no preguntó. El 28 de junio de 1984, la CONADEP fotografió en la Base Naval Mar del Plata las dependencias en planta baja del galpón de buzos, reconocidas por un testigo (HECHO, Archivo Nacional de la Memoria). INVENCIÓN: ese día el guardiamarina Freire estuvo de guardia en la puerta del galpón, con la orden de mirar hacia afuera; la orden se la dio un capitán de corbeta de inteligencia de apellido Olaciregui, un mes después de su bautismo en el Brazo. Pedro oyó, a sus espaldas, a un hombre que reconocía un lugar por el ruido de una persiana. No se dio vuelta. Su padre, en 1945, se dio vuelta. Es lo que Pedro calla desde entonces, a Malena sobre todo, y es la misma imagen del libro (el centinela de espaldas al mar) vuelta del otro lado. Límites: ningún nombre, rostro ni testimonio real en escena; el testigo no tiene nombre ni se describe más allá de su voz; los jefes de Pedro son inventados y no coinciden con ningún condenado; nada se dramatiza del galpón por dentro. Entra en el libro por una nota de servicio (epígrafes de la Parte Tres) y por una escena con Malena en la caída.
- **Herida.** La institución que le dio un nombre a su familia le pidió siempre que no mirara, y él obedeció mejor que su padre. Con Malena, la herida es otra: después de la muerte de Silvia se encerró, y su hija, que escribe sobre crímenes de la dictadura, lo ve como un militar más que cubre a los suyos. Tiene razón en una cosa que ella no sabe.
- **Deseo.** Entender qué le pasó a su padre la noche de 1945 y que el viejo muera sabiendo que alguien le creyó.
- **Necesidad.** Darse vuelta. Entender que la guardia se hace por las personas, no por los secretos.
- **Qué oculta.** A Malena: 1984 (Olaciregui se lo dice en la cara en cap-30; él se lo confiesa a ella en cap-36). A Lucía: el sobre de 1997, que recuerda vagamente y no conecta hasta cap-24. A sí mismo: que Olaciregui lo eligió en 1984 porque obedecía bien.
- **Qué cree al empezar.** "La Armada nos dio todo: a mi padre un país, a mí un oficio. A quien te da el nombre no se lo traiciona. Alguien tiene que quedarse de guardia."
- **Qué cree al final.** La lealtad a la institución es decirle la verdad, aunque sea contra ella. Su padre cumplió órdenes que no entendió; él entiende y decide.
- **Decisiones por Parte.**
  - Uno: vende la casa del Puerto, la del abuelo pescador, para que no le den el alta a su padre en Los Tilos (firma el boleto el jueves 30 de abril, el día del corte), y le dice que no a la plata que le ofrece Olaciregui (cap-04); después de que un hombre de guantes lo tira por la escalera de esa casa buscando lo que su padre guardó, viaja a Bariloche con la astilla contra el consejo de su mentor y de su cardiólogo. Costo: la casa, la primera mentira a su mentor, y el corazón.
  - Dos: pone la mano junto a la de Lucía para parar el auto en la caleta (cap-13). Costo: cinco horas en el frío con un corazón operado.
  - Tres: entra de noche al archivo de la Base (cap-18). Costo: la celda, el comunicado que lo llama inestable, la ficha con su propio nombre.
  - Cuatro: descose el manual de su padre (cap-24); va a buscar a Valeria con la ficha de su padre y la acompaña a declarar ante la jueza, firmando una declaración que lo incrimina por la entrada al archivo (cap-28); le dice que no a Olaciregui en la orilla aunque Olaciregui lo amenaza con 1984 (cap-30). Costo: el mentor, los honores, la cuota del geriátrico que el mentor ofrecía pagar, y que 1984 se sepa.
  - Cinco: rompe la promesa que le hizo a Malena y detiene el casco con la mano (cap-32); saca a su hija de abajo de las piedras (cap-34); da el parte verdadero; declara (cap-36) y le cuenta 1984 a su hija; en septiembre, de guardia en la puerta del depósito del Centro Atómico, mirando hacia adentro (cap-37). Costo: segundo infarto, uniforme, honores.
- **Gana:** a su hija; la verdad de su padre; su voz frente a la Armada. **Paga:** un segundo infarto con daño permanente (no vuelve a navegar); la pérdida de los honores de retiro y del derecho a vestir el uniforme por sanción administrativa (mecanismo exacto, NO VERIFICADO: lo fija el dossier de cap-36); la amistad con Olaciregui; la exposición pública del sobre de 1997.

### Tomás Yáñez
- **Datos.** Nacido el 9 de mayo de 1936 en Villa La Angostura (90 años). Hijo de Anselmo Yáñez, lanchero chilote del Nahuel Huapi, y de una madre de Puerto Montt que murió en 1942, cuando él tenía seis. Fue lanchero, carpintero de ribera y cuidador de casas de veraneo. Soltero. Vive solo con una gata vieja, la Chola, en la casa de alerce que levantó su padre en el puesto de la vieja estancia Dörr, sobre la costa del Brazo Última Esperanza, a unos dos kilómetros por agua de la galería y a la vista de su ladera (R15; ver `biblia/lugares.md`). Al pueblo va con un vecino o en el colectivo internacional que pasa por la ruta a Chile.
- **Voz.** Trata de usted a todos, incluso a la gata. Giros chilotes y de otra época ("al tiro", "harto", "fíjese", "¿cierto?"). Humor seco y cortés; contesta una pregunta con otra cuando tiene miedo. Dice "el caballero" por cualquier hombre que no conoce y "el visitante" por el de mayo.
- **Voz interior y percepción** (alineada con `biblia/estilo.md` §3.1, que manda). Mira como un lanchero y carpintero de ribera: el agua del lago, quieta o rizada (si hay viento arriba antes de que llegue abajo; la rompiente y la marea son de Javier), la madera (cómo está hecha una cosa, con qué clavo, quién la hizo mal), el tiempo que va a hacer y la luz sobre la ladera. Compara con la lancha, con su padre y con el año de la ceniza. Mide el tiempo por la luz y por los relojes que corrige, nunca por una hora anotada. Mezcla 1952 con hoy sin avisar. Es lento y cortés, y tiene miedo. Los animales y el clima son gente para él. Piensa en refranes, en usted y en vueltas largas; es el único punto de vista que tiene permiso para el registro culto pleno de la guía (la meditación sobre el tiempo, la enumeración heterogénea de setenta y tres años de visitas, la cautela erudita de un viejo que leyó poco y pensó mucho): los capítulos de Tomás son donde la voz se acerca más a Borges. Si `biblia/estilo.md` fija la percepción por personaje, manda la guía.
- **Manías.** Corrige los relojes de la casa todas las noches porque siempre "se le atrasan". Sirve el té en la loza buena aunque venga nadie. Tiene la gata en la falda cuando miente; cuando tiene miedo, contesta una pregunta con otra. (Mirar el Brazo no es una manía: es R15, los minutos que pierde mirando la ladera, y está en **Qué oculta**; mirar el agua por la ventana a la madrugada es de Pedro y su puerto.)
- **Historia.** En marzo de 1951, a los catorce, ayudando a su padre a llevar provisiones a la isla Huemul, espió por una ventana del Laboratorio 2: un hombre de guardapolvo quieto unos minutos con la mano en un cajón largo que, cuando suena la sirena de la lancha, levanta la mano, gira la cara hacia la ventana y se queda así, con la boca abierta, mirándolo a él (cap-00; es lo único que Tomás recuerda de su cara), contadores con la aguja en cero, una bola de acero quieta en el aire. La noche del 15 al 16 de noviembre de 1952, a los dieciséis, llevó con su padre el cajón desde Huemul hasta la galería del Brazo y vio a los hombres de Zubiría matar a Vogel y dejar a Brandt, vivo, con la mano en el casco. Brandt le pidió ayuda en alemán; Tomás retrocedió, tropezó con la punta del cajón, apoyó la mano en el casco y, cuando su padre se la separó tirándole de la muñeca por encima de la lana, perdió tres horas (HS-12). Entre septiembre y noviembre había visto la obra de la ladera desde la cocina, sin saber para qué era («un cateo», le dijo su padre). Volvió en la playa con su padre al lado y la ladera cerrada. En 1953 su padre "se ahogó" en un día de lago quieto. Desde entonces, el primer domingo de mayo, un oficial toma el té con él: Zubiría hasta 1978; en 1979-1983 el segundo de Zubiría, con un oficial joven de acompañante desde 1980; desde 1984, ese oficial, Olaciregui. En 1996 el visitante vino con un chofer que no bajó del auto. En 2011 vio el pueblo tapado de ceniza: sabe lo que es despertarse y no reconocer el lugar.
- **Herida.** Retrocedió cuando Brandt le pidió ayuda, y no sabe si apoyó la mano en el casco por accidente o para no ver.
- **Deseo.** Que alguien sepa lo que pasó antes de que él muera, sin que eso le cueste la vida a nadie más.
- **Necesidad.** Quedarse la próxima vez.
- **Qué oculta.** Dónde está la galería (hasta cap-21). Que la visita de mayo le da miedo y también compañía. Que desde hace unos años pierde minutos mirando el Brazo y cree que es la muerte que se acerca.
- **Qué cree al empezar.** "El que ve, calla, o lo callan. Yo ya estoy viejo para tener miedo, pero lo tengo."
- **Qué cree al final.** La próxima vez no se va. Se queda.
- **Decisiones por Parte** (POV menor: Uno, Dos, Tres, Cuatro).
  - Uno: escribe la carta a la física y no la manda. Costo: nada todavía; es la decisión que no toma.
  - Dos: le miente al visitante y manda la carta con el chofer del colectivo (cap-14). Costo: setenta y tres años de silencio comprado con miedo.
  - Tres: deja la Chola con el vecino del bote, lleva a Lucía a la boca de agua y monta guardia toda la noche de espaldas a la cámara (cap-21, cap-22). Costo: la casa y la lancha.
  - Cuatro: graba su testimonio y le dice que no a Olaciregui (cap-27); dice "La próxima vez no me voy" y oye, sin preguntar, la cuenta que Lucía le hace a Pedro sobre cuánto aguanta un hombre. Costo: la protección que también eran esas visitas.
  - Cinco: mira la ladera y no el casco; le dice "Me acuerdo de todo" a Olaciregui ausente (02:06); cuando suena la carga apoya la mano, para su reloj y sostiene el casco y las piedras de la ladera que caen sobre la playa, 41 minutos (cap-34). Costo: la vida (lo mata el frío del agua y el corazón; la ausencia era más larga). Su cuerpo se recupera y se entierra.
- **Gana:** contar la verdad; quedarse cuando antes huyó; ver a su padre en la última ausencia (no se muestra; se infiere del registro). **Paga:** su casa, incendiada por la Custodia; su vida (es quien se sacrifica, `biblia/final.md`).

---

## 2. Las familias

### Javier Freire
- **Datos.** Nacido el 2 de marzo de 1927 en Mar del Plata, hijo de un pescador gallego del puerto. Marinero voluntario desde 1944 (la conscripción era a los veinte, `mar-del-plata-1945.md`). Destacado en junio de 1945 al puesto de vigilancia costera de Zubiría en San Antonio Este. Después, cabo y suboficial en la Base Naval Mar del Plata, siempre cerca de Zubiría; retirado en 1970 como suboficial primero. Viudo de Amparo Nogueira (murió en 1999). Desde 2022 en la Residencia Los Tilos, con demencia avanzada. 99 años durante el libro; 100 en el epílogo. No muere en el libro.
- **Voz.** Frases sueltas, presente y pasado mezclados. Gallego de su madre, alemán que nunca aprendió, partes de servicio de memoria ("Sin novedad, señor"). Llama "meu fillo" a Pedro y a veces "cabo". Cuando está lúcido, habla poco y con exactitud de marinero.
- **Manías.** Saluda a los enfermeros llevándose la mano a una gorra que no tiene. Cuenta con los dedos (contar gente con el dedo es de Funes). Pide que le den vuelta la silla hacia la ventana, del lado del mar, aunque desde Los Tilos el mar no se ve (rediseño 2026-11-04: la puerta es de Pedro; el centinela que en 1945 tuvo que darle la espalda al mar, de viejo quiere mirarlo). Se calla si alguien le pone algo en la mano.
- **Voz interior y percepción** (solo en el prólogo, a los dieciocho; alineada con `biblia/estilo.md` §3.1, que manda). Mira como hijo de pescador del puerto: el mar (la rompiente, la marea, la resaca que tira), los nudos, las velas, los olores (gasoil, sentina, pan con moho); a un hombre lo mide por si serviría en un bote. No sabe los nombres de las estrellas ni de los alemanes: no sabe qué es Venus ni qué dice el alemán, y lo dice como lo oye o como lo ve. Obedece antes de pensar y piensa con la voz de su padre. Frases simples, concretas, verbos de trabajo: un muchacho. El miedo le llega al estómago, como el mareo del primer embarque (el frío del cuerpo es de Lucía y de Pedro). No mira puertas: a los dieciocho, de centinela, mira la meseta porque se lo mandan y siente el mar a la espalda.
- **La noche de 1945.** Ver `escaleta/prologo/cap-00.md` y HS-07. Desde el rediseño del 2026-11-04 el prólogo no muestra lo que Javier ve en su ausencia, ni la astilla descubierta, ni el texto del recibo, ni la coda del 18 de julio: el lector los recibe después, por Pedro, por Rosa y por Lucía. Detuvo el cajón en la rompiente con la mano, perdió 4 h 11 min, se quedó con una astilla, firmó el recibo del cuaderno "para su destrucción" y, el 18 de julio, un parte de vigía por un periscopio que no vio. Zubiría le devolvió el recibo: "Guárdelo usted. Para que se acuerde de lo que firmó." Lo guardó en su caja con la astilla en el pañuelo.
- **Fragmentos.** Los anota Rosa en su cuaderno (`plan-general.md` §0.3; HS-17): recuerdos de su ausencia de 1945 (la muchacha, los nombres, la isla de las dunas, la palabra con chasquidos, "Nicht ansehen", "Lesen. Jemand soll lesen.") y un solo eco, a las 2:14 del 23 de julio (R21). Son siembras; ninguno resuelve nada solo: cada frase suya se vuelve legible después de que alguien hace algo (en cap-24, "Este no lo quemé" llega cuando Pedro ya tiene las hojas en la mano).
- **El cuaderno.** El 18 de julio de 1945 Zubiría le dio el cuaderno de Dalldorf para quemarlo con los papeles del puesto; Javier quemó el hule y las hojas del medio de un manual de señales, y cosió el cuaderno entre las tapas del manual (HS-07). Lo hizo por lo que vio en la ausencia y por un hombre que se lo dio como algo vivo y le dijo una frase que no entendió.
- **Qué oculta.** Todo, y nada: la demencia lo deja decir sin saber qué dice. En sus ratos lúcidos, oculta que se dio vuelta.
- **Gana:** que le crean en vida; su hijo vivo; los cien años con la familia. **Paga:** su secreto de ochenta años se vuelve público; casi pierde a Pedro.

### Malena Freire
- **Datos.** 34 años (n. 1992). Periodista de investigación en *La Sonda* (medio digital ficticio, Buenos Aires); escribe sobre crímenes de la dictadura y archivos. Ahijada de Olaciregui. Escribe la nota del 19 de abril sobre el lote Huemul: el dato se lo pasó su padrino, "por si te sirve para lo de la Base", y ella encontró la firma de Zubiría (M-1).
- **Voz.** Rápida, frontal, humor ácido; cita fechas y números de expediente; le dice "Pedro" a su padre cuando está enojada y "pa" cuando no. Hace preguntas cerradas para que no le contesten con discursos.
- **Manías.** Graba todo con el teléfono y lo anuncia ("te estoy grabando, eh"). Fotografía documentos con una regla al costado para la escala.
- **Herida.** Su madre murió y su padre se encerró; ella cubrió los juicios por la Base Naval y nunca le preguntó qué hizo él, porque tenía miedo de la respuesta.
- **Escena propia en la Parte Uno** (rediseño 2026-11-04): cap-02, la casa del Puerto, domingo 19 de abril. Viene de Buenos Aires a pelear la venta de la casa de sus abuelos (ella pasó ahí los veranos) y ayuda a vaciarla; ve por encima del hombro de su padre el recibo de 1945 con la firma "A. Zubiría", el nombre de su nota de esa mañana; quiere fotografiarlo con la regla; él se lo saca de las manos. Es la primera vez que el lector la ve entera: trabaja, se ríe, lo acorrala con preguntas cerradas, y se va enojada.
- **Arco.** De ver a su padre como parte del silencio a publicar sus notas con su permiso. Ve el recibo (Uno), encuentra los memos del FBI (Dos), descubre MARINO y fotografía a Olaciregui con Caroline (Tres), graba el testimonio de Tomás y publica (Cuatro), le hace prometer a su padre que no lo va a tocar (cap-31), toma su turno en el relevo y queda ausente con la mano encima a las 2:14 (Cinco) y, en la caída, oye de su padre lo de 1984 y filma la Lista.
- **Gana:** el padre; la historia. **Paga:** el padrino preso; amenazas; protección de sus fuentes.

### Raúl Etchart (1948-2004)
- **Datos.** Físico del CAB, espectrometrista. En 1997 Kreimer le pidió que midiera "unas muestras viejas" del lote Huemul sin decirle por qué; tocó la astilla H-9 y empezó a perder horas, sobrio las primeras noches. Lo anotó todo y lo contó. En 1997 comparó en Constituyentes y anotó "la mitad" (su intuición del campo, R8; HS-16). Le encontraron botellas en el laboratorio, un informe lo declaró "no confiable", lo pasaron a un cargo menor. Bebía, sí, cada vez más, después. Apeló; su hija declaró en contra; murió de un ACV en 2004.
- **Voz** (en sus cuadernos y en la cascada). Letra apretada, abreviaturas propias, la hora en cada línea; preguntas a sí mismo entre signos de exclamación. Le escribe a Lucía en los márgenes, sin dirigírselo: "L. diría que falta el blanco."
- **Qué deja.** Los cuadernos (robados en cap-12, recuperados en cap-26), el cronómetro de bolsillo que usa Lucía, una nota que le da a Lucía la hipótesis del campo en cap-10, y (rediseño 2026-11-04) su letra en el sobre de la muestra S-114, en una de las tres cajas de 1997 que nunca se dispusieron: «11/97. Ir: 0,62? no cierra. R. E.» (cap-01). En 1997 midió S-114 con el instrumento de entonces y vio solo un promedio raro; H-9 lo tocó él (HS-16).

### Susana Lombardi de Etchart
- **Datos.** 74 años (n. 1952). Maestra jubilada, Bariloche. Viuda de Raúl. Guarda sus cosas en el garaje. Siempre lo defendió. Le roban los cuadernos en la Parte Dos (cap-12).
- **Voz.** Didáctica sin querer, termina las frases de los demás; ofrece comida como respuesta a todo; dice "tu padre" y nunca "Raúl" delante de Lucía.
- **Manías.** Pone la mesa para tres desde 2004, sin día fijo («toda la vida poniendo tres platos», cap-03; la cena de cap-03 es un jueves), y nadie lo nombra (rediseño 2026-11-04: la escena de cap-03 la hace pesar; Lucía saca el tercer plato y Susana lo vuelve a poner). Guarda las cosas de Raúl en el garaje, en cajas rotuladas con su letra de maestra. (Rediseño de tics: ya no corrige carteles; corregir en voz baja es de Lucía y corregir relojes, de Tomás.)
- **Qué oculta.** Que en 2003 leyó los cuadernos enteros y entendió que Raúl había visto algo, y que no se lo dijo a su hija para no partirla.
- **Arco.** Distancia educada (Uno) → el robo (Dos) → la reconciliación (Cuatro, cap-29) → la tumba de Raúl con Lucía (caída).

### Silvia Ortúzar (m. 2021) y Amparo Nogueira (m. 1999)
- **Datos.** La mujer de Pedro, muerta de cáncer en 2021, y la madre de Pedro, mujer de Javier. Aparecen solo en recuerdos y en lo que dejaron: Silvia, en la cocina de Pedro y en la distancia de Malena; Amparo, en las palabras gallegas y en el caldo de los sábados.

---

## 3. Aliados y testigos

### Rosa Benítez
- **Datos.** 56 años. Enfermera paraguaya de la Residencia Los Tilos. Cuida a Javier desde 2022 y anota sus frases en un cuaderno escolar de tapa azul "porque alguien tiene que acordarse por él". El cuaderno es instrumento de siembra de todo el libro (P-056).
- **Voz.** Cálida y práctica, con "mi hijo" para cualquier hombre y alguna palabra en guaraní cuando se enoja o se ríe. Habla de los viejos de la residencia como de vecinos de un barrio que nadie más conoce.
- **Manías.** Escribe con birome verde para Javier y azul para todo lo demás. En el cuaderno pone la fecha, la hora y "dijo" antes de cada frase: es el formato del registro, no una mirada (en escena no anota horas, no dice la hora en voz alta, no mira relojes ni puertas; la hora vive solo dentro de las entradas del cuaderno, como documento, §3.1 y §2.10). Su marca en página es la birome verde, el "dijo" y el guaraní.

### Gastón Quiroga
- **Datos.** 47 años. Geofísico; mide magnetismo desde un grupo inventado del CAB, con una estación magnética portátil propia y un amigo en el observatorio de Hermanus (Sudáfrica). Amigo de Lucía desde el Balseiro. Casado con Facundo Tello. Es quien le enseña la Anomalía (deriva, profundización, dos lóbulos, la isolínea "de treinta y dos mil"). Lucía lo acusa en la Parte Uno y Dos (pista falsa de la filtración, P-016) con un hecho a mano: él tuvo el borrador abierto en la computadora compartida del grupo esa semana; ella sabe que la cuenta da otro nombre.
- **Voz.** Humor conspirativo en broma («La Anomalía se muda al oeste, veinte kilómetros por año, como media Buenos Aires en enero.», cap-03). Explica con las manos y con servilletas. Se ofende en serio una sola vez en el libro, cuando Lucía lo acusa.
- **Manías.** Lleva un magnetómetro de mano en la guantera "por si acaso", y la estación magnética portátil, con trípode y batería, en el baúl «desde marzo por si acaso» (cap-03). Mira el pronóstico geomagnético como otros el del tiempo.

### Facundo Tello
- **Datos.** Cerca de cincuenta años. Cocinero, dueño de un ahumadero en Colonia Suiza que sirve de refugio en las Partes Dos a Cuatro. Marido de Gastón. En la caída cocina para doscientos en la vereda del Centro Atómico, la noche de la sesión, que es pública.
- **Voz.** Pocas palabras, todas de cocina; ordena a los demás como en una cocina ("vos, pelá"). El humor de la casa es suyo.
- **Familia.** Tiene una hermana en Córdoba, sin nombre, que le manda el video de Ismael («dice que en Capilla ya lo vio todo el pueblo», cap-05). Ninguna ficha la necesita; cap-17 y cap-19 pueden usarla, no contradecirla.

Owen Dekker (sección 4, Wade Meridian) es aliado desde cap-25.

### Nadia Acosta
- **Datos.** 26 años. Ex enfermera de Rosario. Entró a la Comunidad del Umbral con su hermano Julián después de la muerte de su madre, en 2024. Quiere hablar con los muertos.
- **Voz.** Clínica cuando tiene miedo (signos vitales, dosis, la saturación, la escala del dolor; nunca horas, que son de Lucía); tierna con su hermano, cortante con Funes. Le dice "doctora" a Lucía hasta que Lucía le pide que no.
- **Manías.** Toma el pulso sin pensarlo a quien tiene cerca: el pulso es suyo y de nadie más (§3.1; Pedro tampoco). Lleva una manta térmica doblada en la mochila.
- **Arco.** Escribe a Lucía (cap-15) porque teme por Julián; Julián muere; ella rompe con Ismael por no haberlo denunciado y se vuelve aliada; da el suero y cuida a los ausentes en el relevo, toma su turno y Funes la agarra al soltar; cuida a Lucía en sus once días de ausencia; organiza la Lista. Pasa del consuelo al testimonio.
- **Gana:** un sentido para la muerte de su hermano. **Paga:** la esperanza de hablar con él.

### Julián Acosta
- **Datos.** 20 años. Hermano de Nadia. Roba la piedra después de la ronda del solsticio, sube solo por la ladera de afuera del complejo con el cerro cerrado por riesgo de incendio, pide "todo" con la piedra en el puño y muere de frío en la cumbre en horas; lo encuentran los bomberos al tercer día (R11, R17). Antes de la ronda ya había tocado la piedra solo, de noche, y vio a una muchacha rapada que decía nombres: eso le cuenta a Nadia (`sistema.md`, ajuste a cap-19).
- **Voz.** Entusiasta, con el vocabulario del grupo dicho en serio ("subir", "pedir permiso", "los Hermanos"). Le dice "Nadi" a su hermana.

### Abigail Boois
- **Datos.** 44 años. Geofísica del Servicio Geológico de Namibia, nama, de Keetmanshoop. Su familia guarda el nombre de una mujer que en 1906 sacaron de Shark Island para servir en la casa de un oficial alemán de Lüderitzbucht y que volvió a la isla a morir (HS-02); tienen el nombre y no la cara. El testimonio de la peregrina llega a Namibia por la prensa y por las asociaciones de memoria nama, y varias familias creen reconocer a una antepasada; la suya es una de ellas. Ella es la que viaja por su oficio: entiende la nota técnica de Gastón sobre la caída de las 2:14 y sabe que la Anomalía va hacia Lüderitz. La palabra de Javier confirma que es la suya. Solo aparece en el epílogo: en Keetmanshoop en noviembre de 2026 y en Mar del Plata el 2 de marzo de 2027.
- **Voz.** Inglés formal de científica, afrikáans con su abuela, nama para los nombres; habla despacio y espera la traducción. Dice "my grandmother says" antes de lo que ella misma cree.
- **Voz interior y percepción** (epílogo, escena 1; alineada con `biblia/estilo.md` §3.1, que manda). Mira por capas de traducción: piensa en inglés, oye a su abuela en afrikáans, guarda los nombres en nama. Mide con instrumentos de campo (isolíneas, perfiles, distancias del desierto), no contra una línea de base ni con segunda medición (son de Lucía), y desconfía de lo que dice antes de decirlo. Percibe en parentescos: quién es hija de quién y quién guarda qué nombre. Oye antes de ver: los chasquidos de una palabra, el acento de quien la dice mal.
- **Qué trae.** La palabra con chasquidos que Javier dijo en abril es el nombre de esa mujer. Una pregunta: si alguien puede verle la cara.

---

## 4. Las facciones, en persona

Las organizaciones, sus objetivos, métodos y la cronología fuera de página están en `biblia/facciones.md`. Acá, la gente.

### Ernesto Olaciregui
- **Datos.** Contraalmirante (R), 74 años (n. 1952). Oficial de inteligencia naval toda su carrera. Acompañante del segundo de Zubiría en las visitas de mayo desde 1980; jefe de la Custodia desde 1984, cuando hace su bautismo y ve, por los ojos de Tomás y de Brandt, a Zubiría matando (HS-13). En 1977-1980 fue oficial de inteligencia en la Base Naval Mar del Plata, el edificio donde funcionó un centro clandestino; nunca fue acusado; el libro no le atribuye un crimen concreto ni lo absuelve (Malena lo sabe y no lo puede probar). En 1984 puso a Pedro en la puerta del galpón de buzos. Mentor de Pedro desde entonces; padrino de Malena. Viudo, católico, culto; vive en Buenos Aires y en Mar del Plata.
- **Voz.** Elegante y paciente; habla de la Patria con mayúscula y de los hombres en diminutivo ("el doctorcito", "tu viejito"). Tutea a Pedro desde 1984 y lo llama "Pedrito" cuando quiere herirlo. Cita a los clásicos sin decir de quién. Nunca levanta la voz; baja el volumen.
- **Manías.** Llega puntual y con un regalo chico. Se saca los guantes para dar la mano y se los vuelve a poner. Pide té, nunca café.
- **Qué cree.** Que el objeto es "una bomba que no hay que tocar ni regalar" y que el secreto protege a la Patria; en 1984 decidió que lo que vio de Zubiría también era la Patria. Que un testigo que habla de a uno se administra.
- **Qué oculta.** A Pedro: 1984, el sobre, la ficha "no apto por exceso de escrúpulo". A sí mismo: que lo eligió por obediente.
- **Arco.** Guardián seguro (Uno y Dos; le pasa a Malena el dato del lote y le sale mal; en cap-04 toma el té con Pedro en Mar del Plata, en persona, y le ofrece pagar la cuota de Los Tilos "entre marinos"; Pedro dice que no; filtra la cifra y reconoce "Hice ruido") → negociador (Tres: el trato con Wade, que piensa traicionar) → cercado (Cuatro: el reconocimiento judicial le pone fecha; en la orilla, cuando Pedro dice que no, lo amenaza con 1984) → en el clímax ordena seguir cargando delante de trescientos (hundido, nadie prueba qué era; la jueza con buzos lo prueba todo) y, cuando el cable se corta, ofrece la salida sabiendo que soltarlo es dárselo a Wade ("En un depósito de Alabama no lo mira nadie"); a las 02:05 se mete al agua y le agarra la muñeca a Ismael a propósito, para entrar en su ausencia (R9): la única puerta que le queda es volver a ver lo de 1984; lo que ve, por primera vez, es a Hanna, lo que la Custodia guardó setenta y tres años sin mirar. Vuelve a las 02:40, se sienta en las piedras y no da ninguna orden. En la caída calla ante la jueza: el hombre que predicó el silencio lo guarda cuando ya no protege nada.
- **Gana:** ver, por fin, lo que defendió. **Paga:** la cárcel; su silencio ya no sirve para nada.

### Néstor Ibarra
- **Datos.** Suboficial mayor (R), 62 años. Artificiero. Aspecto (fijado en cap-04): el pelo gris cortado al ras, una cara ancha, de suboficial; guantes de cuero. Hombre de procedimientos, sin ideas propias. No hizo el bautismo: lo tiene pendiente desde hace años y lo pospone (HS §3).
- **Voz.** Lenguaje de parte ("se procede", "se procedió", "el masculino", "el elemento"): el "se procede" es solo suyo. Pocas palabras. Dice "correcto" por sí ("afirmativo" es de Pedro).
- **Manías.** Usa guantes de cuero siempre, también adentro; se saca uno una sola vez, para agarrar a Lucía (cap-10), y nunca más (P-027). Deja cada cosa como la encontró: pone en su lugar la silla que movió, con los guantes puestos (cap-14). (Ya no revisa la puerta dos veces: la puerta es de Pedro y la segunda vez, de Lucía.)
- **Qué cree.** Que cumplir es una forma de inocencia.
- **Arco.** Sombra con cara (Uno; rediseño 2026-11-04): la madrugada del miércoles 29 de abril entra a la casa del Puerto, que cree vacía, a buscar "la piedra negra" que la revisión de 1970 dejó en la caja de Javier; Pedro está; en la escalera angosta Ibarra lo aparta y Pedro cae; «Disculpe, capitán.»; se va sin la caja, que ya no estaba ahí. Pedro le ve la cara de suboficial y los guantes de cuero → en cap-10 le agarra la muñeca desnuda a Lucía para quitarle la astilla, entra en su ausencia, ve lo mismo que ella y desde entonces le tiene terror al objeto y nunca más lo toca (P-027) → allana, sigue, incendia la casa de Tomás para quemar la lancha que conoce la boca de agua (Tres) → custodia la extracción y arma en el túnel las tres cargas del croquis (Cuatro) → en el clímax queda fuera de la cadena porque se niega a tocar, ve a su jefe inmóvil y aplica el procedimiento de clausura al pie de la letra: "con lo que haya adentro" es tapar el casco donde está, con la ladera, y elige no ver a la gente de la playa (Cinco). Es Javier sin la noche de 1945: el que cumplió sin darse vuelta. Preso.

### Valeria Medina
- **Datos.** Teniente de navío, 33 años, en actividad. Analista de inteligencia digital: teléfonos, cámaras, cuentas. Candidata a custodio desde 2024, sin bautismo. Cree en la institución como Pedro a su edad.
- **Voz.** Neutra, rápida, en siglas; tutea a todos menos a Olaciregui. Cuando duda, pregunta por el procedimiento.
- **Manías.** Dos teléfonos; uno siempre boca abajo. Toma notas en papel cuadriculado "porque el papel no se hackea".
- **Arco.** Rastrea a Pedro (Dos, fuera de escena) → lo detiene en el archivo, ve en la lista su nombre y no le revisa el teléfono, a propósito (cap-18) → duda y le avisa que "van a mover lo de Última Esperanza" (cap-20) → leyó la orden de clausura "con lo que haya adentro"; Pedro la va a buscar con la ficha de su padre y ella deserta: le pasa el plan de extracción y el procedimiento, y el 13 declara ante la jueza (cap-28) → en el clímax intenta subir a vigilar el túnel y los custodios viejos la bajan; carga ausentes → en la caída entrega el archivo de la Custodia al juzgado federal. Espejo joven de Pedro.

### Osvaldo Kreimer
- **Datos.** 71 años (n. 1955). Físico; trabajó joven en el proyecto secreto de Pilcaniyeu (PU-84). Jubilado del CAB, conserva oficina y firma como asesor; dirigió la tesis de licenciatura y el doctorado de Lucía. Amigo íntimo de Raúl. Topo de la Custodia en el Centro desde 1995 (HS-16). Viudo, sin hijos; Lucía es la hija que no tuvo. Casa en Dina Huapi. Cáncer de páncreas que no le contó a nadie. Muere el 30 de julio de 2026, después de declarar ante la jueza.
- **Voz.** Didáctico y afectuoso; usa "nosotros" cuando habla del Centro. Cuenta anécdotas de físicos viejos para enseñar sin que parezca, y es el personaje que piensa y habla en el registro de falsa erudición de la guía (rediseño 2026-11-04): mezcla casos verdaderos (Oklo, el ozono que imitó a un meteorito) con citas que nadie puede verificar y que él atribuye con precisión sospechosa («Un tal Ruysbroeck, en un tratado de 1702 sobre la fe de los testigos, dejó escrito que no hay declaración más limpia que la del que habla en una sala vacía. Nunca supe si lo decía como elogio.», texto canónico de cap-03); la mitad de sus fuentes no existen y ninguna página lo dice. "Querida", como mucho una vez por escena, y nunca en la primera aparición. No se lo señala con tics: el lector tiene que quererlo en la Parte Uno.
- **Manías.** Limpia los anteojos cuando le preguntan algo difícil (una vez por capítulo, como mucho, y no en cap-01). Trae facturas a las reuniones (cap-01, cap-26, cap-35: es una rima, no una etiqueta). En su casa (cap-05): pantuflas de cuadros, pulóver de cuello alto, anteojos, la radio AM prendida.
- **Qué oculta.** Todo lo de 1995-2004; que en 1997 expuso a su amigo sin avisarle; que desde abril tiene la caja H-41 en su casa (en el ropero del dormitorio, bajo llave; nunca a la vista en el estudio, donde Lucía estuvo el 1 de mayo) y no se la entregó a la Custodia; que la sesión de las 3:12 en el espectrómetro fue suya; que le mintió a Olaciregui sobre los cuadernos de Raúl ("los de un borracho") para guardarse la intuición del campo. Por qué filtró: cree que el ridículo la protege, que a los que ya nadie cree no se los toca (M-4).
- **Arco.** Mentor protector (Uno a Tres). Rediseño 2026-11-04: en cap-05 Lucía lo enfrenta por la filtración y él la admite con su razón verdadera y a medias (el ridículo protege; M-4) y una anécdota apócrifa; le pide que lo calle "porque si digo que fui yo te quedás sin el único que te defiende adentro", y ella lo calla. Esa confesión chica tapa la grande (topo desde 1995, 1997, H-41, las 3:12): el lector y Lucía lo ven como un protector que hizo algo malo por amor → topo descubierto que no se explica (cap-26: Lucía le pone el cronómetro de Raúl sobre el escritorio; él llama a Olaciregui y le da veinte minutos) → custodiado por Olaciregui → en el clímax es la lapicera de la oferta de Olaciregui (debe firmar la retractación del informe de 1997) y en lugar de firmar se mete al agua con el traje y toma un turno → declara y muere días después.
- **Gana:** dejar de firmar; declarar. **Paga:** muere sin el perdón de Lucía en palabras.

### Caroline Pfister Wade
- **Datos.** 58 años (n. 1968). Presidenta ejecutiva de Wade Meridian Systems (Huntsville, Alabama) y de la Fundación Pfister para la Ciencia. Nieta de Konrad Pfister por su madre; hija del fundador de la empresa. Conoció a su abuelo: tenía 21 cuando murió. Educada, ejecutiva, sin brillo propio; heredó la empresa y una leyenda familiar que nunca leyó entera.
- **Voz.** Inglés corporativo y castellano de escuela, cortés; dice "we" por la empresa y "my grandfather" sin nombre. Convierte todo en una oferta con cifra.
- **Manías.** Guantes de cuero fino, siempre (no lo sabe, pero la salvan hasta que se los saca). Agua sin gas a temperatura ambiente.
- **Qué cree.** Que el objeto es tecnología del Eje (inercia, blindaje), operable con instrumentos y guantes, y que "las grabaciones" son folclore argentino; en privado teme lo que dicen los protocolos.
- **Arco.** Llega pulida (Dos; reta por escrito a Hollis por el choque de la caleta) → intenta comprar la piedra del Umbral y a Pedro; pacta con Olaciregui (Tres) → pierde a Dekker y descubre que el pacto era falso (Cuatro) → viene en la segunda lancha porque no le cree a Hollis: el plan del cable es suyo (que caiga donde su batimetría dice que la costa da ciento y pico metros) y quiere tiros al cable, no a la gente; en la playa ofrece y amenaza con lo que pasa si se hunde ("my people" lo recuperan); se saca el guante y toca el núcleo para "tomarlo" hablando de "my grandfather's work", y lo ve eligiendo prisioneros por los ojos de Hanna (R3, R14) → en la caída lee en una audiencia del Senado de EE.UU. una declaración escrita por abogados; la empresa pierde contratos. No se redime.
- **Gana:** nada que quiera. **Paga:** la empresa y el apellido.

### Glenn Hollis
- **Datos.** 49 años. Ex Ejército de EE.UU., contratista de seguridad de Wade Meridian. Práctico, violento, aburrido.
- **Voz.** Monosílabos; llama "the package" al objeto y "the lady" a Caroline; castellano de manual militar.
- **Manías.** Mastica chicle de nicotina. Estaciona siempre de culata, de una sola vez, sin corregir. Maneja una pick-up doble cabina gris plomo, grande, más nueva que todas las de El Cruce (cap-06). Visto por Tomás (cap-06): alto, pelo muy corto, campera de muchos bolsillos, borceguíes nuevos sin barro; no hace la fila; habla castellano «con cada sílaba entera». En la panadería miró un segundo a Tomás, el único que lo miraba: le vio la cara y no sabe su nombre; ninguna ficha necesita que lo reconozca.
- **Arco.** Pregunta por Inalco en Villa La Angostura (Uno) → les cierra el paso en la barranca de la caleta y el auto se va de la huella (Dos) → acosa al Umbral (Tres) → helicóptero y lanchas (Cuatro) → corta a tiros el cable del malacate, por orden de Caroline; entra en la cadena al agarrar la mano desnuda de un peregrino en el instante en que suelta, se queda quieto por primera vez → intenta salir por el paso Samoré el 24 de julio, lo encuentra cerrado por la nevada (HECHO la fecha, `patagonia-hoy.md`) y lo detienen; deportado.

### Owen Dekker
- **Datos.** 39 años. Físico de Wade Meridian; lee alemán; el único que leyó entero el protocolo de Pfister.
- **Voz.** Pregunta antes de afirmar; se disculpa demasiado; cuando entiende algo, se queda callado y escribe.
- **Manías.** Anota en un cuaderno de tapa dura con lapicera de tinta. Traduce en voz alta, palabra por palabra, antes de decir la frase entera.
- **Arco.** Espejo de Lucía. Entiende que los "operadores" numerados eran prisioneros, que la Nr. 17 era una chica de diecinueve años y que su fundación lleva el nombre de quien la hizo fusilar. Lucía lo vio de lejos en el CAB (cap-13) y el 2 de julio le escribe: "Su protocolo tiene una operadora número 17. Yo la vi." Él la reconoce en el protocolo, deserta con él el 5 (cap-25) y traduce la bitácora con Lucía (cap-26). Carga ausentes en el clímax. Testifica en EE.UU.

### Ismael Cejas
- **Datos.** 63 años (n. 1963). Ex profesor de física de secundaria en Cosquín. Fundó la Comunidad del Umbral en 1991 alrededor de la astilla que su abuelo, albañil de la obra de Huemul, se llevó en 1950 "porque estaba tibia" (HS-15). Se dice heredero de un maestro contactista de los ochenta, sin nombrarlo (`uritorco.md`, Notas 3).
- **Voz.** Suave, culto a medias, sincero; mezcla física de manual con el vocabulario del grupo ("la frecuencia del Umbral", "los Hermanos Mayores"). Habla en plural. Cuando miente, se vuelve más dulce.
- **Manías.** Túnica clara en las vigilias y campera de jean el resto del tiempo. Toca la piedra con dos dedos, nunca con la palma (sin saberlo, cobra menos: el piso de lectura, unos segundos quieto cada vez que retira los dedos, que el Umbral llama recogimiento). En el video que circula desde el 30 de abril (cap-05): túnica clara, barba corta, el mentón bajo y las cejas levantadas, hablando en plural; es un recorte que corta entre un toque y otro y nunca muestra cuándo suelta.
- **Qué cree.** Que el tiempo perdido es ascensión y que la piedra trae a los Hermanos Mayores; que los nazis robaron la nave y la Argentina la escondió.
- **Arco.** La filtración de Lucía le confirma treinta años de fe (Uno) → anuncia la vigilia (Dos) → la ronda; no denuncia la desaparición de Julián para no perder el cerro; predica que ascendió; deja crecer a Funes (Tres) → la caravana del Descenso (Cuatro) → Lucía lo convence de llevar a su gente como testigos y no como fieles (cap-31); en su turno ve muertos, no ángeles, y Olaciregui le agarra la muñeca al soltar (Cinco) → disuelve la Comunidad en la Lista. Gana la verdad; paga la fe.

### Sergio Funes
- **Datos.** 41 años. Ex gendarme exonerado por una causa que no llegó a juicio. Jefe de la "guardia" del Umbral.
- **Voz.** Órdenes cortas, jerga de fuerza ("el perímetro", "la columna"); a Ismael le dice "maestro" con ironía que solo oye el lector.
- **Manías.** Una mochila que no suelta nunca. Cuenta a la gente con el dedo.
- **Arco.** Lleva un arma a la ronda (Tres) → toma la piedra después de la muerte de Julián y arma la guardia → arma la columna de la caravana (Cuatro) → embosca a los custodios en el camino; en el clímax agarra a Nadia de la muñeca mojada en el instante en que ella suelta, para sacarla, y entra en su ausencia. Detenido; no se redime; queda aturdido.

### Hugo Iriarte
- **Datos.** 71 años. Dueño de un museo casero de submarinos y leyendas nazis en Necochea; consultor de un programa de cable sobre Hitler en la Patagonia. Cómico, entusiasta, equivocado. Vehículo de la pista falsa de Hitler y del U-977 (P-020, P-023).
- **Voz.** Anecdótico, de bar; "le digo más" antes de cada dato falso; cita a "un filósofo en un podcast" sin nombre (PU-95). Le dice "comandante" a Pedro aunque Pedro le explique el grado.
- **Manías.** Muestra todo con un puntero láser. Cobra la entrada al museo y después no la acepta.
- **Arco.** El museo y el U-977 (Dos) → cava cerca de Inalco para la televisión (Dos-Tres) → en la caída da entrevistas diciendo que "siempre supo que había algo". Alivio cómico; nunca lo humilla el narrador.

---

## 5. Personajes del pasado (ficticios)

### Aurelio Zubiría (1905-1979)
- **Datos.** Capitán de corbeta de Informaciones Navales en 1944-1945 (sello "S.I.N."). Recibe el cajón, a Vogel y a Brandt en Caleta de los Loros; alimenta como MARINO la pista de Hitler; presta el objeto a Huemul por la puerta de Vogel; lo saca antes de la comisión; lo entierra en 1952, remata a Vogel y deja a Brandt enterrado vivo («Déjelo. Ese ya no está.»); hace matar a Anselmo Yáñez en 1953; funda la Custodia (HS-07 a HS-13). Manda quemar el cuaderno de Dalldorf (condición de Vogel) por la mano del marinero que firmó como testigo, y ve prender el hule (lo llaman de la radio; no ve la ceniza); entiende alemán hablado pero no lee la letra manuscrita del cuaderno; guarda en la caja H-41 la declaración de Dalldorf y copias de MARINO, su seguro contra sus propios jefes. En 1970 hace revisar la caja de Javier. Bautismo en 1949.
- **Voz** (en papeles y en la cascada). Cortés, sin apuro, en usted; traduce en voz alta lo que conviene; frases que se vuelven doctrina ("Usted no vio nada", "Usted estaba de guardia", "El General quiere que esto no haya existido nunca").

### Konrad Pfister (1908-1989)
- **Datos.** Físico afiliado a las SS, ambicioso y mediano. Funda en 1943 el Prüfgruppe Z en una galería del complejo Riese; usa prisioneros numerados como "operadores"; dicta "Nicht ansehen". En 1945 se entrega a los estadounidenses con los protocolos; Paperclip lo lleva a Wright Field y a Huntsville; muere celebrado como pionero espacial. En 1951 escribe el memo sobre Huemul (HS-14). Nunca tocó el objeto: está grabado solo por los ojos de sus prisioneros. Visto siempre por sus propias palabras y por las grabaciones: un funcionario, nunca un genio.

### Ewald Vogel (1901-1952)
- **Datos.** SS-Sturmbannführer, oficial de seguridad del Prüfgruppe Z: elige a los operadores, firma los traslados, manda los fusilamientos del 9 de febrero de 1945. Nacido en Lüderitzbucht, hijo de un oficial de la Schutztruppe; de niño vio desde la casa la isla de los prisioneros (HS-02). Toca el objeto una vez en 1944 y queda grabado con su infancia: la mujer nama que lo crió, su nombre y su cara (HS-02). Exige que el cuaderno de Dalldorf se destruya. Huye al sur con la prueba de sus crímenes y la vende como arma (HS-05). Inventa la cortina: "Wer einen Mann sucht, sucht keine Kiste." Asesinado en la galería en 1952.
- **Voz.** Castellano de diccionario; reclama comprobantes; en alemán, órdenes cortas y quejas. Un funcionario asustado, nunca admirable.

### Werner Brandt (1926-1952)
- **Datos.** Marinero del U-530, diecinueve años en 1945. Ayudó a Adler y lo vio morir; se ofreció a bajar con la carga para no volver al barco. Siete años de custodio forzado en el galpón y en Huemul; aprendió castellano. Enterrado vivo en 1952; murió apoyado en el casco, y el objeto grabó su agonía (HS-12).
- **Voz.** En 1945, señas y un cigarrillo pedido con dos dedos; en 1952, castellano de galpón y un pueblo con mar del que le habla a Tomás: un mar de marea grande que «dos veces cada día se va, lejos, y la gente camina abajo, en el barro» (cap-00). Es un pueblo de la costa del Wattenmeer, en Frisia; el nombre no se da nunca, y cap-22 (sus recuerdos) respeta la planicie de barro y la marea que vuelve «cada día un poco más tarde».

### Ulrich Dalldorf
- **Datos.** Obersteuermann (navegante) del U-530. Lleva el diario de guerra desde junio de 1945 porque el comandante dejó de escribirlo; anota horas perdidas, lo que se vio, lo que dijo el Doktor antes de saltar, Adler. Entrega el cuaderno a Zubiría en la playa esperando que alguien lo lea, y le dice a Javier, el único que le sostiene la mirada, "Lesen. Jemand soll lesen." Entre los nueve interrogados en Mar del Plata; menciona una "carga" y Zubiría saca esa hoja (HS-07). Autor de los epígrafes de la Parte Cuatro.
- **Voz.** Asientos de navegante: hora, posición, viento, y una frase personal al final, cada vez más larga.

### Emil Adler
- **Datos.** Maquinista del U-530. En el intento de sacar el cajón por la escotilla de torpedos, con mar gruesa frente al sur de Brasil, el aparejo cede; se tira sobre el cajón suelto, lo detiene y lo sostiene solo unas dos horas, hasta que lo vuelven a trincar; queda ausente más de un día y medio y muere sin volver: el cajón le hundió las costillas al detenerlo y un ausente no tose ni traga. Lo entregan al mar. Es el modelo del sacrificio (R11, R17).

### Hanna Lewin (1925-1945)
- **Datos.** Judía, nacida en Breslau, estudiante hasta la deportación; "operadora Nr. 17" del Prüfgruppe Z. La primera que entiende que el objeto toma nota: "Es schreibt mit." Cada vez que la obligan a operarlo le recita los nombres de los prisioneros muertos, con la edad y el pueblo cuando los sabe: 211 nombres. Fusilada el 9 de febrero de 1945. Su recitación es el corazón de lo que guarda el testigo.
- **Voz.** Solo se la oye recitar, en polaco, ídish, húngaro y alemán, y decir la frase del protocolo. Nunca es decorado: lo que se muestra de ella es lo que ella eligió que quedara.

### Gottlieb Dörr
- **Datos.** Estanciero germanoargentino con tierras sobre el Brazo Última Esperanza, en un lote de la vieja colonia anterior al Parque (ver `biblia/lugares.md`). Informante de Zubiría desde 1944 sobre la comunidad alemana del Nahuel Huapi; por él llega la oferta de Vogel. Mantiene a Vogel y a Brandt en el galpón (1945-1949). En 1953 su tierra pasa a la Custodia por una sociedad pantalla. Ficticio, sin vínculo con dueños reales de la zona ni con Inalco.

### Anselmo Yáñez (1908-1953)
- **Datos.** Lanchero chilote, padre de Tomás. Lleva provisiones a Huemul; conoce la cueva del Brazo donde guarda la lancha en los temporales. La noche de 1952 cruza el lago sin luces con el cajón. Le pone a Tomás su reloj de bolsillo en la mano para despertarlo. Muerto por la Custodia en 1953.
- **Voz.** Pocas palabras, en usted también con su hijo; "no viste nada" es la única vez que lo tutea.

### 5.1 Otros de 1945 y 1952
- **El Doktor.** Técnico civil del Prüfgruppe, sin nombre en el libro; tiene una ausencia larga cerca del ecuador, ve lo que hizo y se tira al agua (HS-06).
- **Marinero Montiel**: conscripto correntino de veintiún años, clase 1924, el único centinela que se queda con Javier en la playa al alba ("Cuatro horas así. Con los ojos abiertos.").
- **Los hombres de Zubiría.** Seis marineros, un cabo y un cabo radiotelegrafista en 1945; tres hombres de civil en 1952. Sin nombre.

---

## 6. Personas reales: cómo se usan

Regla general: la narración solo afirma de una persona real lo que el dossier marca como HECHO. Lo inventado se atribuye a un personaje ficticio, a un documento ficticio identificable como tal o queda fuera de escena. La nota del autor separa hecho, leyenda e invención.

- **Ronald Richter.** Lo documentado: su llegada, la isla, el anuncio del 24 de marzo de 1951, la comisión, el cierre. En escena solo desde afuera (Tomás por una ventana). Sus "notas privadas" (epígrafes de la Parte Dos) son un documento ficticio cuya autenticidad discuten los personajes; no imitan formato real ni usan frases suyas como escritas en ellas. No es nazi ni criminal. Que el objeto pasó por su mesa es invención declarada.
- **Juan Domingo Perón.** No habla ni aparece. "El General quiere..." es palabra de Zubiría; la verdad del diseño es que Perón nunca supo (HS-08).
- **La comisión de 1952 e Iraolagoitía.** No encubren nada ni saben del objeto: estaba bajo el muelle (HS-11).
- **Comandantes del U-530 y del U-977.** "El comandante"; solo hechos documentados. La bitácora la escribe el navegante ficticio.
- **Oficiales argentinos de 1945** (Sayús, Mallea, Sáenz Valiente, Vernengo Lima, Manrique, Pantín y otros). Ninguna orden inventada; Zubiría no ocupa sus cargos.
- **Von Braun, Paperclip, Schreiber, Kopps, Priebke.** Solo lo documentado y nunca vinculado con el objeto.
- **FBI.** Los memos de la Parte Uno son ficticios, con agentes ficticios; los reales no nombran Bariloche ni Inalco, y la nota del autor lo dice.
- **Casa Inalco.** Solo como sitio de la leyenda; sus dueños, pasados y presentes, no se mencionan ni se implican.
- **La Base Naval Mar del Plata en la dictadura.** Hecho de fondo (centro clandestino; la foto de la CONADEP del 28 de junio de 1984). Ningún perpetrador, víctima o testigo real en escena ni con nombre; los jefes de Pedro y de Olaciregui son inventados. Las víctimas nunca son decorado.
- **Personal real del CAB, la CNEA y el Balseiro.** Nadie aparece, ni de figurante; Lucía, Kreimer, Raúl y Gastón no ocupan cargos reales reconocibles (`fisica.md`, Riesgos).
- **Gross-Rosen, el complejo Riese y Shark Island.** Lugares y hechos reales tratados con la precisión del dossier; el Prüfgruppe Z y los nombres recitados son invención; el patrón de los crímenes no se exagera.
- **Contactismo real del Uritorco, dueños del cerro, intendentes y comercios reales.** Fuera de la novela; el Umbral, su ritual y su radicalización son invención (`uritorco.md`, Riesgos).
- **Funcionarios de 2026.** (Presidente, ministro de Defensa, titulares de la obra social). Fuera de escena; si hace falta un ministro o un jefe de la Armada, es ficticio y sin nombre parecido.

---

## 7. Nombres inventados para el modo riesgos

Para el investigador, antes de cerrar el diseño (`workflow.md`, capa 4). Buscar cada uno con su contexto; si coincide con una persona real vinculada a un delito o a la institución, se renombra.
- **Lucía, Raúl y Susana Etchart; Osvaldo Kreimer; Gastón Quiroga:** con "Centro Atómico Bariloche", "Instituto Balseiro", "CNEA". Riesgo ALTO si coinciden con personal real.
- **Ernesto Olaciregui; Néstor Ibarra; Valeria Medina; Pedro y Javier Freire:** con "Armada Argentina", "inteligencia naval", "Base Naval Mar del Plata"; Olaciregui además con "contraalmirante" y con las causas de lesa humanidad de Mar del Plata.
- **Tomás y Anselmo Yáñez:** con "Villa La Angostura", "Nahuel Huapi", "lanchero".
- **Ismael Cejas; Sergio Funes; Nadia y Julián Acosta:** con "Capilla del Monte", "Uritorco", "contactista", "gendarme".
- **Hugo Iriarte:** con "Necochea", "museo", "submarino".
- **Caroline Pfister Wade; Wade Meridian Systems; Fundación Pfister; Glenn Hollis; Owen Dekker; Konrad Pfister:** con "Huntsville", "Paperclip", "defense contractor".
- **Ewald Vogel; Ulrich Dalldorf; Emil Adler; Werner Brandt:** contra la lista de oficiales de las SS y la tripulación conocida del U-530.
- **Gottlieb Dörr:** con "Villa La Angostura", "estancia", "Brazo Última Esperanza".
- **Abigail Boois:** con "Geological Survey of Namibia", "Lüderitz".
- **Residencia Los Tilos:** con "geriátrico", "Mar del Plata" (Los Tilos es un barrio; la residencia se ubica en él a propósito).
- **Rosa Benítez; Montiel; Silvia Ortúzar; Amparo Nogueira; Facundo Tello:** chequeo general.

---

## 8. Cambios respecto del borrador previo

Registrados en `decisiones.md` (2026-11-02, capa 4).
1. **Nombres**: la tabla de la sección 0.
2. **Lucía en 2003**: alumna de licenciatura con Kreimer como director de tesis; doctorado después (HS-16; `fisica.md`, Notas 2). Su laboratorio es un grupo inventado que usa el TOF-SIMS real. "Comisión de ética" pasa a "una comisión interna de la CNEA".
3. **Pedro y la dictadura**: cadete de 1979 a 1982 sin contacto con la represión; guardia en la puerta del galpón de buzos durante la inspección de la CONADEP del 28 de junio de 1984, con la orden de mirar hacia afuera, dada por Olaciregui. Es lo que calla y la inversión de la noche de su padre. Malvinas sale de su historia (no había forma de verificar qué hacía un cadete de cuarto año en 1982).
4. **Pedro firmó la constancia del sobre** de 1997: Kreimer la guardó (rima con el recibo de 1945).
5. **Visitas de mayo**: Zubiría 1953-1978; su segundo 1979-1983 con Olaciregui de acompañante desde 1980; Olaciregui desde 1984 (corrige "desde 1980, Olaciregui").
6. **Tomás** tiene 14 años en marzo de 1951 (corrige 15); vive en el puesto de la vieja estancia Dörr, sobre la costa del Brazo, a unos dos kilómetros por agua de la galería y a la vista (R15), no en el pueblo.
7. **Richter** no figura entre los desacreditados por la Custodia (HS-11).
8. **Kreimer**: reclutado en 1995; en 1997 le pidió a Raúl medir sin decirle por qué; guarda H-41 en su estudio sin entregarla; la sesión de las 3:12 es suya; jubilado con oficina, no "ex jefe de división" (cargo real reconocible).
9. **Olaciregui**: oficial de inteligencia en la Base en 1977-1980, nunca acusado; el libro no le atribuye un crimen concreto.
10. **Ibarra**: artificiero; nunca hizo el bautismo.
11. **Julián**: muere con el cerro cerrado por riesgo de incendio y sin denuncia de desaparición de parte de Ismael y Funes (`uritorco.md`, Notas 2); su visión de Hanna viene de una toma propia anterior a la ronda.
12. **Hollis** cae en el paso Samoré cerrado por la nevada del 24 de julio (HECHO la fecha).
13. **Pedro paga la cuota de Los Tilos** desde la disolución de la obra social militar (HECHO, DNU 88/2026): presión real que Olaciregui ofrece resolver.
14. **"Informaciones Navales"** para 1944-1955; "inteligencia naval" para los noventa.
15. **Abigail Boois** (sin efecto desde la capa 5: no hay piedra ni magnetómetro en escena; ver la ficha).
16. **Respuesta a la crítica de las capas 1 a 5** (`informes/respuesta-diseno.md`; `decisiones.md` 2026-11-02): decisiones por Parte de Lucía (la cuenta que no hace en cap-05; el video; la ronda; la convocatoria; la sesión contra la ley) y de Pedro (el manual, Valeria, la amenaza de 1984, la promesa rota, la guardia mirando adentro); Tomás en la playa; Javier sin ecos salvo el de las 2:14; Malena, Raúl ("la mitad"), Gastón, Nadia, Julián, Abigail, Olaciregui, Ibarra, Valeria, Kreimer, Caroline, Hollis, Dekker, Ismael, Funes, Zubiría, Dalldorf, Adler y Vogel alineados con `final.md` y `revelaciones.md`.

18. **Rediseño del prólogo y las Partes Uno y Dos** (2026-11-04, `informes/evaluacion-parte-1.md`; `decisiones.md`): una línea **Voz interior y percepción** por cada punto de vista (Lucía, Pedro, Tomás, Javier en el prólogo, Abigail); las manías de medir y anotar quedan en Lucía, las de puertas y procedimiento en Pedro; Javier pide la silla hacia la ventana del mar y no hacia la puerta; Rosa no mira relojes en escena; Lucía con humor, deseo concreto (el concurso, el lote limpio) y miedo del cuerpo, y la muestra de su padre (S-114, «no cierra», 1997); Susana con el tercer plato; Malena con escena propia en cap-02; Kreimer sin tics que lo señalen, con el registro de falsa erudición y la filtración admitida en cap-05.

19. **Alineación con la tabla de tics de `biblia/estilo.md` §3.1** (2026-11-04; `decisiones.md`): las cinco líneas de percepción reescritas sobre §3.1; Pedro sin pulso (pastillas, frío, cansancio) y sin "meu fillo"; Javier sin las manos de los otros ni el frío; Tomás sin mirar el Brazo como manía; Rosa sin decir la hora; Nadia sin horarios; Ibarra sin la puerta ni "afirmativo"; Susana sin corregir carteles; Lucía sin la comida como disculpa y sin regla.

17. **Segunda vuelta** (`informes/respuesta-diseno-2.md`): Lucía con un plan para el 22 y el radio elegido con el croquis; Pedro firma ante la jueza (cap-28); Tomás oye la pregunta que hace Pedro en cap-27 y mira la ladera en la playa; Abigail llega por un camino ancho y viaja por su oficio; Olaciregui, Caroline, Hollis, Funes, Valeria y Adler ajustados a la noche corregida; Facundo cocina en la vereda del Centro Atómico.

---

## 9. Necesidades de investigación

1. Escuela Naval Militar en 1979-1982: dónde, duración, cuándo egresa un cadete de 1979 y qué grado tiene en junio de 1984.
2. Inspección de la CONADEP en la Base Naval Mar del Plata (28/6/1984): si había personal naval de guardia o acompañando, sin buscar nombres.
3. Sanción administrativa a un capitán de navío retirado por declaraciones públicas: qué pierde (uniforme, honores, haber) y quién la dicta.
4. Escalafón de investigadores de la CNEA en 2026 (nombre del cargo que concursa Lucía).
5. Edad de retiro de un capitán de navío y de un contraalmirante (Ley 19.101).
6. Cuota de una residencia geriátrica privada en Mar del Plata en 2026 y qué cubre la nueva obra social militar.
7. Grafía del nombre de la mujer nama (palabra con chasquidos) con un hablante o una fuente nama; sin inventar uno real.
8. Modo riesgos: la lista de la sección 7.
