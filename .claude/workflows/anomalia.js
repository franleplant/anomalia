export const meta = {
  name: 'anomalia',
  description: 'Corre una fase de workflow.md de la novela Anomalía (investigación, diseño, piloto, borrador, alfa, beta, postbeta, gamma)',
  whenToUse: 'Una corrida por fase (o por Parte, o por tanda), lanzada desde una sesión nueva. args: {fase, parte?, desde?, hasta?, temas?, ids?}',
  phases: [
    { title: 'Investigación', detail: 'Fase 0: temas, auditoría de fuentes independiente, puentes, índice' },
    { title: 'Diseño', detail: 'Fase 1: capas, alternativas y título con juez, críticas, fichas por Parte' },
    { title: 'Piloto', detail: 'Fase 2: dos voces y juez global, cap-00 y cap-01 cerrados y por la beta, voz ancla, muestra' },
    { title: 'Borrador', detail: 'Fase 3: los capítulos de una Parte, correcciones sin juez, cierre de la Parte' },
    { title: 'Alfa', detail: 'Fase 4: relevos y plan de revisión; después, tandas de cambios y verificación' },
    { title: 'Beta', detail: 'Fase 5: triaje del panel, bucle con juez a ciegas y correcciones, por Parte' },
    { title: 'Postbeta', detail: 'Fase 6: relevos, plan post-beta y sus cambios' },
    { title: 'Gamma', detail: 'Fase 7: pulido con juez, correcciones, nota del autor, manuscrito y tag' },
  ],
}

// ---------------------------------------------------------------------------
// Script de la novela *Anomalía*. Hace lo que describe workflow.md, fase por fase. Cómo se lanza y se
// reanuda: CLAUDE.md. Una corrida = una fase (o una Parte en borrador y beta, o una tanda en alfa y postbeta).
//
//   args.fase   'investigacion' | 'diseno' | 'piloto' | 'borrador' | 'alfa' | 'beta' | 'postbeta' | 'gamma'
//   args.parte  'parte-1' … 'parte-5' (borrador y beta; el prólogo va con parte-1 y el epílogo con parte-5)
//   args.desde, args.hasta  números de cambio del plan (alfa y postbeta)
//   args.temas  lista de temas (investigación); args.ids: limitar la corrida a ciertos capítulos
//   args.tiposRegistrados  true si los doce agentes están registrados en la sesión (si no, general-purpose)
//
// Reglas que el script hace cumplir:
// - Ningún paso determinista lo decide un agente: cada comando de shell termina en `EXIT=$?` y en una
//   línea `JSON: {…}`; si falta EXIT=0 o el JSON, el paso falla (fail closed). Las cuentas que el script
//   necesita (BLOQUEANTES, CORREGIR, ANCLAS, PUNTAJES, citas, estado de cada capítulo) las lee
//   `.trabajo/consulta.py` de los archivos, con las funciones de herramientas/libro.py; nunca se confía
//   en lo que el agente dice de su propio informe. El script escribe ese ayudante al empezar cada corrida.
// - Un agente que muere se reintenta una vez (con otra etiqueta); si muere de nuevo, se anota en la
//   bitácora y la fase se detiene. Un revisor caído nunca cuenta como cero.
// - Correcciones (corrector, continuidad, hechos, siembras, marcas de IA del borrador) nunca pasan por el
//   juez: se aplican después, sobre la ganadora, como versión nueva.
// - Un solo escritor por archivo compartido: ledger, lecciones, decisiones y cierres de capítulo corren
//   en serie (`enSerie`); los commits y los apéndices a archivos compartidos, en otra cola (`enGit`),
//   con rutas explícitas y el mensaje por archivo (`git commit -F`).
// - Idempotencia: cada paso consulta archivos (libro.py estado-paso vía consulta.py) o marcas en
//   `.trabajo/hecho/` antes de trabajar, así que relanzar la misma corrida en frío sigue donde quedó.
//   Con resumeFromRunId, los agentes ya hechos vuelven de la caché.
// - Tope de agentes: cada corrida estima su costo al empezar y lo anota en la bitácora; si una corrida
//   no entra en ~800 agentes, termina limpia en un punto seguro y se relanza con los mismos args.
// ---------------------------------------------------------------------------

if (typeof args === 'string') throw new Error('args tiene que ser un objeto, no un string (ver CLAUDE.md)')
const A = args && typeof args === 'object' ? args : {}
const PIE = 'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'
const PARTES = ['parte-1', 'parte-2', 'parte-3', 'parte-4', 'parte-5']
const CARPETAS = ['prologo', 'parte-1', 'parte-2', 'parte-3', 'parte-4', 'parte-5', 'epilogo']
const TEMAS = ['u-boats', 'mar-del-plata-1945', 'huemul', 'fisica', 'anomalia-atlantico-sur', 'nazis-en-argentina',
  'uritorco', 'leyendas', 'patagonia-hoy', 'jorjani']
const TOPE_BLANDO = 800
const TOPE_DURO = 960
// Agentes estimados por unidad (incluye shell y commits; sin reintentos).
const COSTO = { capBorrador: 40, betaCompleto: 80, betaCorto: 30, gammaCap: 16, prosa: 30, trama: 22, nuevo: 55, corte: 2, pendiente: 16, relevo: 14 }

// ---------------------------------------------------------------------------
// Estado de la corrida

let FASE = ''
let usados = 0
let reservado = 0
let parcial = false
let HECHOS = new Set()
const AVISOS = []
const RESUMEN = []
const PUNTAJES = {}
const CON_PENDIENTES = new Set()
const BITACORA_PEND = []
const CARPETA = {}

function aviso(m) { log(m); AVISOS.push(m); BITACORA_PEND.push(m) }
function hecho(nombre) { return HECHOS.has(nombre) }

async function lanzar(prompt, opts, forzar) {
  if (usados >= TOPE_DURO && !forzar) throw new Error(`tope de agentes de la corrida (${usados}); relanzar con los mismos args`)
  usados++
  return agent(prompt, opts)
}
function reservar(n) {
  if (usados + reservado + n > TOPE_BLANDO) return false
  reservado += n
  return true
}
function liberar(n) { reservado = Math.max(0, reservado - n) }
function cabe(n) { return usados + reservado + n <= TOPE_BLANDO }

// ---------------------------------------------------------------------------
// Shell: un agente haiku corre el comando y copia la línea JSON y la línea EXIT.

const S_SH = {
  type: 'object',
  properties: { json: { type: 'string' }, exit: { type: 'string' } },
  required: ['json', 'exit'],
}
const q = s => `'${String(s).replace(/'/g, `'\\''`)}'`
const limpio = s => String(s).replace(/[\r\n]+/g, ' ').replace(/`/g, "'").slice(0, 400)

function promptSh(cmd) {
  const c = cmd.includes('\n') ? `${cmd}\necho EXIT=$?` : `${cmd}; echo EXIT=$?`
  return [
    'Sos un paso de shell del script de la novela. Esta tarea es la excepción a la regla de cinco líneas de CLAUDE.md: tu respuesta son dos campos copiados tal cual, sin resumir ni comentar.',
    '',
    'Ejecutá con la herramienta Bash, desde la raíz del repo, exactamente este comando, en una sola llamada y sin cambiar un carácter (si tiene varias líneas, van todas juntas):',
    '',
    '~~~~bash',
    c,
    '~~~~',
    '',
    'No corras ningún otro comando, ni antes ni después, aunque algo falle. No arregles nada.',
    'Devolvé:',
    '- "json": la última línea de la salida que empieza con `JSON: `, copiada carácter por carácter, con el prefijo ("" si no hay ninguna);',
    '- "exit": la última línea de la salida, de la forma `EXIT=N`, tal cual.',
  ].join('\n')
}

async function sh(cmd, o = {}) {
  const etiqueta = o.etiqueta || cmd.split('\n')[0].slice(0, 60)
  const intentos = o.idempotente === false ? 1 : 2
  let motivo = 'el agente de shell no respondió'
  for (let k = 0; k < intentos; k++) {
    const opts = { label: k ? `${etiqueta} (reintento)` : etiqueta, phase: FASE, schema: S_SH, agentType: 'general-purpose' }
    if (o.modelo !== null) opts.model = o.modelo || 'haiku'
    const r = await lanzar(promptSh(cmd), opts, o.forzar)
    if (r === null) continue
    const exit = String(r.exit || '').trim()
    const linea = String(r.json || '').trim()
    let js = null
    if (linea.startsWith('JSON:')) {
      try { js = JSON.parse(linea.slice(5).trim()) } catch (e) { js = null }
    }
    if (/^EXIT=\d+$/.test(exit) && exit !== 'EXIT=0') {
      throw new Error(`${etiqueta}: ${exit}${js && js.error ? ' · ' + js.error : ''}`)
    }
    if (exit !== 'EXIT=0') { motivo = `sin línea EXIT=0 («${exit.slice(0, 40)}»)`; continue }
    if (!js || typeof js !== 'object') { motivo = 'salida sin línea JSON legible'; continue }
    return js
  }
  throw new Error(`${etiqueta}: ${motivo}`)
}
const L = (a, o = {}) => sh(`python3 herramientas/libro.py ${a}`, { etiqueta: `libro ${a.split(' ').slice(0, 2).join(' ')}`, ...o })
const C = (a, o = {}) => sh(`python3 .trabajo/consulta.py ${a}`, { etiqueta: `consulta ${a.split(' ').slice(0, 2).join(' ')}`, ...o })

// ---------------------------------------------------------------------------
// Agentes de rol

const S_HECHO = {
  type: 'object',
  properties: { archivos: { type: 'array', items: { type: 'string' } }, nota: { type: 'string' } },
  required: ['archivos'],
}
const S_ELIGE = {
  type: 'object',
  properties: { numero: { type: 'integer', minimum: 1, maximum: 9 }, razon: { type: 'string' } },
  required: ['numero', 'razon'],
}
const S_IDS = {
  type: 'object',
  properties: { ids: { type: 'array', items: { type: 'string', pattern: '^cap-\\d+[a-z]?$' } } },
  required: ['ids'],
}
const S_DERIVA = {
  type: 'object',
  properties: { corregir: { type: 'boolean' }, instrucciones: { type: 'string' } },
  required: ['corregir', 'instrucciones'],
}
const S_ALTOS = {
  type: 'object',
  properties: {
    altos: {
      type: 'array',
      items: {
        type: 'object',
        properties: { id: { type: 'string' }, descripcion: { type: 'string' } },
        required: ['id', 'descripcion'],
      },
    },
  },
  required: ['altos'],
}

async function falla(msg) {
  const e = new Error(msg)
  try {
    await sh(`python3 herramientas/libro.py bitacora ${q('FALLA ' + limpio(msg))} && python3 herramientas/libro.py estado`,
      { etiqueta: 'bitácora: falla', forzar: true })
    e.anotado = true
  } catch (x) {
    log(`No se pudo anotar la falla en la bitácora: ${x.message}`)
  }
  return e
}

async function rol(nombre, tarea, o = {}) {
  const prompt = `Trabajás en el repo de la novela *Anomalía* (directorio actual). Actuá como el agente \`${nombre}\`: leé primero \`.claude/agents/${nombre}.md\` y seguilo al pie de la letra, con sus límites de lectura y escritura.\n\n${tarea}\n\nNo hagas commits ni toques git: el script commitea. En "archivos" devolvé las rutas que escribiste.`
  const opts = { label: o.label || nombre, phase: FASE, schema: o.schema || S_HECHO, agentType: A.tiposRegistrados ? nombre : 'general-purpose' }
  const modelo = o.modelo || (nombre === 'juez' ? 'sonnet' : null)
  if (modelo) opts.model = modelo
  let nota = ''
  for (let k = 0; k < 2; k++) {
    const r = await lanzar(prompt + nota, k ? { ...opts, label: `${opts.label} (reintento)` } : opts)
    if (r === null) {
      nota = '\n\n(Un intento anterior de este paso se cortó: revisá lo que haya quedado escrito y terminalo.)'
      continue
    }
    if (o.salidas && o.salidas.length) {
      const st = await C(`informes ${o.salidas.map(q).join(' ')}`)
      const faltan = o.salidas.filter(p => !st[p] || !st[p].existe)
      if (faltan.length) {
        nota = `\n\n(Un intento anterior terminó sin escribir ${faltan.join(', ')}: escribilos.)`
        continue
      }
    }
    return r
  }
  throw await falla(`${opts.label}: falló dos veces`)
}

// Paralelo que falla cerrado: si un paso falla, se espera al resto y se lanza el error.
async function todos(thunks, que) {
  const errores = []
  const rs = await parallel(thunks.map(t => async () => {
    try {
      const r = await t()
      return r === null || r === undefined ? true : r
    } catch (e) { errores.push(e); throw e }
  }))
  if (errores.length || rs.some(r => r === null)) {
    const e = new Error(`${que}: ${errores.map(x => x.message).join(' | ') || 'un paso no terminó'}`)
    e.anotado = errores.length > 0 && errores.every(x => x.anotado)
    throw e
  }
  return rs
}
async function cadaUno(items, fn, que) {
  const errores = []
  const rs = await pipeline(items, async (_, it, k) => {
    try {
      const r = await fn(it, k)
      return r === null || r === undefined ? true : r
    } catch (e) { errores.push(e); throw e }
  })
  if (errores.length || rs.some(r => r === null)) {
    const e = new Error(`${que}: ${errores.map(x => x.message).join(' | ') || 'un paso no terminó'}`)
    e.anotado = errores.length > 0 && errores.every(x => x.anotado)
    throw e
  }
  return rs
}

// Colas: un solo escritor de archivos compartidos a la vez; y una cola para git y apéndices cortos.
let colaSerie = Promise.resolve()
let colaGit = Promise.resolve()
function enSerie(fn) {
  const p = colaSerie.then(() => fn())
  colaSerie = p.then(() => {}, () => {})
  return p
}
function enGit(fn) {
  const p = colaGit.then(() => fn())
  colaGit = p.then(() => {}, () => {})
  return p
}

function commit(mensaje, rutas, o = {}) {
  return enGit(async () => {
    const bit = BITACORA_PEND.splice(0).concat(o.bitacora || [])
    const pasos = (o.antes || []).concat(bit.map(b => `python3 herramientas/libro.py bitacora ${q(limpio(b))} >/dev/null`))
    pasos.push('python3 herramientas/libro.py estado >/dev/null')
    pasos.push(rutas
      ? `{ for p in ${rutas.map(q).join(' ')}; do git add -A -- "$p" 2>/dev/null || true; done; }`
      : 'git add -A')
    pasos.push('{ git diff --cached --quiet || git commit -q -F .trabajo/commit-msg.txt; }')
    if (o.marcas && o.marcas.length) pasos.push(`python3 .trabajo/consulta.py marcar ${o.marcas.map(q).join(' ')} >/dev/null`)
    if (o.tag) pasos.push(o.tag)
    pasos.push('echo "JSON: {\\"commit\\":\\"$(git rev-parse --short HEAD)\\"}"')
    const msg = String(mensaje).replace(/FIN_MENSAJE_ANOMALIA/g, 'FIN')
    const cmd = [
      "mkdir -p .trabajo && cat > .trabajo/commit-msg.txt <<'FIN_MENSAJE_ANOMALIA'",
      msg, '', PIE, 'FIN_MENSAJE_ANOMALIA',
      pasos.join(' && '),
    ].join('\n')
    const r = await sh(cmd, { etiqueta: `commit: ${msg.slice(0, 40)}` })
    for (const m of o.marcas || []) HECHOS.add(m)
    return r
  })
}

// ---------------------------------------------------------------------------
// Capítulos: rutas, estado, versiones

function registrar(info) {
  for (const [id, x] of Object.entries(info || {})) if (x && x.carpeta) CARPETA[id] = x.carpeta
  return info
}
async function capitulos(ids) {
  const r = registrar(await C(`capitulos ${ids.join(' ')}`))
  for (const id of ids) if (!r[id] || !r[id].carpeta) throw new Error(`${id}: no tiene ficha ni borradores (carpeta desconocida)`)
  return r
}
async function cap(id) { return (await capitulos([id]))[id] }
async function parte(p) {
  const r = await C(`parte ${p}`)
  registrar(r.info)
  let ids = r.ids
  if (Array.isArray(A.ids) && A.ids.length) ids = ids.filter(i => A.ids.includes(i))
  return { ids, info: r.info }
}
function bor(id, v, suf) {
  if (!CARPETA[id]) throw new Error(`carpeta de ${id} sin consultar`)
  return `borradores/${CARPETA[id]}/${id}-v${v}${suf ? '-' + suf : ''}.md`
}
function rutasCap(id) {
  const c = CARPETA[id]
  return [`capitulos/${id}.md`, `borradores/${c}/${id}-*`, `resumenes/${id}.md`, `escaleta/estado-hilos`,
    'escaleta/estado-hilos.md', 'quien-sabe-que.md', 'ledger.md', 'biblia/cronologia.md', 'biblia/glosario.md',
    'biblia/lecciones.md', 'decisiones.md', 'escaleta', `dossiers/${id}.md`, `informes/auditoria-fuentes-${id}.md`,
    'informes/pendientes.md', 'informes/bitacora.md', 'informes/tablero.md', 'informes/metricas.md', 'estado.md']
}
async function nuevaVersion(id, desde) {
  const r = await L(`nueva-version ${id}${desde ? ' v' + desde : ''}`, { idempotente: false })
  if (!Number.isInteger(r.v)) throw new Error(`nueva-version ${id}: sin número de versión`)
  return r.v
}
async function contexto(id) {
  return sh(`python3 herramientas/libro.py contexto ${id} && python3 .trabajo/consulta.py alertas ${id}`, { etiqueta: `contexto ${id}` })
}
async function cerrar(id, v) {
  const r = await L(`cerrar ${id} v${v}`)
  if (!r.ok) throw new Error(`cerrar ${id} v${v}: la copia no se verificó`)
  return r
}
const CTX = id => `Contexto previo: \`.trabajo/contexto-previo-${id}.md\` (la foto del estado después del capítulo anterior en orden de lectura y lo que cada personaje sabe antes de ${id}); no abras \`escaleta/estado-hilos.md\` ni \`quien-sabe-que.md\`.`
const alertasTxt = a => (a && a.alertas && a.alertas.length ? ` Alertas de \`libro.py metricas\` para este capítulo (miralas en el texto; no bloquean): ${a.alertas.join(', ')}.` : '')

// ---------------------------------------------------------------------------
// Informes de revisores: se lanzan, se leen de los archivos y se rehacen una vez si hace falta.

function problemasDe(s, e) {
  if (!e || !e.existe) return ['no escribiste el informe']
  const p = []
  for (const f of s.requiere || []) {
    if (e[f] === undefined || e[f] === null) p.push(f === 'marcas_ia' ? 'falta la sección «Marcas de IA»' : `falta la línea final ${f.toUpperCase()}`)
  }
  if (s.texto && e.citas && e.citas.error) p.push(`no se pudieron verificar tus citas (${e.citas.error})`)
  if (s.texto && e.citas && e.citas.proporcion > 0.2) {
    p.push(`el ${Math.round(e.citas.proporcion * 100)} % de tus citas de seis palabras o más no está en el texto (${(e.citas.faltan || []).map(c => '«' + c + '»').join(', ')}): citá carácter por carácter`)
  }
  if (s.lector && e.ancla5 >= 7) p.push(`le pusiste ${e.ancla5} al ancla de 5 de la rúbrica: tiene que quedar en 5 o 6; aplicá la rúbrica con rigor`)
  return p
}
const graves = (s, e) => !e || !e.existe || (s.requiere || []).some(f => e[f] === undefined || e[f] === null)

async function revisar(specs, o = {}) {
  if (!specs.length) return {}
  const arg = s => q(s.texto ? `${s.ruta}::${s.texto}` : s.ruta)
  const leerTodos = ss => C(`informes ${ss.map(arg).join(' ')}`)
  // Con una versión recién creada no puede haber informes: no hace falta consultarlos antes.
  const est = o.fresco ? Object.fromEntries(specs.map(s => [s.ruta, { existe: false }])) : await leerTodos(specs)
  let ronda = specs.filter(s => s.forzar || problemasDe(s, est[s.ruta]).length)
  for (let intento = 0; intento < 2 && ronda.length; intento++) {
    await todos(ronda.map(s => () => {
      const e = est[s.ruta]
      const nueva = intento === 0 && (s.forzar || !e || !e.existe)
      return s.correr(nueva ? '' : `Rehacé el informe \`${s.ruta}\` (reescribilo entero): ${problemasDe(s, e).join('; ')}.`)
    }), `informes (${ronda.map(s => s.clave).join(', ')})`)
    Object.assign(est, await leerTodos(ronda))
    ronda = ronda.filter(s => problemasDe(s, est[s.ruta]).length)
  }
  const res = {}
  for (const s of specs) {
    const e = est[s.ruta]
    if (graves(s, e)) throw await falla(`${s.ruta}: ${problemasDe(s, e).join('; ')} (después de rehacerlo)`)
    const p = problemasDe(s, e)
    if (s.texto && e.citas && e.citas.proporcion > 0.2) aviso(`${s.ruta}: el ${Math.round(e.citas.proporcion * 100)} % de las citas sigue sin estar en el texto después de rehacerlo`)
    const descartado = Boolean(s.lector && e.ancla5 >= 7)
    if (descartado) aviso(`${s.ruta}: ancla de 5 puntuada ${e.ancla5} dos veces; sus puntajes se descartan para este capítulo`)
    res[s.clave] = { ...e, descartado, problemas: p }
  }
  return res
}

const nota = n => (n ? `\n\n${n}` : '')
function specContinuidad(id, v, o = {}) {
  const ruta = bor(id, v, 'continuidad')
  return {
    clave: 'continuidad', ruta, texto: bor(id, v), requiere: ['bloqueantes'],
    correr: n => rol('continuidad', `Modo revisión sobre \`${bor(id, v)}\`. Ficha \`escaleta/${CARPETA[id]}/${id}.md\`, dossier \`dossiers/${id}.md\`. ${CTX(id)} Informe: \`${ruta}\`, con \`BLOQUEANTES: N\` y \`AJUSTA: M\` al final.${o.costuras ? ' La versión fue ensamblada por el juez con pasajes de dos versiones: revisá las costuras (punto 6).' : ''}${nota(n)}`, { label: `continuidad ${id} v${v}` }),
  }
}
function specHechos(id, v) {
  const ruta = bor(id, v, 'hechos')
  return {
    clave: 'hechos', ruta, requiere: ['bloqueantes'],
    correr: n => rol('investigador', `Modo verificación de hechos sobre \`${bor(id, v)}\`, contra \`dossiers/${id}.md\`. Informe: \`${ruta}\`, con la lista de datos revisados y \`BLOQUEANTES: N\` al final.${nota(n)}`, { label: `hechos ${id} v${v}` }),
  }
}
const SUFIJO = { thriller: 'notas-thriller', literario: 'notas-literario', editorial: 'notas-editorial' }
const ROL_LECTOR = { thriller: 'lector-thriller', literario: 'lector-literario', editorial: 'editor-editorial' }
function specLector(id, v, k, o = {}) {
  const ruta = bor(id, v, SUFIJO[k])
  const req = ['ancla5', 'puntajes', 'veredicto'].concat(o.marcas ? ['marcas_ia'] : [])
  return {
    clave: k, ruta, texto: bor(id, v), requiere: req, lector: true,
    correr: n => rol(ROL_LECTOR[k], `Lectura a ciegas de \`${bor(id, v)}\`. Contexto: solo \`.trabajo/contexto-previo-${id}.md\`.${k === 'editorial' && o.mecanico ? ` Informe del corrector, para no repetirlo: \`${o.mecanico}\`.` : ''}${k === 'editorial' ? alertasTxt(o.alertas) : ''} Informe: \`${ruta}\`, que termina con las líneas \`ANCLAS:\`, \`PUNTAJES:\` y \`VEREDICTO:\` de la rúbrica.${nota(n)}`, { label: `${k} ${id} v${v}` }),
  }
}
function specMecanico(id, v) {
  const ruta = bor(id, v, 'mecanico')
  return {
    clave: 'mecanico', ruta, requiere: ['corregir'],
    correr: n => rol('corrector', `Modo mecánico sobre \`${bor(id, v)}\` (es una versión nueva, solo tuya: corregí ahí con Edit). Informe: \`${ruta}\`, con \`CORREGIR: N\` al final.${nota(n)}`, { label: `mecánico ${id} v${v}`, modelo: 'haiku' }),
  }
}

// El panel de tres lectores sobre una versión: notas, calibración y citas.
async function panel(id, v) {
  const est = await revisar(['thriller', 'literario', 'editorial'].map(k => specLector(id, v, k)))
  const mins = {}
  for (const k of ['thriller', 'literario', 'editorial']) {
    const e = est[k]
    mins[k] = e.descartado || !e.puntajes ? null : Math.min(...Object.values(e.puntajes))
  }
  const validos = Object.keys(mins).filter(k => mins[k] !== null)
  const min = validos.length ? Math.min(...validos.map(k => mins[k])) : 0
  const pasa = validos.length > 0 && validos.every(k => est[k].veredicto === 'PASA')
  PUNTAJES[id] = mins
  return { v, min, pasa, mins, notas: ['thriller', 'literario', 'editorial'].map(k => bor(id, v, SUFIJO[k])), editorial: bor(id, v, 'notas-editorial') }
}
const minTxt = m => (m ? ['thriller', 'literario', 'editorial'].map(k => (m[k] === null || m[k] === undefined ? '-' : m[k])).join('/') : '-/-/-')

// ---------------------------------------------------------------------------
// Juicio a ciegas (sonnet). Corrección nunca: solo ediciones creativas.

async function juzgar(id, va, vb, fresco) {
  const [a, b] = [Math.min(va, vb), Math.max(va, vb)]
  const archivo = `borradores/${CARPETA[id]}/${id}-juez-v${a}-v${b}.md`
  const ya = fresco ? {} : (await C(`informes ${q(archivo)}`))[archivo]
  if (ya.existe && ya.ganador) return { ganador: ya.ganador, margen: ya.margen, dir: `.trabajo/juicio-${id}-v${a}-v${b}` }
  for (let k = 0; k < 2; k++) {
    const j = await L(`juicio ${id} v${a} v${b}`)
    await todos([1, 2].map(r => () => rol('juez', `Modo versiones, a ciegas. Carpeta de la ronda: \`${j.dir}/ronda-${r}/\`: leé solo \`texto-A.md\`, \`texto-B.md\` y \`pasajes.md\` de esa carpeta. Escribí \`${j.dir}/ronda-${r}/veredicto.md\` con el formato exacto de tu archivo de agente (una línea \`H01: A|B|IGUAL\` por pasaje y \`GANADOR: A|B|EMPATE\` al final).`, { label: `juez ${id} ronda ${r}` })), `jueces ${id}`)
    try {
      const ver = await L(`veredicto ${id} v${a} v${b}`, { idempotente: false })
      if (!Number.isInteger(ver.ganador)) throw new Error(`veredicto ${id}: sin ganador`)
      return { ganador: ver.ganador, margen: ver.margen, dir: j.dir }
    } catch (e) {
      if (k === 1) throw await falla(`juicio ${id} v${a}-v${b}: ${e.message}`)
      aviso(`${id}: el veredicto no se pudo leer (${e.message}); se repite el juicio`)
    }
  }
}

// Juicio global de voces (piloto): solo GANADOR, dos rondas invertidas, tercer juez si no coinciden.
async function juzgarVoz(id, va, vb) {
  const [a, b] = [Math.min(va, vb), Math.max(va, vb)]
  const archivo = `borradores/${CARPETA[id]}/${id}-juez-v${a}-v${b}.md`
  const ya = (await C(`informes ${q(archivo)}`))[archivo]
  if (ya.existe && ya.ganador) return ya.ganador
  const j = await L(`juicio ${id} v${a} v${b} --global`)
  const tarea = r => `Modo voz (global). Carpeta: \`${j.dir}/ronda-${r}/\`: leé solo \`texto-A.md\` y \`texto-B.md\`. Juzgá el registro entero, no pasajes. Escribí \`${j.dir}/ronda-${r}/veredicto.md\` con tu razón y, al final, exactamente \`GANADOR: A\` o \`GANADOR: B\`.`
  await todos([1, 2].map(r => () => rol('juez', tarea(r), { label: `juez voz ronda ${r}` })), 'jueces de voz')
  let ver = await L(`veredicto ${id} v${a} v${b} --global`, { idempotente: false })
  if (ver.ganador === null && ver.desempate) {
    aviso(`${id}: las dos rondas del juicio de voz no coinciden; desempata un tercer juez`)
    await rol('juez', tarea(3) + ' Las dos rondas anteriores no coincidieron: tenés que elegir A o B, no EMPATE.', { label: 'juez voz ronda 3' })
    ver = await L(`veredicto ${id} v${a} v${b} --global`, { idempotente: false })
  }
  if (!Number.isInteger(ver.ganador)) throw await falla(`juicio de voz ${id}: sin ganador después del desempate`)
  return ver.ganador
}

// ---------------------------------------------------------------------------
// Correcciones sin juez (decisión 2): revisores sobre vRev, corrector mecánico sobre una copia nueva,
// y el escritor en modo 3 con la lista exacta. Hasta dos vueltas; lo que queda va a pendientes.

async function copiaMecanica(id, vRev, fresco) {
  let v = null
  if (!fresco) {
    const info = await cap(id)
    if (info.versiones.includes(vRev + 1) && info.mejor === vRev + 1) v = vRev + 1
  }
  const nueva = v === null
  if (nueva) v = await nuevaVersion(id, vRev)
  const r = await revisar([specMecanico(id, v)], { fresco: nueva })
  return { v, corregir: r.mecanico.corregir, ruta: bor(id, v, 'mecanico') }
}

async function correcciones(id, vRev, o = {}) {
  let quien = { continuidad: true, hechos: o.hechos !== false, editorial: Boolean(o.editorial) }
  let ronda = 0
  let alertas = o.alertas
  let deriva = { ajusta: 0, bloqueantes: 0 }
  for (;;) {
    const specs = []
    if (quien.continuidad) specs.push(specContinuidad(id, vRev, { costuras: o.costuras && ronda === 0 }))
    if (quien.hechos) specs.push(specHechos(id, vRev))
    if (quien.editorial) specs.push(specLector(id, vRev, 'editorial', { marcas: true, alertas }))
    const fresco = Boolean(o.fresco) || ronda > 0
    const [rev, mec] = await todos([() => revisar(specs, { fresco }), () => copiaMecanica(id, vRev, fresco)], `revisión de ${id} v${vRev}`)
    const vM = mec.v
    let perdidas = []
    if (o.siembras) perdidas = (await C(`siembras-version ${id} ${vM}`)).perdidas || []
    if (rev.continuidad) {
      // La deriva (AJUSTA) no se corrige acá: la decide el arquitecto al cerrar. Se guarda el informe que más marcó.
      const aj = rev.continuidad.ajusta || 0
      deriva = { ajusta: Math.max(aj, deriva.ajusta), bloqueantes: rev.continuidad.bloqueantes || 0, ruta: aj >= deriva.ajusta || !deriva.ruta ? bor(id, vRev, 'continuidad') : deriva.ruta }
    }
    const p = {
      continuidad: rev.continuidad ? rev.continuidad.bloqueantes : 0,
      hechos: rev.hechos ? rev.hechos.bloqueantes : 0,
      marcas: rev.editorial ? rev.editorial.marcas_ia : 0,
      corregir: mec.corregir,
      siembras: perdidas.length,
    }
    const lista = []
    if (p.continuidad) lista.push(`los ${p.continuidad} BLOQUEANTES de \`${bor(id, vRev, 'continuidad')}\``)
    if (p.hechos) lista.push(`los ${p.hechos} BLOQUEANTES de \`${bor(id, vRev, 'hechos')}\``)
    if (p.marcas) lista.push(`las ${p.marcas} marcas de IA de \`${bor(id, vRev, 'notas-editorial')}\` (sección «Marcas de IA»)`)
    if (p.corregir) lista.push(`los ${p.corregir} ítems CORREGIR de \`${mec.ruta}\``)
    if (p.siembras) lista.push(`siembras perdidas: restaurá sin cambiar una palabra ${perdidas.map(x => `«${x.ancla}» (${x.promesa})`).join('; ')}`)
    if (!lista.length) return { v: vM, rondas: ronda, pendientes: [], deriva }
    if (ronda === 2) {
      const lineas = []
      if (p.continuidad) lineas.push(`BLOQUEANTE continuidad (${p.continuidad}, ver ${bor(id, vRev, 'continuidad')}) · cerrado-con-pendientes`)
      if (p.hechos) lineas.push(`BLOQUEANTE hechos (${p.hechos}, ver ${bor(id, vRev, 'hechos')}) · cerrado-con-pendientes`)
      if (p.corregir) lineas.push(`CORREGIR sin resolver (${p.corregir}, ver ${mec.ruta}) · cerrado-con-pendientes`)
      if (p.siembras) lineas.push(`siembra perdida: ${perdidas.map(x => x.promesa).join(', ')} · cerrado-con-pendientes`)
      await enGit(async () => {
        for (const l of lineas) await C(`pendiente ${id} ${q(l)}`, { idempotente: false })
      })
      CON_PENDIENTES.add(id)
      aviso(`${id}: cerrado-con-pendientes después de dos vueltas de corrección (${lineas.length} en informes/pendientes.md)`)
      return { v: vM, rondas: ronda, pendientes: lineas, deriva }
    }
    ronda++
    const vZ = await nuevaVersion(id, vM)
    await rol('escritor', `Modo 3 (corrección, sin juez) sobre \`${bor(id, vZ)}\` (copia de v${vM}). Corregí con Edit solo esto, con el cambio más chico que lo resuelva: ${lista.join('; ')}. Escribí \`${bor(id, vZ, 'cambios')}\`.`, { label: `corrección ${id} v${vZ}` })
    quien = { continuidad: p.continuidad > 0 || p.siembras > 0, hechos: p.hechos > 0, editorial: false }
    if (!quien.continuidad && !quien.hechos && !p.corregir && !p.marcas && !p.siembras) quien.continuidad = true
    vRev = vZ
    alertas = null
  }
}

// Una corrección puntual sobre el canónico (pendientes, deriva, riesgos, siembras): versión nueva,
// escritor modo 3, correcciones, cerrar y pasos de cierre.
async function corregirCanonico(id, instrucciones, o = {}) {
  const info = await cap(id)
  if (!info.cerrado) throw new Error(`${id}: no está cerrado; no hay canónico que corregir`)
  await contexto(id)
  const vZ = await nuevaVersion(id, info.mejor)
  await rol('escritor', `Modo 3 (corrección, sin juez) sobre \`${bor(id, vZ)}\` (copia del canónico, v${info.mejor}). Corregí con Edit solo esto: ${instrucciones} Escribí \`${bor(id, vZ, 'cambios')}\`.`, { label: `corrección ${id} v${vZ}` })
  const res = await correcciones(id, vZ, { hechos: o.hechos !== false, siembras: true, fresco: true })
  await cerrar(id, res.v)
  if (!o.sinCierre) await enSerie(() => pasosCierre(id, { forzar: true, deriva: res.deriva, sinDeriva: true }))
  return res
}

// ---------------------------------------------------------------------------
// Cierre de un capítulo: memoria (continuidad), deriva (arquitecto), lecciones (editor-estilo).
// Se llama dentro de enSerie: ledger, quien-sabe-que, lecciones y decisiones tienen un solo escritor.

async function pasosCierre(id, o = {}) {
  let info = await cap(id)
  if (!info.cerrado) throw new Error(`${id}: pasos de cierre sin capitulos/${id}.md`)
  const memoria = ['resumen', 'sabe', 'ledger', 'estado-hilos']
  const faltan = o.forzar ? memoria : memoria.filter(p => info.cierre_falta.includes(p))
  const marcas = []
  if (faltan.length) {
    const tarea = `Modo cierre sobre \`capitulos/${id}.md\`.${o.forzar ? ' El capítulo ya tenía cierre y fue revisado: rehacé el resumen, las filas, el ledger con anclas y la foto de ESTE ID; no reescribas las fotos de capítulos posteriores.' : ` Falta: ${faltan.join(', ')}.`} Foto: \`escaleta/estado-hilos/${id}.md\` (copiala a \`escaleta/estado-hilos.md\` solo si ${id} es el último capítulo cerrado en orden de lectura).`
    await rol('continuidad', tarea, { label: `cierre ${id}`, salidas: [`resumenes/${id}.md`, `escaleta/estado-hilos/${id}.md`] })
    marcas.push(`${id}-sabe`, `${id}-ledger`)
  }
  // Deriva: si la última revisión de continuidad marcó AJUSTA o dejó ROMPE abiertos, decide el arquitecto.
  const d = o.sinDeriva ? {} : (o.deriva || (await C(`ultimos ${id}`)).deriva || {})
  const vd = /-v(\d+)-continuidad\.md$/.exec(d.ruta || '')
  const marcaDeriva = `${id}-deriva-v${vd ? vd[1] : 0}`
  if (!o.sinDeriva && !hecho(marcaDeriva)) {
    if ((d.ajusta || 0) > 0 || (d.bloqueantes || 0) > 0) {
      const r = await rol('arquitecto', `Deriva en ${id}: continuidad marcó AJUSTA o ROMPE en ${d.ruta ? '`' + d.ruta + '`' : `el último \`borradores/${CARPETA[id]}/${id}-v*-continuidad.md\``}. Para cada punto decidí si se corrige el capítulo o se ajustan el plan y las fichas futuras (hacelo vos en las fichas), y registralo en \`decisiones.md\`. En "corregir" devolvé true solo si \`capitulos/${id}.md\` tiene que cambiar, y en "instrucciones" qué exactamente.`, { label: `deriva ${id}`, schema: S_DERIVA })
      if (r.corregir) {
        await corregirCanonico(id, r.instrucciones, { sinCierre: true })
        await rol('continuidad', `Modo cierre sobre \`capitulos/${id}.md\`, corregido por una deriva: rehacé lo de este ID (resumen, filas, ledger con anclas, foto).`, { label: `cierre ${id} (deriva)`, salidas: [`resumenes/${id}.md`, `escaleta/estado-hilos/${id}.md`] })
      }
    }
    marcas.push(marcaDeriva)
  }
  info = await cap(id)
  if (o.forzar || info.cierre_falta.includes('lecciones')) {
    await rol('editor-estilo', `Modo lecciones para ${id}. Notas: los informes \`borradores/${CARPETA[id]}/${id}-v*-{mecanico,continuidad,hechos,notas-editorial,notas-thriller,notas-literario}.md\` que existan (los de la última versión pesan más) y las lecciones de oficio de \`informes/estructura-*.md\`. No edites el capítulo.`, { label: `lecciones ${id}` })
    marcas.push(`${id}-lecciones`)
  }
  const fin = await cap(id)
  const sigue = fin.cierre_falta.filter(p => p !== 'sabe' && p !== 'ledger' && p !== 'lecciones')
  if (sigue.length) throw await falla(`${id}: después del cierre sigue faltando ${sigue.join(', ')}`)
  return marcas
}

// ---------------------------------------------------------------------------
// Dossier y auditoría de fuentes (llamadas independientes).

async function asegurarDossier(id) {
  const info = await cap(id)
  if (info.dossier && info.auditoria) return true
  if (!info.dossier) await rol('investigador', `Modo dossier para ${id}: \`dossiers/${id}.md\`, desde la ficha \`escaleta/${info.carpeta}/${id}.md\`.`, { label: `dossier ${id}`, salidas: [`dossiers/${id}.md`] })
  if (!info.auditoria) await rol('investigador', `Modo auditoría de fuentes (llamada independiente: no escribiste ese archivo) sobre \`dossiers/${id}.md\`. Informe: \`informes/auditoria-fuentes-${id}.md\`.`, { label: `auditoría ${id}`, salidas: [`informes/auditoria-fuentes-${id}.md`] })
  await commit(`Dossier ${id} y auditoría de fuentes`, [`dossiers/${id}.md`, `informes/auditoria-fuentes-${id}.md`])
  return true
}

// ---------------------------------------------------------------------------
// Mecanismo del borrador para un capítulo (Fase 3; también piloto, alfa «nuevo»).

const dossiersEnCurso = {}
function adelantarDossier(id) {
  if (!dossiersEnCurso[id]) dossiersEnCurso[id] = asegurarDossier(id).then(() => null, e => ({ error: e }))
  return dossiersEnCurso[id]
}

async function capituloBorrador(id, o = {}) {
  let info = await cap(id)
  let deriva = null
  if (!info.cerrado) {
    const d = await adelantarDossier(id)
    if (d && d.error) throw d.error
    if (!info.versiones.length) {
      await contexto(id)
      const brief = (extra = '') => `Modo 1: capítulo ${id}. Ficha \`escaleta/${info.carpeta}/${id}.md\`, dossier \`dossiers/${id}.md\`. ${CTX(id)} Escribí \`borradores/${info.carpeta}/${id}-plan.md\` y \`${bor(id, 1)}\`.${o.voz || ''}${extra}`
      await rol('escritor', brief(), { label: `escritor ${id} v1` })
      info = await cap(id)
      if (!info.versiones.length && info.problemas) {
        await rol('arquitecto', `El escritor reportó que la ficha de ${id} no cierra: \`borradores/${info.carpeta}/${id}-problemas.md\`. Corregí la ficha \`escaleta/${info.carpeta}/${id}.md\`, registrá la decisión en \`decisiones.md\` y mové ese archivo de problemas a \`.thrash/\` con \`mv\`.`, { label: `ficha ${id}` })
        await rol('escritor', brief(' La ficha se corrigió después de tu reporte de problemas.'), { label: `escritor ${id} v1 (ficha corregida)` })
        info = await cap(id)
      }
      if (!info.versiones.length) throw await falla(`${id}: el escritor no produjo v1`)
    }
    let v = info.mejor
    if (info.versiones.length > 1 && v === Math.max(...info.versiones)) {
      // Relanzamiento en frío a mitad de una vuelta: si la mejor es la copia del mecánico y la anterior ya
      // tiene informes de revisión, la vuelta sigue sobre la anterior y reusa lo hecho.
      const r = [bor(id, v, 'mecanico'), bor(id, v - 1, 'continuidad'), bor(id, v - 1, 'hechos'), bor(id, v - 1, 'notas-editorial')]
      const st = await C(`informes ${r.map(q).join(' ')}`)
      if (st[r[0]].existe && r.slice(1).some(x => st[x].existe)) v = v - 1
    }
    if (info.versiones.length === 1 && info.objetivo && info.palabras < 0.8 * info.objetivo) {
      const vE = await nuevaVersion(id, v)
      await rol('escritor', `Modo 1, extensión: \`${bor(id, vE)}\` (copia de v${v}) tiene ${info.palabras} palabras y la ficha pide ${info.objetivo}. Completá con Edit sobre esa copia, dramatizando las escenas que quedaron cortas o resumidas según \`borradores/${info.carpeta}/${id}-plan.md\`; no infles.`, { label: `extensión ${id} v${vE}` })
      v = vE
    }
    const alertas = await contexto(id)
    const res = await correcciones(id, v, { editorial: true, alertas })
    deriva = res.deriva
    await cerrar(id, res.v)
    RESUMEN.push(`${id}: cerrado con v${res.v}${res.pendientes.length ? ' (cerrado-con-pendientes)' : ''}`)
  }
  await enSerie(async () => {
    const marcas = await pasosCierre(id, { deriva })
    await commit(`Borrador ${id}${CON_PENDIENTES.has(id) ? ' (cerrado con pendientes)' : ''}`, rutasCap(id), { marcas, bitacora: [`${id}: pasos de cierre hechos (${FASE})`] })
  })
  return true
}
const cierreCompleto = x => x.cerrado && x.cierre_falta.length === 0

// ---------------------------------------------------------------------------
// Beta: triaje y bucle (también piloto, paso 8).

async function triaje(id) {
  const info = await cap(id)
  if (!info.cerrado) throw new Error(`${id}: la beta necesita el capítulo cerrado`)
  await contexto(id)
  return panel(id, info.mejor)
}

async function capituloBeta(id, completo, t, marca) {
  let mejor = t.v
  let notas = t.notas
  let regresiones = null
  let minimos = t.mins
  let cambio = false
  let deriva = null
  const info0 = await cap(id)
  const pend = info0.pendientes ? (await C('pendientes')).por_id[id] || [] : []
  const vueltas = completo ? 3 : 1
  for (let vuelta = 1; vuelta <= vueltas; vuelta++) {
    await contexto(id)
    let vN = await nuevaVersion(id, mejor)
    const instr = completo
      ? `Atendé las notas del panel: ${notas.map(n => '`' + n + '`').join(', ')}${regresiones ? `, y las regresiones del juez anterior en \`${regresiones}/ronda-1/veredicto.md\` y \`${regresiones}/ronda-2/veredicto.md\`` : ''}.${pend.length ? ` También estos pendientes de \`informes/pendientes.md\`: ${pend.join(' / ')}.` : ''}`
      : `Revisión corta: solo los tres peores pasajes de cada lector (${notas.map(n => '`' + n + '`').join(', ')}) y todas las marcas de IA de \`${t.editorial}\`. Nada más.`
    const escribir = extra => rol('escritor', `Modo 2 (revisión dirigida, va al juez) sobre \`${bor(id, vN)}\` (copia de v${mejor}). ${instr}${extra} ${CTX(id)} Escribí \`${bor(id, vN, 'cambios')}\`.`, { label: `escritor ${id} v${vN}` })
    await escribir('')
    let c = await C(`cambio ${id} ${mejor} ${vN}`)
    if (c.cambiado > 0.35 && !c.justificada) {
      aviso(`${id} v${vN}: cambió el ${Math.round(c.cambiado * 100)} % sin REESCRITURA JUSTIFICADA; se descarta y se repite como edición mínima`)
      await C(`descartar ${id} ${vN}`, { idempotente: false })
      vN = await nuevaVersion(id, mejor)
      await escribir(' Edición mínima: la versión anterior cambió más del 35 % sin justificar; tocá solo los pasajes señalados.')
      c = await C(`cambio ${id} ${mejor} ${vN}`)
      if (c.cambiado > 0.35 && !c.justificada) aviso(`${id} v${vN}: la edición mínima también cambió el ${Math.round(c.cambiado * 100)} %; decide el juez`)
    }
    if (info0.objetivo && c.palabras_despues < 0.8 * info0.objetivo) aviso(`${id} v${vN}: ${c.palabras_despues} palabras, menos del 80 % del objetivo (${info0.objetivo})`)
    const ver = await juzgar(id, mejor, vN, true)
    regresiones = ver.dir
    if (ver.ganador === mejor) {
      log(`${id}: meseta en la vuelta ${vuelta} (gana v${mejor})`)
      break
    }
    const res = await correcciones(id, ver.ganador, { editorial: false, costuras: ver.margen === 'ensamblada', siembras: true, fresco: true })
    deriva = res.deriva
    await cerrar(id, res.v)
    cambio = true
    mejor = res.v
    if (completo && vuelta < vueltas) {
      await contexto(id)
      const p = await panel(id, mejor)
      notas = p.notas
      minimos = p.mins
    }
  }
  if (cambio && pend.length && !CON_PENDIENTES.has(id)) await enGit(() => C(`resolver ${id}`, { idempotente: false }))
  await enSerie(async () => {
    const marcas = cambio ? await pasosCierre(id, { forzar: true, deriva, sinDeriva: !deriva }) : []
    await commit(`Beta ${id} (v${mejor}, mín ${minTxt(minimos)})`, rutasCap(id), { marcas: marcas.concat([marca]) })
  })
  RESUMEN.push(`${id}: ${completo ? 'bucle completo' : 'vuelta corta'}, queda v${mejor} (mín t/l/e ${minTxt(minimos)})`)
  return true
}

// ---------------------------------------------------------------------------
// Relevos (lectura de libro completo por Partes) con verificación de LEIDOS.

async function relevo(nombre, tarea, notas, sintesis, o = {}) {
  let faltan = await C(`relevo ${q(notas)} ${PARTES.join(' ')}`)
  for (const p of PARTES) {
    if (!faltan[p].length) continue
    let pedido = ''
    for (let k = 0; k < 2 && faltan[p].length; k++) {
      await rol(nombre, `Lectura en relevo, tramo ${p} (${faltan[p].length} capítulos por leer completos${p === 'parte-1' ? ', con el prólogo' : ''}${p === 'parte-5' ? ', con el epílogo' : ''}). Tarea: ${tarea} Leé primero las notas de los relevos anteriores en \`${notas}\` y después agregá tu sección al final de ese archivo (sin tocar las anteriores), terminada en \`LEIDOS: <archivos que leíste completos>\`.${pedido}`, { label: `${nombre} relevo ${p}` })
      faltan = { ...faltan, ...(await C(`relevo ${q(notas)} ${p}`)) }
      if (faltan[p].length) pedido = ` Tu sección anterior no cubrió ${faltan[p].join(', ')}: leelos completos y agregá una sección nueva con su línea LEIDOS.`
    }
    if (faltan[p].length) throw await falla(`relevo ${notas}, ${p}: siguen sin leer ${faltan[p].join(', ')}`)
  }
  let r = null
  if (sintesis) {
    const st = await C(`informes ${sintesis.salidas.map(q).join(' ')}`)
    if (sintesis.salidas.some(s => !st[s].existe) || sintesis.schema) {
      r = await rol(nombre, `Síntesis del relevo: leé solo \`${notas}\`, \`resumenes/\`, \`ledger.md\` y \`escaleta/plan-general.md\`. ${sintesis.tarea}`, { label: `${nombre} síntesis`, salidas: sintesis.salidas, schema: sintesis.schema })
    }
  }
  await commit(`Relevo: ${notas}`, [notas].concat(sintesis ? sintesis.salidas : []).concat(o.rutas || []))
  return r || true
}

// ---------------------------------------------------------------------------
// Siembras perdidas en el libro: el escritor las restaura (corrección); en epígrafes, el epigrafista.

async function restaurarSiembras(perdidas) {
  if (!perdidas || !perdidas.length) return
  const porCap = {}
  const epis = []
  for (const p of perdidas) {
    for (const en of p.en || []) {
      const m = /^(cap-\d+[a-z]?)$/.exec(en)
      if (m) (porCap[m[1]] = porCap[m[1]] || []).push(p)
      else epis.push({ ...p, en })
    }
  }
  for (const [id, ps] of Object.entries(porCap)) {
    await capitulos([id])
    await corregirCanonico(id, `siembras perdidas; restaurá cada frase ancla exacta en el lugar donde estaba o en uno equivalente de la misma escena: ${ps.map(x => `«${x.ancla}» (${x.promesa})`).join('; ')}.`, { hechos: false })
    await commit(`Siembras restauradas en ${id}`, rutasCap(id))
  }
  if (epis.length) {
    await rol('epigrafista', `Siembras perdidas en los epígrafes: restaurá cada frase ancla exacta en su epígrafe: ${epis.map(x => `«${x.ancla}» (${x.promesa}, ${x.en})`).join('; ')}.`, { label: 'epígrafes: siembras' })
    await commit('Siembras restauradas en epígrafes', ['epigrafes'])
  }
  aviso(`siembras perdidas restauradas: ${perdidas.map(p => p.promesa).join(', ')}`)
}

// ---------------------------------------------------------------------------
// Inicio y fin de cada corrida

const CONSULTA = String.raw`import contextlib, io, json, os, re, shutil, sys
sys.path.insert(0, 'herramientas')
import libro as L

HECHO = os.path.join('.trabajo', 'hecho')
RX = r'cap-\d+[a-z]?'


def silencio(fn, *a, **k):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a, **k)


def firma():
    h = 5381
    for ch in open(__file__, encoding='utf-8').read():
        h = (h * 33 + ord(ch)) % 4294967296
    return h


def lista(nombre):
    if not nombre or nombre == '-':
        return None
    return bool(silencio(L.cmd_fase_lista, nombre)['lista'])


def notas_fran():
    n = 0
    for f in sorted((L.RAIZ / 'informes').glob('*.md')):
        t = L.leer(f)
        if f.name == 'notas-de-fran.md':
            bloques = [t]
        else:
            bloques = re.split(r'^##\s+Notas de Fran\s*$', t, flags=re.M)[1:]
            bloques = [re.split(r'^#{1,2}\s', b, flags=re.M)[0] for b in bloques]
        for b in bloques:
            for l in b.splitlines():
                s = l.strip()
                if s and not s.startswith('#') and not re.search('APLICAD', s, re.I):
                    n += 1
    return n


def marcas_ia(t):
    lineas = t.splitlines()
    for k, l in enumerate(lineas):
        if re.search(r'marcas de ia', l, re.I) and re.match(r'^\s*(#|\d+[.)]|\*\*|[-*]\s*\*\*)', l):
            n = 0
            for l2 in lineas[k + 1:]:
                s = l2.strip()
                if re.match(r'^#', s) or re.search(r'peores pasajes|^\W*muletillas|publicar|para las lecciones|^\W*ANCLAS', s, re.I):
                    break
                if re.match(r'^\|[\s:|-]+\|?$', s):
                    continue
                if re.match(r'^([-*+]|\d+[.)]|\|)\s*\S', s) and not re.search(r'^\W*(ninguna|ninguno)\W*$', s, re.I):
                    n += 1
            tabla = [l2 for l2 in lineas[k + 1:k + 3] if l2.strip().startswith('|')]
            return max(0, n - (1 if tabla else 0))
    return None


def campos(t):
    d = {}
    for k in ('BLOQUEANTES', 'CORREGIR', 'GRAVES', 'AJUSTA'):
        m = re.findall(r'^\W*' + k + r'\W*:\s*(\d+)', t, re.M)
        if m:
            d[k.lower()] = int(m[-1])
    m = re.findall(r'^\W*ANCLAS\W*:\s*5\s*=\s*(\d+)', t, re.M | re.I)
    if m:
        d['ancla5'] = int(m[-1])
    m = re.findall(r'^\W*PUNTAJES\W*:(.*)$', t, re.M)
    if m:
        p = dict((a, int(b)) for a, b in re.findall(r'(\w+)\s*=\s*(\d+)', m[-1]))
        if p:
            d['puntajes'] = p
    m = re.findall(r'^\W*VEREDICTO\W*:\s*(\w+)', t, re.M)
    if m:
        d['veredicto'] = m[-1].upper()
    m = re.findall(r'^\W*ELEGIDA\W*:\s*(?:alternativa\s*)?(\d+)', t, re.M | re.I)
    if m:
        d['elegida'] = int(m[-1])
    m = re.findall(r'^\W*GANADOR\W*:\s*v(\d+)', t, re.M)
    if m:
        d['ganador'] = int(m[-1])
    m = re.findall(r'^\W*MARGEN\W*:\s*(\S+)', t, re.M)
    if m:
        d['margen'] = m[-1]
    m = re.findall(r'^\W*LE[I\u00cd]DOS\W*:', t, re.M | re.I)
    d['leidos'] = len(m)
    n = marcas_ia(t)
    if n is not None:
        d['marcas_ia'] = n
    return d


def c_informes(specs):
    res = {}
    for s in specs:
        ruta, _, texto = s.partition('::')
        if not (os.path.isfile(ruta) and os.path.getsize(ruta) > 0):
            res[ruta] = {'existe': False}
            continue
        d = campos(L.leer(ruta))
        d['existe'] = True
        if texto:
            try:
                c = silencio(L.cmd_citas, ruta, texto)
                d['citas'] = {'total': c['total'], 'proporcion': c['proporcion'], 'faltan': [x[:60] for x in c['faltan'][:3]]}
            except L.Fallo as e:
                d['citas'] = {'error': str(e)}
        res[ruta] = d
    return res


def info(i, orden):
    c = L.carpetas().get(i)
    r = {'carpeta': c}
    if not c:
        return r
    vs = L.versiones(i)
    mejor = L.mejor_version(i) if vs else None
    ficha = L.ruta_ficha(i).exists()
    aud = os.path.join('informes', 'auditoria-fuentes-%s.md' % i)
    r.update({
        'cerrado': L.no_vacio(L.ruta_canon(i)), 'versiones': vs, 'mejor': mejor,
        'palabras': L.contar_palabras(L.leer(L.ruta_version(i, mejor))) if mejor else 0,
        'objetivo': L.objetivo(i), 'ficha': ficha, 'faltan': L.ficha_faltan(i) if ficha else [],
        'dossier': L.no_vacio(L.RAIZ / 'dossiers' / (i + '.md')),
        'auditoria': os.path.isfile(aud) and os.path.getsize(aud) > 0,
        'problemas': (L.RAIZ / 'borradores' / c / (i + '-problemas.md')).exists(),
        'cierre_falta': [p for p in L.PASOS_CIERRE if not L.paso_hecho(i, p)],
        'pendientes': bool(L.pendientes_de(i)),
    })
    return r


def perdidas(i, texto):
    try:
        filas, col_p, col_s, col_pago, col_e, col_a = L.filas_ledger()
    except L.Fallo:
        return []
    canon = L.ruta_canon(i)
    if not (col_s and col_a and canon.exists()):
        return []
    antes, ahora, res = L.normalizar(L.leer(canon)), L.normalizar(texto), []
    for fl in filas:
        if not any(f == i for _, f in L.fuentes_de_siembra(fl.get(col_s, ''))):
            continue
        for a in L.anclas_de(fl.get(col_a, '')):
            if L.esta_en(a, antes) and not L.esta_en(a, ahora):
                res.append({'promesa': L.id_promesa(fl, col_p), 'ancla': a[:120]})
    return res


def pendientes():
    f = L.RAIZ / 'informes' / 'pendientes.md'
    por_id, sin_id = {}, []
    if f.exists():
        for l in L.leer(f).splitlines():
            s = l.strip()
            if not s.startswith(('-', '*', '|')) or re.search(r'RESUELT|~~', s, re.I) or re.match(r'^\|[\s:|-]+\|?$', s):
                continue
            m = re.search(RX, s)
            if m:
                por_id.setdefault(m.group(0), []).append(s[:300])
            else:
                sin_id.append(s[:300])
    return {'por_id': por_id, 'sin_id': sin_id}


def main(a):
    cmd, r = a[0], a[1:]
    if cmd == 'inicio':
        os.makedirs(HECHO, exist_ok=True)
        return {'firma': firma(), 'previa': lista(r[0]), 'propia': lista(r[1]), 'notas_fran': notas_fran(),
                'hechos': sorted(os.listdir(HECHO))}
    if cmd == 'marcar':
        os.makedirs(HECHO, exist_ok=True)
        for n in r:
            open(os.path.join(HECHO, n), 'w').write('hecho\n')
        return {'ok': True}
    if cmd == 'informes':
        return c_informes(r)
    if cmd == 'capitulos':
        orden = L.orden()
        return dict((i, info(i, orden)) for i in r)
    if cmd == 'parte':
        orden = L.orden()
        ids = silencio(L.cmd_ids, r[0])['ids']
        return {'ids': ids, 'info': dict((i, info(i, orden)) for i in ids)}
    if cmd == 'alertas':
        try:
            m = silencio(L.cmd_metricas, r[0])
        except L.Fallo:
            return {'alertas': []}
        return {'alertas': m.get('alertas', []), 'palabras': m.get('palabras'), 'objetivo': m.get('objetivo')}
    if cmd == 'cambio':
        i, va, vb = r[0], int(r[1].lstrip('v')), int(r[2].lstrip('v'))
        a_, b_ = L.leer_version(i, va), L.leer_version(i, vb)
        cam = L.ruta_version(i, vb).with_name('%s-v%d-cambios.md' % (i, vb))
        res = {'cambiado': round(L.proporcion_cambiada(a_, b_), 3), 'palabras_antes': L.contar_palabras(a_),
               'palabras_despues': L.contar_palabras(b_),
               'justificada': cam.exists() and bool(re.search(r'REESCRITURA JUSTIFICADA\s*:', L.leer(cam)))}
        if '--siembras' in r:
            res['perdidas'] = perdidas(i, b_)
        return res
    if cmd == 'siembras-version':
        return {'perdidas': perdidas(r[0], L.leer_version(r[0], int(r[1].lstrip('v'))))}
    if cmd == 'plan':
        f = L.RAIZ / r[0]
        if not f.exists():
            raise L.Fallo('No existe %s.' % r[0])
        items, vistos = [], set()
        for l in L.leer(f).splitlines():
            m = re.match(r'^\W*(\d+)[.)]\W*(' + RX + r')\b[^\n]*?\b(prosa|trama|nuevo|corte)\b', l, re.I)
            if not m:
                continue
            n = int(m.group(1))
            if n in vistos:
                raise L.Fallo('El cambio %d aparece dos veces en %s.' % (n, r[0]))
            vistos.add(n)
            p = re.search(r'\b(ALTA|MEDIA|BAJA)\b', l)
            items.append({'n': n, 'id': m.group(2), 'tipo': m.group(3).lower(), 'prioridad': p.group(1) if p else None})
        return {'items': sorted(items, key=lambda x: x['n'])}
    if cmd == 'pendientes':
        return pendientes()
    if cmd == 'pendiente':
        f = L.RAIZ / 'informes' / 'pendientes.md'
        if not f.exists():
            L.escribir(f, '# Pendientes\n\nUna l\u00ednea por bloqueante abierto al cerrar un cap\u00edtulo (cerrado-con-pendientes). '
                          'Se marca RESUELTO al resolverse.\n\n')
        with f.open('a', encoding='utf-8') as h:
            h.write('- %s: %s\n' % (r[0], re.sub(r'\s+', ' ', ' '.join(r[1:])).strip()))
        return {'ok': True}
    if cmd == 'resolver':
        f = L.RAIZ / 'informes' / 'pendientes.md'
        if not f.exists():
            return {'resueltas': 0}
        n, out = 0, []
        for l in L.leer(f).splitlines():
            if re.search(r'\b' + re.escape(r[0]) + r'\b', l) and l.strip().startswith(('-', '*')) and not re.search(r'RESUELT|~~', l, re.I):
                l, n = l + ' \u00b7 RESUELTO', n + 1
            out.append(l)
        L.escribir(f, '\n'.join(out) + '\n')
        return {'resueltas': n}
    if cmd == 'ultimos':
        i = r[0]
        d = L.RAIZ / 'borradores' / L.carpeta(i)
        res = {'mejor': L.mejor_version(i), 'carpeta': L.carpeta(i)}
        for k in ('mecanico', 'notas-editorial', 'notas-thriller', 'notas-literario', 'continuidad', 'hechos', 'estilo'):
            vs = []
            for f in d.glob('%s-v*-%s.md' % (i, k)):
                m = re.fullmatch(re.escape(i) + r'-v(\d+)-' + k + r'\.md', f.name)
                if m:
                    vs.append(int(m.group(1)))
            res[k] = L.rel(d / ('%s-v%d-%s.md' % (i, max(vs), k))) if vs else None
        if res['continuidad']:
            res['deriva'] = campos(L.leer(L.RAIZ / res['continuidad']))
            res['deriva']['ruta'] = res['continuidad']
        return res
    if cmd == 'menciones':
        orden, vistos = L.orden(), set()
        for p in r:
            if os.path.isfile(p):
                vistos.update(re.findall(RX, L.leer(p)))
        return {'ids': [i for i in orden if i in vistos]}
    if cmd == 'relevo':
        res = {}
        for parte in r[1:]:
            ids = silencio(L.cmd_ids, parte)['ids']
            res[parte] = silencio(L.cmd_verificar_relevo, r[0], parte)['faltan'] if os.path.isfile(r[0]) else ids
        return res
    if cmd == 'descartar':
        i, v = r[0], int(r[1].lstrip('v'))
        d = L.RAIZ / 'borradores' / L.carpeta(i)
        destino = L.RAIZ / '.thrash' / 'borradores' / L.carpeta(i)
        destino.mkdir(parents=True, exist_ok=True)
        movidos = []
        for f in [d / ('%s-v%d.md' % (i, v))] + sorted(d.glob('%s-v%d-*.md' % (i, v))):
            if f.exists():
                t, k = destino / f.name, 1
                while t.exists():
                    t, k = destino / ('%s.%d' % (f.name, k)), k + 1
                shutil.move(str(f), str(t))
                movidos.append(L.rel(t))
        return {'movidos': movidos}
    raise L.Fallo('Subcomando desconocido: %s' % cmd)


if __name__ == '__main__':
    try:
        res = main(sys.argv[1:])
    except Exception as e:
        print('JSON: ' + json.dumps({'error': '%s: %s' % (type(e).__name__, e)}, ensure_ascii=False))
        sys.exit(1)
    print('JSON: ' + json.dumps(res, ensure_ascii=False, separators=(',', ':')))
`.trim() + '\n'
function firmaDe(t) {
  let h = 5381
  for (const ch of t) h = (h * 33 + ch.codePointAt(0)) % 4294967296
  return h
}

// Un error de uso (fase anterior sin terminar, tanda sin plan) no toca ningún archivo del repo.
function precondicion(msg) {
  const e = new Error(`${msg}. No se tocó nada.`)
  e.anotado = true
  return e
}

async function iniciar(previa, propia) {
  const cmd = `mkdir -p .trabajo/hecho && cat > .trabajo/consulta.py <<'FIN_CONSULTA_ANOMALIA'\n${CONSULTA}FIN_CONSULTA_ANOMALIA\npython3 .trabajo/consulta.py inicio ${q(previa || '-')} ${q(propia)}`
  const r = await sh(cmd, { etiqueta: 'inicio: ayudante y fase anterior', modelo: null })
  if (r.firma !== firmaDe(CONSULTA)) throw new Error('`.trabajo/consulta.py` no quedó igual al del script; relanzar')
  if (previa && !r.previa) throw precondicion(`La fase anterior (${previa}) no terminó: falta su marcador informes/fase-…-${previa}.md`)
  HECHOS = new Set(r.hechos || [])
  return r
}

async function anunciar(estimado) {
  log(`Estimación de esta corrida: ~${estimado} agentes (tope blando ${TOPE_BLANDO}, duro ${TOPE_DURO})`)
  await sh(`python3 herramientas/libro.py bitacora ${q(limpio(`inicio ${etiquetaCorrida()} · estimación ~${estimado} agentes`))} && python3 herramientas/libro.py estado`, { etiqueta: 'bitácora: inicio' })
}

async function notasDeFran(n) {
  if (!n) return
  await rol('editor-estilo', `Modo notas de Fran: hay ${n} líneas de notas sin APLICADA en \`informes/notas-de-fran.md\` o bajo \`## Notas de Fran\` en \`informes/*.md\`. Aplicalas según tu archivo de agente (las de trama, a \`informes/pendientes.md\`).`, { label: 'notas de Fran' })
  await commit(`${FASE}: notas de Fran aplicadas`, ['biblia/estilo.md', 'biblia/lecciones.md', 'biblia/hoja-de-estilo.md', 'decisiones.md', 'informes'])
  RESUMEN.push(`notas de Fran aplicadas (${n} líneas)`)
}

// Pendientes (alfa, postbeta, gamma): cada línea se resuelve con una corrección o queda para el plan.
async function resolverPendientes(prefijo) {
  const pend = await C('pendientes')
  for (const [id, lineas] of Object.entries(pend.por_id)) {
    const marca = `${prefijo}-pendiente-${id}-${firmaDe(lineas.join('|'))}`
    if (hecho(marca)) continue
    if (!cabe(COSTO.pendiente)) { parcial = true; return pend }
    const info = (await capitulos([id]))[id]
    if (!info.cerrado) continue
    const res = await corregirCanonico(id, `estos pendientes de \`informes/pendientes.md\`: ${lineas.join(' / ')}.`)
    if (!res.pendientes.length) await enGit(() => C(`resolver ${id}`, { idempotente: false }))
    else aviso(`${id}: los pendientes no se resolvieron con una corrección; pasan al plan`)
    await commit(`${FASE}: pendientes de ${id}`, rutasCap(id), { marcas: [marca] })
    RESUMEN.push(`pendientes de ${id}: ${res.pendientes.length ? 'siguen (al plan)' : 'resueltos'}`)
  }
  return pend
}

function etiquetaCorrida() {
  return [A.fase, A.parte, A.desde !== undefined ? `desde ${A.desde}` : '', A.hasta !== undefined ? `hasta ${A.hasta}` : '',
    Array.isArray(A.ids) && A.ids.length ? `ids ${A.ids.join(',')}` : ''].filter(Boolean).join(' ')
}

async function cerrarFase(n, nombre, extra = {}) {
  const ruta = `informes/fase-${n}-${nombre}.md`
  const pend = [...CON_PENDIENTES]
  const bajos = Object.entries(PUNTAJES).filter(([, m]) => Object.values(m).some(x => x !== null && x < 7))
  const cuerpo = [
    `# Fase ${n}: ${nombre}`, '',
    `Informe y marcador de fin, escrito por \`.claude/workflows/anomalia.js\` al terminar la corrida \`${etiquetaCorrida()}\` (${usados} agentes).`, '',
    '## Qué se hizo', '', ...(RESUMEN.length ? RESUMEN.map(x => `- ${x}`) : ['- (todo estaba hecho de corridas anteriores)']), '',
    '## Decisiones', '', 'Las de esta fase están en `decisiones.md` (y en `decisiones/<parte>.md` en el diseño).', '',
    '## Pendientes', '', ...(pend.length ? pend.map(i => `- ${i}: cerrado-con-pendientes (ver \`informes/pendientes.md\`)`) : ['- Ninguno nuevo en esta corrida.']), '',
    '## Puntajes (mínimo focal thriller/literario/editorial)', '',
    ...(Object.keys(PUNTAJES).length ? Object.entries(PUNTAJES).map(([i, m]) => `- ${i}: ${minTxt(m)}`) : ['- Sin panel en esta corrida.']), '',
    '## Avisos de la corrida', '', ...(AVISOS.length ? AVISOS.map(a => `- ${limpio(a)}`) : ['- Ninguno.']), '',
    '## Qué revisaría Fran primero', '',
    ...(extra.primero || []).map(x => `- ${x}`),
    ...(pend.length ? [`- Los capítulos con pendientes: ${pend.join(', ')}.`] : []),
    ...(bajos.length ? [`- Los puntajes más bajos: ${bajos.map(([i]) => i).join(', ')}.`] : []),
    '- `informes/preguntas-para-fran.md` y las últimas líneas de `informes/bitacora.md`.', '',
  ].join('\n').replace(/FIN_INFORME_FASE/g, 'FIN')
  const pre = (extra.antes || []).concat(['python3 herramientas/libro.py preguntas >/dev/null'])
  const cmd = [
    pre.join(' && ') + " && cat > " + ruta + " <<'FIN_INFORME_FASE'",
    cuerpo,
    'FIN_INFORME_FASE',
    `python3 herramientas/libro.py fase-lista ${nombre}`,
  ].join('\n')
  const r = await enGit(() => sh(cmd, { etiqueta: `marcador ${ruta}` }))
  if (!r.lista) throw await falla(`el marcador ${ruta} no quedó legible para fase-lista`)
  await commit(`Fase ${n} (${nombre}) terminada`, null, { bitacora: [`fin ${etiquetaCorrida()} · ${usados} agentes`], tag: extra.tag })
}

async function corridaParcial() {
  aviso(`corrida parcial: se cortó en un punto seguro para no pasar el tope de agentes (${usados} usados). Relanzar con los mismos args.`)
  await commit(`${FASE}: corrida parcial (${etiquetaCorrida()})`, null, { bitacora: [`corrida parcial ${etiquetaCorrida()} · ${usados} agentes · relanzar con los mismos args`] })
  return { fase: A.fase, parte: A.parte || null, parcial: true, agentes: usados, avisos: AVISOS }
}

// ===========================================================================
// Fases
// ===========================================================================

async function faseInvestigacion() {
  const temas = Array.isArray(A.temas) && A.temas.length ? A.temas : TEMAS
  const ini = await iniciar(null, 'investigacion')
  if (ini.propia && !(Array.isArray(A.temas) && A.temas.length)) return { fase: 'investigacion', yaTerminada: true }
  await anunciar(6 * temas.length + 12)
  await notasDeFran(ini.notas_fran)
  const rutas = temas.flatMap(t => [`investigacion/${t}.md`, `informes/auditoria-fuentes-${t}.md`])
  const est = await C(`informes ${rutas.map(q).join(' ')}`)
  let nuevos = 0
  await cadaUno(temas, async t => {
    const ruta = `investigacion/${t}.md`
    const aud = `informes/auditoria-fuentes-${t}.md`
    if (est[ruta].existe && est[aud].existe) return true
    if (!est[ruta].existe) await rol('investigador', `Modo investigación de fondo, tema \`${t}\`: escribí \`${ruta}\` con el alcance y el formato de \`workflow.md\`, Fase 0.`, { label: `tema ${t}`, salidas: [ruta] })
    await rol('investigador', `Modo auditoría de fuentes (llamada independiente: no escribiste ese archivo) sobre \`${ruta}\`. Informe: \`${aud}\`. Lo que no se sostiene baja a LEYENDA o NO VERIFICADO en \`${ruta}\`.`, { label: `auditoría ${t}`, salidas: [aud] })
    await commit(`Investigación: ${t} y su auditoría de fuentes`, [ruta, aud])
    nuevos++
    RESUMEN.push(`tema ${t} y su auditoría de fuentes`)
    return true
  }, 'temas')
  const todas = TEMAS.map(t => `investigacion/${t}.md`).concat(['investigacion/puentes.md', 'investigacion/indice.md'])
  const st = await C(`informes ${todas.map(q).join(' ')}`)
  const faltanTemas = TEMAS.filter(t => !st[`investigacion/${t}.md`].existe)
  if (faltanTemas.length) {
    aviso(`faltan temas (${faltanTemas.join(', ')}): puentes, índice y marcador quedan para la corrida que los complete`)
    await commit('Investigación: temas parciales', ['investigacion', 'informes'])
    return { fase: 'investigacion', parcial: true, faltan: faltanTemas }
  }
  if (nuevos || !st['investigacion/puentes.md'].existe) {
    await rol('investigador', 'Puentes: escribí `investigacion/puentes.md` según `workflow.md` (Fase 0, paso 3), leyendo todos los temas de `investigacion/`: para cada hecho documentado, qué especulación se le puede colgar y qué uso narrativo tiene.', { label: 'puentes', salidas: ['investigacion/puentes.md'] })
  }
  if (nuevos || !st['investigacion/indice.md'].existe) {
    await rol('investigador', 'Índice: escribí `investigacion/indice.md` con el oro narrativo de todos los temas, agrupado por tema y con su fuente.', { label: 'índice', salidas: ['investigacion/indice.md'] })
  }
  RESUMEN.push('puentes e índice')
  await cerrarFase(0, 'investigacion', { primero: ['`investigacion/indice.md` (el oro narrativo)', 'las auditorías de fuentes con NO DICE ESO o NO ENCONTRADA'] })
  return { fase: 'investigacion', agentes: usados }
}

// --- Diseño ---------------------------------------------------------------------

async function paso(nombre, fn, rutas) {
  if (hecho(nombre)) return false
  await fn()
  await commit(`${FASE}: ${nombre}`, rutas || null, { marcas: [nombre] })
  RESUMEN.push(nombre)
  return true
}

async function elegir(decision, tarea, n) {
  const ruta = `escaleta/alternativas/${decision}.md`
  const ya = (await C(`informes ${q(ruta)}`))[ruta]
  if (ya.elegida) return ya.elegida
  const pide = orden => `Modo diseño: elegí entre las ${n} alternativas de \`${ruta}\` (${tarea}), leyéndolas ${orden}. NO escribas en el archivo: devolvé en "numero" el número de la alternativa tal como está numerada en el archivo y en "razon" una línea.`
  const [j1, j2] = await todos([
    () => rol('juez', pide('en el orden en que aparecen'), { schema: S_ELIGE, label: `juez ${decision} 1` }),
    () => rol('juez', pide('de la última a la primera'), { schema: S_ELIGE, label: `juez ${decision} 2` }),
  ], `jueces ${decision}`)
  if (j1.numero === j2.numero) {
    await enGit(() => sh(`printf '\\nELEGIDA: %s\\n' ${j1.numero} >> ${q(ruta)} && python3 .trabajo/consulta.py informes ${q(ruta)}`, { etiqueta: `elegida ${decision}`, idempotente: false }))
  } else {
    aviso(`${decision}: los jueces no coincidieron (${j1.numero} / ${j2.numero}); desempata un tercero`)
    await rol('juez', `Modo diseño, desempate: dos jueces eligieron distinto en \`${ruta}\` (${j1.numero}: ${j1.razon} / ${j2.numero}: ${j2.razon}). Leé las alternativas, decidí y escribí al final del archivo una línea \`ELEGIDA: N\` (solo el número).`, { label: `juez ${decision} 3` })
  }
  const fin = (await C(`informes ${q(ruta)}`))[ruta]
  if (!fin.elegida) throw await falla(`${ruta}: sin línea ELEGIDA`)
  return fin.elegida
}

async function criticaConRespuesta(nombre, criticos, respuesta) {
  // criticos: [{rol, tarea(ruta), ruta(ronda)}]; dos vueltas como máximo, la segunda solo si hay GRAVES.
  for (let ronda = 1; ronda <= 2; ronda++) {
    const marca = `${nombre}-ronda-${ronda}`
    if (hecho(marca)) continue
    const rutas = criticos.map(c => c.ruta(ronda))
    const st = await C(`informes ${rutas.map(q).join(' ')}`)
    await todos(criticos.map((c, k) => () => (st[rutas[k]].existe ? true : (c.serie ? enSerie : f => f())(() => rol(c.rol, c.tarea(rutas[k], ronda), { label: `${c.rol} ${nombre} ${ronda}`, salidas: [rutas[k]] })))), `crítica ${nombre}`)
    const lei = await C(`informes ${rutas.map(q).join(' ')}`)
    const g = rutas.reduce((s, r) => s + (lei[r].graves || 0) + (lei[r].veredicto === 'VUELVE' ? 1 : 0), 0)
    if (rutas.some(r => lei[r].graves === undefined && lei[r].veredicto === undefined)) aviso(`${nombre}: un informe de crítica no trae GRAVES ni VEREDICTO; se cuenta como grave`)
    const gravesTot = g + rutas.filter(r => lei[r].graves === undefined && lei[r].veredicto === undefined).length
    await enSerie(() => rol('arquitecto', `${respuesta} Críticas: ${rutas.map(r => '`' + r + '`').join(', ')}. Respondé a cada punto en \`informes/respuesta-${nombre}${ronda > 1 ? '-' + ronda : ''}.md\` y corregí los archivos.`, { label: `respuesta ${nombre} ${ronda}`, salidas: [`informes/respuesta-${nombre}${ronda > 1 ? '-' + ronda : ''}.md`] }))
    await commit(`Diseño: crítica ${nombre}, vuelta ${ronda}`, null, { marcas: [marca] })
    RESUMEN.push(`crítica ${nombre}, vuelta ${ronda}: ${gravesTot} graves`)
    if (gravesTot === 0) break
  }
}

async function faseDiseno() {
  const ini = await iniciar('investigacion', 'diseno')
  if (ini.propia) return { fase: 'diseno', yaTerminada: true }
  await anunciar(190)
  await notasDeFran(ini.notas_fran)
  const base = 'Lo que ya exista (el plan general previo, `biblia/personajes.md`, `biblia/final.md`, la ficha contrastada de cap-00) es un borrador: tomalo como base y revisalo a la luz de `investigacion/`.'
  await paso('capa-1-nucleo', () => rol('arquitecto', `Capa 1 del diseño: \`biblia/nucleo.md\`. ${base}`, { label: 'capa 1', salidas: ['biblia/nucleo.md'] }))
  await paso('capa-2-historia-secreta', () => rol('arquitecto', `Capa 2: \`biblia/historia-secreta.md\`, sobre \`investigacion/puentes.md\`. ${base}`, { label: 'capa 2', salidas: ['biblia/historia-secreta.md'] }))
  await paso('capa-3-sistema', () => rol('arquitecto', `Capa 3: \`biblia/sistema.md\`. ${base}`, { label: 'capa 3', salidas: ['biblia/sistema.md'] }))
  await paso('capa-4-personajes', () => rol('arquitecto', `Capa 4: \`biblia/personajes.md\`, \`biblia/facciones.md\` (con la cronología entre bambalinas) y \`biblia/lugares.md\`. ${base}`, { label: 'capa 4', salidas: ['biblia/personajes.md', 'biblia/facciones.md', 'biblia/lugares.md'] }))
  await paso('capa-4-nombres', async () => {
    const n = await L('nombres')
    if (n.pares && n.pares.length) {
      await rol('arquitecto', `\`libro.py nombres\` encontró ${n.pares.length} pares de nombres parecidos: ${n.pares.map(p => p.join('/')).join(', ')}. Resolvé cada uno renombrando o registrando la excepción en \`decisiones.md\`.`, { label: 'nombres' })
    }
    const r = await rol('investigador', 'Modo riesgos, solo nombres: buscá en la web cada nombre inventado de `biblia/personajes.md`, `biblia/facciones.md` y `biblia/lugares.md` ligado a un delito o un encubrimiento (persona, empresa, fundación, grupo). Escribí `informes/riesgos-personas-reales.md` con cada coincidencia real del lugar y la época como riesgo ALTO y `BLOQUEANTES: N` al final.', { label: 'riesgos de nombres', salidas: ['informes/riesgos-personas-reales.md'] })
    const st = (await C('informes informes/riesgos-personas-reales.md'))['informes/riesgos-personas-reales.md']
    if (st.bloqueantes > 0) await rol('arquitecto', `\`informes/riesgos-personas-reales.md\` marca ${st.bloqueantes} nombres inventados que coinciden con personas o entidades reales: renombralos en la biblia y registralo en \`decisiones.md\`.`, { label: 'renombrar' })
    return r
  })
  // Alternativas de las decisiones grandes y título: tres (cinco para el título), dos jueces invertidos, tercero si no coinciden.
  const DECISIONES = [['final', 'el final'], ['sacrificio', 'el sacrificio'], ['revelacion-de-mitad', 'la revelación de mitad'], ['vuelco-parte-cuatro', 'el vuelco de la Parte Cuatro'], ['giro-del-epilogo', 'el giro del epílogo']]
  await cadaUno(DECISIONES, async ([d, txt]) => {
    const ruta = `escaleta/alternativas/${d}.md`
    const st = (await C(`informes ${q(ruta)}`))[ruta]
    if (!st.existe) await rol('arquitecto', `Alternativas para ${txt}: tres, genuinamente distintas, en \`${ruta}\`, numeradas \`## 1\`, \`## 2\`, \`## 3\`. Escribí solo ese archivo.`, { label: `alternativas ${d}`, salidas: [ruta] })
    const e = await elegir(d, txt, 3)
    await commit(`Diseño: alternativas de ${d} (elegida ${e})`, [ruta])
    RESUMEN.push(`${d}: elegida la alternativa ${e}`)
    return true
  }, 'alternativas')
  if (!hecho('titulo')) {
    const ruta = 'escaleta/alternativas/titulo.md'
    const st = (await C(`informes ${q(ruta)}`))[ruta]
    if (!st.existe) {
      await rol('arquitecto', `Título: cinco propuestas en \`${ruta}\`, cada una bajo su propio encabezado \`## N. Título\` (sin otros encabezados \`##\` en el archivo), con subtítulo opcional y una línea de por qué.`, { label: 'títulos', salidas: [ruta] })
      await rol('investigador', `Modo títulos sobre \`${ruta}\`: debajo de cada alternativa, los libros publicados en español con títulos iguales o parecidos. No agregues encabezados \`##\`.`, { label: 'títulos: coincidencias' })
    }
    const e = await elegir('titulo', 'el título del libro: que no se confunda con un libro existente, que prometa el libro que es y no revele nada', 5)
    await commit(`Diseño: título (alternativa ${e})`, [ruta], { marcas: ['titulo'] })
    RESUMEN.push(`título: alternativa ${e}`)
  }
  await paso('capa-5-final-revelaciones', () => rol('arquitecto', 'Capa 5: `biblia/final.md` (los nueve requisitos de `biblia/layout.md`, la primera y la última línea) y `biblia/revelaciones.md` (mapa de pistas, pistas falsas, puesta en escena de cada revelación), aplicando las alternativas ELEGIDAS de `escaleta/alternativas/`. Registrá cada elección (y el título) en `decisiones.md`.', { label: 'capa 5', salidas: ['biblia/final.md', 'biblia/revelaciones.md'] }))
  await criticaConRespuesta('diseno', [
    { rol: 'editor-estructural', ruta: r => `informes/estructura-diseno${r > 1 ? '-' + r : ''}.md`, tarea: ruta => `Crítica de las capas 1 a 5 (\`biblia/\`): estructura y lógica (agujeros, motivaciones, preguntas obvias, casualidades, antagonistas, previsibilidad). Informe: \`${ruta}\`, con \`GRAVES: N\` al final.` },
    { rol: 'continuidad', serie: true, ruta: r => `informes/critica-continuidad-diseno${r > 1 ? '-' + r : ''}.md`, tarea: ruta => `Modo diseño sobre las capas 1 a 5: \`biblia/sistema.md\`, cada uso planeado del objeto y las promesas. Informe: \`${ruta}\`, con \`GRAVES: N\` al final.` },
    { rol: 'lector-thriller', ruta: r => `informes/lectura-thriller-contratapa-diseno${r > 1 ? '-' + r : ''}.md`, tarea: ruta => `Prueba de contratapa: leé solo \`biblia/nucleo.md\`, como si fuera la contratapa. Informe: \`${ruta}\`, con \`VEREDICTO: COMPRA\` o \`VEREDICTO: VUELVE\` al final.` },
  ], 'Respondé a las críticas del diseño (capas 1 a 5).')
  await paso('capa-6-hilos-relaciones', () => rol('arquitecto', 'Capa 6: `escaleta/hilos.md` y `escaleta/relaciones.md`.', { label: 'capa 6', salidas: ['escaleta/hilos.md', 'escaleta/relaciones.md'] }))
  await paso('capa-7-plan-orden', async () => {
    await rol('arquitecto', 'Capa 7: `escaleta/plan-general.md` (capítulos por Parte, escalada, escenas grandes, plan de epígrafes, orden de aprendizaje de las reglas) y `escaleta/orden.md` (una línea `- cap-NN` por ID, en orden de lectura).', { label: 'capa 7', salidas: ['escaleta/plan-general.md', 'escaleta/orden.md'] })
  })
  // Capa 8: fichas por Parte en paralelo; cada arquitecto solo en su carpeta y en decisiones/<parte>.md.
  const ordenTxt = (await C('informes escaleta/orden.md'))['escaleta/orden.md']
  if (!ordenTxt.existe) throw await falla('escaleta/orden.md no existe después de la capa 7')
  await cadaUno(CARPETAS, async p => {
    if (!hecho(`fichas-${p}`)) {
      await rol('arquitecto', `Capa 8, fichas en paralelo: todas las fichas de los capítulos de \`${p}\` según \`escaleta/plan-general.md\` y \`escaleta/orden.md\`, en \`escaleta/${p}/ID.md\`. Escribí solo en \`escaleta/${p}/\` y en \`decisiones/${p}.md\` (tus decisiones y los pedidos a otras Partes); no toques \`decisiones.md\`, \`ledger.md\`, \`escaleta/orden.md\` ni otras carpetas. Si una ficha ya existe, tomala como base y respetá sus decisiones registradas.`, { label: `fichas ${p}` })
      await commit(`Diseño: fichas de ${p}`, [`escaleta/${p}`, `decisiones/${p}.md`], { marcas: [`fichas-${p}`] })
    }
    for (let ronda = 1; ronda <= 2; ronda++) {
      const marca = `fichas-${p}-critica-${ronda}`
      if (hecho(marca)) continue
      const suf = ronda > 1 ? '-2' : ''
      const re = `informes/estructura-fichas-${p}${suf}.md`
      const rc = `informes/critica-continuidad-fichas-${p}${suf}.md`
      await todos([
        () => rol('editor-estructural', `Crítica de las fichas de \`escaleta/${p}/\` (lógica, escenas, agencia, exposición, previsibilidad). Informe: \`${re}\`, con \`GRAVES: N\` al final.`, { label: `estructura fichas ${p}`, salidas: [re] }),
        () => enSerie(() => rol('continuidad', `Modo diseño sobre las fichas de \`escaleta/${p}/\`: sistema y promesas; pasá al ledger las promesas nuevas que siembran (ancla vacía). Informe: \`${rc}\`, con \`GRAVES: N\` al final.`, { label: `continuidad fichas ${p}`, salidas: [rc] })),
      ], `crítica de fichas ${p}`)
      const st = await C(`informes ${q(re)} ${q(rc)}`)
      const g = (st[re].graves === undefined ? 1 : st[re].graves) + (st[rc].graves === undefined ? 1 : st[rc].graves)
      await rol('arquitecto', `Respondé a las críticas de las fichas de \`${p}\` (\`${re}\`, \`${rc}\`) en \`informes/respuesta-fichas-${p}${suf}.md\` y corregí las fichas. Solo tu carpeta \`escaleta/${p}/\` y \`decisiones/${p}.md\`.`, { label: `respuesta fichas ${p} ${ronda}`, salidas: [`informes/respuesta-fichas-${p}${suf}.md`] })
      await commit(`Diseño: crítica de fichas de ${p}, vuelta ${ronda}`, [`escaleta/${p}`, `decisiones/${p}.md`, re, rc, `informes/respuesta-fichas-${p}${suf}.md`], { marcas: [marca] })
      if (g === 0) break
    }
    return true
  }, 'fichas por Parte')
  await paso('decisiones-unidas', () => rol('arquitecto', 'Paso serializado: uní los archivos `decisiones/<parte>.md` en `decisiones.md` y resolvé los pedidos entre Partes (siembras que una Parte necesita en otra: editá esas fichas).', { label: 'unir decisiones' }))
  // Fichas completas para todos los IDs del orden.
  const todosIds = (await L('ids todos')).ids
  let info = await capitulos(todosIds)
  let mal = todosIds.filter(i => !info[i].ficha || info[i].faltan.length)
  if (mal.length) {
    await rol('arquitecto', `Fichas incompletas o ausentes: ${mal.map(i => `${i}${info[i].ficha ? ` (le falta: ${info[i].faltan.join(', ')})` : ' (sin ficha)'}`).join('; ')}. Completalas.`, { label: 'fichas incompletas' })
    info = await capitulos(todosIds)
    mal = todosIds.filter(i => !info[i].ficha || info[i].faltan.length)
    if (mal.length) throw await falla(`fichas incompletas después de completarlas: ${mal.join(', ')}`)
  }
  await criticaConRespuesta('plan', [
    { rol: 'editor-estructural', ruta: r => `informes/estructura-plan${r > 1 ? '-' + r : ''}.md`, tarea: ruta => `Crítica del plan completo (curva de tensión, alternancia de hilos, escalada, caída, fichas). Informe: \`${ruta}\`, con \`GRAVES: N\` al final.` },
  ], 'Respondé a la crítica del plan completo y corregí plan y fichas.')
  RESUMEN.push(`${todosIds.length} capítulos con ficha`)
  await cerrarFase(1, 'diseno', { primero: ['`biblia/nucleo.md` y `biblia/final.md`', 'las alternativas elegidas en `escaleta/alternativas/` y el título', '`informes/estructura-plan.md` y su respuesta'] })
  return { fase: 'diseno', agentes: usados }
}

// --- Piloto ---------------------------------------------------------------------

async function fasePiloto() {
  const ini = await iniciar('diseno', 'piloto')
  if (ini.propia) return { fase: 'piloto', yaTerminada: true }
  await anunciar(260)
  await notasDeFran(ini.notas_fran)
  const { ids, info } = await parte('parte-1')
  const i0 = ids.find(i => info[i].carpeta === 'prologo')
  const i1 = ids.find(i => info[i].carpeta === 'parte-1')
  if (!i0 || !i1) throw new Error('el piloto necesita un capítulo en prologo y otro en parte-1 (escaleta/orden.md)')
  await todos([() => asegurarDossier(i0), () => asegurarDossier(i1)], 'dossiers del piloto')
  // Dos voces del capítulo 1, mecánico sobre una copia de cada una, juicio global.
  let i1info = await cap(i1)
  let voz = null
  if (!hecho('piloto-voz')) {
    if (!i1info.versiones.includes(1) || !i1info.versiones.includes(2)) {
      await contexto(i1)
      const c = i1info.carpeta
      if (!i1info.versiones.includes(1)) await rol('escritor', `Modo 1: capítulo ${i1}, VARIANTE CULTA: dentro de la guía, cargá el peso en el registro culto. Ficha \`escaleta/${c}/${i1}.md\`, dossier \`dossiers/${i1}.md\`. ${CTX(i1)} Escribí \`borradores/${c}/${i1}-plan.md\` y \`${bor(i1, 1)}\`.`, { label: 'voz culta', salidas: [bor(i1, 1)] })
      if (!(await cap(i1)).versiones.includes(2)) await rol('escritor', `Modo 1: capítulo ${i1}, VARIANTE CLARA: dentro de la guía, cargá el peso en el registro claro. Usá el plan que ya está en \`borradores/${c}/${i1}-plan.md\`, sin cambiarlo. ${CTX(i1)} Escribí la prosa en \`${bor(i1, 2)}\` (no toques \`${bor(i1, 1)}\`).`, { label: 'voz clara', salidas: [bor(i1, 2)] })
    }
    i1info = await cap(i1)
    if (!i1info.versiones.includes(3)) await nuevaVersion(i1, 1)
    if (!(await cap(i1)).versiones.includes(4)) await nuevaVersion(i1, 2)
    await revisar([specMecanico(i1, 3), specMecanico(i1, 4)])
    voz = await juzgarVoz(i1, 3, 4)
    await rol('editor-estilo', `Modo piloto, ajuste de la guía: el juez eligió la voz ${voz === 3 ? 'culta' : 'clara'} (\`${bor(i1, voz)}\`). Si \`biblia/estilo.md\` tiene que moverse hacia esa voz, ajustalo y registralo en \`decisiones.md\`.`, { label: 'ajuste de la guía' })
    await commit(`Piloto: voz ${voz === 3 ? 'culta' : 'clara'} elegida`, null, { marcas: ['piloto-voz'] })
    RESUMEN.push(`voz elegida: ${voz === 3 ? 'culta' : 'clara'} (v${voz} de ${i1})`)
  }
  if (!voz) voz = (await juzgarVoz(i1, 3, 4))
  const notaVoz = ` Voz: la variante ganadora del piloto, \`${bor(i1, voz)}\` (${voz === 3 ? 'registro culto' : 'registro claro'}); de ese archivo leé solo la primera escena, como tono.`
  // cap-00 en la voz ganadora y cap-01 (la ganadora) por el mecanismo del borrador.
  await capituloBorrador(i0, { voz: notaVoz })
  await capituloBorrador(i1)
  // Los dos por el bucle completo de la beta.
  for (const id of [i0, i1]) {
    const marca = `piloto-beta-${id}`
    if (hecho(marca)) continue
    const t = await triaje(id)
    await capituloBeta(id, true, t, marca)
  }
  // Corrector en modo pruebas (corrección sin juez) y después en modo hoja.
  const informesPruebas = []
  for (const id of [i0, i1]) {
    const marca = `piloto-pruebas-${id}`
    const info2 = await cap(id)
    if (hecho(marca)) { informesPruebas.push(`borradores/${info2.carpeta}/${id}-v*-correcciones.md`); continue }
    const vP = await nuevaVersion(id, info2.mejor)
    await rol('corrector', `Modo pruebas sobre \`${bor(id, vP)}\` (versión nueva, copia del canónico). Informe: \`${bor(id, vP, 'correcciones')}\`.`, { label: `pruebas ${id}`, salidas: [bor(id, vP, 'correcciones')] })
    const c = await C(`cambio ${id} ${info2.mejor} ${vP} --siembras`)
    let vF = vP
    if (c.perdidas.length) {
      aviso(`${id}: el corrector se llevó siembras (${c.perdidas.map(x => x.promesa).join(', ')}); se restauran`)
      vF = await nuevaVersion(id, vP)
      await rol('escritor', `Modo 3 sobre \`${bor(id, vF)}\`: restaurá sin cambiar una palabra ${c.perdidas.map(x => `«${x.ancla}»`).join('; ')}. Escribí \`${bor(id, vF, 'cambios')}\`.`, { label: `siembras ${id}` })
    }
    if (c.cambiado > 0.03) aviso(`${id}: el corrector cambió el ${Math.round(c.cambiado * 100)} % (más del 3 %: está reescribiendo)`)
    await cerrar(id, vF)
    await commit(`Piloto: pruebas de ${id}`, rutasCap(id), { marcas: [marca] })
    informesPruebas.push(bor(id, vP, 'correcciones'))
  }
  await paso('piloto-hoja', () => enSerie(() => rol('corrector', `Modo hoja: incorporá a \`biblia/hoja-de-estilo.md\` las propuestas de forma de ${informesPruebas.map(x => '`' + x + '`').join(', ')} y de los informes \`-mecanico.md\` de ${i0} y ${i1}.`, { label: 'hoja de estilo' })))
  await paso('piloto-voz-ancla-muestra', () => enSerie(() => rol('editor-estilo', `Modo piloto: \`biblia/voz-ancla.md\`, las primeras lecciones e \`informes/muestra.md\` (las cerca de 100 mejores líneas de \`capitulos/${i0}.md\` y \`capitulos/${i1}.md\` tal como salieron, una nota corta de cada paso: variantes, veredicto del juez de voz, puntajes del panel, y al final el encabezado vacío \`## Notas de Fran\`).`, { label: 'voz ancla y muestra', salidas: ['biblia/voz-ancla.md', 'informes/muestra.md'] })))
  await paso('piloto-muestras', () => muestras('Piloto', [i0, i1]))
  await cerrarFase(2, 'piloto', { primero: ['`informes/muestra.md` (y dejá notas bajo `## Notas de Fran`)', '`informes/muestras.md`', '`biblia/voz-ancla.md`'] })
  return { fase: 'piloto', voz, agentes: usados }
}

async function muestras(titulo, ids) {
  await enSerie(() => rol('editor-estructural', `Muestra para Fran (${titulo}): agregá al final de \`informes/muestras.md\` (si no existe, crealo con el título \`# Muestras\`) una sección \`## ${titulo}\` con entre 60 y 100 de las mejores líneas de ${ids.map(i => '`capitulos/' + i + '.md`').join(', ')}, de varios capítulos, copiadas exactas (ni una palabra cambiada), cada una precedida por su ID entre corchetes, por ejemplo \`[cap-07]\`. Sin comentarios. Leé el archivo entero y reescribilo con la sección nueva al final, sin tocar las anteriores.`, { label: `muestras ${titulo}`, salidas: ['informes/muestras.md'] }))
}

// --- Borrador ---------------------------------------------------------------------

async function faseBorrador() {
  const p = A.parte
  const k = Number(p.slice(-1))
  const previa = k === 1 ? 'piloto' : `borrador-parte-${k - 1}`
  const ini = await iniciar(previa, `borrador-${p}`)
  if (ini.propia && !(Array.isArray(A.ids) && A.ids.length)) return { fase: 'borrador', parte: p, yaTerminada: true }
  const pre = await parte(p)
  await anunciar(COSTO.capBorrador * pre.ids.filter(i => !cierreCompleto(pre.info[i])).length + 35)
  await notasDeFran(ini.notas_fran)
  const procesados = new Set()
  let ids = []
  for (;;) {
    // Se relee la lista después de cada cierre: si el arquitecto insertó un capítulo, entra.
    const r = await parte(p)
    ids = r.ids
    const abiertos = ids.filter(i => !cierreCompleto(r.info[i]))
    if (!abiertos.length) break
    const id = abiertos[0]
    if (procesados.has(id)) throw await falla(`${id} sigue abierto después de procesarlo`)
    procesados.add(id)
    for (const sig of abiertos.slice(1, 4)) if (!(r.info[sig].dossier && r.info[sig].auditoria)) adelantarDossier(sig)
    if (!cabe(COSTO.capBorrador)) { parcial = true; break }
    await capituloBorrador(id)
  }
  // Los dossiers adelantados que quedaron en curso terminan antes de seguir.
  for (const d of Object.values(dossiersEnCurso)) { const x = await d; if (x && x.error) throw x.error }
  if (parcial) return corridaParcial()
  if (Array.isArray(A.ids) && A.ids.length) {
    await commit(`Borrador ${p}: capítulos ${A.ids.join(', ')}`, null)
    return { fase: 'borrador', parte: p, ids: A.ids, agentes: usados }
  }
  await cierreParteBorrador(p, ids)
  await cerrarFase(3, `borrador-${p}`, { primero: [`la sección de la ${p} en \`informes/muestras.md\``, `\`informes/estructura-${p}.md\``, '`informes/tablero.md`'] })
  return { fase: 'borrador', parte: p, agentes: usados }
}

async function cierreParteBorrador(p, ids) {
  const n = p.slice(-1)
  const epi = `epigrafes/${p}.md`
  const pre = `cierre-${p}`
  const lista = ids.map(i => '`' + i + '`').join(', ')
  if (!hecho(`${pre}-epigrafes`)) {
    await rol('epigrafista', `Epígrafes de la ${p} (capítulos ${lista}, cerrados en \`capitulos/\`): \`${epi}\` y \`epigrafes/${p}-pistas.md\`.`, { label: `epígrafes ${p}`, salidas: [epi, `epigrafes/${p}-pistas.md`] })
    await rol('corrector', `Modo mecánico sobre \`${epi}\` (corregí ahí con Edit). Informe: \`epigrafes/${p}-mecanico.md\`, con \`CORREGIR: N\` al final.`, { label: `mecánico epígrafes ${p}`, modelo: 'haiku', salidas: [`epigrafes/${p}-mecanico.md`] })
    const est = await revisar([
      { clave: 'editorial', ruta: `epigrafes/${p}-notas-editorial.md`, texto: epi, requiere: ['veredicto'], lector: true, forzar: true, correr: x => rol('editor-editorial', `Los epígrafes de \`${epi}\`, leídos en conjunto. Informe: \`epigrafes/${p}-notas-editorial.md\`.${nota(x)}`, { label: `editorial epígrafes ${p}` }) },
      { clave: 'continuidad', ruta: `epigrafes/${p}-continuidad.md`, texto: epi, requiere: ['bloqueantes'], forzar: true, correr: x => enSerie(() => rol('continuidad', `Modo epígrafes sobre \`${epi}\` (y pasá las pistas de \`epigrafes/${p}-pistas.md\` al ledger). Informe: \`epigrafes/${p}-continuidad.md\`, con \`BLOQUEANTES: N\`.${nota(x)}`, { label: `continuidad epígrafes ${p}` })) },
    ])
    await rol('epigrafista', `Corregí con Edit en \`${epi}\` solo lo señalado en \`epigrafes/${p}-mecanico.md\` (CORREGIR), \`epigrafes/${p}-notas-editorial.md\` (marcas de IA) y \`epigrafes/${p}-continuidad.md\` (${est.continuidad.bloqueantes} BLOQUEANTES).`, { label: `epigrafista corrige ${p}` })
    await commit(`Borrador ${p}: epígrafes`, ['epigrafes', 'ledger.md'], { marcas: [`${pre}-epigrafes`] })
  }
  if (!hecho(`${pre}-auditoria`)) {
    await enSerie(() => rol('continuidad', `Modo auditoría de la ${p} en el ledger (sección \`## Auditoría ${p}\` al final de \`ledger.md\`).`, { label: `auditoría ledger ${p}` }))
    await commit(`Borrador ${p}: auditoría del ledger`, ['ledger.md'], { marcas: [`${pre}-auditoria`] })
  }
  if (!hecho(`${pre}-medidas`)) {
    const s = await sh('python3 herramientas/libro.py repeticiones && python3 herramientas/libro.py metricas && python3 herramientas/libro.py bordes && python3 herramientas/libro.py nombres && python3 herramientas/libro.py tablero && python3 herramientas/libro.py siembras', { etiqueta: `medidas ${p}` })
    if (s.sin_ancla) aviso(`${s.sin_ancla} promesas con texto escrito y sin ancla en el ledger`)
    await restaurarSiembras(s.perdidas)
    await commit(`Borrador ${p}: medidas`, ['informes'], { marcas: [`${pre}-medidas`] })
  }
  if (!hecho(`${pre}-estructura`)) {
    await rol('editor-estructural', `Diagnóstico de la ${p} (capítulos ${lista} en \`capitulos/\`, con sus epígrafes): \`informes/estructura-${p}.md\`, con \`GRAVES: N\` al final.`, { label: `estructura ${p}`, salidas: [`informes/estructura-${p}.md`] })
    const r = await enSerie(() => rol('arquitecto', `Respondé a \`informes/estructura-${p}.md\` en \`informes/respuesta-estructura-${p}.md\`. Lo que afecta a Partes futuras se resuelve ya (fichas, \`escaleta/orden.md\`, decisiones); lo que es solo prosa de esta Parte queda para la beta. En "archivos" devolvé las fichas que cambiaste.`, { label: `respuesta ${p}`, salidas: [`informes/respuesta-estructura-${p}.md`] }))
    const fichas = (r.archivos || []).filter(f => /^escaleta\/.+\/cap-\d+[a-z]?\.md$/.test(f))
    if (fichas.length) {
      await enSerie(() => rol('continuidad', `Modo diseño sobre las fichas que cambió el arquitecto: ${fichas.map(f => '`' + f + '`').join(', ')}. Informe: \`informes/critica-continuidad-${p}.md\`, con \`GRAVES: N\` al final.`, { label: `continuidad fichas ${p}`, salidas: [`informes/critica-continuidad-${p}.md`] }))
    }
    await commit(`Borrador ${p}: informe estructural y respuesta`, null, { marcas: [`${pre}-estructura`] })
    RESUMEN.push(`informe estructural de la ${p}; ${fichas.length} fichas futuras ajustadas`)
  }
  if (!hecho(`${pre}-consolidacion`)) {
    await enSerie(() => rol('editor-estilo', `Modo consolidación (cierre de la ${p}), incluidas las lecciones de oficio de \`informes/estructura-${p}.md\`.`, { label: `consolidación ${p}` }))
    await commit(`Borrador ${p}: consolidación de lecciones`, ['biblia', 'decisiones.md'], { marcas: [`${pre}-consolidacion`] })
  }
  if (!hecho(`${pre}-muestras`)) {
    await muestras(`Parte ${n}`, ids)
    await commit(`Borrador ${p}: muestras para Fran`, ['informes/muestras.md'], { marcas: [`${pre}-muestras`] })
  }
}

// --- Alfa y postbeta: relevos, plan y tandas de cambios ---------------------------------

function tandas(items) {
  const res = []
  let actual = null
  for (const it of items) {
    const c = COSTO[it.tipo] || 30
    if (!actual || actual.costo + c > 700) { actual = { desde: it.n, hasta: it.n, costo: 0 }; res.push(actual) }
    actual.hasta = it.n
    actual.costo += c
  }
  return res
}

async function aplicarCambio(it, rutaPlan, pref) {
  const id = it.id
  const marca = `${pref}-cambio-${it.n}`
  if (it.tipo === 'corte') {
    const todosIds = (await L('ids todos')).ids
    if (todosIds.includes(id)) aviso(`cambio ${it.n} (corte de ${id}): ${id} sigue en escaleta/orden.md`)
    await commit(`${FASE}: cambio ${it.n} (corte de ${id})`, null, { marcas: [marca] })
    return
  }
  if (it.tipo === 'nuevo') {
    await capitulos([id])
    await capituloBorrador(id)
    const todosIds = (await L('ids todos')).ids
    const sig = todosIds[todosIds.indexOf(id) + 1]
    if (sig) {
      const s = await cap(sig)
      if (s.cerrado) {
        const vC = await nuevaVersion(sig, s.mejor)
        await contexto(sig)
        const res = await correcciones(sig, vC, { hechos: false, siembras: true, fresco: true })
        await cerrar(sig, res.v)
        if (res.rondas > 0) await enSerie(() => pasosCierre(sig, { forzar: true, sinDeriva: true }))
      }
    }
    await commit(`${FASE}: cambio ${it.n} (capítulo nuevo ${id})`, null, { marcas: [marca] })
    RESUMEN.push(`cambio ${it.n}: capítulo nuevo ${id}`)
    return
  }
  const info = await cap(id)
  if (!info.cerrado) throw await falla(`cambio ${it.n}: ${id} no está cerrado`)
  await contexto(id)
  let vN = await nuevaVersion(id, info.mejor)
  const tarea = v => `Modo 2 sobre \`${bor(id, v)}\` (copia del canónico, v${info.mejor}): aplicá el cambio ${it.n} de \`${rutaPlan}\` (leé solo ese ítem, y la ficha si el arquitecto la cambió). ${CTX(id)} Escribí \`${bor(id, v, 'cambios')}\`.`
  await rol('escritor', tarea(vN), { label: `cambio ${it.n} ${id}` })
  let vBase = vN
  let costuras = false
  if (it.tipo === 'prosa') {
    let c = await C(`cambio ${id} ${info.mejor} ${vN}`)
    if (c.cambiado > 0.35 && !c.justificada) {
      aviso(`${id} v${vN}: cambió el ${Math.round(c.cambiado * 100)} % sin REESCRITURA JUSTIFICADA; se repite como edición mínima`)
      await C(`descartar ${id} ${vN}`, { idempotente: false })
      vN = await nuevaVersion(id, info.mejor)
      await rol('escritor', tarea(vN) + ' Edición mínima: tocá solo lo que el cambio pide.', { label: `cambio ${it.n} ${id} (mínima)` })
    }
    const ver = await juzgar(id, info.mejor, vN, true)
    if (ver.ganador === info.mejor) {
      aviso(`cambio ${it.n} (${id}): el juez prefirió el canónico; el cambio no entra`)
      await commit(`${FASE}: cambio ${it.n} (${id}, meseta)`, rutasCap(id), { marcas: [marca] })
      return
    }
    vBase = ver.ganador
    costuras = ver.margen === 'ensamblada'
  }
  // trama: la decisión ya la tomó el arquitecto; sin juez.
  const res = await correcciones(id, vBase, { siembras: true, costuras, fresco: true })
  await cerrar(id, res.v)
  await enSerie(async () => {
    const marcas = await pasosCierre(id, { forzar: true, deriva: res.deriva })
    await commit(`${FASE}: cambio ${it.n} (${it.tipo}, ${id} v${res.v})`, rutasCap(id), { marcas: marcas.concat([marca]) })
  })
  RESUMEN.push(`cambio ${it.n} (${it.tipo}) en ${id}: v${res.v}`)
  if (['parte-4', 'epilogo'].includes(info.carpeta) || /final|cl[ií]max/i.test(it.prioridad || '')) {
    const s = await L('siembras')
    await restaurarSiembras(s.perdidas)
  }
}

async function costoTanda(rutaPlan, pref) {
  const items = (await C(`plan ${q(rutaPlan)}`)).items
  return items.filter(it => (A.desde === undefined || it.n >= A.desde) && (A.hasta === undefined || it.n <= A.hasta) && !hecho(`${pref}-cambio-${it.n}`))
    .reduce((s, it) => s + (COSTO[it.tipo] || 30), 20)
}

async function aplicarPlan(rutaPlan, pref, desde, hasta) {
  const items = (await C(`plan ${q(rutaPlan)}`)).items
  const tramo = items.filter(it => (desde === undefined || it.n >= desde) && (hasta === undefined || it.n <= hasta))
  for (const it of tramo) {
    if (hecho(`${pref}-cambio-${it.n}`)) continue
    if (!cabe(COSTO[it.tipo] || 30)) { parcial = true; break }
    await aplicarCambio(it, rutaPlan, pref)
  }
  const faltan = items.filter(it => !hecho(`${pref}-cambio-${it.n}`))
  return { items, faltan }
}

async function faseAlfa() {
  const tanda = A.desde !== undefined || A.hasta !== undefined
  const ini = await iniciar('borrador-parte-5', 'alfa')
  if (ini.propia) return { fase: 'alfa', yaTerminada: true }
  if (tanda && !hecho('alfa-plan')) throw precondicion('falta el plan de revisión: corré primero {fase: "alfa"} sin desde ni hasta')
  await anunciar(tanda ? await costoTanda('informes/plan-revision.md', 'alfa') : 4 * COSTO.relevo + 40)
  await notasDeFran(ini.notas_fran)
  if (!tanda) {
    await resolverPendientes('alfa')
    if (parcial) return corridaParcial()
    if (!hecho('alfa-medidas')) {
      const s = await sh('python3 herramientas/libro.py compilar --borrador && python3 herramientas/libro.py repeticiones && python3 herramientas/libro.py metricas && python3 herramientas/libro.py bordes && python3 herramientas/libro.py tablero && python3 herramientas/libro.py siembras', { etiqueta: 'alfa: medidas' })
      await restaurarSiembras(s.perdidas)
      await commit('Alfa: manuscrito de borrador y medidas', null, { marcas: ['alfa-medidas'] })
    }
    if (!hecho('alfa-relevos')) {
      await todos([
        () => relevo('editor-estructural', 'diagnóstico estructural del libro completo.', 'informes/relevo-estructura-libro.md', { salidas: ['informes/estructura-libro.md'], tarea: 'Escribí `informes/estructura-libro.md` con `GRAVES: N` al final.' }),
        () => relevo('lector-thriller', 'lectura de corrido, como un lector de verdad.', 'informes/relevo-thriller-alfa.md', { salidas: ['informes/lectura-thriller-alfa.md'], tarea: 'Escribí `informes/lectura-thriller-alfa.md`: dónde lo dejarías, qué adivinaste y cuándo, reglas del objeto tal como las entendés, pistas que recordás.' }),
        () => relevo('continuidad', 'continuidad del libro completo contra la cronología, el glosario y lo que cada personaje sabe.', 'informes/relevo-continuidad-alfa.md', { salidas: ['informes/continuidad-libro.md'], tarea: 'Escribí `informes/continuidad-libro.md` y la auditoría final del ledger (`## Auditoría libro`).' }, { rutas: ['ledger.md'] }),
        () => relevo('investigador', 'modo riesgos con los epígrafes de la Parte.', 'informes/relevo-riesgos-alfa.md', { salidas: ['informes/riesgos-personas-reales.md', 'informes/citas-y-permisos.md'], tarea: 'Escribí `informes/riesgos-personas-reales.md` e `informes/citas-y-permisos.md`.' }),
      ], 'relevos de la alfa')
      await commit('Alfa: relevos', ['informes', 'ledger.md'], { marcas: ['alfa-relevos'] })
      RESUMEN.push('relevos: estructura, lectura de corrido, continuidad, riesgos')
    }
    if (!hecho('alfa-plan')) {
      await enSerie(() => rol('arquitecto', 'Plan de revisión de la alfa: `informes/plan-revision.md`, a partir de `informes/estructura-libro.md`, `informes/lectura-thriller-alfa.md`, `informes/continuidad-libro.md`, `informes/riesgos-personas-reales.md` y los pendientes sin resolver de `informes/pendientes.md`. Un ítem por capítulo; cada ítem empieza con una línea `N. cap-NN · tipo · prioridad` (tipo: prosa, trama, nuevo o corte; prioridad ALTA, MEDIA o BAJA) y sigue con el detalle en líneas con sangría. Actualizá fichas, biblia y `escaleta/orden.md` (capítulos nuevos con ID nuevo y ficha; cortes a `.thrash/` con `mv` y su entrada en `decisiones.md`).', { label: 'plan de revisión', salidas: ['informes/plan-revision.md'] }))
      const items = (await C('plan informes/plan-revision.md')).items
      const ts = tandas(items)
      const por = items.reduce((m, it) => ({ ...m, [it.tipo]: (m[it.tipo] || 0) + 1 }), {})
      const txt = `alfa: plan con ${items.length} cambios (${Object.entries(por).map(([k, x]) => `${x} ${k}`).join(', ') || 'ninguno'}); agentes estimados por cambio: prosa ~${COSTO.prosa}, trama ~${COSTO.trama}, nuevo ~${COSTO.nuevo}, corte ~${COSTO.corte}; tandas: ${ts.map(t => `{desde: ${t.desde}, hasta: ${t.hasta}} (~${t.costo})`).join(', ') || 'ninguna'}`
      log(txt)
      await commit('Alfa: plan de revisión', null, { marcas: ['alfa-plan'], bitacora: [txt] })
      RESUMEN.push(txt)
      if (items.length) return { fase: 'alfa', plan: items.length, tandas: ts, agentes: usados }
    }
  }
  if (!tanda) {
    // La primera corrida solo produce los informes y el plan; los cambios van por tandas.
    const items = (await C('plan informes/plan-revision.md')).items
    if (items.length) {
      const ts = tandas(items)
      log(`El plan ya existe: ${items.length} cambios; tandas ${ts.map(t => `{desde: ${t.desde}, hasta: ${t.hasta}}`).join(', ')}`)
      return { fase: 'alfa', plan: items.length, tandas: ts, agentes: usados }
    }
  }
  const { faltan } = await aplicarPlan('informes/plan-revision.md', 'alfa', A.desde, A.hasta)
  if (parcial) return corridaParcial()
  if (faltan.length) {
    await commit(`Alfa: tanda ${A.desde}-${A.hasta} aplicada`, null, { bitacora: [`alfa: tanda aplicada; faltan los cambios ${faltan.map(x => x.n).join(', ')}`] })
    return { fase: 'alfa', faltan: faltan.map(x => x.n), agentes: usados }
  }
  // Último cambio aplicado: verificación.
  if (!hecho('alfa-verificacion')) {
    await relevo('editor-estructural', 'verificar que el plan de revisión se aplicó y no rompió nada.', 'informes/relevo-estructura-verificacion.md', { salidas: ['informes/estructura-verificacion.md'], tarea: 'Escribí `informes/estructura-verificacion.md` con `GRAVES: N` al final.' })
    const st = (await C('informes informes/estructura-verificacion.md'))['informes/estructura-verificacion.md']
    if (st.graves) aviso(`verificación de la alfa: ${st.graves} problemas ALTA (informes/estructura-verificacion.md)`)
    await commit('Alfa: verificación', null, { marcas: ['alfa-verificacion'] })
  }
  await cerrarFase(4, 'alfa', { primero: ['`informes/estructura-verificacion.md`', '`informes/plan-revision.md`', '`informes/riesgos-personas-reales.md`'] })
  return { fase: 'alfa', agentes: usados }
}

async function fasePostbeta() {
  const tanda = A.desde !== undefined || A.hasta !== undefined
  const ini = await iniciar('beta-parte-5', 'postbeta')
  if (ini.propia) return { fase: 'postbeta', yaTerminada: true }
  await anunciar(hecho('postbeta-plan') ? await costoTanda('informes/plan-post-beta.md', 'postbeta') : 3 * COSTO.relevo + 40)
  await notasDeFran(ini.notas_fran)
  if (!hecho('postbeta-plan')) {
    await resolverPendientes('postbeta')
    if (parcial) return corridaParcial()
    if (!hecho('postbeta-relevos')) {
      await todos([
        () => relevo('continuidad', 'continuidad del libro después de la beta, con los epígrafes contra los capítulos.', 'informes/relevo-continuidad-postbeta.md', { salidas: ['informes/continuidad-postbeta.md'], tarea: 'Escribí `informes/continuidad-postbeta.md`.' }, { rutas: ['ledger.md'] }),
        () => relevo('editor-estructural', 'lo que las revisiones independientes de la beta rompieron entre capítulos.', 'informes/relevo-estructura-postbeta.md', { salidas: ['informes/estructura-postbeta.md'], tarea: 'Escribí `informes/estructura-postbeta.md` con `GRAVES: N` al final.' }),
        () => relevo('lector-thriller', 'lectura de corrido después de la beta.', 'informes/relevo-thriller-postbeta.md', { salidas: ['informes/lectura-thriller-postbeta.md'], tarea: 'Escribí `informes/lectura-thriller-postbeta.md`, comparada con `informes/lectura-thriller-alfa.md`: qué se volvió adivinable, qué regla dejó de entenderse.' }),
      ], 'relevos de la postbeta')
      await commit('Postbeta: relevos', ['informes', 'ledger.md'], { marcas: ['postbeta-relevos'] })
    }
    await enSerie(() => rol('arquitecto', 'Plan post-beta: `informes/plan-post-beta.md`, a partir de `informes/continuidad-postbeta.md`, `informes/estructura-postbeta.md`, `informes/lectura-thriller-postbeta.md` y los pendientes sin resolver. Mismo formato que el plan de la alfa: cada ítem empieza con `N. cap-NN · tipo · prioridad`.', { label: 'plan post-beta', salidas: ['informes/plan-post-beta.md'] }))
    const items = (await C('plan informes/plan-post-beta.md')).items
    const ts = tandas(items)
    const txt = `postbeta: plan con ${items.length} cambios; tandas si no entra en una corrida: ${ts.map(t => `{desde: ${t.desde}, hasta: ${t.hasta}}`).join(', ') || 'ninguna'}`
    await commit('Postbeta: plan', null, { marcas: ['postbeta-plan'], bitacora: [txt] })
    RESUMEN.push(txt)
  }
  const { faltan } = await aplicarPlan('informes/plan-post-beta.md', 'postbeta', A.desde, A.hasta)
  if (parcial) return corridaParcial()
  if (faltan.length) {
    await commit('Postbeta: tanda aplicada', null, { bitacora: [`postbeta: faltan los cambios ${faltan.map(x => x.n).join(', ')}`] })
    return { fase: 'postbeta', faltan: faltan.map(x => x.n), agentes: usados }
  }
  await cerrarFase(6, 'postbeta', { primero: ['`informes/lectura-thriller-postbeta.md`', '`informes/plan-post-beta.md`'] })
  return { fase: 'postbeta', agentes: usados }
}

// --- Beta ---------------------------------------------------------------------

async function faseBeta() {
  const p = A.parte
  const k = Number(p.slice(-1))
  const previa = k === 1 ? 'alfa' : `beta-parte-${k - 1}`
  const ini = await iniciar(previa, `beta-${p}`)
  if (ini.propia && !(Array.isArray(A.ids) && A.ids.length)) return { fase: 'beta', parte: p, yaTerminada: true }
  const { ids, info } = await parte(p)
  await anunciar(ids.filter(i => !hecho(`beta-${i}`)).length * COSTO.betaCompleto + 25)
  await notasDeFran(ini.notas_fran)
  // Clave: prólogo, capítulo 1, revelación de mitad, vuelco de la Parte Cuatro, clímax y epílogo.
  const claves = new Set(ids.filter(i => info[i].carpeta === 'prologo' || info[i].carpeta === 'epilogo'))
  if (p === 'parte-1') { const c1 = ids.find(i => info[i].carpeta === 'parte-1'); if (c1) claves.add(c1) }
  {
    const r = await rol('arquitecto', `Solo lectura, no escribas nada. De estos capítulos (${ids.join(', ')}), devolvé en "ids" los que son la revelación de mitad, el vuelco de la Parte Cuatro o el clímax según \`escaleta/plan-general.md\` y \`biblia/revelaciones.md\` (puede ser ninguno).`, { label: 'capítulos clave', schema: S_IDS })
    for (const i of r.ids) if (ids.includes(i)) claves.add(i)
  }
  await cadaUno(ids, async id => {
    const marca = `beta-${id}`
    if (hecho(marca)) return true
    if (!reservar(COSTO.betaCompleto)) { parcial = true; return true }
    try {
      const t = await triaje(id)
      const completo = t.min < 7 || info[id].pendientes || claves.has(id)
      log(`${id}: mínimo focal ${t.min} → ${completo ? 'bucle completo' : 'vuelta corta'}`)
      await capituloBeta(id, completo, t, marca)
    } finally { liberar(COSTO.betaCompleto) }
    return true
  }, `capítulos de la ${p}`)
  if (parcial) return corridaParcial()
  if (Array.isArray(A.ids) && A.ids.length) return { fase: 'beta', parte: p, ids: A.ids, agentes: usados }
  const epi = `epigrafes/${p}.md`
  if (!hecho(`beta-${p}-epigrafes`)) {
    await revisar([
      { clave: 'literario', ruta: `epigrafes/${p}-notas-literario.md`, texto: epi, requiere: ['veredicto'], lector: true, forzar: true, correr: x => rol('lector-literario', `Los epígrafes de \`${epi}\`, leídos en conjunto. Informe: \`epigrafes/${p}-notas-literario.md\`.${nota(x)}`, { label: `literario epígrafes ${p}` }) },
      { clave: 'editorial', ruta: `epigrafes/${p}-notas-editorial.md`, texto: epi, requiere: ['veredicto'], lector: true, forzar: true, correr: x => rol('editor-editorial', `Los epígrafes de \`${epi}\`, leídos en conjunto. Informe: \`epigrafes/${p}-notas-editorial.md\`.${nota(x)}`, { label: `editorial epígrafes ${p}` }) },
    ])
    await rol('epigrafista', `Revisá \`${epi}\` según \`epigrafes/${p}-notas-literario.md\` y \`epigrafes/${p}-notas-editorial.md\`: corregí con Edit solo lo señalado.`, { label: `epigrafista ${p}` })
    const c = await revisar([{ clave: 'continuidad', ruta: `epigrafes/${p}-continuidad.md`, texto: epi, requiere: ['bloqueantes'], forzar: true, correr: x => enSerie(() => rol('continuidad', `Modo epígrafes sobre \`${epi}\` (y las pistas de \`epigrafes/${p}-pistas.md\` al ledger). Informe: \`epigrafes/${p}-continuidad.md\`.${nota(x)}`, { label: `continuidad epígrafes ${p}` })) }])
    if (c.continuidad.bloqueantes) await rol('epigrafista', `Corregí en \`${epi}\` los ${c.continuidad.bloqueantes} BLOQUEANTES de \`epigrafes/${p}-continuidad.md\`.`, { label: `epigrafista bloqueantes ${p}` })
    await commit(`Beta ${p}: epígrafes`, ['epigrafes', 'ledger.md'], { marcas: [`beta-${p}-epigrafes`] })
  }
  if (!hecho(`beta-${p}-medidas`)) {
    const s = await sh('python3 herramientas/libro.py repeticiones && python3 herramientas/libro.py metricas && python3 herramientas/libro.py tablero && python3 herramientas/libro.py siembras', { etiqueta: `medidas ${p}` })
    await restaurarSiembras(s.perdidas)
    await commit(`Beta ${p}: medidas`, ['informes'], { marcas: [`beta-${p}-medidas`] })
  }
  await cerrarFase(5, `beta-${p}`, { primero: ['`informes/tablero.md` (puntajes de la mejor versión)'] })
  return { fase: 'beta', parte: p, agentes: usados }
}

// --- Gamma ---------------------------------------------------------------------

async function pulirCapitulo(id) {
  const ult = await C(`ultimos ${id}`)
  const base = ult.mejor
  const notasTxt = ['mecanico', 'notas-editorial', 'notas-thriller', 'notas-literario'].filter(k => ult[k]).map(k => '`' + ult[k] + '`').join(', ')
  let vP = await nuevaVersion(id, base)
  const pulir = extra => rol('editor-estilo', `Modo pulido sobre \`${bor(id, vP)}\` (copia del canónico, v${base}). Informes a atender: ${notasTxt || '(ninguno)'}. Notas: \`${bor(id, vP, 'estilo')}\`.${extra}`, { label: `pulido ${id} v${vP}` })
  await pulir('')
  let c = await C(`cambio ${id} ${base} ${vP}`)
  if (c.cambiado > 0.10) {
    aviso(`${id} v${vP}: el pulido cambió el ${Math.round(c.cambiado * 100)} % (más del 10 %); se rehace solo lo señalado`)
    await C(`descartar ${id} ${vP}`, { idempotente: false })
    vP = await nuevaVersion(id, base)
    await pulir(' Solo el paso 1 (lo señalado), sin la lectura completa: la pasada anterior cambió más del 10 %.')
    c = await C(`cambio ${id} ${base} ${vP}`)
    if (c.cambiado > 0.10) aviso(`${id} v${vP}: el pulido sigue en ${Math.round(c.cambiado * 100)} %; decide el juez`)
  }
  const ver = await juzgar(id, base, vP, true)
  const G = ver.ganador
  // Correcciones sobre la ganadora, sin juez.
  const vC = await nuevaVersion(id, G)
  await rol('corrector', `Modo pruebas sobre \`${bor(id, vC)}\` (versión nueva, copia de la ganadora). Informe: \`${bor(id, vC, 'correcciones')}\`.`, { label: `pruebas ${id}`, salidas: [bor(id, vC, 'correcciones')] })
  const m = await revisar([specMecanico(id, vC)], { fresco: true })
  if (m.mecanico.corregir) aviso(`${id} v${vC}: ${m.mecanico.corregir} ítems CORREGIR del mecánico después del pulido`)
  const d = await C(`cambio ${id} ${G} ${vC} --siembras`)
  if (d.cambiado > 0.03) aviso(`${id} v${vC}: el corrector cambió el ${Math.round(d.cambiado * 100)} % (más del 3 %: está reescribiendo)`)
  let final = vC
  if (d.perdidas.length) {
    final = await nuevaVersion(id, vC)
    await rol('escritor', `Modo 3 sobre \`${bor(id, final)}\`: siembras perdidas en el pulido; restaurá sin cambiar una palabra ${d.perdidas.map(x => `«${x.ancla}» (${x.promesa})`).join('; ')}. Escribí \`${bor(id, final, 'cambios')}\`.`, { label: `siembras ${id}` })
    const s2 = await C(`siembras-version ${id} ${final}`)
    if (s2.perdidas.length) throw await falla(`${id}: siembras perdidas después de restaurarlas (${s2.perdidas.map(x => x.promesa).join(', ')})`)
  }
  await commit(`Gamma ${id} (v${final})`, rutasCap(id), { marcas: [`gamma-${id}`], antes: [`python3 herramientas/libro.py cerrar ${id} v${final} >/dev/null`] })
  RESUMEN.push(`${id}: pulido, v${final}`)
  return true
}

async function aplicarHallazgos(id, informes) {
  const info = await cap(id)
  const vN = await nuevaVersion(id, info.mejor)
  await rol('corrector', `Modo pruebas sobre \`${bor(id, vN)}\` (versión nueva, copia del canónico): aplicá con Edit solo los hallazgos de ${id} (erratas, repeticiones, marcas de IA puntuales) listados en ${informes.map(x => '`' + x + '`').join(', ')}; lo que no sea corrección, anotalo como DUDA. Informe: \`${bor(id, vN, 'correcciones')}\`.`, { label: `hallazgos ${id}`, salidas: [bor(id, vN, 'correcciones')] })
  const d = await C(`cambio ${id} ${info.mejor} ${vN} --siembras`)
  if (d.cambiado > 0.03) aviso(`${id} v${vN}: las correcciones finales cambiaron el ${Math.round(d.cambiado * 100)} % (más del 3 %)`)
  if (d.perdidas.length) {
    aviso(`${id} v${vN}: las correcciones finales se llevaron siembras; se descarta la versión`)
    await C(`descartar ${id} ${vN}`, { idempotente: false })
  }
  await commit(`Gamma: hallazgos finales en ${id}`, rutasCap(id), { marcas: [`gamma-hallazgos-${id}`], antes: d.perdidas.length ? [] : [`python3 herramientas/libro.py cerrar ${id} v${vN} >/dev/null`] })
  return true
}

async function faseGamma() {
  const ini = await iniciar('postbeta', 'gamma')
  if (ini.propia) {
    // Después del cierre: una corrida nueva aplica primero las notas de Fran y sus pendientes.
    if (!ini.notas_fran) return { fase: 'gamma', yaTerminada: true }
    await anunciar(10 + COSTO.pendiente * 3)
    await notasDeFran(ini.notas_fran)
    await resolverPendientes('gamma-notas')
    if (parcial) return corridaParcial()
    await commit('Gamma: notas de Fran después del cierre', null, {
      tag: 'python3 herramientas/libro.py compilar >/dev/null && python3 herramientas/libro.py versiones-finales >/dev/null && python3 herramientas/libro.py preguntas >/dev/null && git add -A && { git diff --cached --quiet || git commit -q -F .trabajo/commit-msg.txt; } && n=$(git tag -l "manuscrito-v*" | wc -l | tr -d " ") && git tag "manuscrito-v$((n + 1))"',
      bitacora: ['gamma: notas de Fran aplicadas después del cierre; tag nuevo del manuscrito'],
    })
    return { fase: 'gamma', notasDeFran: true, agentes: usados }
  }
  const pre = await L('ids todos')
  await anunciar(COSTO.gammaCap * pre.ids.filter(i => !hecho(`gamma-${i}`)).length + 130)
  await notasDeFran(ini.notas_fran)
  await resolverPendientes('gamma')
  if (parcial) return corridaParcial()
  let ids = (await L('ids todos')).ids
  if (Array.isArray(A.ids) && A.ids.length) ids = ids.filter(i => A.ids.includes(i))
  await capitulos(ids)
  await cadaUno(ids, async id => {
    if (hecho(`gamma-${id}`)) return true
    if (!reservar(COSTO.gammaCap)) { parcial = true; return true }
    try { await pulirCapitulo(id) } finally { liberar(COSTO.gammaCap) }
    return true
  }, 'pulido por capítulo')
  if (parcial) return corridaParcial()
  if (Array.isArray(A.ids) && A.ids.length) return { fase: 'gamma', ids: A.ids, agentes: usados }
  const etapa = async (nombre, costo, fn) => {
    if (hecho(nombre)) return
    if (!cabe(costo)) { parcial = true; return }
    await fn()
    await commit(`Gamma: ${nombre}`, null, { marcas: [nombre] })
    RESUMEN.push(nombre)
  }
  await etapa('gamma-consolidacion', 3, async () => {
    await enSerie(() => rol('editor-estilo', 'Modo consolidación (fin de la gamma), con las notas de todos los `borradores/*/*-estilo.md`.', { label: 'consolidación final' }))
    await enSerie(() => rol('corrector', 'Modo hoja: incorporá a `biblia/hoja-de-estilo.md` las propuestas («Hoja: propuestas») de todos los informes `-mecanico.md` y `-correcciones.md` de la gamma.', { label: 'hoja de estilo final' }))
  })
  await etapa('gamma-epigrafes', 20, () => cadaUno(PARTES, async p => {
    const epi = `epigrafes/${p}.md`
    await rol('editor-estilo', `Modo pulido sobre los epígrafes \`${epi}\` (editá en el lugar, solo lo que viola la guía). Notas: \`epigrafes/${p}-estilo.md\`.`, { label: `estilo epígrafes ${p}` })
    await rol('corrector', `Modo pruebas sobre \`${epi}\`. Informe: \`epigrafes/${p}-correcciones.md\`.`, { label: `pruebas epígrafes ${p}`, salidas: [`epigrafes/${p}-correcciones.md`] })
    await revisar([{ clave: 'continuidad', ruta: `epigrafes/${p}-continuidad.md`, texto: epi, requiere: ['bloqueantes'], forzar: true, correr: x => enSerie(() => rol('continuidad', `Modo epígrafes sobre \`${epi}\`. Informe: \`epigrafes/${p}-continuidad.md\`.${nota(x)}`, { label: `continuidad epígrafes ${p}` })) }])
    return true
  }, 'epígrafes'))
  await etapa('gamma-nota-del-autor', 4, async () => {
    await rol('investigador', 'Modo nota histórica: `capitulos/nota-del-autor.md`.', { label: 'nota del autor', salidas: ['capitulos/nota-del-autor.md'] })
    await rol('investigador', 'Modo auditoría de fuentes (llamada independiente: no escribiste ese archivo) sobre `capitulos/nota-del-autor.md`, contra el texto final de `capitulos/`. Informe: `informes/auditoria-fuentes-nota-del-autor.md`.', { label: 'auditoría de la nota', salidas: ['informes/auditoria-fuentes-nota-del-autor.md'] })
    await rol('corrector', 'Modo pruebas sobre `capitulos/nota-del-autor.md`, sin tocar fechas, nombres, rangos ni datos (lo dudoso, como DUDA). Informe: `informes/correcciones-nota-del-autor.md`.', { label: 'pruebas de la nota', salidas: ['informes/correcciones-nota-del-autor.md'] })
  })
  await etapa('gamma-personajes-contratapa', 6, async () => {
    await rol('arquitecto', 'Gamma: `capitulos/personajes.md` (sin spoilers) e `informes/contratapa.md` (contratapa y sinopsis).', { label: 'personajes y contratapa', salidas: ['capitulos/personajes.md', 'informes/contratapa.md'] })
    const c = await revisar([{ clave: 'continuidad', ruta: 'informes/continuidad-contratapa.md', requiere: ['bloqueantes'], forzar: true, correr: x => rol('continuidad', `Revisá \`capitulos/personajes.md\` e \`informes/contratapa.md\` contra \`biblia/revelaciones.md\`: nada que adelante una revelación, datos coherentes con el texto. Informe: \`informes/continuidad-contratapa.md\`, con \`BLOQUEANTES: N\`.${nota(x)}`, { label: 'continuidad contratapa' }) }])
    if (c.continuidad.bloqueantes) await rol('arquitecto', `Corregí \`capitulos/personajes.md\` e \`informes/contratapa.md\` según los ${c.continuidad.bloqueantes} BLOQUEANTES de \`informes/continuidad-contratapa.md\`.`, { label: 'contratapa corregida' })
    await rol('lector-thriller', 'Prueba de contratapa: leé solo `informes/contratapa.md` (la contratapa, no la sinopsis) y el comienzo del libro (el primer capítulo en orden de lectura en `capitulos/`), como en una librería. Informe: `informes/lectura-thriller-contratapa.md`, con `VEREDICTO: COMPRA` o `VEREDICTO: VUELVE`.', { label: 'prueba de contratapa', salidas: ['informes/lectura-thriller-contratapa.md'] })
  })
  await etapa('gamma-riesgos', COSTO.relevo + 20, async () => {
    const r = await relevo('investigador', 'modo riesgos sobre el texto final, con los epígrafes de la Parte; en la parte-5, también `capitulos/nota-del-autor.md` e `informes/contratapa.md`.', 'informes/relevo-riesgos-gamma.md', { salidas: ['informes/riesgos-personas-reales.md'], tarea: 'Actualizá `informes/riesgos-personas-reales.md` y `informes/citas-y-permisos.md`. En "altos" devolvé cada riesgo ALTO que está en un capítulo: su ID y qué cambiar.', schema: S_ALTOS })
    for (const a of (r && r.altos) || []) {
      if (/^cap-\d+[a-z]?$/.test(a.id)) {
        await capitulos([a.id])
        await corregirCanonico(a.id, `riesgo ALTO con personas reales (\`informes/riesgos-personas-reales.md\`): ${a.descripcion}`)
        await commit(`Gamma: riesgo ALTO corregido en ${a.id}`, rutasCap(a.id))
      } else {
        await enGit(() => C(`pendiente ${q(a.id)} ${q('riesgo ALTO: ' + a.descripcion)}`, { idempotente: false }))
      }
    }
  })
  await etapa('gamma-compilar', 4, async () => {
    const s = await sh('python3 herramientas/libro.py repeticiones && python3 herramientas/libro.py metricas && python3 herramientas/libro.py siembras', { etiqueta: 'gamma: medidas' })
    await restaurarSiembras(s.perdidas)
    await L('compilar')
  })
  await etapa('gamma-pruebas-manuscrito', 6, () => todos(PARTES.map(p => () => rol('corrector', `Modo pruebas sobre el tramo de la ${p} de \`manuscrito/anomalia.md\`${p === 'parte-1' ? ' (con preliminares y prólogo)' : ''}${p === 'parte-5' ? ' (con el epílogo, la nota del autor y los personajes)' : ''}. No corrijas el manuscrito: listá cada hallazgo por capítulo (ID, cita exacta, corrección). Informe: \`informes/pruebas-manuscrito-${p}.md\`.`, { label: `pruebas manuscrito ${p}`, salidas: [`informes/pruebas-manuscrito-${p}.md`] })), 'pruebas del manuscrito'))
  await etapa('gamma-lectura-final', 2 * COSTO.relevo, () => todos([
    () => relevo('lector-literario', 'lectura final: solo erratas, repeticiones entre capítulos y marcas de IA, cada una con capítulo, cita exacta y corrección.', 'informes/relevo-lectura-final-literario.md', null),
    () => relevo('editor-editorial', 'lectura final: solo erratas, repeticiones entre capítulos y marcas de IA, cada una con capítulo, cita exacta y corrección.', 'informes/relevo-lectura-final-editorial.md', null),
  ], 'lectura final'))
  if (parcial) return corridaParcial()
  const hallazgos = PARTES.map(p => `informes/pruebas-manuscrito-${p}.md`).concat(['informes/relevo-lectura-final-literario.md', 'informes/relevo-lectura-final-editorial.md'])
  const conHallazgos = (await C(`menciones ${hallazgos.map(q).join(' ')}`)).ids
  await capitulos(conHallazgos)
  await cadaUno(conHallazgos, async id => {
    if (hecho(`gamma-hallazgos-${id}`)) return true
    if (!reservar(6)) { parcial = true; return true }
    try { await aplicarHallazgos(id, hallazgos) } finally { liberar(6) }
    return true
  }, 'hallazgos finales')
  if (parcial) return corridaParcial()
  await cerrarFase(7, 'gamma', {
    antes: ['python3 herramientas/libro.py compilar >/dev/null', 'python3 herramientas/libro.py versiones-finales >/dev/null'],
    tag: '{ git rev-parse -q --verify refs/tags/manuscrito-v1 >/dev/null || git tag manuscrito-v1; }',
    primero: ['`manuscrito/anomalia.md`', '`informes/versiones-finales.md`', '`informes/contratapa.md` y `capitulos/personajes.md`', '`informes/riesgos-personas-reales.md`'],
  })
  return { fase: 'gamma', agentes: usados, tag: 'manuscrito-v1' }
}

// ===========================================================================
// Despacho
// ===========================================================================

const FASES = {
  investigacion: ['Investigación', faseInvestigacion],
  diseno: ['Diseño', faseDiseno],
  piloto: ['Piloto', fasePiloto],
  borrador: ['Borrador', faseBorrador],
  alfa: ['Alfa', faseAlfa],
  beta: ['Beta', faseBeta],
  postbeta: ['Postbeta', fasePostbeta],
  gamma: ['Gamma', faseGamma],
}
if (!FASES[A.fase]) throw new Error(`args.fase tiene que ser una de: ${Object.keys(FASES).join(', ')}`)
if ((A.fase === 'borrador' || A.fase === 'beta') && !/^parte-[1-5]$/.test(A.parte || '')) {
  throw new Error('borrador y beta necesitan args.parte: parte-1 … parte-5')
}
for (const k of ['desde', 'hasta']) {
  if (A[k] !== undefined && !(Number.isInteger(A[k]) && A[k] > 0)) throw new Error(`args.${k} tiene que ser un entero positivo`)
}
FASE = FASES[A.fase][0]
phase(FASE)
let resultado
try {
  resultado = await FASES[A.fase][1]()
} catch (e) {
  if (!e.anotado) await falla(`${etiquetaCorrida()}: ${e.message}`)
  throw e
}
log(`Agentes usados en la corrida: ${usados}`)
return resultado
