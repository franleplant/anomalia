export const meta = {
  name: 'anomalia',
  description: 'Ejecuta una fase de workflow.md de la novela Anomalía (investigación, diseño, piloto, borrador, alfa, beta, gamma)',
  whenToUse: 'Correr una fase o una Parte del libro. args: {fase, parte?, temas?, ids?}',
  phases: [
    { title: 'Investigación', detail: 'Fase 0: temas en paralelo, puentes, índice' },
    { title: 'Diseño', detail: 'Fase 1: capas, alternativas con juez, crítica, fichas por Parte' },
    { title: 'Piloto', detail: 'Fase 2: dos voces, juez, bucle completo, voz ancla, muestra' },
    { title: 'Borrador', detail: 'Fase 3: capítulos de una Parte con bucle liviano, cierre de Parte' },
    { title: 'Alfa', detail: 'Fase 4: relevos de libro completo, plan de revisión, cambios' },
    { title: 'Beta', detail: 'Fase 5: triage y bucle de mejora con juez a ciegas, por Parte' },
    { title: 'Gamma', detail: 'Fase 6: pulido, nota del autor, compilación, maqueta, lectura final' },
  ],
}

// ---------------------------------------------------------------------------
// Uso (desde la sesión orquestadora):
//   Workflow({scriptPath: '.claude/workflows/anomalia.js', args: {fase: 'investigacion'}})
//   args.fase: 'investigacion' | 'diseno' | 'piloto' | 'borrador' | 'alfa' | 'beta' | 'gamma'
//   args.parte: 'parte-1'… (borrador y beta; el prólogo va con parte-1 y el epílogo con parte-5)
//   args.temas: lista de temas (investigacion); args.ids: limitar a ciertos capítulos
// Cada paso es idempotente: antes de trabajar se consulta el estado en archivos
// (libro.py inventario), así que relanzar una fase retoma donde quedó.
// ---------------------------------------------------------------------------

const A = args || {}
const PIE = 'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'

// --- Esquemas -------------------------------------------------------------
const S_TEXTO = { type: 'object', properties: { salida: { type: 'string' } }, required: ['salida'] }
const S_HECHO = { type: 'object', properties: { archivos: { type: 'array', items: { type: 'string' } }, nota: { type: 'string' } }, required: ['archivos'] }
const S_BLOQ = { type: 'object', properties: { archivo: { type: 'string' }, bloqueantes: { type: 'number' } }, required: ['bloqueantes'] }
const S_LECTOR = { type: 'object', properties: { veredicto: { type: 'string', enum: ['PASA', 'VUELVE'] }, minimo: { type: 'number' }, ancla5: { type: 'number' } }, required: ['veredicto', 'minimo'] }
const S_JUEZ = { type: 'object', properties: { ganador: { type: 'string', enum: ['A', 'B', 'EMPATE'] } }, required: ['ganador'] }
const S_ELEGIDA = { type: 'object', properties: { elegida: { type: 'string' } }, required: ['elegida'] }
const S_IDS = { type: 'object', properties: { ids: { type: 'array', items: { type: 'string' } } }, required: ['ids'] }
const S_CRITICA = { type: 'object', properties: { graves: { type: 'number' }, archivo: { type: 'string' } }, required: ['graves'] }
const S_CAMBIOS = {
  type: 'object',
  properties: {
    cambios: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' },
          tipo: { type: 'string', enum: ['prosa', 'trama', 'nuevo', 'corte'] },
          descripcion: { type: 'string' },
        },
        required: ['id', 'tipo', 'descripcion'],
      },
    },
  },
  required: ['cambios'],
}

// --- Ayudantes ------------------------------------------------------------
function rol(nombre, tarea, o) {
  o = o || {}
  const prompt = `Trabajás en el repo de la novela *Anomalía* (directorio actual). Actuá como el agente definido en \`.claude/agents/${nombre}.md\`: leelo primero y seguilo al pie de la letra.\n\n${tarea}\n\nNo commitees: el orquestador commitea.`
  const opts = { agentType: 'general-purpose', label: o.label || nombre, phase: o.phase, schema: o.schema || S_HECHO }
  if (o.model) opts.model = o.model
  if (o.effort) opts.effort = o.effort
  // Un agente caído (null) no puede contar como "cero problemas": se reintenta una vez y, si vuelve a caer, se lanza error.
  return agent(prompt, opts).then(r => r !== null ? r : agent(prompt, Object.assign({}, opts, { label: `${opts.label} (reintento)` })))
    .then(r => { if (r === null) throw new Error(`El agente ${opts.label} falló dos veces`); return r })
}

function sh(cmd, fase, etiqueta) {
  return agent(
    `Ejecutá con Bash, en el directorio del repo, exactamente este comando y nada más:\n\n${cmd}\n\nDevolvé en "salida" la salida completa (stdout y stderr), sin comentarios.`,
    { model: 'haiku', label: etiqueta || 'sh', phase: fase, schema: S_TEXTO, agentType: 'general-purpose' },
  ).then(r => (r ? r.salida : ''))
}

const libro = (args_, fase) => sh(`python3 herramientas/libro.py ${args_}`, fase, `libro ${args_.split(' ')[0]}`)

// Los commits se encadenan para que dos agentes nunca toquen el índice de git a la vez.
let cadena = Promise.resolve()
function commit(mensaje, estado, fase) {
  cadena = cadena.then(() =>
    agent(
      `En el repo de la novela *Anomalía* (directorio actual):\n` +
        (estado ? `1. Reescribí \`estado.md\` con este contenido (en markdown, breve):\n${estado}\n` : '') +
        `${estado ? '2' : '1'}. Ejecutá: git add -A && git commit -q -m "${mensaje.replace(/"/g, "'")}" -m "${PIE}" || true\nDevolvé en "salida" la línea de \`git log --oneline -1\`.`,
      { model: 'haiku', label: 'commit', phase: fase, schema: S_TEXTO, agentType: 'general-purpose' },
    ),
  )
  return cadena
}

function carpetaDe(inventario) {
  const m = inventario.match(/^cap-\w+ \(([^)]+)\)/m)
  return m ? m[1] : null
}
const cerrado = inv => /cerrado: sí/.test(inv)
const versionDe = salida => { const m = salida.match(/-v(\d+)\.md/); return m ? Number(m[1]) : null }
const mejorDe = inv => { const m = inv.match(/mejor versión: v(\d+)/); return m ? Number(m[1]) : null }
const pctDe = salida => { const m = salida.match(/(\d+)% de palabras/); return m ? Number(m[1]) : 0 }
function palabrasYObjetivo(inv, v) {
  const m = inv.match(new RegExp(`v${v}: (\\d+) palabras`))
  const o = inv.match(/objetivo: (\d+)/)
  return { palabras: m ? Number(m[1]) : 0, objetivo: o ? Number(o[1]) : 0 }
}

async function idsDeParte(parte, fase) {
  const r = await rol('arquitecto',
    `Solo lectura. Devolvé en "ids" los IDs de capítulo de la carpeta ${parte} en orden de lectura según \`escaleta/orden.md\` (o el orden natural si no existe). Si ${parte} es parte-1, agregá primero los de \`prologo\`; si es parte-5, agregá al final los de \`epilogo\`. No escribas nada.`,
    { phase: fase, schema: S_IDS, label: `ids ${parte}`, model: 'haiku' })
  const ids = r ? r.ids : []
  return A.ids ? ids.filter(i => A.ids.includes(i)) : ids
}

// --- Revisión mecánica y especialistas sobre una versión -------------------
async function mecanicos(id, carpeta, v, fase) {
  const base = `borradores/${carpeta}/${id}-v${v}`
  // La tipografía edita el archivo: va primero; las muletillas leen el texto ya corregido.
  const t = await rol('revisor-tipografia', `Archivo: \`${base}.md\`. Informe: \`${base}-tipografia.md\`. En "bloqueantes" devolvé la cantidad de PENDIENTES.`, { phase: fase, schema: S_BLOQ, model: 'haiku', label: `tipografía ${id} v${v}` })
  const m = await rol('revisor-muletillas', `Archivo: \`${base}.md\`. Informe: \`${base}-muletillas.md\`. En "bloqueantes" devolvé la cantidad de CORREGIR.`, { phase: fase, schema: S_BLOQ, model: 'haiku', label: `muletillas ${id} v${v}` })
  return (t ? t.bloqueantes : 0) + (m ? m.bloqueantes : 0)
}

async function especialistas(id, carpeta, v, fase, que) {
  que = que || ['continuidad', 'sistema', 'hechos', 'sensibilidad']
  const base = `borradores/${carpeta}/${id}-v${v}`
  const tareas = []
  if (que.includes('continuidad')) {
    tareas.push(() => libro(`sabe ${id}`, fase).then(sabe =>
      rol('continuidad', `Modo 1 sobre \`${base}.md\`. Informe: \`${base}-continuidad.md\`. Contexto previo: \`.trabajo/contexto-previo-${id}.md\`. Lo que cada personaje sabe antes de este capítulo:\n${sabe}\nEn "bloqueantes" devolvé BLOQUEANTES.`, { phase: fase, schema: S_BLOQ, label: `continuidad ${id} v${v}` })))
  }
  if (que.includes('sistema')) {
    tareas.push(() => rol('guardian-sistema', `Revisá el borrador \`${base}.md\`. Informe: \`${base}-sistema.md\`. Si ni la ficha ni el texto ponen en juego el objeto, escribí APROBADO sin más análisis. En "bloqueantes" devolvé 1 si el veredicto es RECHAZADO, si no 0.`, { phase: fase, schema: S_BLOQ, label: `sistema ${id} v${v}` }))
  }
  if (que.includes('hechos')) {
    tareas.push(() => rol('investigador', `Modo verificación sobre \`${base}.md\` contra \`dossiers/${id}.md\`. Informe: \`${base}-hechos.md\`. Si el capítulo no usa datos históricos ni técnicos, escribilo en una línea con BLOQUEANTES: 0. En "bloqueantes" devolvé BLOQUEANTES.`, { phase: fase, schema: S_BLOQ, label: `hechos ${id} v${v}` }))
  }
  if (que.includes('sensibilidad')) {
    tareas.push(() => rol('lector-sensibilidad', `Si la ficha de ${id} marca "Material sensible" distinto de "ninguno", revisá \`${base}.md\` e informá en \`${base}-sensibilidad.md\`; si no, devolvé 0 sin escribir. En "bloqueantes" devolvé GRAVES.`, { phase: fase, schema: S_BLOQ, label: `sensibilidad ${id} v${v}` }))
  }
  const rs = await parallel(tareas)
  return rs.filter(Boolean).reduce((s, r) => s + (r.bloqueantes || 0), 0)
}

async function panel(id, ruta, prefijoInforme, fase) {
  const lectores = ['lector-thriller', 'lector-literario', 'editor-editorial']
  const sufijo = { 'lector-thriller': 'thriller', 'lector-literario': 'literario', 'editor-editorial': 'editorial' }
  const rs = await parallel(lectores.map(l => () =>
    rol(l, `Texto: \`${ruta}\`. Contexto previo: \`.trabajo/contexto-previo-${id}.md\`. Informe: \`${prefijoInforme}-notas-${sufijo[l]}.md\`. Devolvé tu VEREDICTO, tu puntaje focal mínimo y tu puntaje del ancla de 5.`, { phase: fase, schema: S_LECTOR, label: `${sufijo[l]} ${id}` })))
  const validos = rs.filter(Boolean)
  // Un lector que puntúa el ancla de 5 con 7 o más no está calibrado: se repite una vez.
  for (let k = 0; k < validos.length; k++) {
    if ((validos[k].ancla5 || 0) >= 7) {
      log(`${id}: ${lectores[k]} puntuó el ancla de 5 con ${validos[k].ancla5}; se repite la lectura`)
      const r = await rol(lectores[k], `Texto: \`${ruta}\`. Contexto previo: \`.trabajo/contexto-previo-${id}.md\`. Informe: \`${prefijoInforme}-notas-${sufijo[lectores[k]]}.md\` (reescribilo). Tu lectura anterior puntuó el ancla de 5 de la rúbrica con 7 o más: estás puntuando con indulgencia. Aplicá la rúbrica con rigor.`, { phase: fase, schema: S_LECTOR, label: `${sufijo[lectores[k]]} ${id} (repite)` })
      if (r) validos[k] = r
    }
  }
  return {
    pasa: validos.length === 3 && validos.every(r => r.veredicto === 'PASA'),
    minimo: Math.min(...validos.map(r => r.minimo)),
  }
}

// Juez a ciegas: dos rondas con el orden invertido, en paralelo; libro.py decide y ensambla.
async function juzgar(id, va, vb, fase) {
  await libro(`juicio ${id} v${va} v${vb}`, fase)
  const dir = `.trabajo/juicio-${id}-v${va}-v${vb}`
  await parallel([1, 2].map(r => () =>
    rol('juez', `Modo versiones. Carpeta de la ronda: \`${dir}/ronda-${r}/\`. Escribí \`${dir}/ronda-${r}/veredicto.md\`.`, { phase: fase, schema: S_JUEZ, label: `juez ${id} ronda ${r}` })))
  const salida = await libro(`veredicto ${id} v${va} v${vb}`, fase)
  const m = salida.match(/GANADOR v(\d+)/)
  return m ? Number(m[1]) : va
}

async function revisionDirigida(id, carpeta, desdeV, instruccion, fase) {
  const nueva = versionDe(await libro(`nueva-version ${id} v${desdeV}`, fase))
  await libro(`contexto ${id}`, fase)
  await rol('escritor', `Modo 2 sobre \`borradores/${carpeta}/${id}-v${nueva}.md\` (copia de v${desdeV}). ${instruccion}`, { phase: fase, label: `escritor ${id} v${nueva}` })
  const pct = pctDe(await libro(`diff ${id} v${desdeV} v${nueva}`, fase))
  if (pct > 35) log(`${id} v${nueva}: cambió ${pct}% (más del 35 %); el juez decide pasaje por pasaje`)
  return nueva
}

// --- Fase 3: capítulo con bucle liviano -------------------------------------
async function capituloBorrador(id, fase) {
  let inv = await libro(`inventario ${id}`, fase)
  if (cerrado(inv)) { log(`${id} ya está cerrado`); return }
  const carpeta = carpetaDe(inv)
  await libro(`contexto ${id}`, fase)
  let v = mejorDe(inv)
  if (!v) {
    await rol('escritor', `Modo 1. Capítulo ${id}. Contexto previo: \`.trabajo/contexto-previo-${id}.md\`.`, { phase: fase, label: `escritor ${id} v1` })
    inv = await libro(`inventario ${id}`, fase)
    if (/-problemas\.md existe/.test(inv)) {
      await rol('arquitecto', `El escritor reportó problemas en \`borradores/${carpeta}/${id}-problemas.md\`. Corregí la ficha \`escaleta/${carpeta}/${id}.md\` y registrá la decisión. Después mové ese archivo de problemas a \`.thrash/\`.`, { phase: fase, label: `arquitecto ${id}` })
      await rol('escritor', `Modo 1. Capítulo ${id}, con la ficha corregida: reescribí \`borradores/${carpeta}/${id}-v1.md\` desde cero. Contexto previo: \`.trabajo/contexto-previo-${id}.md\`.`, { phase: fase, label: `escritor ${id} v1 (de nuevo)` })
      inv = await libro(`inventario ${id}`, fase)
    }
    v = 1
  }
  const { palabras, objetivo } = palabrasYObjetivo(inv, v)
  if (objetivo && palabras < 0.8 * objetivo) {
    v = await revisionDirigida(id, carpeta, v, `El capítulo tiene ${palabras} palabras y el objetivo es ${objetivo}. Completá dramatizando las escenas que quedaron resumidas o cortas según \`${id}-plan.md\`; no infles.`, fase)
  }
  for (let vuelta = 0; vuelta < 3; vuelta++) {
    const [mec, esp] = await parallel([() => mecanicos(id, carpeta, v, fase), () => especialistas(id, carpeta, v, fase)])
    if ((mec || 0) + (esp || 0) === 0 || vuelta === 2) {
      if (vuelta === 2 && (mec || esp)) log(`${id}: quedan bloqueantes después de dos vueltas; se anota en el informe de la Parte`)
      break
    }
    v = await revisionDirigida(id, carpeta, v, `Solo bloqueantes: atendé los informes \`-continuidad\`, \`-sistema\`, \`-hechos\` (BLOQUEANTES), \`-sensibilidad\` (GRAVES), los CORREGIR de \`-muletillas\` y los pendientes de \`-tipografia\` de v${v}. No toques nada más.`, fase)
  }
  await sh(`cp borradores/${carpeta}/${id}-v${v}.md capitulos/${id}.md`, fase, `cerrar ${id}`)
  await parallel([
    () => rol('continuidad', `Modo 2 sobre \`capitulos/${id}.md\`.`, { phase: fase, label: `memoria ${id}` }),
    () => rol('contador-promesas', `Capítulo ${id}, texto canónico \`capitulos/${id}.md\`. Completá la columna ancla de las promesas que siembra.`, { phase: fase, label: `ledger ${id}` }),
    () => rol('editor-estilo', `Modo lecciones para ${id}: notas en \`borradores/${carpeta}/${id}-v*-*.md\`.`, { phase: fase, label: `lecciones ${id}` }),
  ])
  const deriva = await rol('cronista', `Capítulo cerrado: \`capitulos/${id}.md\`. Actualizá \`escaleta/estado-hilos.md\`. En "bloqueantes" devolvé la cantidad de derivas ROMPE más AJUSTA.`, { phase: fase, schema: S_BLOQ, label: `cronista ${id}` })
  if (deriva && deriva.bloqueantes > 0) {
    await rol('arquitecto', `El cronista marcó deriva después de ${id} (\`escaleta/estado-hilos.md\`, sección Deriva). Para cada ROMPE o AJUSTA decidí: actualizar plan y fichas futuras, o anotar en \`informes/correcciones-pendientes.md\` el cambio que necesita \`capitulos/${id}.md\` (se aplica en la beta). Registrá las decisiones.`, { phase: fase, label: `arquitecto deriva ${id}` })
  }
  await libro('tablero', fase)
  await commit(`Borrador ${id} (v${v})`, `Fase 3, ${A.parte}. Cerrado ${id}. Sigue el capítulo siguiente de la Parte.`, fase)
}

async function cierreParte(parte, ids, fase) {
  const n = parte.replace('parte-', '')
  await rol('epigrafista', `Epígrafes de la ${parte} (capítulos ${ids.join(', ')}): \`epigrafes/${parte}.md\` y \`epigrafes/${parte}-pistas.md\`.`, { phase: fase })
  await parallel([
    () => rol('revisor-tipografia', `Archivo: \`epigrafes/${parte}.md\`. Informe: \`epigrafes/${parte}-tipografia.md\`.`, { phase: fase, schema: S_BLOQ, model: 'haiku' }),
    () => rol('editor-editorial', `Texto: los epígrafes de \`epigrafes/${parte}.md\`, leídos en conjunto. Informe: \`epigrafes/${parte}-notas-editorial.md\`.`, { phase: fase, schema: S_LECTOR }),
  ])
  await rol('epigrafista', `Revisá \`epigrafes/${parte}.md\` según \`epigrafes/${parte}-notas-editorial.md\` (editá en el lugar).`, { phase: fase, label: 'epigrafista revisa' })
  await rol('contador-promesas', `Pasá las pistas de \`epigrafes/${parte}-pistas.md\` al ledger.`, { phase: fase })
  await parallel([() => libro('repeticiones', fase), () => libro('siembras', fase), () => libro('tablero', fase)])
  await rol('editor-estructural', `Diagnóstico de la ${parte}: \`informes/estructura-${parte}.md\`.`, { phase: fase })
  await rol('arquitecto', `Leé \`informes/estructura-${parte}.md\`. Lo que afecta a Partes futuras se resuelve ya: actualizá las fichas de los capítulos que vienen y registrá las decisiones. Devolvé en "archivos" las fichas que cambiaste. Lo que es solo prosa de esta Parte queda para la beta.`, { phase: fase })
  await parallel([
    () => rol('guardian-sistema', `Revisá las fichas futuras que cambiaron en el último commit pendiente (\`git status\` y \`git diff escaleta/\`).`, { phase: fase }),
    () => rol('contador-promesas', `Auditoría de la ${parte} (sección al final del ledger) y revisión de las fichas futuras que cambiaron (\`git diff escaleta/\`).`, { phase: fase }),
    () => rol('editor-estilo', `Consolidá \`biblia/lecciones.md\` según sus reglas (cierre de la ${parte}).`, { phase: fase }),
  ])
  await rol('editor-estructural', `Escribí el informe de cierre \`informes/parte-${n}.md\` para Fran: qué se hizo, decisiones nuevas (\`decisiones.md\`), problemas abiertos, puntajes (\`informes/tablero.md\`), qué revisaría primero. Breve.`, { phase: fase, label: 'informe de la Parte' })
  await commit(`Cierre de la ${parte}`, `Fase 3: ${parte} cerrada. Sigue la Parte siguiente (o la Fase 4 si era la parte-5).`, fase)
}

// --- Fase 5: bucle de mejora ---------------------------------------------------
async function capituloBeta(id, notasIniciales, completo, fase) {
  let inv = await libro(`inventario ${id}`, fase)
  const carpeta = carpetaDe(inv)
  let mejor = versionDe(await libro(`nueva-version ${id}`, fase)) // copia del canónico como punto de partida
  let notas = notasIniciales
  for (let vuelta = 0; vuelta < (completo ? 3 : 1); vuelta++) {
    const instr = completo
      ? `Notas a atender: ${notas}. Editá pasaje por pasaje; lo que los lectores marcaron como "qué funcionó" no se toca. Declará en \`-cambios.md\` qué TOCA.`
      : `Solo los tres peores pasajes de cada lector en ${notas}. Nada más.`
    const nueva = await revisionDirigida(id, carpeta, mejor, instr, fase)
    await mecanicos(id, carpeta, nueva, fase)
    const toca = await sh(`grep -h "^TOCA:" borradores/${carpeta}/${id}-v${nueva}-cambios.md || true`, fase, 'toca')
    const que = []
    if (/conocimiento/.test(toca)) que.push('continuidad')
    if (/sistema/.test(toca)) que.push('sistema')
    if (/hechos/.test(toca)) que.push('hechos')
    if (que.length) await especialistas(id, carpeta, nueva, fase, que)
    const ganador = await juzgar(id, mejor, nueva, fase)
    if (ganador === mejor) { log(`${id}: meseta en la vuelta ${vuelta + 1}`); break }
    mejor = ganador
    if (completo && vuelta < 2) {
      await libro(`contexto ${id}`, fase)
      const p = await panel(id, `borradores/${carpeta}/${id}-v${mejor}.md`, `borradores/${carpeta}/${id}-v${mejor}`, fase)
      if (p.pasa) break
      notas = `\`borradores/${carpeta}/${id}-v${mejor}-notas-*.md\``
    }
  }
  // Bloqueantes pendientes: una revisión extra sin juez.
  const bloq = await especialistas(id, carpeta, mejor, fase, ['continuidad'])
  if (bloq > 0) mejor = await revisionDirigida(id, carpeta, mejor, `Solo los BLOQUEANTES de \`-continuidad\` de v${mejor}.`, fase)
  await sh(`cp borradores/${carpeta}/${id}-v${mejor}.md capitulos/${id}.md`, fase, `canónico ${id}`)
  await parallel([
    () => rol('continuidad', `Modo 2 sobre \`capitulos/${id}.md\` (corregí solo las filas de este capítulo si cambió información).`, { phase: fase, label: `memoria ${id}` }),
    () => rol('cronista', `Capítulo revisado en la beta: \`capitulos/${id}.md\`. Si cambió la trama, actualizá \`escaleta/estado-hilos.md\`; si no, no toques nada.`, { phase: fase, label: `cronista ${id}` }),
  ])
  const s = await libro('siembras', fase)
  if (!/^0 siembras perdidas/m.test(s)) log(`${id}: siembras perdidas:\n${s}`)
  await libro('tablero', fase)
  await commit(`Beta ${id} (v${mejor})`, `Fase 5, ${A.parte}. Beta cerrada en ${id}.`, fase)
}

// --- Relevo de libro completo ------------------------------------------------------
async function relevo(nombreRol, tarea, informeFinal, fase) {
  const partes = ['parte-1', 'parte-2', 'parte-3', 'parte-4', 'parte-5']
  const notas = `informes/lectura-continua-${nombreRol}.md`
  for (const p of partes) {
    await rol(nombreRol, `Lectura en relevo, tramo ${p} (con el prólogo si es parte-1 y el epílogo si es parte-5). Tarea: ${tarea}. Notas continuas: \`${notas}\`.`, { phase: fase, label: `${nombreRol} ${p}` })
  }
  return rol(nombreRol, `Síntesis del relevo: leé \`${notas}\`, \`resumenes/\`, \`ledger.md\` y \`escaleta/plan-general.md\`, y escribí \`${informeFinal}\`. En "graves" devolvé la cantidad de problemas ALTA o que ROMPEN EL LIBRO.`, { phase: fase, schema: S_CRITICA, label: `${nombreRol} síntesis` })
}

// ===========================================================================
// Fases
// ===========================================================================

async function investigacion() {
  const fase = 'Investigación'
  phase(fase)
  const TEMAS = A.temas || ['u-boats', 'mar-del-plata-1945', 'huemul', 'fisica', 'anomalia-atlantico-sur', 'nazis-en-argentina', 'uritorco', 'leyendas', 'patagonia-hoy', 'jorjani']
  const existentes = await sh(`ls investigacion/ 2>/dev/null`, fase, 'ls investigacion')
  const faltan = TEMAS.filter(t => !existentes.includes(`${t}.md`))
  log(`Temas que faltan: ${faltan.join(', ') || 'ninguno'}`)
  await pipeline(faltan,
    t => rol('investigador', `Modo investigación de fondo, tema \`${t}\`: \`investigacion/${t}.md\`, con el alcance de \`workflow.md\` (Fase 0).`, { phase: fase, label: `tema ${t}` }),
    (_, t) => commit(`Investigación: ${t}`, null, fase))
  await rol('investigador', 'Síntesis: escribí `investigacion/puentes.md` según `workflow.md` (Fase 0, "Síntesis: puentes"), leyendo todos los archivos de `investigacion/`.', { phase: fase, label: 'puentes' })
  await rol('investigador', 'Escribí `investigacion/indice.md`: el oro narrativo de todos los temas, agrupado por tema, con fuente.', { phase: fase, label: 'índice', model: 'haiku' })
  await commit('Investigación: puentes e índice', 'Fase 0 terminada. Sigue la Fase 1 (diseño por capas).', fase)
}

async function diseno() {
  const fase = 'Diseño'
  phase(fase)
  const capas = [
    ['núcleo', '`biblia/nucleo.md` (Capa 1)'],
    ['historia secreta', '`biblia/historia-secreta.md` (Capa 2), sobre `investigacion/puentes.md`'],
    ['sistema', '`biblia/sistema.md` (Capa 3)'],
    ['personajes y facciones', '`biblia/personajes.md` y `biblia/facciones.md` (Capa 4); el reparto existente es un borrador'],
  ]
  for (const [nombre, archivo] of capas) {
    await rol('arquitecto', `Capa del diseño: ${archivo}. Tomá como borrador lo que ya existe (plan general previo a la investigación) y revisalo a la luz de la investigación.`, { phase: fase, label: `capa ${nombre}` })
    await commit(`Diseño: ${nombre}`, null, fase)
  }
  const decisiones = ['final', 'sacrificio', 'revelacion-de-mitad', 'vuelco-parte-cuatro', 'giro-del-epilogo']
  await pipeline(decisiones,
    d => rol('arquitecto', `Tres alternativas para la decisión \`${d}\` en \`escaleta/alternativas/${d}.md\`. El final existente (\`biblia/final.md\`) puede ser una de ellas.`, { phase: fase, label: `alternativas ${d}` }),
    async (_, d) => {
      const [j1, j2] = await parallel([
        () => rol('juez', `Modo diseño: \`escaleta/alternativas/${d}.md\`. Leé las alternativas en el orden en que aparecen. NO escribas en el archivo: devolvé tu elección en "elegida".`, { phase: fase, schema: S_ELEGIDA, label: `juez ${d} 1` }),
        () => rol('juez', `Modo diseño: \`escaleta/alternativas/${d}.md\`. Leé las alternativas de la última a la primera. NO escribas en el archivo: devolvé tu elección en "elegida".`, { phase: fase, schema: S_ELEGIDA, label: `juez ${d} 2` }),
      ])
      let elegida = j1 && j2 && j1.elegida === j2.elegida ? j1.elegida : null
      if (!elegida) {
        const j3 = await rol('juez', `Modo diseño: \`escaleta/alternativas/${d}.md\`. Dos jueces no coincidieron (${j1 && j1.elegida} / ${j2 && j2.elegida}). Decidí vos y escribí ELEGIDA al final del archivo.`, { phase: fase, schema: S_ELEGIDA, label: `juez ${d} 3` })
        elegida = j3 ? j3.elegida : (j1 && j1.elegida)
      } else {
        await sh(`printf '\\nELEGIDA: %s\\n' "${elegida.replace(/"/g, "'")}" >> escaleta/alternativas/${d}.md`, fase, `elegida ${d}`)
      }
      return elegida
    })
  await rol('arquitecto', 'Capa 5: `biblia/final.md` y `biblia/revelaciones.md`, aplicando las alternativas ELEGIDAS en `escaleta/alternativas/` y registrando cada decisión.', { phase: fase, label: 'capa final y revelaciones' })
  await commit('Diseño: final y revelaciones', null, fase)

  for (let ronda = 1; ronda <= 2; ronda++) {
    const [abogado] = await parallel([
      () => rol('abogado-del-diablo', 'Sobre las capas 1 a 5 (`biblia/`): `informes/abogado-diseno.md`. En "graves" devolvé los problemas que ROMPEN EL LIBRO.', { phase: fase, schema: S_CRITICA }),
      () => rol('editor-estructural', 'Crítica de las capas 1 a 5 según `workflow.md` (Fase 1, crítica del diseño): `informes/estructura-diseno.md`.', { phase: fase }),
      () => rol('guardian-sistema', 'Revisá `biblia/sistema.md` y cada uso planeado del objeto en `biblia/`: `informes/sistema-diseno.md`.', { phase: fase }),
      () => rol('lector-sensibilidad', 'Sobre las capas 1 a 5 (`biblia/`): `informes/sensibilidad-diseno.md`.', { phase: fase }),
      () => rol('lector-thriller', 'Leé SOLO `biblia/nucleo.md` (como contratapa) y la lista de revelaciones de `biblia/revelaciones.md` (como sinopsis). ¿Lo comprarías? ¿Qué adivinás y en qué momento? Escribí `informes/contratapa-diseno.md`. Devolvé VEREDICTO PASA si lo comprarías y no adivinás los giros grandes.', { phase: fase, schema: S_LECTOR }),
    ])
    await rol('arquitecto', 'Respondé a las críticas de `informes/abogado-diseno.md`, `informes/estructura-diseno.md`, `informes/sistema-diseno.md`, `informes/sensibilidad-diseno.md` y `informes/contratapa-diseno.md` (archivos `informes/respuesta-*.md`) y corregí la biblia.', { phase: fase, label: `respuesta crítica ${ronda}` })
    await commit(`Diseño: crítica de capas, ronda ${ronda}`, null, fase)
    if (!abogado || abogado.graves === 0) break
  }

  await rol('arquitecto', 'Capa 6: `escaleta/hilos.md`.', { phase: fase, label: 'capa hilos' })
  await rol('arquitecto', 'Capa 7: reescribí `escaleta/plan-general.md` trenzando los hilos, y escribí `escaleta/orden.md` (una línea por ID en orden de lectura). Actualizá el ledger con el mapa de promesas.', { phase: fase, label: 'capa plan general' })
  await commit('Diseño: hilos y plan general', null, fase)

  const partes = ['prologo', 'parte-1', 'parte-2', 'parte-3', 'parte-4', 'parte-5', 'epilogo']
  await pipeline(partes,
    p => rol('arquitecto', `Capa 8: fichas de todos los capítulos de \`${p}\` en \`escaleta/${p}/\`, según el plan general.`, { phase: fase, label: `fichas ${p}` }),
    async (_, p) => {
      await parallel([
        () => rol('abogado-del-diablo', `Sobre las fichas de \`escaleta/${p}/\`: \`informes/abogado-fichas-${p}.md\`.`, { phase: fase, schema: S_CRITICA, label: `abogado ${p}` }),
        () => rol('guardian-sistema', `Revisá las fichas de \`escaleta/${p}/\` que tengan "Reglas del objeto en juego" (un \`-sistema.md\` por ficha).`, { phase: fase, label: `guardián ${p}` }),
        () => rol('contador-promesas', `Revisá siembras y pagos de las fichas de \`escaleta/${p}/\` contra el ledger; informe en \`informes/promesas-fichas-${p}.md\`.`, { phase: fase, label: `contador ${p}` }),
      ])
      return rol('arquitecto', `Respondé a las críticas de las fichas de \`${p}\` (\`informes/abogado-fichas-${p}.md\`, los \`-sistema.md\`, \`informes/promesas-fichas-${p}.md\`) y corregí las fichas.`, { phase: fase, label: `respuesta fichas ${p}` })
    },
    (_, p) => commit(`Diseño: fichas de ${p}`, null, fase))
  await rol('editor-estructural', 'Crítica del plan completo (curva de tensión, alternancia de hilos, caída): `informes/estructura-plan.md`.', { phase: fase })
  await rol('arquitecto', 'Respondé a `informes/estructura-plan.md` y corregí plan y fichas. Después escribí `informes/01-diseno.md` para Fran: qué se decidió, alternativas elegidas, críticas atendidas, qué revisaría primero.', { phase: fase, label: 'cierre del diseño' })
  await commit('Diseño terminado', 'Fase 1 terminada. Sigue la Fase 2 (piloto).', fase)
}

async function piloto() {
  const fase = 'Piloto'
  phase(fase)
  const [i0, i1] = ['cap-00', 'cap-01']
  await parallel([i0, i1].map(id => () =>
    sh(`test -f dossiers/${id}.md && echo existe || echo falta`, fase, `dossier? ${id}`).then(r =>
      /falta/.test(r) ? rol('investigador', `Modo dossier para ${id}.`, { phase: fase, label: `dossier ${id}` }) : null)))
  const carpeta1 = carpetaDe(await libro(`inventario ${i1}`, fase))
  await libro(`contexto ${i1}`, fase)
  // Dos variantes de voz del capítulo 1.
  await rol('escritor', `Modo 1, capítulo ${i1}, VARIANTE CULTA: dentro de la guía, cargá el peso en el registro culto (sección 2). Escribí \`borradores/${carpeta1}/${i1}-v1.md\`.`, { phase: fase, label: 'voz culta' })
  await rol('escritor', `Modo 1, capítulo ${i1}, VARIANTE CLARA: dentro de la guía, cargá el peso en el registro claro (sección 3). Usá el mismo plan \`${i1}-plan.md\`. Escribí \`borradores/${carpeta1}/${i1}-v2.md\`.`, { phase: fase, label: 'voz clara' })
  await parallel([() => mecanicos(i1, carpeta1, 1, fase), () => mecanicos(i1, carpeta1, 2, fase)])
  const voz = await juzgar(i1, 1, 2, fase)
  await rol('editor-estilo', `El juez eligió la voz de \`borradores/${carpeta1}/${i1}-v${voz}.md\` (${voz === 1 ? 'culta' : voz === 2 ? 'clara' : 'ensamblada'}). Si \`biblia/estilo.md\` necesita moverse hacia esa voz, ajustalo (y registralo en \`decisiones.md\`).`, { phase: fase, label: 'ajuste de la guía' })
  await commit('Piloto: voz elegida', null, fase)
  // Prólogo en la voz ganadora, y los dos por el bucle completo.
  await capituloBorrador(i0, fase)
  await sh(`cp borradores/${carpeta1}/${i1}-v${voz}.md capitulos/${i1}.md`, fase, 'canónico cap-01')
  for (const id of [i0, i1]) {
    await libro(`contexto ${id}`, fase)
    const c = carpetaDe(await libro(`inventario ${id}`, fase))
    await panel(id, `capitulos/${id}.md`, `borradores/${c}/${id}-canon`, fase)
    await capituloBeta(id, `\`borradores/${c}/${id}-canon-notas-*.md\``, true, fase)
  }
  await rol('editor-estilo', 'Armá `biblia/voz-ancla.md`: unas 1.500 palabras de los mejores pasajes de `capitulos/cap-00.md` y `capitulos/cap-01.md`, tal cual. Copiá el pasaje más fuerte (150 a 250 palabras) como "Ancla de 8" en `biblia/rubrica.md`. Agregá las primeras lecciones.', { phase: fase, label: 'voz ancla' })
  await rol('editor-estructural', 'Escribí `informes/muestra.md` para Fran: las cerca de 100 mejores líneas de `capitulos/cap-00.md` y `capitulos/cap-01.md`, tal cual, y una nota corta de qué pasó en cada paso (variantes de voz, veredictos del juez, puntajes en `informes/tablero.md`).', { phase: fase, label: 'muestra' })
  await commit('Piloto terminado: voz ancla y muestra', 'Fase 2 terminada. Sigue la Fase 3 (borrador), parte-1.', fase)
}

async function borrador() {
  const fase = 'Borrador'
  phase(fase)
  const parte = A.parte
  const ids = await idsDeParte(parte, fase)
  log(`${parte}: ${ids.join(', ')}`)
  // Los dossiers corren adelantados, en paralelo; cada capítulo espera solo el suyo.
  const dossiers = {}
  for (const id of ids) {
    dossiers[id] = sh(`test -f dossiers/${id}.md && echo existe || echo falta`, fase, `dossier? ${id}`).then(r =>
      /falta/.test(r) ? rol('investigador', `Modo dossier para ${id}.`, { phase: fase, label: `dossier ${id}` }) : null)
  }
  for (const id of ids) {
    await dossiers[id]
    await capituloBorrador(id, fase)
  }
  await cierreParte(parte.startsWith('parte-') ? parte : 'parte-1', ids, fase)
}

async function alfa() {
  const fase = 'Alfa'
  phase(fase)
  await parallel([() => libro('compilar --borrador', fase), () => libro('repeticiones', fase), () => libro('siembras', fase), () => libro('tablero', fase)])
  await parallel([
    () => relevo('editor-estructural', 'diagnóstico estructural del libro completo', 'informes/estructura-libro.md', fase),
    () => relevo('abogado-del-diablo', 'agujeros de trama del libro escrito', 'informes/abogado-libro.md', fase),
    () => relevo('lector-thriller', 'leer de corrido: dónde dejarías el libro, qué adivinaste y cuándo', 'informes/lector-de-corrido.md', fase),
    () => relevo('continuidad', 'continuidad del libro completo contra cronología, glosario y quién-sabe-qué', 'informes/continuidad-libro.md', fase),
    () => rol('contador-promesas', 'Auditoría final del ledger contra el libro (`capitulos/`): ninguna promesa ABIERTA sin plan.', { phase: fase }),
    () => rol('investigador', 'Modo riesgos sobre el libro completo, Parte por Parte.', { phase: fase }),
    () => relevo('lector-sensibilidad', 'sensibilidad del libro completo', 'informes/sensibilidad-libro.md', fase),
  ])
  const plan = await rol('arquitecto', 'Consolidá `informes/plan-revision.md` a partir de los informes de la Fase 4 (`informes/estructura-libro.md`, `abogado-libro.md`, `lector-de-corrido.md`, `continuidad-libro.md`, riesgos, `informes/sensibilidad-libro.md`, auditoría del ledger). Actualizá fichas, biblia y `escaleta/orden.md` (capítulos nuevos con ID nuevo y su ficha, cortados fuera del orden). Devolvé en "cambios" la lista de cambios en orden de lectura.', { phase: fase, schema: S_CAMBIOS, label: 'plan de revisión' })
  await commit('Alfa: plan de revisión', null, fase)
  for (const c of (plan ? plan.cambios : [])) {
    if (c.tipo === 'corte') continue
    if (c.tipo === 'nuevo') { await capituloBorrador(c.id, fase); continue }
    const inv = await libro(`inventario ${c.id}`, fase)
    const carpeta = carpetaDe(inv)
    const v = await revisionDirigida(c.id, carpeta, versionDe(await libro(`nueva-version ${c.id}`, fase)),
      `Cambio del plan de revisión (\`informes/plan-revision.md\`): ${c.descripcion}`, fase)
    await parallel([() => mecanicos(c.id, carpeta, v, fase), () => especialistas(c.id, carpeta, v, fase)])
    await sh(`cp borradores/${carpeta}/${c.id}-v${v}.md capitulos/${c.id}.md`, fase, `canónico ${c.id}`)
    await rol('continuidad', `Modo 2 sobre \`capitulos/${c.id}.md\`.`, { phase: fase, label: `memoria ${c.id}` })
    await commit(`Alfa: ${c.id}: ${c.descripcion.slice(0, 50)}`, `Fase 4: aplicando el plan de revisión; último: ${c.id}.`, fase)
  }
  const v2 = await relevo('editor-estructural', 'verificar que el plan de revisión se aplicó y no rompió nada', 'informes/estructura-libro-2.md', fase)
  if (v2 && v2.graves) log(`Alfa: quedan ${v2.graves} problemas ALTA (ver informes/estructura-libro-2.md)`)
  await commit('Alfa terminada', 'Fase 4 terminada. Sigue la Fase 5 (beta), parte-1.', fase)
}

async function beta() {
  const fase = 'Beta'
  phase(fase)
  const parte = A.parte
  const ids = await idsDeParte(parte, fase)
  const CLAVE = /^cap-(00|01|99)$/ // y los que el plan marca como clave (ver abajo)
  const claves = await rol('arquitecto', `Solo lectura. De estos capítulos (${ids.join(', ')}), devolvé en "ids" los que son clave según \`escaleta/plan-general.md\`: revelación de mitad, vuelco de la Parte Cuatro, clímax.`, { phase: fase, schema: S_IDS, model: 'haiku', label: 'capítulos clave' })
  // Triage: lectura barata del panel sobre el canónico de todos los capítulos de la Parte.
  const triage = await parallel(ids.map(id => async () => {
    await libro(`contexto ${id}`, fase)
    const c = carpetaDe(await libro(`inventario ${id}`, fase))
    const p = await panel(id, `capitulos/${id}.md`, `borradores/${c}/${id}-canon`, fase)
    return { id, c, p }
  }))
  for (const t of triage.filter(Boolean)) {
    const completo = !t.p.pasa || t.p.minimo < 7 || CLAVE.test(t.id) || (claves && claves.ids.includes(t.id))
    log(`${t.id}: mínimo ${t.p.minimo}, ${completo ? 'bucle completo' : 'una revisión'}`)
    await capituloBeta(t.id, `\`borradores/${t.c}/${t.id}-canon-notas-*.md\``, completo, fase)
  }
  const n = parte.replace('parte-', '')
  await parallel([
    () => rol('lector-literario', `Epígrafes de \`epigrafes/${parte}.md\` en conjunto: \`epigrafes/${parte}-notas-literario.md\`.`, { phase: fase, schema: S_LECTOR }),
    () => rol('editor-editorial', `Epígrafes de \`epigrafes/${parte}.md\` en conjunto: \`epigrafes/${parte}-notas-editorial.md\`.`, { phase: fase, schema: S_LECTOR }),
  ])
  await rol('epigrafista', `Revisá \`epigrafes/${parte}.md\` según sus notas de beta (editá en el lugar).`, { phase: fase })
  await libro('repeticiones', fase)
  await commit(`Beta: ${parte} terminada`, `Fase 5: ${parte} terminada. Sigue la Parte siguiente o, tras la parte-5, el relevo posterior y la Fase 6.`, fase)
  if (parte === 'parte-5') {
    await parallel([
      () => relevo('continuidad', 'continuidad del libro completo después de la beta', 'informes/continuidad-post-beta.md', fase),
      () => relevo('editor-estructural', 'lo que las revisiones independientes rompieron entre capítulos', 'informes/estructura-post-beta.md', fase),
    ])
    await rol('arquitecto', 'Leé `informes/continuidad-post-beta.md` y `informes/estructura-post-beta.md`; para cada problema ALTA, anotá en `informes/plan-post-beta.md` el capítulo y el cambio. El orquestador lo aplica con el mecanismo del borrador.', { phase: fase })
    await commit('Beta: relevo posterior', 'Fase 5 terminada salvo `informes/plan-post-beta.md`. Sigue aplicarlo y la Fase 6.', fase)
  }
}

async function gamma() {
  const fase = 'Gamma'
  phase(fase)
  const todos = (await rol('arquitecto', 'Solo lectura. Devolvé en "ids" todos los IDs de `escaleta/orden.md`, en orden.', { phase: fase, schema: S_IDS, model: 'haiku', label: 'orden' }))
  const ids = A.ids || (todos ? todos.ids : [])
  // El pulido de un capítulo no cambia información: los capítulos van en paralelo.
  await pipeline(ids,
    async id => {
      const inv = await libro(`inventario ${id}`, fase)
      const carpeta = carpetaDe(inv)
      const base = versionDe(await libro(`nueva-version ${id}`, fase)) // copia del canónico de la beta
      const v = versionDe(await libro(`nueva-version ${id} v${base}`, fase))
      await mecanicos(id, carpeta, v, fase)
      await rol('editor-estilo', `Modo pulido sobre \`borradores/${carpeta}/${id}-v${v}.md\`. Notas: \`borradores/${carpeta}/${id}-v${v}-{tipografia,muletillas}.md\` y las notas de la beta.`, { phase: fase, label: `estilo ${id}` })
      const pct = pctDe(await libro(`diff ${id} v${base} v${v}`, fase))
      if (pct > 10) log(`${id}: el pulido cambió ${pct}%`)
      await rol('corrector', `Archivo: \`borradores/${carpeta}/${id}-v${v}.md\`. Correcciones: \`borradores/${carpeta}/${id}-v${v}-correcciones.md\`.`, { phase: fase, label: `corrector ${id}` })
      await rol('revisor-tipografia', `Archivo: \`borradores/${carpeta}/${id}-v${v}.md\`. Informe: \`borradores/${carpeta}/${id}-v${v}-tipografia-final.md\`.`, { phase: fase, schema: S_BLOQ, model: 'haiku', label: `tipografía final ${id}` })
      const g = await juzgar(id, base, v, fase)
      await sh(`cp borradores/${carpeta}/${id}-v${g}.md capitulos/${id}.md`, fase, `canónico ${id}`)
      return commit(`Gamma ${id} (v${g})`, null, fase)
    })
  const s = await libro('siembras', fase)
  if (!/^0 siembras perdidas/m.test(s)) log(`Siembras perdidas tras el pulido:\n${s}`)
  for (let n = 1; n <= 5; n++) {
    await rol('editor-estilo', `Modo pulido sobre \`epigrafes/parte-${n}.md\` (editá en el lugar).`, { phase: fase, label: `epígrafes ${n}` })
    await rol('corrector', `Archivo: \`epigrafes/parte-${n}.md\`. Correcciones: \`epigrafes/parte-${n}-correcciones.md\`.`, { phase: fase, label: `corrector epígrafes ${n}` })
  }
  await rol('investigador', 'Modo nota histórica.', { phase: fase })
  await rol('editor-estilo', 'Modo pulido sobre `capitulos/nota-del-autor.md` (editá en el lugar).', { phase: fase })
  await rol('corrector', 'Archivo: `capitulos/nota-del-autor.md`.', { phase: fase })
  await libro('repeticiones', fase)
  await rol('editor-estilo', 'Leé `informes/repeticiones.md`. Corregí con Edit en `capitulos/` cada tic por encima del umbral y cada imagen repetida entre capítulos sin intención (cambios mínimos; anotalos en `informes/repeticiones-corregidas.md`).', { phase: fase, label: 'repeticiones' })
  await rol('lector-thriller', 'Prueba de la contratapa: leé solo `biblia/nucleo.md` (como contratapa), `capitulos/cap-00.md` y `capitulos/cap-01.md`, como en una librería. ¿Te lo llevás? Escribí `informes/prueba-contratapa.md`.', { phase: fase, schema: S_LECTOR })
  await commit('Gamma: capítulos pulidos', null, fase)
  await sh('which pandoc || brew install pandoc', fase, 'pandoc')
  await libro('compilar', fase)
  await parallel(['parte-1', 'parte-2', 'parte-3', 'parte-4', 'parte-5'].map(p => () =>
    rol('corrector', `Modo maqueta, tramo ${p} (con el prólogo si es parte-1; con el epílogo y la nota del autor si es parte-5) de \`manuscrito/anomalia.md\`. Corregí en \`capitulos/\` y \`epigrafes/\`, no en el manuscrito.`, { phase: fase, label: `maqueta ${p}` })))
  await libro('compilar', fase)
  await parallel([
    () => relevo('lector-literario', 'lectura final: solo erratas, repeticiones y frases flojas; listá cada una con cita y capítulo', 'informes/lectura-final-literario.md', fase),
    () => relevo('editor-editorial', 'lectura final: solo marcas de IA y repeticiones; listá cada una con cita y capítulo', 'informes/lectura-final-editorial.md', fase),
  ])
  await rol('corrector', 'Aplicá en `capitulos/` lo que listan `informes/lectura-final-literario.md` y `informes/lectura-final-editorial.md` que sea errata o repetición (lo demás, anotalo).', { phase: fase, label: 'correcciones finales' })
  await libro('compilar', fase)
  await libro('tablero', fase)
  await rol('editor-estructural', 'Escribí `informes/final.md` para Fran: tablero, decisiones, riesgos con personas reales, puntajes por capítulo, qué revisaría primero.', { phase: fase, label: 'informe final' })
  await commit('Libro terminado', 'Libro terminado: manuscrito/anomalia.md. Ver informes/final.md.', fase)
}

// ===========================================================================
const FASES = { investigacion, diseno, piloto, borrador, alfa, beta, gamma }
if (!FASES[A.fase]) throw new Error(`args.fase debe ser una de: ${Object.keys(FASES).join(', ')}`)
if ((A.fase === 'borrador' || A.fase === 'beta') && !A.parte) throw new Error('borrador y beta necesitan args.parte (parte-1 … parte-5)')
await FASES[A.fase]()
return { fase: A.fase, parte: A.parte || null, ultimoCommit: await cadena }
