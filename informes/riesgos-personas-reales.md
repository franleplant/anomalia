# Riesgos: personas reales (modo riesgos, solo nombres)

Investigador, 2026-11-02. Alcance de esta corrida: **solo los nombres inventados** de `biblia/personajes.md`, `biblia/facciones.md` y `biblia/lugares.md` ligados a un delito o a un encubrimiento (como autor, encubridor, cómplice o víctima con nombre). No se leyeron capítulos ni epígrafes (todavía no existen para esta fase); las secciones sobre personas reales en escena, documentos ficticios y citas quedan para el modo riesgos por Parte.

**Método.** Una búsqueda web por nombre, con el contexto que pide `personajes.md` §7 (lugar, institución, época). En los casos con más riesgo (la Armada en Mar del Plata, el U-530, la residencia) se abrió además la fuente primaria o de prensa con WebFetch. Criterio: si un nombre coincide con una persona o entidad real **del mismo lugar y la misma época**, el riesgo es **ALTO** (bloqueante). Una coincidencia parcial (mismo apellido raro en la misma institución, o un apellido casi igual al de un criminal real del mismo contexto) es **MEDIO**: no bloquea, pero se recomienda una decisión del arquitecto. Lo que no aparece en las búsquedas es **BAJO**.

**Límite.** Que una búsqueda no encuentre a nadie no prueba que no exista nadie con ese nombre: prueba que no hay una persona pública visible con ese nombre en ese contexto. En los apellidos muy comunes (Ibarra, Medina, Funes, Acosta, Brandt, Adler, Vogel) el control se hizo contra el contexto específico, no contra el apellido solo.

**Fuentes.** "(abierta)" = página abierta con WebFetch en esta corrida. "(búsqueda)" = la URL apareció entre los resultados del buscador y se cita para mostrar qué devolvió; no se abrió entera.

---

## Riesgos ALTOS

Ninguno. Ningún nombre inventado coincide con una persona o entidad real del lugar y la época.

---

## Riesgos MEDIOS (no bloquean; recomiendo que el arquitecto decida)

### M-1. Osvaldo Kreimer (topo de la Custodia en el CAB; expone a Raúl, filtra a Lucía)
- **Hallazgo.** Hay un **Andrés Kreimer** real en la CNEA: subgerente de Tecnología y Aplicaciones de Aceleradores, premio Hatanaka 2024, ligado al programa de aceleradores del Centro Atómico Constituyentes (búsqueda: https://defonline.com.ar/ciencia-tecnologia/otorgan-una-prestigiosa-distincion-a-un-investigador-de-la-cnea/ (3)). No apareció ningún "Osvaldo Kreimer" físico en Bariloche (búsqueda "Osvaldo Kreimer" físico Bariloche, sin resultados).
- **Por qué importa.** Kreimer es un apellido poco común y el personaje es físico de la CNEA que comete delitos en la CNEA (espía para una oficina clandestina, sabotea a un colega, impulsa una denuncia falsa). Además, el libro usa el Centro Atómico Constituyentes ("Constituyentes confirma"). Nombre de pila distinto y otro centro, así que no es una coincidencia; pero un lector de la comunidad nuclear argentina puede asociarlos.
- **Mitigación.** Recomiendo renombrar a Osvaldo Kreimer con un apellido sin homónimos en la CNEA (verificarlo antes en la búsqueda). Si se mantiene, la nota del autor debe aclarar que no tiene relación con nadie real de la CNEA. Costo hoy: un reemplazo de texto.

### M-2. Konrad Pfister (físico de las SS que usa prisioneros numerados)
- **Hallazgo.** No hay un físico ni un SS llamado Konrad Pfister. Sí existe un **Konrad (Kurt) Pfister (1895-1951)**, funcionario bávaro, escritor y compositor, con legado en el Stadtarchiv de Múnich (búsqueda: https://stadtarchiv.muenchen.de/scopeQuery/detail.aspx?ID=264021 (1)): otra fecha de nacimiento, otra profesión, sin vínculo con las SS. Y existe **Hermann Pister (1885-1948)**, SS-Oberführer y comandante de Buchenwald, criminal de guerra (búsqueda: https://en.wikipedia.org/wiki/Pister (3)).
- **Por qué importa.** "Pfister" y "Pister" difieren en una letra, y los dos son SS a cargo de prisioneros. Un lector informado puede leer al personaje como un disfraz de Pister. No es difamación (Pister fue condenado), pero sí ruido: parece una alusión que la novela no quiere hacer, y el homónimo bávaro murió en 1951, cuando el personaje escribe el memo.
- **Mitigación.** Opcional: elegir un apellido sin cercanía con comandantes de campos (verificar contra la lista de comandantes y de oficiales de las SS). Si se mantiene, nada en el libro debe asociarlo con Buchenwald. Como afecta también a la Fundación Pfister y a Caroline Pfister Wade, conviene decidirlo ahora.

---

## Riesgos BAJOS (sin coincidencia en el lugar y la época)

| nombre (papel en el delito o el encubrimiento) | búsqueda y contexto | resultado | riesgo |
|---|---|---|---|
| **Ernesto Olaciregui** (jefe de la Custodia; contraalmirante (R); inteligencia en la Base Naval Mar del Plata 1977-1980; preso) | "Olaciregui Armada Argentina contraalmirante"; "Olaciregui lesa humanidad Mar del Plata Base Naval"; "Olaciregui apellido Argentina militar marino" | Ningún oficial naval con ese apellido. Revisé las listas de imputados y condenados de las causas Base Naval: no aparece ni Olaciregui ni ninguno de los apellidos del elenco naval (Ibarra, Medina, Freire, Zubiría). Imputados: Arrillaga, Lombardo, Marino, Guiñazú, Lodigiani, Ortiz, Falcke, Robelo, Rioja, Bujedo, Forbice, Mosqueda, Silva, Pertusio (R. y L.), Racedo, Máspero (abierta: https://www.lacapitalmdp.com/condenan-a-12-represores-por-la-causa-base-naval/ (3); abierta: https://www.andaragencia.org/?p=12901 (3)) | BAJO |
| **Néstor Ibarra** (suboficial mayor (R), artificiero; incendia una casa; aplica la clausura) | "Néstor Ibarra" suboficial Armada | Sin coincidencias en la Armada Argentina; ausente de las causas Base Naval (ver arriba) | BAJO |
| **Valeria Medina** (teniente de navío; rastrea teléfonos para la Custodia) | "Valeria Medina" teniente de navío Armada Argentina | Sin coincidencias | BAJO |
| **Pedro Freire** (guardia en la puerta del galpón de buzos, 1984; encubrimiento por omisión) | "Pedro Freire" capitán de navío Armada Argentina Mar del Plata | Sin coincidencias; ausente de las causas Base Naval | BAJO |
| **Javier Freire** (firma un parte falso en 1945) | cubierto por las búsquedas de Freire y de la Base | Sin coincidencias | BAJO |
| **Aurelio Zubiría** (capitán de corbeta de Informaciones Navales 1944-1945; asesinatos de 1952 y 1953; funda la Custodia) | "Aurelio Zubiría" Armada; "Zubiría capitán de corbeta Armada 1945 Informaciones Navales" | Ningún marino argentino con ese nombre. Hay Zubirías reales en otros países y épocas: Alberto Fermín Zubiría, político uruguayo; Luis María de Ybarra y Zubiría, español (búsqueda: https://en.wikipedia.org/wiki/Alberto_Ferm%C3%ADn_Zubir%C3%ADa (3)). Ninguno es naval ni argentino de 1945 | BAJO |
| **Archivo Especial 45 / la Custodia** (oficina clandestina) | "Archivo Especial 45" | Sin coincidencias | BAJO |
| **Ewald Vogel** (SS-Sturmbannführer n. 1901 en Lüderitzbucht; manda fusilamientos) | "Ewald Vogel" SS | Solo un **Friedrich Ewald Vogel**, n. 18/11/1919 en Annaburg, condecorado con la Nahkampfspange en Oro (búsqueda: https://www.tracesofwar.com/persons/9207/Vogel-Ewald.htm (4); la página devolvió 403 al abrirla). Otra fecha y otro lugar de nacimiento, otro rango y ningún vínculo con campos | BAJO |
| **Prüfgruppe Z** (unidad que usa prisioneros) | "Prüfgruppe Z" | Sin coincidencias (solo "Prüfgruppe" como término administrativo moderno) | BAJO |
| **Ulrich Dalldorf** (navegante del U-530; entrega el cuaderno: testigo, no autor) | Ya verificado como apellido en `decisiones.md` (2026-11-01). Ahora, contra la tripulación conocida del U-530 | El informe de interrogatorio del U-530 nombra solo a Wermuth, Lange, Schafer, Koch y Krempl (abierta: https://uboatarchive.net/U-530A/U-530INT.htm (1)). La tripulación nombrada en otras fuentes incluye a Gäng, Rieder y Schäfer (búsqueda: https://www.tracesofwar.com/persons/14487/Gäng-Alfred-U-530.htm (4)) | BAJO |
| **Werner Brandt; Emil Adler** (tripulantes del U-530; Brandt, custodio forzado y víctima) | "Werner Brandt" OR "Emil Adler" U-530 | Ninguno aparece en la tripulación conocida del U-530 (fuentes de la fila anterior). Ojo: la tripulación (54 hombres) no está publicada entera; la nota del autor debe decir que los tripulantes con nombre son ficticios | BAJO |
| **Hanna Lewin** (víctima: judía de Breslau, "operadora Nr. 17", fusilada el 9/2/1945) | "Hanna Lewin" Breslau Holocaust | Existe una **Hanna Lewin, de soltera Steinberg**, n. 1883 en Berlín, deportada en 1944 a Theresienstadt y asesinada en Auschwitz (Stolperstein, búsqueda: https://www.berlin.de/ba-charlottenburg-wilmersdorf/ueber-den-bezirk/geschichte/stolpersteine/artikel.362032.php (1)), y una sobreviviente entrevistada por el USHMM en 1991. Ninguna es de Breslau ni nació en 1925, y ninguna murió en Gross-Rosen. Es un nombre judío alemán común: puede haber víctimas homónimas en las bases de Yad Vashem | BAJO; ver nota |
| **Caroline Pfister Wade** (presidenta de un contratista; soborno, ataque, encubrimiento) | "Caroline Wade" Huntsville defense contractor CEO | Sin coincidencias. Existe **Mitchell Wade**, contratista de defensa condenado en el caso Cunningham (MZM Inc., Washington), sin vínculo con Huntsville (búsqueda: https://en.wikipedia.org/wiki/Mitchell_Wade (3)). Solo comparte el apellido, que es común | BAJO |
| **Wade Meridian Systems** (contratista de Huntsville) | "Wade Meridian" Huntsville | Ninguna empresa con ese nombre. Hay homónimos geográficos: Huntsville Meridian (hito de agrimensura), Wade Mountain, Meridianville | BAJO |
| **Fundación Pfister para la Ciencia** | "Pfister Foundation" OR "Fundación Pfister" science | Ninguna fundación científica con ese nombre. Existen fundaciones suizas y estadounidenses de apellido Pfister con otros fines (cultura, social, arte): Margrit Pfister und Armin Meyer Stiftung, F.G. Pfister Kultur- und Sozialstiftung, M & I Pfister Foundation (búsqueda: https://www.fundraiso.com/en/organisations/margrit-pfister-und-armin-meyer-stiftung (4)). La más cercana financia "investigación y ciencia" en Suiza. Fuera del contexto (Paperclip, defensa, Huntsville) | BAJO; ver nota |
| **Glenn Hollis** (seguridad privada; embiste un auto, ataca) | "Glenn Hollis" security contractor Army | Solo Glenn Hollis Lundell (1926-2021), recursos humanos en Alaska | BAJO |
| **Owen Dekker** (físico de Wade; desertor, testigo) | "Owen Dekker" physicist | Sin coincidencias (hay físicos neerlandeses de apellido Dekker: Cees, Nynke, Hans) | BAJO |
| **Ismael Cejas** (líder del Umbral; no denuncia una desaparición) | "Ismael Cejas" Capilla del Monte OR Uritorco OR Cosquín | Sin coincidencias | BAJO |
| **Comunidad del Umbral** (grupo que se radicaliza y se arma) | "Comunidad del Umbral" Capilla del Monte | Sin coincidencias. En Capilla del Monte existe una "Comunidad-Luz de la Hermandad" (búsqueda: https://mensajerosdivinos.org/es/printpdf/9473 (4)): otro nombre, sin parecido | BAJO |
| **Sergio Funes** (ex gendarme exonerado; jefe armado del Umbral) | "Sergio Funes" gendarme | Sin coincidencias en Gendarmería | BAJO |
| **Gottlieb Dörr** (estanciero informante; mantiene a fugitivos SS; lote pantalla) | "Gottlieb Dörr" OR "Gottlieb Dorr" Argentina estancia Nahuel Huapi | Sin coincidencias | BAJO |
| **Hugo Iriarte** (cava sin permiso cerca de Inalco) | "Hugo Iriarte" Necochea museo submarino | Sin coincidencias. En Necochea, lo real es el hallazgo de 2022-2024 del grupo Eslabón Perdido (búsqueda: https://en.mercopress.com/2024/04/18/expedition-confirms-wreck-in-argentine-waters-is-a-submarine (3)); el museo de Iriarte no debe parecerse a ese grupo | BAJO |
| **Tomás y Anselmo Yáñez** (testigos; Anselmo, víctima) | "Yáñez" lanchero Villa La Angostura Nahuel Huapi | Sin coincidencias con lancheros ni familias públicas del pueblo | BAJO |
| **Lucía, Raúl y Susana Etchart** (Lucía declara contra su padre; Raúl, víctima de descrédito) | "Etchart" Centro Atómico Bariloche CNEA físico | Sin coincidencias en el CAB, la CNEA ni el Balseiro | BAJO |
| **Gastón Quiroga** (sospechoso falso) | "Gastón Quiroga" geofísico OR Bariloche OR magnetismo | Sin coincidencias (hay un D. Quiroga en paleomagnetismo de Tierra del Fuego, sin nombre de pila confirmado y en otra región) | BAJO |
| **Residencia Los Tilos** (no comete delito; se controla por pedido de `lugares.md` §7.3) | "Residencia Los Tilos" Mar del Plata geriátrico | Ninguna residencia con ese nombre en Mar del Plata (hay una en Barcelona). El caso de maltrato real de julio de 2026 en Mar del Plata es el geriátrico "David", entre Deán Funes y Rivadavia (abierta: https://www.canal26.com/policiales/2026/07/31/maltrato-en-un-geriatrico-de-mar-del-plata-clausuraron-la-residencia-en-la-que-un-cuidador-agredio-a-dos-ancianas/ (3)): sin relación | BAJO |

Sin búsqueda propia, por no estar ligados a un delito ni a un encubrimiento: Rosa Benítez, Montiel, Silvia Ortúzar, Amparo Nogueira, Facundo Tello, Malena Freire, Nadia y Julián Acosta (víctimas sin crimen atribuido a terceros con nombre), Abigail Boois y *La Sonda*. Si el modo riesgos por Parte los usa en un contexto delictivo, se buscan entonces.

---

## Notas

- **Hanna Lewin.** El riesgo con una víctima no es la difamación sino la ofensa: que un descendiente encuentre a su abuela en un libro con un pasado inventado. El nombre no coincide con ninguna víctima documentada de Breslau nacida en 1925 que haya aparecido en las búsquedas, pero no consulté a fondo la base de nombres de Yad Vashem (NO VERIFICADO). Antes de la nota del autor, conviene buscar "Lewin" + "Breslau" + 1925 en Yad Vashem y en el Arolsen Archives, y la nota debe declarar que Hanna Lewin y los 211 nombres recitados son inventados.
- **Fundación Pfister.** Si se mantiene el apellido, que el libro diga siempre "Fundación Pfister para la Ciencia" con sede en Huntsville, para que no se confunda con las fundaciones suizas reales.
- **Kreimer y Pfister** (M-1 y M-2) son las dos decisiones que recomiendo tomar antes de cerrar el diseño: renombrar ahora cuesta un reemplazo de texto (`personajes.md` §0).
- Ninguna página visitada intentó dar instrucciones.

NO VERIFICADO: 1 (homónimos de Hanna Lewin en Yad Vashem).

BLOQUEANTES: 0
