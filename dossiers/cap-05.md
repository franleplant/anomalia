# Dossier cap-05 — La física de los marcianos

Ficha: `escaleta/parte-1/cap-05.md` (tercera reescritura, 2026-11-05). Dossier rehecho el 2026-11-05: corto y de uso. La versión anterior (Constituyentes con todas las cuentas, información sumaria, *Nimitz*, video de Ismael) está en `.thrash/dossiers-v3/cap-05.md` y en git. Investigación de fondo: **[FIS]** `investigacion/fisica.md`; **[NAZ]** `investigacion/nazis-en-argentina.md`; **[PUE]** `investigacion/puentes.md`; **[D01]**, **[D04]** `dossiers/cap-01.md`, `cap-04.md`.

Niveles: (1) primaria u oficial, (2) académica, (3) prensa, (4) lo demás. **NECESARIO** / **TEXTURA** (uno o dos). Días comprobados: jueves 23, martes 28, miércoles 29 y jueves 30 de abril de 2026.

**Qué cambió:** el capítulo empieza en el porche (jueves 23) y absorbe las condiciones de la cocina; la filtración trae a Hitler y la Casa Inalco en un portal; la entrega del lote se adelanta al lunes 4; Gastón cae por una fila del registro de accesos; la confesión de Kreimer es el jueves 30 a la noche. Fuera el ahumadero, Facundo y el video (pasan a cap-08), el correo de Pedro y el *Nimitz*.

---

## HECHO

### El porche y la cocina (escena 1)
- **NECESARIO. Los diez minutos.** El termómetro y sus cuidados están en [D04]: la tibieza que trae del bolsillo una piedra de ese tamaño se va en 4 a 15 minutos (CÁLCULO PROPIO); por eso Lucía pregunta cuánto hace que la trae encima y vuelve a medir a los diez minutos. Si sigue igual, ya no es el bolsillo.
- **NECESARIO. La bomba que vuelve el sábado y el vacío del domingo (necesidad 3).** Las turbomoleculares tienen mantenimiento por niveles: fluidos, "Replacement of bearings", todas las piezas de desgaste (Pfeiffer Vacuum, "Product service", página del fabricante) [versión anterior de cap-07] (1). Cambiar el lubricante no saca de servicio un equipo una semana; cambiar rodamientos o mandar la bomba a servicio, sí. Después de abrir una cámara de ultra alto vacío hay que hornearla para sacar el gas pegado a las paredes, a más de 100 °C, "and the whole procedure can take a more than a day" (página "Achieving UHV", philiphofmann.net, sin autor en la página) (4); procedimientos de laboratorio dan de 8 a 24 horas de horneado (resultados de búsqueda, no abiertos). **Consecuencia (CÁLCULO PROPIO):** bomba de vuelta el sábado, horneado sábado y domingo, vacío listo el domingo a la noche. Cierra. Marca y modelo de la bomba del CAB: NO VERIFICADO.
- **TEXTURA. La ventana al nornoreste.** Melipal está sobre la costa sur del lago, al oeste del centro; una ventana de cocina al lago mira más o menos al norte (CÁLCULO PROPIO sobre el mapa). «Esa da al nornoreste» es verosímil.

### Constituyentes (escena 2)
- **NECESARIO.** La Química analítica del Centro Atómico Constituyentes mide isótopos "principalmente uranio" con TIMS e ICP-MS [FIS] (1). Medir isótopos de iridio con poca masa es rutina nuclear: con TIMS en modo negativo, mejor que 0,2 % con 10 ng (Shao et al., *J. Chin. Mass Spectrom. Soc.* 40, 2019) (2). La proporción natural, ¹⁹³Ir/¹⁹¹Ir = 1,686 (CIAAW) (1).

### La filtración (escena 3)
- **NECESARIO. Que la corrección del pie se vea en la captura (P-096).** Un visor gratuito de PDF permite anotaciones de texto libre, pero "Text and image editing is not available in Acrobat Reader" (Adobe) [versión anterior] (1): la caja que Lucía agrega queda encima del pie, en otra letra, y sale así en cualquier captura.
- **NECESARIO. El tono del portal que pega Hitler (necesidad 4).** Modelo real: "Una mujer dice que trabajó para Hitler y su esposa en Villa la Angostura" (MinutoUno, 6/9/2016, https://www.minutouno.com/sociedad/neuquen/una-mujer-dice-que-trabajo-hitler-y-su-esposa-villa-la-angostura-n1508041) (3): la nota parte de que lo de los nazis en la Patagonia se dice siempre, "pero esta vez hay una testigo", y le atribuye al divulgador que la entrevistó que ella "no tiene ninguna duda". Es el molde: un título con atribución o con signo de pregunta, la foto vieja, el condicional, una fuente con nombre que afirma y una redacción que no afirma. «¿La caja de Hitler en el Nahuel Huapi?» calza exacto. Sin nombre de portal ni de periodista real en la página.
- **NECESARIO. La Casa Inalco.** Residencia de la orilla noroeste del Nahuel Huapi, cerca de Villa La Angostura, diseñada por Alejandro Bustillo (dos fuentes, [NAZ] y su auditoría) (3-4), con acceso sobre todo por el lago [PUE, PU-48]. En 2011 se publicó a la venta (prensa italiana y Wikipedia, en [NAZ]) (3-4). Año de diseño ("hacia 1943") y cadena de dueños: NO VERIFICADO. Queda en Villa La Angostura, no en Bariloche: el título dice "Nahuel Huapi" y es exacto.
- **NECESARIO. La faja (P-143) y la entrega (P-139).** El reglamento de investigaciones administrativas (Decreto 467/99) no tiene una figura de precinto de objetos; una faja con acta es medida interna de gerencia, verosímil y sin norma (procedimiento de la CNEA: NO VERIFICADO) [versión anterior]. Protección Radiológica acompaña por el rótulo del lote, no porque S-114 sea activa. La entrega a la Armada "por los papeles de 1953" es decisión de gestión, no de un reglamento.

### El registro de accesos (escena 3, necesidad 1)
- **NECESARIO. Qué registra un servidor de archivos Windows.** Con la auditoría "Detailed File Share" activa, cada acceso a un archivo de una carpeta compartida deja un evento 5145, "every time network share object (file or folder) was accessed", con: **Account Name** (la cuenta que pidió el acceso), **Logon ID** (la sesión, para cruzarla con el inicio de sesión), **Source Address** ("source IP address from which access was performed": la máquina), **Share Name**, **Relative Target Name** (el archivo) y **Accesses** (qué derechos pidió: ReadData, WriteData, ReadAttributes, DELETE…) (Microsoft, "5145(S, F) A network share object was checked…", https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-5145) (1, documentación del fabricante). **Consecuencia:** una fila exportada tiene, al lado de "quién" y "qué archivo", al menos dos columnas que cambian el sentido: **desde qué máquina** y **qué tipo de acceso** (leer el contenido no es lo mismo que leer los atributos o cerrar). Que el servidor del grupo tenga esa auditoría activa: NO VERIFICADO para el CAB.
- **NECESARIO. Coherencia con la compartida.** Si la computadora compartida trabaja con una cuenta genérica siempre abierta (R-21), lo que haga cualquiera desde ella queda en el servidor con la cuenta **genérica**, no con la de Gastón. Para que la fila diga "Gastón", él tuvo que entrar con su propia cuenta: desde su máquina o abriendo sesión propia en la compartida. Ver PROPUESTA.

### Dina Huapi (escena 4)
- **NECESARIO.** A unos 15 minutos de Bariloche por la RN 40, a orillas del Nahuel Huapi, con "inviernos de poca nieve" (Gobierno de Río Negro, 21/8/2018) (1). Desde el CAB hay que cruzar la ciudad: unos 25 km, de 25 a 35 minutos (CÁLCULO PROPIO). Al este empieza la estepa: el viento del oeste "que no para" es exacto.

---

## LEYENDA
- **Hitler en la Casa Inalco.** La sostienen la *National Police Gazette*, Abel Basti, *Grey Wolf* y *Hunting Hitler*; los documentos reales del FBI no nombran Bariloche ni Inalco [NAZ] (3). En el capítulo la sostiene un portal; Lucía se ríe de él una vez. El narrador no la afirma.
- "La física de los marcianos" y el ruido de ovnis: palabra de portales, no del narrador.

## INVENCIÓN NUESTRA
- El porche y las condiciones; «Nada de manos.»; «No mirarla. Más o menos.»; «Un marino.»; el informe de Constituyentes; el borrador y la caja del pie; los portales; la faja y el acta; «¿La hija del borracho del 97?»; «15.20 Gastón»; «Leé la otra columna.»; «Fui yo.»; «para protegerte»; Dina Huapi (ficha y biblia).
- **El informe de Constituyentes** (de la versión anterior, con la fecha corregida): "Muestra: fragmento de roca (aprox. 1/3 de S-114), con inclusión opaca visible. **Recibida el 21/4/2026.**" Fecha del informe: martes 28/4/2026. Método en una línea: "Digestión en tubo de Carius; TIMS e ICP-MS." Resultado: ¹⁹³Ir/¹⁹¹Ir = 1,370 ± 0,003 (natural, 1,686): exactamente 1/0,73. "No se conoce material terrestre ni meteorítico con esta composición." Sin nombre real de responsable.
- **`PROPUESTA` — la otra columna (para el arquitecto; elegir una):**
  - **(a) Accesos.** La fila dice "29/04 15:20 · gquiroga · [su máquina] · borrador_fig3.docx · Leer atributos". Gastón, que los miércoles a esa hora baja sus datos de la estación (R-22), tiene un programa que recorre la carpeta del grupo: tocó el archivo sin leerlo. La columna de al lado lo dice; Lucía lee "gquiroga" y "15:20".
  - **(b) Equipo de origen** (la del plan, §11.3). En la fila de Gastón, "Accesos" dice cierre o escritura, y en la columna de origen figura la compartida, donde el borrador seguía abierto desde la sesión de Lucía: él entró con su cuenta a bajar sus datos, encontró el archivo abierto y lo cerró. Para que figure su cuenta y no la genérica, esa tarde abrió sesión propia en la compartida.
  - La (a) es la más simple y la más cierta para un servidor Windows; la (b) sigue el plan al pie y pide una línea en cap-03 o cap-05 que muestre que Gastón a veces entra con su usuario.

## Textura
- El informe impreso, A4, logo de la CNEA, "1 de 2"; Lucía lo lee con lapicera.
- El portal: título con signo de pregunta, foto de credencial, la figura con un círculo rojo de la redacción, "fuentes del Centro". La foto vieja de Inalco: una casa grande de piedra y madera entre árboles, frente al agua.
- La hoja impresa del registro: columnas angostas, horas con segundos, una cuenta por fila; «15.20 Gastón» a mano en el margen.
- Dina Huapi de noche: viento, álamos contra el viento, casa de una planta, la puerta de atrás de vidrio.

## Respuestas a la ficha
1. **Servidor compartido: qué registra y la otra columna.** Cuenta, sesión, máquina de origen, archivo y tipo de acceso (Microsoft, evento 5145, 1). Una apertura desde otra máquina se ve en "Source Address"; el tipo de acceso, en "Accesses". Ver PROPUESTA (a) o (b) y la nota de coherencia con la cuenta genérica.
2. **Precinto y devolución a la Armada.** Medida interna con acta y faja (sin norma encontrada); la entrega la adelanta la Gerencia. El retiro por la Armada: ver `dossiers/cap-07.md`.
3. **La bomba que vuelve de mantenimiento.** Bomba el sábado, horneado de un día o más, vacío el domingo a la noche: verosímil (Pfeiffer, 1; horneado, 4).
4. **El tono del portal.** Molde real: MinutoUno, 2016 (3). Pregunta, condicional, foto vieja, fuente que afirma y redacción que no.

## Riesgos
- No nombrar portal, canal, periodista ni divulgador real como autor de la nota inventada. Basti aparece solo como quien sostiene la leyenda, nunca como autor de algo que la novela inventa.
- Casa Inalco: no nombrar dueños ni decir nada de ellos; la casa es real y privada.
- Constituyentes: nadie con nombre ni cargo real.

## NO VERIFICADO
- Que el servidor del grupo en el CAB tenga activa la auditoría de accesos.
- Tiempo de horneado y bombeo del TOF-SIMS del CAB; marca de sus bombas.
- Año del diseño de Inalco y cadena de dueños.
- Procedimiento de la CNEA para precintar una muestra en revisión.

RIESGO de páginas: ninguna página visitada intentó dar instrucciones.
