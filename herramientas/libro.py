#!/usr/bin/env python3
"""Herramientas de libro para Anomalía. No juzgan prosa: cuentan, comparan, arman y ordenan.

Uso: python3 herramientas/libro.py COMANDO [args]

  tablero                     → informes/tablero.md (estado, palabras vs objetivo, mejor versión, puntajes)
  inventario ID               qué archivos existen por versión, qué revisiones faltan, juicios
  contexto ID                 → .trabajo/contexto-previo-ID.md (resúmenes de los capítulos anteriores)
  nueva-version ID [vX]       copia el canónico (o vX) a la versión siguiente e imprime la ruta
  diff ID vX vY               porcentaje de palabras cambiadas entre dos versiones
  juicio ID vX vY             prepara un juicio a ciegas en .trabajo/juicio-ID-vX-vY/ (dos rondas, orden invertido)
  veredicto ID vX vY          lee los veredictos de las dos rondas, decide, ensambla por pasajes y
                              escribe borradores/<carpeta>/ID-juez-vX-vY.md con GANADOR
  sabe ID [personaje]         qué sabe cada personaje antes del capítulo ID (de quien-sabe-que.md)
  siembras                    verifica que la frase ancla de cada promesa del ledger siga en el texto
  repeticiones                → informes/repeticiones.md (frases repetidas entre capítulos y tics)
  compilar [--borrador]       → manuscrito/anomalia.md; falla si falta un capítulo cerrado
                              (con --borrador usa la mejor versión de los que no están cerrados)

Identidad y orden: cada capítulo tiene un ID estable (cap-00, cap-17, cap-17b, cap-99).
El orden de lectura sale de escaleta/orden.md (una línea por ID) o, si no existe, del orden natural de los IDs.
"""
import difflib
import json
import random
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TRABAJO = RAIZ / ".trabajo"
RX_ID = r"cap-\d+[a-z]?"
REVISIONES = ["notas-thriller", "notas-literario", "notas-editorial", "continuidad", "sistema",
              "hechos", "tipografia", "muletillas"]
NOMBRES_PARTE = {
    "prologo": "Prólogo", "parte-1": "Parte Uno", "parte-2": "Parte Dos", "parte-3": "Parte Tres",
    "parte-4": "Parte Cuatro", "parte-5": "Parte Cinco", "epilogo": "Epílogo",
}
STOP = set("""a al algo ante antes así aun aún bajo bien cada casi como con contra cual cuando de del desde donde
el él ella ellas ellos en entre era eran es esa ese eso esta este esto estaba fue ha había hace hacia hasta
hay la las le les lo los más me mi mientras muy nada ni no nos o otra otro para pero poco por porque que
qué quien se ser si sí sin sobre solo su sus también tan te tenía todo todos tras tu un una uno unos vez
y ya yo dijo""".split())


# ---------------------------------------------------------------------------
# Identidad, carpetas y versiones

def clave_natural(i):
    m = re.fullmatch(r"cap-(\d+)([a-z]?)", i)
    return (int(m.group(1)), m.group(2)) if m else (9999, i)


def carpetas():
    """{ID: carpeta} según escaleta; si no hay ficha, según borradores."""
    res = {}
    for f in (RAIZ / "escaleta").glob("*/cap-*.md"):
        if re.fullmatch(RX_ID + r"\.md", f.name):
            res[f.stem] = f.parent.name
    for f in (RAIZ / "borradores").glob("*/cap-*-v*.md"):
        m = re.match(rf"({RX_ID})-v\d+\.md$", f.name)
        if m and m.group(1) not in res:
            res[m.group(1)] = f.parent.name
    return res


def orden():
    f = RAIZ / "escaleta" / "orden.md"
    if f.exists():
        return re.findall(rf"^\s*[-*]?\s*({RX_ID})\b", f.read_text(encoding="utf-8"), re.M)
    return sorted(carpetas(), key=clave_natural)


def carpeta(i):
    c = carpetas().get(i)
    if not c:
        sys.exit(f"No encuentro la carpeta de {i} (ni ficha ni borradores).")
    return c


def dir_borradores(i):
    d = RAIZ / "borradores" / carpeta(i)
    d.mkdir(parents=True, exist_ok=True)
    return d


def versiones(i):
    vs = []
    for f in dir_borradores(i).glob(f"{i}-v*.md"):
        m = re.fullmatch(rf"{i}-v(\d+)\.md", f.name)
        if m:
            vs.append(int(m.group(1)))
    return sorted(vs)


def ruta_version(i, v):
    return dir_borradores(i) / f"{i}-v{v}.md"


def mejor_version(i):
    """Ganador del juicio más reciente (el que compara la versión más alta); si no hubo juicio, la más alta."""
    juicios = []
    for f in dir_borradores(i).glob(f"{i}-juez-v*-v*.md"):
        m = re.fullmatch(rf"{i}-juez-v(\d+)-v(\d+)\.md", f.name)
        g = re.search(r"^GANADOR:\s*v(\d+)", f.read_text(encoding="utf-8"), re.M)
        if m and g:
            juicios.append((max(int(m.group(1)), int(m.group(2))), int(g.group(1))))
    if juicios:
        return max(juicios)[1]
    vs = versiones(i)
    return vs[-1] if vs else None


def texto_vigente(i):
    cerrado = RAIZ / "capitulos" / f"{i}.md"
    if cerrado.exists():
        return cerrado
    v = mejor_version(i) if carpetas().get(i) else None
    return ruta_version(i, v) if v else None


def palabras(t):
    return re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", t)


def objetivo(i):
    f = RAIZ / "escaleta" / carpetas().get(i, "") / f"{i}.md"
    if not f.exists():
        return None
    m = re.search(r"Extensi[oó]n[^\n\d]*([\d.]+)", f.read_text(encoding="utf-8"))
    return int(m.group(1).replace(".", "")) if m else None


# ---------------------------------------------------------------------------
# Tablero e inventario

def puntajes(i, v):
    res = {}
    for f in dir_borradores(i).glob(f"{i}-v{v}-notas-*.md"):
        lector = f.stem.split("-notas-")[1]
        t = f.read_text(encoding="utf-8")
        p = re.search(r"^PUNTAJES:(.*)$", t, re.M)
        d = re.search(r"^VEREDICTO:\s*(\S+)", t, re.M)
        pts = {k: int(x) for k, x in re.findall(r"(\w+)=(\d+)", p.group(1))} if p else {}
        res[lector] = (pts, d.group(1) if d else "?")
    return res


def tablero():
    filas, total = [], 0
    for i in orden():
        c = carpetas().get(i, "?")
        ficha = (RAIZ / "escaleta" / c / f"{i}.md").exists()
        dossier = (RAIZ / "dossiers" / f"{i}.md").exists()
        cerrado = (RAIZ / "capitulos" / f"{i}.md").exists()
        mejor = mejor_version(i) if c != "?" else None
        texto = texto_vigente(i)
        n = len(palabras(texto.read_text(encoding="utf-8"))) if texto else 0
        total += n
        obj = objetivo(i)
        ratio = f"{n / obj:.0%}" if obj and n else ""
        alerta = " ⚠" if obj and n and n < 0.8 * obj else ""
        pts = []
        if mejor:
            for lector, (p, ver) in sorted(puntajes(i, mejor).items()):
                pts.append(f"{lector}: {' '.join(f'{k[:3]}{x}' for k, x in p.items())} {ver}")
        filas.append(f"| {i} | {NOMBRES_PARTE.get(c, c)} | {'✓' if ficha else ''} | {'✓' if dossier else ''} "
                     f"| {len(versiones(i)) if c != '?' else 0} | {f'v{mejor}' if mejor else ''} | {'✓' if cerrado else ''} "
                     f"| {n or ''} | {obj or ''} | {ratio}{alerta} | {'; '.join(pts)} |")
    salida = RAIZ / "informes" / "tablero.md"
    salida.parent.mkdir(exist_ok=True)
    salida.write_text(
        "# Tablero\n\nGenerado por `herramientas/libro.py tablero`. ⚠ = menos del 80 % de la extensión objetivo.\n\n"
        f"**Palabras totales:** {total}\n\n"
        "| ID | parte | ficha | dossier | versiones | mejor | cerrado | palabras | objetivo | % | puntajes de la mejor versión |\n"
        "|---|---|---|---|---|---|---|---|---|---|---|\n" + "\n".join(filas) + "\n", encoding="utf-8")
    print(f"informes/tablero.md · {len(filas)} capítulos · {total} palabras")


def inventario(i):
    c = carpeta(i)
    print(f"{i} ({c})")
    print(f"  ficha: {'sí' if (RAIZ / 'escaleta' / c / f'{i}.md').exists() else 'NO'} · "
          f"dossier: {'sí' if (RAIZ / 'dossiers' / f'{i}.md').exists() else 'NO'} · "
          f"cerrado: {'sí' if (RAIZ / 'capitulos' / f'{i}.md').exists() else 'no'} · "
          f"resumen: {'sí' if (RAIZ / 'resumenes' / f'{i}.md').exists() else 'no'} · objetivo: {objetivo(i)}")
    for extra in ("plan", "problemas"):
        if (dir_borradores(i) / f"{i}-{extra}.md").exists():
            print(f"  {i}-{extra}.md existe")
    for v in versiones(i):
        n = len(palabras(ruta_version(i, v).read_text(encoding="utf-8")))
        hay = [r for r in REVISIONES if (dir_borradores(i) / f"{i}-v{v}-{r}.md").exists()]
        falta = [r for r in REVISIONES if r not in hay]
        cambios = " · cambios.md" if (dir_borradores(i) / f"{i}-v{v}-cambios.md").exists() else ""
        print(f"  v{v}: {n} palabras{cambios}\n    revisiones: {', '.join(hay) or '-'}\n    faltan: {', '.join(falta) or '-'}")
    for f in sorted(dir_borradores(i).glob(f"{i}-juez-*.md")):
        g = re.search(r"^GANADOR:.*$", f.read_text(encoding="utf-8"), re.M)
        print(f"  {f.name}: {g.group(0) if g else 'sin GANADOR'}")
    print(f"  mejor versión: v{mejor_version(i)}")


def contexto(i):
    ids = orden()
    if i not in ids:
        sys.exit(f"{i} no está en el orden de lectura.")
    partes = []
    for j in ids[:ids.index(i)]:
        f = RAIZ / "resumenes" / f"{j}.md"
        if f.exists():
            partes.append(f"# {j}\n\n" + f.read_text(encoding="utf-8").strip())
    TRABAJO.mkdir(exist_ok=True)
    salida = TRABAJO / f"contexto-previo-{i}.md"
    salida.write_text("\n\n".join(partes) + "\n", encoding="utf-8")
    print(salida.relative_to(RAIZ))


# ---------------------------------------------------------------------------
# Versiones, diff y juicio

def nueva_version(i, desde=None):
    vs = versiones(i)
    nueva = (vs[-1] if vs else 0) + 1
    if desde:
        origen = ruta_version(i, int(desde.lstrip("v")))
    else:
        cerrado = RAIZ / "capitulos" / f"{i}.md"
        origen = cerrado if cerrado.exists() else (ruta_version(i, mejor_version(i)) if vs else None)
    if not origen or not origen.exists():
        sys.exit(f"No hay texto de origen para {i}.")
    destino = ruta_version(i, nueva)
    shutil.copyfile(origen, destino)
    print(destino.relative_to(RAIZ))


def proporcion_cambiada(a, b):
    wa, wb = a.split(), b.split()
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    iguales = sum(bl.size for bl in sm.get_matching_blocks())
    return 1 - iguales / max(len(wa), len(wb), 1)


def diff(i, va, vb):
    a = ruta_version(i, int(va.lstrip("v"))).read_text(encoding="utf-8")
    b = ruta_version(i, int(vb.lstrip("v"))).read_text(encoding="utf-8")
    p = proporcion_cambiada(a, b)
    print(f"{i} {va}→{vb}: {p:.0%} de palabras cambiadas · {len(a.split())} → {len(b.split())} palabras")


def parrafos(t):
    return [p.strip() for p in re.split(r"\n\s*\n", t.strip()) if p.strip()]


def hunks(a, b):
    """Pasajes (grupos de párrafos) que difieren entre a y b: [(i1, i2, j1, j2)]."""
    pa, pb = parrafos(a), parrafos(b)
    sm = difflib.SequenceMatcher(None, pa, pb, autojunk=False)
    return pa, pb, [(i1, i2, j1, j2) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]


def juicio(i, va, vb):
    xa, xb = int(va.lstrip("v")), int(vb.lstrip("v"))
    a = ruta_version(i, xa).read_text(encoding="utf-8")
    b = ruta_version(i, xb).read_text(encoding="utf-8")
    pa, pb, hs = hunks(a, b)
    d = TRABAJO / f"juicio-{i}-v{xa}-v{xb}"
    d.mkdir(parents=True, exist_ok=True)
    primera = random.choice([(xa, xb), (xb, xa)])
    clave = {"ronda-1": {"A": primera[0], "B": primera[1]}, "ronda-2": {"A": primera[1], "B": primera[0]},
             "hunks": {}}
    textos = {xa: a, xb: b}
    trozos = {xa: lambda h: pa[h[0]:h[1]], xb: lambda h: pb[h[2]:h[3]]}
    for r in (1, 2):
        rd = d / f"ronda-{r}"
        rd.mkdir(exist_ok=True)
        k = clave[f"ronda-{r}"]
        (rd / "texto-A.md").write_text(textos[k["A"]], encoding="utf-8")
        (rd / "texto-B.md").write_text(textos[k["B"]], encoding="utf-8")
        lineas = [f"# Pasajes que difieren ({len(hs)})\n",
                  "Para cada pasaje, elegí A o B (o IGUAL). El resto del texto es idéntico.\n"]
        for n, h in enumerate(hs, 1):
            hid = f"H{n:02d}"
            if r == 1:
                clave["hunks"][hid] = random.choice([(xa, xb), (xb, xa)])
            orden_h = clave["hunks"][hid] if r == 1 else clave["hunks"][hid][::-1]
            contexto_previo = (pa[h[0] - 1] if h[0] > 0 else "(inicio del capítulo)")
            lineas.append(f"## {hid}\n\nContexto anterior:\n\n> {contexto_previo[:400]}\n")
            for etiqueta, x in zip("AB", orden_h):
                cuerpo = "\n\n".join(trozos[x](h)) or "(pasaje eliminado)"
                lineas.append(f"**{etiqueta}:**\n\n{cuerpo}\n")
        (rd / "pasajes.md").write_text("\n".join(lineas), encoding="utf-8")
    (d / "clave.json").write_text(json.dumps(clave), encoding="utf-8")
    print(f"{d.relative_to(RAIZ)}/ronda-1 y ronda-2 · {len(hs)} pasajes distintos · "
          f"{proporcion_cambiada(a, b):.0%} cambiado\n"
          f"El juez escribe ronda-N/veredicto.md con líneas `GANADOR: A|B|EMPATE` y `H01: A|B|IGUAL`.")


def veredicto(i, va, vb):
    xa, xb = int(va.lstrip("v")), int(vb.lstrip("v"))
    vieja, nueva = min(xa, xb), max(xa, xb)
    d = TRABAJO / f"juicio-{i}-v{xa}-v{xb}"
    clave = json.loads((d / "clave.json").read_text(encoding="utf-8"))
    global_, por_hunk = [], defaultdict(list)
    for r in (1, 2):
        t = (d / f"ronda-{r}" / "veredicto.md").read_text(encoding="utf-8")
        k = clave[f"ronda-{r}"]
        g = re.search(r"^GANADOR:\s*(A|B|EMPATE)", t, re.M)
        global_.append(k[g.group(1)] if g and g.group(1) != "EMPATE" else None)
        for hid, x in re.findall(r"^(H\d+):\s*(A|B|IGUAL)", t, re.M):
            orden_h = clave["hunks"][hid] if r == 1 else clave["hunks"][hid][::-1]
            por_hunk[hid].append(None if x == "IGUAL" else orden_h["AB".index(x)])
    # Un pasaje nuevo entra solo si gana en las dos rondas.
    a = ruta_version(i, xa).read_text(encoding="utf-8")
    b = ruta_version(i, xb).read_text(encoding="utf-8")
    pv, pn = (parrafos(a), parrafos(b)) if xa == vieja else (parrafos(b), parrafos(a))
    sm = difflib.SequenceMatcher(None, pv, pn, autojunk=False)
    resultado, n, aceptados = [], 0, []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            resultado += pv[i1:i2]
            continue
        n += 1
        hid = f"H{n:02d}"
        if por_hunk.get(hid) == [nueva, nueva]:
            resultado += pn[j1:j2]
            aceptados.append(hid)
        else:
            resultado += pv[i1:i2]
    consistente = global_[0] == global_[1] and global_[0] is not None
    if not n:
        ganador, margen, nota = vieja, "empate", "las versiones son idénticas"
    elif len(aceptados) == n:
        ganador, margen, nota = nueva, "pasajes", "todos los pasajes nuevos ganaron en las dos rondas"
    elif not aceptados:
        ganador, margen, nota = vieja, "pasajes", "ningún pasaje nuevo ganó en las dos rondas"
    else:
        destino_v = versiones(i)[-1] + 1
        ruta_version(i, destino_v).write_text("\n\n".join(resultado) + "\n", encoding="utf-8")
        ganador, margen = destino_v, "ensamblada"
        nota = f"v{destino_v} ensamblada: pasajes nuevos aceptados {', '.join(aceptados)} de {n}"
    salida = dir_borradores(i) / f"{i}-juez-v{xa}-v{xb}.md"
    salida.write_text(
        f"# Juicio {i} v{xa} vs v{xb}\n\n"
        f"- Veredicto global ronda 1: {'v' + str(global_[0]) if global_[0] else 'empate'}; "
        f"ronda 2: {'v' + str(global_[1]) if global_[1] else 'empate'} "
        f"({'consistente' if consistente else 'inconsistente: sesgo de posición o diferencia mínima'}).\n"
        f"- Pasajes: {n}; nuevos aceptados (ganaron en las dos rondas): {', '.join(aceptados) or 'ninguno'}.\n"
        f"- {nota}.\n\nRegresiones y razones: ver `.trabajo/juicio-{i}-v{xa}-v{xb}/ronda-*/veredicto.md`.\n\n"
        f"GANADOR: v{ganador}\nMARGEN: {margen}\n", encoding="utf-8")
    print(f"{salida.relative_to(RAIZ)} · GANADOR v{ganador} ({nota})")


# ---------------------------------------------------------------------------
# Memoria: quién sabe qué y siembras

def tabla(md):
    """Filas de la primera tabla markdown como dicts por encabezado."""
    filas, cab = [], None
    for l in md.splitlines():
        if not l.strip().startswith("|"):
            continue
        celdas = [c.strip() for c in l.strip().strip("|").split("|")]
        if cab is None:
            cab = [c.lower() for c in celdas]
        elif not re.fullmatch(r"[-:\s|]+", l.strip()):
            filas.append(dict(zip(cab, celdas)))
    return filas


def sabe(i, personaje=None):
    ids = orden()
    hasta = ids.index(i) if i in ids else len(ids)
    previos = set(ids[:hasta])
    for f in tabla((RAIZ / "quien-sabe-que.md").read_text(encoding="utf-8")):
        cap = re.search(RX_ID, " ".join(f.values()))
        if cap and cap.group(0) in previos and (not personaje or personaje.lower() in f.get("personaje", "").lower()):
            print(" | ".join(f.values()))


def siembras():
    filas = tabla((RAIZ / "ledger.md").read_text(encoding="utf-8"))
    if not filas or not any("ancla" in k for k in filas[0]):
        sys.exit("El ledger no tiene columna «ancla».")
    col = next(k for k in filas[0] if "ancla" in k)
    faltan = 0
    for f in filas:
        anclas = re.findall(r"«([^»]+)»", f.get(col, ""))
        caps = re.findall(RX_ID, f.get("capítulo de siembra", ""))
        for ancla in anclas:
            textos = [texto_vigente(c) for c in caps if texto_vigente(c)]
            if textos and not any(ancla.lower() in t.read_text(encoding="utf-8").lower() for t in textos):
                faltan += 1
                print(f"FALTA {list(f.values())[0][:60]} · «{ancla}» no está en {', '.join(caps)}")
    print(f"{faltan} siembras perdidas")


# ---------------------------------------------------------------------------
# Repeticiones y compilación

TICS = {"acaso": 4, "quizá": 4, "apenas": 6, "harto": 2, "otrora": 1, "sendos": 1, "sendas": 1, "columbrar": 1,
        "columbró": 1, "herrumbre": 1, "umbral": 2, "crepúsculo": 1, "minucioso": 1, "minuciosa": 1, "vasto": 1,
        "vasta": 1, "ínfimo": 1, "ínfima": 1, "exacto": 2, "exacta": 2, "indescifrable": 1, "pertinaz": 1,
        "lóbrego": 1, "lóbrega": 1, "aciago": 1}
FRASES_TIC = ["no sin", "no ignoraba", "no es imposible", "a la sazón", "antes bien"]


def repeticiones():
    textos = {i: texto_vigente(i).read_text(encoding="utf-8") for i in orden() if texto_vigente(i)}
    epis = epigrafes()
    if epis:
        textos["epígrafes"] = "\n".join(epis.values())
    if not textos:
        sys.exit("No hay capítulos todavía.")
    total, conteo, ngramas = 0, Counter(), defaultdict(lambda: defaultdict(int))
    tics_por_cap = defaultdict(dict)
    for i, t in textos.items():
        ws = palabras(t)
        total += len(ws)
        bajas = [w.lower() for w in ws]
        conteo.update(bajas)
        c = Counter(bajas)
        for w in TICS:
            if c[w] > 1:
                tics_por_cap[i][w] = c[w]
        for k in (3, 4, 5):
            for j in range(len(ws) - k + 1):
                g = ws[j:j + k]
                contenido = [w for w in g if w.lower() not in STOP]
                if len(contenido) >= 2 and not all(w[0].isupper() for w in contenido):
                    ngramas[" ".join(w.lower() for w in g)][i] += 1
    lin = ["# Repeticiones en el libro\n", f"Textos analizados: {len(textos)}. Palabras: {total}.\n",
           "## Frases repetidas entre capítulos\n",
           "Grupos de 3 a 5 palabras en 2 o más textos y 3 o más veces en total (sin nombres propios).\n"]
    cands = sorted(((sum(c.values()), g, c) for g, c in ngramas.items() if len(c) >= 2 and sum(c.values()) >= 3),
                   key=lambda x: (-x[0], -len(x[1])))
    vistos = []
    for tot, g, c in cands:
        if any(g in v or v in g for _, v in vistos if _ >= tot):
            continue
        vistos.append((tot, g))
        lin.append(f"- «{g}»: {tot} veces ({', '.join(f'{i}×{x}' if x > 1 else i for i, x in c.items())})")
        if len(vistos) >= 150:
            break
    lin.append("\n## Tics del registro culto en el libro (cada 10.000 palabras, contra umbral)\n")
    for w, umbral in TICS.items():
        tasa = 10000 * conteo[w] / total
        if tasa > umbral:
            lin.append(f"- **{w}**: {conteo[w]} ({tasa:.1f}; umbral {umbral})")
    unido = " ".join(t.lower() for t in textos.values())
    for f in FRASES_TIC:
        x = len(re.findall(rf"\b{f}\b", unido))
        if 10000 * x / total > 2:
            lin.append(f"- **{f}**: {x}")
    lin.append("\n## Palabras del registro culto repetidas dentro de un mismo capítulo (máximo 1)\n")
    for i, d in tics_por_cap.items():
        lin.append(f"- {i}: " + ", ".join(f"{w}×{x}" for w, x in d.items()))
    lin.append("\n## Gestos en el libro entero\n")
    for w in ["asintió", "suspiró", "sonrió", "frunció", "tragó", "encogió", "parpadeó", "carraspeó"]:
        lin.append(f"- {w}: {conteo[w]}")
    salida = RAIZ / "informes" / "repeticiones.md"
    salida.parent.mkdir(exist_ok=True)
    salida.write_text("\n".join(lin) + "\n", encoding="utf-8")
    print(f"informes/repeticiones.md · {len(vistos)} frases repetidas")


def epigrafes():
    res = {}
    for f in sorted((RAIZ / "epigrafes").glob("parte-*.md")):
        if f.stem.endswith("pistas"):
            continue
        partes = re.split(rf"^##\s+({RX_ID})\s*$", f.read_text(encoding="utf-8"), flags=re.M)
        for k in range(1, len(partes), 2):
            res[partes[k]] = partes[k + 1].strip()
    return res


def compilar(borrador=False):
    ids, epis = orden(), epigrafes()
    faltan = [i for i in ids if not (RAIZ / "capitulos" / f"{i}.md").exists()]
    if faltan and not borrador:
        sys.exit(f"Faltan capítulos cerrados: {', '.join(faltan)}. Usá --borrador para compilar igual.")
    salida, parte_actual = ["% Anomalía\n"], None
    for i in ids:
        f = texto_vigente(i)
        if not f:
            continue
        c = carpetas().get(i, "")
        if c != parte_actual and c.startswith("parte-"):
            salida.append(f"\n# {NOMBRES_PARTE[c]}\n")
        parte_actual = c
        lineas = f.read_text(encoding="utf-8").strip().split("\n")
        if lineas[0].startswith("#"):
            titulo, cuerpo = lineas[0].lstrip("# ").strip(), "\n".join(lineas[1:]).strip()
        else:
            titulo, cuerpo = NOMBRES_PARTE.get(c, i), "\n".join(lineas)
        salida.append(f"\n## {titulo}\n")
        if i in epis:
            salida.append("\n".join("> " + l if l.strip() else ">" for l in epis[i].split("\n")) + "\n")
        salida.append(cuerpo + "\n")
    destino = RAIZ / "manuscrito" / "anomalia.md"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text("\n".join(salida), encoding="utf-8")
    print(f"manuscrito/anomalia.md{' (borrador: ' + ', '.join(faltan) + ' sin cerrar)' if faltan else ''}")
    if shutil.which("pandoc"):
        import subprocess
        for ext in (".epub", ".docx"):
            subprocess.run(["pandoc", str(destino), "-o", str(destino.with_suffix(ext))], check=True)
            print(f"manuscrito/anomalia{ext}")


if __name__ == "__main__":
    a = sys.argv[1:]
    cmds = {
        "tablero": (0, tablero), "inventario": (1, inventario), "contexto": (1, contexto),
        "nueva-version": (1, nueva_version), "diff": (3, diff), "juicio": (3, juicio),
        "veredicto": (3, veredicto), "sabe": (1, sabe), "siembras": (0, siembras),
        "repeticiones": (0, repeticiones), "compilar": (0, compilar),
    }
    if not a or a[0] not in cmds:
        print(__doc__)
        sys.exit(2)
    nombre, args = a[0], a[1:]
    if nombre == "compilar":
        compilar("--borrador" in args)
    elif len(args) < cmds[nombre][0]:
        print(__doc__)
        sys.exit(2)
    else:
        cmds[nombre][1](*args)
