#!/usr/bin/env python3
"""Herramientas de libro para Anomalía. No juzgan prosa: cuentan, miden, comparan, arman y ordenan.

Uso: python3 herramientas/libro.py COMANDO [args]

Cada comando imprime su salida para humanos y, como ÚLTIMA línea, un objeto JSON compacto con el
prefijo `JSON: `. Sale con 0 si anduvo y con otro código si falló (el motivo va impreso y en
`{"error": ...}`).

Orden y estado
  ids PARTE|todos               IDs de la Parte en orden de lectura (prólogo con parte-1, epílogo con parte-5)
  inventario ID                 ficha, dossier, versiones, revisiones, juicios, mejor versión, pasos de cierre
  estado-paso ID PASO           ¿existe la salida del paso? (dossier, v1, mecanico-vX, continuidad-vX,
                                hechos-vX, notas-vX, juicio-vX-vY, cerrado, resumen, sabe, ledger,
                                estado-hilos, lecciones)
  marcar ID PASO                deja el marcador .trabajo/hecho/ID-PASO (pasos de cierre sin archivo propio)
  fase-lista NOMBRE             ¿existe informes/fase-<n>-NOMBRE.md?
  bitacora "mensaje"            agrega una línea con fecha y hora a informes/bitacora.md
  estado                        → estado.md, generado desde los archivos
  tablero                       → informes/tablero.md (versiones, palabras, deriva, puntajes, pendientes)

Versiones y juicio
  nueva-version ID [vX]         copia el canónico (o la mejor versión, o vX) a la versión siguiente
  diff ID vX vY                 proporción de palabras cambiadas
  juicio ID vX vY [--global]    prepara el juicio a ciegas en .trabajo/juicio-ID-vX-vY/ (borra el anterior)
  veredicto ID vX vY [--global] [--corte] [--nueva] lee los veredictos, decide, ensambla y escribe borradores/<c>/ID-juez-vX-vY.md
                                (--corte: un pasaje con rondas divididas entra si lo nuevo es más corto;
                                 --nueva: un pasaje con rondas divididas entra siempre: vuelta que aplica notas de Fran)
  cerrar ID vX                  copia vX a capitulos/ID.md, verifica la copia y lo anota en la bitácora
  versiones-finales             → informes/versiones-finales.md (versión, palabras y huella de cada capítulo)

Memoria y contexto
  contexto ID                   → .trabajo/contexto-previo-ID.md (resúmenes, estado de hilos, sabe, siembras, voces)
  sabe ID [personaje]           qué saben los personajes antes de ID (columna «lo aprende en») → .trabajo/sabe-ID.md
  siembras                      anclas del ledger en el texto (capítulos y epígrafes) y densidad → informes/siembras.md

Medidas (informan a los agentes; nunca bloquean)
  metricas [ID]                 deriva por capítulo contra la media del libro y la referencia humana → informes/metricas.md
  repeticiones                  ecos entre capítulos, léxico §1.2, cautelas, símiles, imágenes, marcas, gestos
  citas INFORME TEXTO           ¿están en el texto las citas de 6 o más palabras del informe?
  verificar-relevo NOTAS PARTE  ¿las líneas LEIDOS: del relevo cubren todos los capítulos de la Parte?
  nombres                       pares de nombres demasiado parecidos (personajes y glosario)
  bordes                        → informes/bordes.md (títulos, primer y último párrafo de cada capítulo)
  preguntas                     → informes/preguntas-para-fran.md (NO VERIFICADO, DUDA, PROPUESTA, pendientes)

Manuscrito
  compilar [--borrador]         → manuscrito/anomalia.md (portada, créditos, índice, Partes, epígrafes,
                                capítulos, nota del autor, personajes). Sin --borrador falla si falta algo.
                                Título: la línea ELEGIDA de escaleta/alternativas/titulo.md (o una línea
                                `TÍTULO: ...` en decisiones.md, que manda). Créditos: capitulos/creditos.md si existe.

Juicio global (voces): si las dos rondas no coinciden, veredicto devuelve {"ganador": null, "desempate": true}
con código 0; un tercer juez escribe ronda-3/veredicto.md (A o B) y se vuelve a correr veredicto --global.

Identidad y orden: cada capítulo tiene un ID estable (cap-00, cap-17, cap-17b, cap-99). El orden de lectura
sale de escaleta/orden.md (líneas sueltas, listas, listas numeradas, tablas o IDs entre acentos graves; se
ignoran las líneas con «cortado» y las secciones de cortados).
"""
import difflib
import hashlib
import json
import math
import random
import re
import shutil
import sys
import traceback
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TRABAJO = RAIZ / ".trabajo"
HECHO = TRABAJO / "hecho"
RX_ID = r"cap-\d+[a-z]?"
RX_CARPETA = r"prologo|epilogo|parte-\d+"
REVISIONES = ["notas-thriller", "notas-literario", "notas-editorial", "continuidad", "hechos", "mecanico"]
NOTAS = ["notas-thriller", "notas-literario", "notas-editorial"]
NOMBRES_PARTE = {
    "prologo": "Prólogo", "parte-1": "Parte Uno", "parte-2": "Parte Dos", "parte-3": "Parte Tres",
    "parte-4": "Parte Cuatro", "parte-5": "Parte Cinco", "epilogo": "Epílogo",
}
FASES = (["investigacion", "diseno", "piloto"] + [f"borrador-parte-{n}" for n in range(1, 6)] + ["alfa"]
         + [f"beta-parte-{n}" for n in range(1, 6)] + ["postbeta", "gamma"])
PASOS_CIERRE = ["resumen", "sabe", "ledger", "estado-hilos", "lecciones"]
OBJETIVO_TOKENS = 25000
STOP = set("""a al algo ante antes así aun aún bajo bien cada casi como con contra cual cuando de del desde donde
el él ella ellas ellos en entre era eran es esa ese eso esta este esto estaba fue ha había hace hacia hasta
hay la las le les lo los más me mi mientras muy nada ni no nos o otra otro para pero poco por porque que
qué quien se ser si sí sin sobre solo su sus también tan te tenía todo todos tras tu un una uno unos vez
y ya yo dijo""".split())


class Fallo(Exception):
    """Error esperado: se imprime el motivo y el comando sale con código 1."""


# ---------------------------------------------------------------------------
# Utilidades de texto

def leer(p):
    return unicodedata.normalize("NFC", Path(p).read_text(encoding="utf-8"))


def escribir(p, texto):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texto, encoding="utf-8")


def rel(p):
    return str(Path(p).relative_to(RAIZ))


def no_vacio(p):
    return Path(p).is_file() and Path(p).stat().st_size > 0


def sin_tildes(s):
    """Quita tildes y diéresis (conserva la ñ); el largo del texto no cambia."""
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if ch not in "́̈̀")
    return unicodedata.normalize("NFC", s)


RX_PALABRA = re.compile(r"[^\W_]+(?:[-'’][^\W_]+)*")


def palabras(t):
    """La única forma de partir en palabras: la usan todos los conteos."""
    return RX_PALABRA.findall(t)


def contar_palabras(t):
    return len(palabras(t))


def normalizar(t):
    """Para buscar citas y anclas: sin tildes, sin mayúsculas, sin puntuación ni marcas de formato."""
    t = sin_tildes(t.replace("...", "…")).lower()
    t = re.sub(r"[^\w\s]|_", " ", t)
    return " " + re.sub(r"\s+", " ", t).strip() + " "


def esta_en(fragmento, texto_normalizado):
    f = normalizar(fragmento)
    return f.strip() != "" and f in texto_normalizado


def parrafos(t):
    return [p.strip() for p in re.split(r"\n\s*\n", t.strip()) if p.strip()]


def oraciones(t):
    t = re.sub(r"\s+", " ", t).strip()
    return [o for o in re.split(r"(?<=[.!?…])[»”\"')]*\s+(?=[^\s])", t) if palabras(o)]


def media(xs):
    return sum(xs) / len(xs) if xs else 0.0


def desvio(xs):
    if len(xs) < 2:
        return 0.0
    m = media(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def cv(xs):
    m = media(xs)
    return desvio(xs) / m if m else 0.0


def redondo(x, n=2):
    return round(x, n) if isinstance(x, float) else x


def num_version(v):
    m = re.fullmatch(r"v?(\d+)", str(v).strip())
    if not m:
        raise Fallo(f"Versión inválida: {v} (se espera vN).")
    return int(m.group(1))


# ---------------------------------------------------------------------------
# Identidad, carpetas, orden y versiones

def clave_natural(i):
    m = re.fullmatch(r"cap-(\d+)([a-z]?)", i)
    return (int(m.group(1)), m.group(2)) if m else (9999, i)


_CARPETAS = None


def carpetas():
    """{ID: carpeta} según la ficha en escaleta/; si no hay ficha, según borradores/. Se calcula una vez por corrida."""
    global _CARPETAS
    if _CARPETAS is not None:
        return _CARPETAS
    res = {}
    for f in (RAIZ / "escaleta").glob("*/cap-*.md"):
        if re.fullmatch(RX_ID + r"\.md", f.name) and re.fullmatch(RX_CARPETA, f.parent.name):
            res[f.stem] = f.parent.name
    for f in (RAIZ / "borradores").glob("*/cap-*-v*.md"):
        m = re.match(rf"({RX_ID})-v\d+\.md$", f.name)
        if m and m.group(1) not in res and re.fullmatch(RX_CARPETA, f.parent.name):
            res[m.group(1)] = f.parent.name
    _CARPETAS = res
    return res


def orden():
    """IDs en orden de lectura. Lista vacía si orden.md no tiene IDs (quien llama decide si es error)."""
    f = RAIZ / "escaleta" / "orden.md"
    if not f.exists():
        return sorted(carpetas(), key=clave_natural)
    ids, en_cortados = [], False
    for linea in leer(f).splitlines():
        s = linea.strip()
        if s.startswith("#"):
            en_cortados = bool(re.search(r"cortad|eliminad|descartad", s, re.I))
            continue
        if en_cortados or not s or re.search(r"cortad|~~", s, re.I):
            continue
        if s.startswith("|"):
            if re.fullmatch(r"[\s|:-]+", s):
                continue
            m = re.search(rf"\b({RX_ID})\b", s)
        else:
            m = re.match(rf"(?:[-*+]|\d+[.)])?\s*[*_`\[]*({RX_ID})\b", s)
        if m and m.group(1) not in ids:
            ids.append(m.group(1))
    return ids


def carpeta(i):
    c = carpetas().get(i)
    if not c:
        raise Fallo(f"No encuentro la carpeta de {i} (ni ficha en escaleta/ ni borradores).")
    return c


def dir_borradores(i, crear=False):
    d = RAIZ / "borradores" / carpeta(i)
    if crear:
        d.mkdir(parents=True, exist_ok=True)
    return d


def ruta_ficha(i):
    return RAIZ / "escaleta" / carpetas().get(i, "_") / f"{i}.md"


def ruta_canon(i):
    return RAIZ / "capitulos" / f"{i}.md"


def versiones(i):
    d = RAIZ / "borradores" / carpetas().get(i, "_")
    vs = []
    for f in d.glob(f"{i}-v*.md"):
        m = re.fullmatch(rf"{re.escape(i)}-v(\d+)\.md", f.name)
        if m:
            vs.append(int(m.group(1)))
    return sorted(vs)


def ruta_version(i, v):
    return RAIZ / "borradores" / carpeta(i) / f"{i}-v{v}.md"


def ruta_juez(i, a, b):
    a, b = sorted((a, b))
    return RAIZ / "borradores" / carpeta(i) / f"{i}-juez-v{a}-v{b}.md"


def dir_juicio(i, a, b):
    a, b = sorted((a, b))
    return TRABAJO / f"juicio-{i}-v{a}-v{b}"


def juicios(i):
    """Juicios decididos: [{"de": (a, b), "hasta": max, "ganador": n, "margen", "mtime"}]."""
    res = []
    d = RAIZ / "borradores" / carpetas().get(i, "_")
    for f in d.glob(f"{i}-juez-v*-v*.md"):
        m = re.fullmatch(rf"{re.escape(i)}-juez-v(\d+)-v(\d+)\.md", f.name)
        t = leer(f)
        g = re.search(r"^GANADOR:\s*v(\d+)", t, re.M)
        mg = re.search(r"^MARGEN:\s*(\S+)", t, re.M)
        if m and g:
            a, b = int(m.group(1)), int(m.group(2))
            res.append({"de": (a, b), "hasta": max(a, b), "ganador": int(g.group(1)),
                        "margen": mg.group(1) if mg else "?", "mtime": f.stat().st_mtime})
    return sorted(res, key=lambda j: (j["hasta"], j["mtime"]))


def juicio_pendiente(i, v):
    """¿Es v la candidata (la más alta) de un juicio preparado que todavía no tiene veredicto?"""
    for d in TRABAJO.glob(f"juicio-{i}-v*-v*"):
        m = re.fullmatch(rf"juicio-{re.escape(i)}-v(\d+)-v(\d+)", d.name)
        if m and v == max(int(m.group(1)), int(m.group(2))):
            if not ruta_juez(i, int(m.group(1)), int(m.group(2))).exists():
                return True
    return False


def mejor_version(i):
    """La mejor versión real.
    1. Si el capítulo está cerrado, la versión idéntica a capitulos/ID.md.
    2. Si no, el ganador del último juicio, salvo que haya versiones posteriores a ese juicio
       (correcciones aplicadas sobre el ganador) que no estén esperando su propio veredicto.
    3. Sin juicios, la más alta."""
    vs = versiones(i)
    if not vs:
        return None
    canon = ruta_canon(i)
    if canon.exists():
        t = leer(canon)
        iguales = [v for v in vs if leer(ruta_version(i, v)) == t]
        if iguales:
            return iguales[-1]
    js = juicios(i)
    if not js:
        return vs[-1]
    ultimo = js[-1]
    posteriores = [v for v in vs if v > ultimo["hasta"] and v != ultimo["ganador"] and not juicio_pendiente(i, v)]
    return posteriores[-1] if posteriores else ultimo["ganador"]


def texto_vigente(i):
    """Ruta del texto que vale hoy: el canónico si está cerrado; si no, la mejor versión."""
    if ruta_canon(i).exists():
        return ruta_canon(i)
    if not carpetas().get(i):
        return None
    v = mejor_version(i)
    return ruta_version(i, v) if v else None


def objetivo(i):
    """Extensión objetivo de la ficha. Acepta `**Extensión objetivo**: 3.000 palabras` y el encabezado
    `## Extensión objetivo` con la cifra en una de las líneas siguientes."""
    f = ruta_ficha(i)
    if not f.exists():
        return None
    m = re.search(r"Extensi[oó]n objetivo[^\d\n]*(?:\n[^\d\n]*){0,2}?(\d[\d.  ]*\d|\d)", leer(f), re.I)
    return int(re.sub(r"\D", "", m.group(1))) if m else None


def seccion(t, nombre):
    """Contenido de una sección de la ficha (encabezado `## Nombre` o ítem `- **Nombre**: ...`); None si no está."""
    n = sin_tildes(nombre).lower()
    lineas = t.splitlines()
    for k, linea in enumerate(lineas):
        s = sin_tildes(linea).strip().lower()
        m = re.match(r"(#+)\s*(.*)", s)
        if m and m.group(2).strip(" :*").startswith(n):
            nivel, cuerpo = len(m.group(1)), []
            for l2 in lineas[k + 1:]:
                m2 = re.match(r"(#+)\s", l2.strip())
                if m2 and len(m2.group(1)) <= nivel:
                    break
                cuerpo.append(l2)
            return "\n".join(cuerpo).strip()
        m = re.match(r"(?:[-*]\s*)?\*\*(.+?)\*\*", s)
        if m and m.group(1).strip(" :.").startswith(n):
            cuerpo = [linea.split("**", 2)[-1].lstrip(" :.")]
            for l2 in lineas[k + 1:]:
                if not l2.startswith(("  ", "\t")):
                    break
                cuerpo.append(l2)
            return "\n".join(cuerpo).strip()
    return None


SECCIONES_FICHA = ["Objetivo", "POV", "Extensión objetivo", "Escenas", "Emoción", "Respiro", "Relaciones",
                   "Promesas que siembra", "Promesas que paga", "Pistas", "Revelación", "Recordatorios",
                   "Exposición", "Apertura", "Gancho"]


def ficha_faltan(i):
    f = ruta_ficha(i)
    if not f.exists():
        return SECCIONES_FICHA[:]
    t = leer(f)
    return [s for s in SECCIONES_FICHA if seccion(t, s) is None]


def tabla(md):
    """Filas de la PRIMERA tabla markdown, como dicts con encabezados sin tildes y en minúscula."""
    filas, cab, empezo = [], None, False
    for linea in md.splitlines():
        s = linea.strip()
        if not s.startswith("|"):
            if empezo:
                break
            continue
        empezo = True
        celdas = [c.strip() for c in s.strip("|").split("|")]
        if cab is None:
            cab = [sin_tildes(c).lower() for c in celdas]
        elif not re.fullmatch(r"[-:\s|]+", s):
            filas.append(dict(zip(cab, celdas)))
    return filas


def columna(filas, *claves):
    """Nombre de la primera columna que contiene alguna de las claves."""
    if not filas:
        return None
    for k in filas[0]:
        if any(c in k for c in claves):
            return k
    return None


def id_de_celda(celda, ids_orden):
    """Primer ID de la celda; acepta «Prólogo» y «Epílogo» escritos con palabras."""
    m = re.search(RX_ID, celda)
    if m:
        return m.group(0)
    s = sin_tildes(celda).lower()
    c = carpetas()
    for palabra, carp in (("prologo", "prologo"), ("epilogo", "epilogo")):
        if palabra in s:
            de_carpeta = [j for j in ids_orden if c.get(j) == carp]
            if de_carpeta:
                return de_carpeta[0]
    return None


def pendientes_de(i):
    """Líneas no resueltas de informes/pendientes.md que mencionan el capítulo."""
    f = RAIZ / "informes" / "pendientes.md"
    if not f.exists():
        return []
    return [l.strip() for l in leer(f).splitlines()
            if re.search(rf"\b{re.escape(i)}\b", l) and not re.search(r"RESUELT|~~", l, re.I)]


def marcador(i, paso):
    return HECHO / f"{i}-{paso}"


# ---------------------------------------------------------------------------
# Comandos: orden y estado

def cmd_ids(parte):
    todos = orden()
    if parte == "todos":
        res = todos
    else:
        extra = {"parte-1": ["prologo"], "parte-5": ["epilogo"]}
        quiero = {parte, *extra.get(parte, [])}
        c = carpetas()
        res = [i for i in todos if c.get(i) in quiero]
    if not res:
        raise Fallo(f"No hay IDs para «{parte}» en escaleta/orden.md (¿orden vacío o Parte sin fichas?).")
    print(" ".join(res))
    return {"ids": res}


def paso_hecho(i, paso):
    c = carpetas().get(i)
    d = RAIZ / "borradores" / (c or "_")
    if paso == "dossier":
        return no_vacio(RAIZ / "dossiers" / f"{i}.md")
    if paso == "v1":
        return no_vacio(d / f"{i}-v1.md")
    m = re.fullmatch(r"(mecanico|continuidad|hechos|notas)-v(\d+)", paso)
    if m:
        tipo, v = m.group(1), m.group(2)
        nombres = NOTAS if tipo == "notas" else [tipo]
        return all(no_vacio(d / f"{i}-v{v}-{n}.md") for n in nombres)
    m = re.fullmatch(r"juicio-v(\d+)-v(\d+)", paso)
    if m:
        if not c:
            return False
        f = ruta_juez(i, int(m.group(1)), int(m.group(2)))
        return f.exists() and bool(re.search(r"^GANADOR:\s*v\d+", leer(f), re.M))
    if paso == "cerrado":
        return no_vacio(ruta_canon(i))
    if paso not in PASOS_CIERRE:
        raise Fallo(f"Paso desconocido: {paso}.")
    if marcador(i, paso).exists():
        return True
    if paso == "resumen":
        return no_vacio(RAIZ / "resumenes" / f"{i}.md")
    if paso == "estado-hilos":
        return no_vacio(RAIZ / "escaleta" / "estado-hilos" / f"{i}.md")
    if paso == "sabe":
        f = RAIZ / "quien-sabe-que.md"
        filas = tabla(leer(f)) if f.exists() else []
        col = columna(filas, "aprende")
        return bool(col) and any(id_de_celda(fl.get(col, ""), orden()) == i for fl in filas)
    if paso == "ledger":
        f = RAIZ / "ledger.md"
        filas = tabla(leer(f)) if f.exists() else []
        col_s, col_a = columna(filas, "siembra"), columna(filas, "ancla")
        if not (col_s and col_a):
            return False
        mias = [fl for fl in filas if i in re.findall(RX_ID, fl.get(col_s, ""))]
        return bool(mias) and all(fl.get(col_a, "").strip(" -—") for fl in mias)
    return False  # lecciones: solo con marcador


def cmd_estado_paso(i, paso):
    hecho = paso_hecho(i, paso)
    print(f"{i} {paso}: {'hecho' if hecho else 'falta'}")
    return {"hecho": hecho}


def cmd_marcar(i, paso):
    if paso not in PASOS_CIERRE:
        raise Fallo(f"Solo se marcan pasos de cierre: {', '.join(PASOS_CIERRE)}.")
    escribir(marcador(i, paso), datetime.now().isoformat(timespec="seconds") + "\n")
    print(f"{rel(marcador(i, paso))}")
    return {"ok": True}


def clave_fase(s):
    return sin_tildes(s).lower().replace("ñ", "n").strip()


def marcas_de_fase():
    """{nombre normalizado: ruta} de los informes informes/fase-<n>-<nombre>.md."""
    res = {}
    for f in (RAIZ / "informes").glob("fase-*.md"):
        m = re.fullmatch(r"fase-(?:[^-]+-)?(.+)\.md", f.name)
        if m:
            res[clave_fase(m.group(1))] = f
    return res


def cmd_fase_lista(nombre):
    nombre_n = clave_fase(nombre)
    rutas = [f for f in (RAIZ / "informes").glob("fase-*.md")
             if re.fullmatch(rf"fase-(?:[^-]+-)?{re.escape(nombre_n)}\.md", clave_fase(f.name))]
    lista = bool(rutas) and no_vacio(rutas[0])
    print(f"fase {nombre}: {'terminada (' + rel(rutas[0]) + ')' if lista else 'sin marcador de fin'}")
    return {"lista": lista, "ruta": rel(rutas[0]) if rutas else None}


def bitacora(msg):
    f = RAIZ / "informes" / "bitacora.md"
    if not f.exists():
        escribir(f, "# Bitácora\n\nUna línea por evento. La escribe `herramientas/libro.py bitacora`.\n\n")
    msg = re.sub(r"\s+", " ", msg).strip()
    linea = f"- {datetime.now().strftime('%Y-%m-%d %H:%M')} · {msg}\n"
    with f.open("a", encoding="utf-8") as h:
        h.write(linea)
    return linea.strip()


def cmd_bitacora(*msg):
    texto = " ".join(msg).strip()
    if not texto:
        raise Fallo("Falta el mensaje.")
    print(bitacora(texto))
    return {"ok": True}


def cmd_estado():
    ids = orden()
    marcas = marcas_de_fase()
    hechas = [f for f in FASES if f in marcas]
    ultima = max(marcas.items(), key=lambda kv: kv[1].stat().st_mtime)[0] if marcas else None
    pos = max((FASES.index(f) for f in hechas), default=-1)
    siguiente = FASES[pos + 1] if pos + 1 < len(FASES) else None
    cerrados = [i for i in ids if ruta_canon(i).exists()]
    abiertos = [i for i in ids if not ruta_canon(i).exists()]
    total_palabras = sum(contar_palabras(leer(texto_vigente(i))) for i in ids if texto_vigente(i))
    con_pend = [i for i in cerrados if pendientes_de(i)]
    bit = RAIZ / "informes" / "bitacora.md"
    ultimas = [l for l in leer(bit).splitlines() if l.startswith("- ")][-8:] if bit.exists() else []
    preg = RAIZ / "informes" / "preguntas-para-fran.md"
    n_preg = len([l for l in leer(preg).splitlines() if l.startswith("- ")]) if preg.exists() else 0
    lineas = [
        "# Estado", "",
        f"Generado por `herramientas/libro.py estado` el {datetime.now().strftime('%Y-%m-%d %H:%M')}. "
        "No se edita a mano: sale de los archivos.", "",
        f"- **Última fase terminada:** {ultima or 'ninguna'}",
        f"- **Fases terminadas:** {', '.join(hechas) or 'ninguna'}",
        f"- **Fase siguiente:** {siguiente or 'ninguna (libro terminado)'}",
        f"- **Capítulos cerrados:** {len(cerrados)} de {len(ids)} · **palabras:** {total_palabras}",
        f"- **Último cerrado en orden de lectura:** {cerrados[-1] if cerrados else '—'} · "
        f"**primer abierto:** {abiertos[0] if abiertos else '—'}",
        f"- **Cerrados con pendientes:** {', '.join(con_pend) or 'ninguno'} (ver `informes/pendientes.md`)",
        f"- **Preguntas para Fran:** {n_preg} (ver `informes/preguntas-para-fran.md`)", "",
        "## Últimas líneas de la bitácora", "", *(ultimas or ["(vacía)"]), "",
        "Cómo lanzar y reanudar una fase: ver `CLAUDE.md`. El detalle de cada paso: `workflow.md`.", "",
    ]
    escribir(RAIZ / "estado.md", "\n".join(lineas))
    print(f"estado.md · última fase {ultima or 'ninguna'} · siguiente {siguiente} · {len(cerrados)}/{len(ids)} cerrados")
    return {"ultima_fase": ultima, "siguiente": siguiente, "cerrados": len(cerrados), "total": len(ids),
            "palabras": total_palabras, "con_pendientes": con_pend}


# ---------------------------------------------------------------------------
# Inventario y tablero

def puntajes(i, v):
    res = {}
    d = RAIZ / "borradores" / carpetas().get(i, "_")
    for f in d.glob(f"{i}-v{v}-notas-*.md"):
        lector = f.stem.split("-notas-")[1]
        t = leer(f)
        p = re.search(r"^\W*PUNTAJES\W*:(.*)$", t, re.M)
        dv = re.search(r"^\W*VEREDICTO\W*:\s*(\w+)", t, re.M)
        pts = {k: int(x) for k, x in re.findall(r"(\w+)\s*=\s*(\d+)", p.group(1))} if p else {}
        res[lector] = (pts, dv.group(1) if dv else "?")
    return res


def cmd_inventario(i):
    c = carpeta(i)
    d = RAIZ / "borradores" / c
    vs = []
    for v in versiones(i):
        n = contar_palabras(leer(ruta_version(i, v)))
        hay = [r for r in REVISIONES if (d / f"{i}-v{v}-{r}.md").exists()]
        vs.append({"v": v, "palabras": n, "revisiones": hay})
    estado_cierre = {p: paso_hecho(i, p) for p in PASOS_CIERRE}
    res = {
        "id": i, "carpeta": c, "ficha": ruta_ficha(i).exists(),
        "dossier": no_vacio(RAIZ / "dossiers" / f"{i}.md"), "cerrado": no_vacio(ruta_canon(i)),
        "estado_cierre": estado_cierre, "versiones": vs, "mejor": mejor_version(i), "objetivo": objetivo(i),
        "problemas": (d / f"{i}-problemas.md").exists(),
        "juicios": [{"de": list(j["de"]), "ganador": j["ganador"]} for j in juicios(i)],
        "ficha_faltan": ficha_faltan(i) if ruta_ficha(i).exists() else [],
        "pendientes": bool(pendientes_de(i)),
    }
    print(f"{i} ({c}) · ficha: {'sí' if res['ficha'] else 'NO'} · dossier: {'sí' if res['dossier'] else 'NO'} · "
          f"cerrado: {'sí' if res['cerrado'] else 'no'} · objetivo: {res['objetivo']}")
    print("  cierre: " + ", ".join(f"{k} {'✓' if x else '·'}" for k, x in estado_cierre.items()))
    if res["ficha_faltan"]:
        print(f"  la ficha no tiene: {', '.join(res['ficha_faltan'])}")
    for x in vs:
        falta = [r for r in REVISIONES if r not in x["revisiones"]]
        print(f"  v{x['v']}: {x['palabras']} palabras · revisiones: {', '.join(x['revisiones']) or '-'} · "
              f"faltan: {', '.join(falta) or '-'}")
    for j in res["juicios"]:
        print(f"  juicio v{j['de'][0]}-v{j['de'][1]}: GANADOR v{j['ganador']}")
    print(f"  mejor versión: {'v' + str(res['mejor']) if res['mejor'] else '-'}"
          f"{' · hay ' + i + '-problemas.md' if res['problemas'] else ''}"
          f"{' · CERRADO CON PENDIENTES' if res['pendientes'] else ''}")
    return res


def cmd_tablero():
    ids = orden()
    med = medir_libro(ids)
    filas, total, n_alertas = [], 0, 0
    for i in ids:
        c = carpetas().get(i)
        mejor = mejor_version(i) if c else None
        texto = texto_vigente(i)
        n = contar_palabras(leer(texto)) if texto else 0
        total += n
        obj = objetivo(i) if c else None
        alertas = []
        if obj and n:
            if n < 0.7 * obj:
                alertas.append("⚠ <70%")
            if n > 1.2 * obj:
                alertas.append("✂ >120%")
        if n > 7000:
            alertas.append("✂ >7000")
        deriva = med["capitulos"].get(i, {}).get("alertas", [])
        pend = "⛔ cerrado con pendientes" if ruta_canon(i).exists() and pendientes_de(i) else ""
        n_alertas += len(alertas) + len(deriva) + bool(pend)
        pts = []
        if mejor:
            for lector, (p, ver) in sorted(puntajes(i, mejor).items()):
                pts.append(f"{lector}: {' '.join(f'{k[:3]}{x}' for k, x in p.items())} {ver}")
        filas.append(
            f"| {i} | {NOMBRES_PARTE.get(c, c or '?')} | {'✓' if c and ruta_ficha(i).exists() else ''} "
            f"| {'✓' if (RAIZ / 'dossiers' / f'{i}.md').exists() else ''} | {len(versiones(i)) if c else 0} "
            f"| {'v' + str(mejor) if mejor else ''} | {'✓' if ruta_canon(i).exists() else ''} | {n or ''} "
            f"| {obj or ''} | {f'{n / obj:.0%}' if obj and n else ''} | {' '.join(alertas)} "
            f"| {', '.join(deriva)} | {pend} | {'; '.join(pts)} |")
    escribir(RAIZ / "informes" / "tablero.md",
             "# Tablero\n\nGenerado por `herramientas/libro.py tablero`. ⚠ = menos del 70 % de la extensión objetivo; "
             "✂ = más del 120 % o más de 7.000 palabras (al editor estructural, para cortes). «Deriva» = medidas a más "
             "de 2σ de la media del libro o de la referencia humana (ver `informes/metricas.md`): informan, no bloquean.\n\n"
             f"**Palabras totales:** {total}\n\n"
             "| ID | parte | ficha | dossier | versiones | mejor | cerrado | palabras | objetivo | % | extensión "
             "| deriva | pendientes | puntajes de la mejor versión |\n"
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n" + "\n".join(filas) + "\n")
    print(f"informes/tablero.md · {len(filas)} capítulos · {total} palabras · {n_alertas} alertas")
    return {"ruta": "informes/tablero.md", "capitulos": len(filas), "palabras": total, "alertas": n_alertas}


# ---------------------------------------------------------------------------
# Versiones, diff, juicio, veredicto y cierre

def cmd_nueva_version(i, desde=None):
    carpeta(i)
    vs = versiones(i)
    nueva = (vs[-1] if vs else 0) + 1
    if desde:
        origen = ruta_version(i, num_version(desde))
    elif ruta_canon(i).exists():
        origen = ruta_canon(i)
    else:
        origen = ruta_version(i, mejor_version(i)) if vs else None
    if not origen or not origen.exists():
        raise Fallo(f"No hay texto de origen para {i}{' (' + desde + ')' if desde else ''}.")
    destino = dir_borradores(i, crear=True) / f"{i}-v{nueva}.md"
    shutil.copyfile(origen, destino)
    print(f"{rel(destino)} (copia de {rel(origen)})")
    return {"v": nueva, "ruta": rel(destino)}


def proporcion_cambiada(a, b):
    wa, wb = palabras(a), palabras(b)
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    iguales = sum(bl.size for bl in sm.get_matching_blocks())
    return 1 - iguales / max(len(wa), len(wb), 1)


def leer_version(i, v):
    f = ruta_version(i, v)
    if not f.exists():
        raise Fallo(f"No existe {rel(f)}.")
    return leer(f)


def cmd_diff(i, va, vb):
    xa, xb = num_version(va), num_version(vb)
    a, b = leer_version(i, xa), leer_version(i, xb)
    p = proporcion_cambiada(a, b)
    print(f"{i} v{xa}→v{xb}: {p:.0%} de palabras cambiadas · {contar_palabras(a)} → {contar_palabras(b)} palabras")
    return {"cambiado": round(p, 3), "palabras_antes": contar_palabras(a), "palabras_despues": contar_palabras(b)}


def hunks(vieja, nueva):
    """Pasajes (grupos de párrafos) que difieren: [(i1, i2, j1, j2)] con i sobre vieja y j sobre nueva."""
    pv, pn = parrafos(vieja), parrafos(nueva)
    sm = difflib.SequenceMatcher(None, pv, pn, autojunk=False)
    return pv, pn, [(i1, i2, j1, j2) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]


def cmd_juicio(i, va, vb, global_=False):
    vieja, nueva = sorted((num_version(va), num_version(vb)))
    if vieja == nueva:
        raise Fallo("Las dos versiones son la misma.")
    tv, tn = leer_version(i, vieja), leer_version(i, nueva)
    d = dir_juicio(i, vieja, nueva)
    if d.exists():
        shutil.rmtree(d)  # nunca reusar veredictos de un sorteo anterior
    d.mkdir(parents=True)
    textos = {vieja: tv, nueva: tn}
    primera = random.choice([(vieja, nueva), (nueva, vieja)])
    clave = {"global": global_, "vieja": vieja, "nueva": nueva,
             "ronda-1": {"A": primera[0], "B": primera[1]}, "ronda-2": {"A": primera[1], "B": primera[0]},
             "hunks": {}}
    rondas = [1, 2]
    if global_:
        tercera = random.choice([(vieja, nueva), (nueva, vieja)])
        clave["ronda-3"] = {"A": tercera[0], "B": tercera[1]}
        rondas.append(3)
    pv, pn, hs = hunks(tv, tn)
    for n, h in enumerate(hs, 1):
        clave["hunks"][f"H{n:02d}"] = random.choice([[vieja, nueva], [nueva, vieja]])
    for r in rondas:
        rd = d / f"ronda-{r}"
        rd.mkdir()
        k = clave[f"ronda-{r}"]
        escribir(rd / "texto-A.md", textos[k["A"]])
        escribir(rd / "texto-B.md", textos[k["B"]])
        if global_:
            continue
        lineas = [f"# Pasajes que difieren ({len(hs)})\n",
                  "Para cada pasaje, elegí A o B (o IGUAL). El resto del texto es idéntico.\n"]
        for n, h in enumerate(hs, 1):
            hid = f"H{n:02d}"
            orden_h = clave["hunks"][hid] if r == 1 else clave["hunks"][hid][::-1]
            previo = pv[h[0] - 1] if h[0] > 0 else "(inicio del capítulo)"
            lineas.append(f"## {hid}\n\nContexto anterior:\n\n> {previo[:400]}\n")
            for etiqueta, x in zip("AB", orden_h):
                trozo = "\n\n".join(pv[h[0]:h[1]] if x == vieja else pn[h[2]:h[3]]) or "(pasaje eliminado)"
                lineas.append(f"**{etiqueta}:**\n\n{trozo}\n")
        escribir(rd / "pasajes.md", "\n".join(lineas))
    escribir(d / "clave.json", json.dumps(clave))
    pasajes = 0 if global_ else len(hs)
    if global_:
        print(f"{rel(d)}/ronda-1, ronda-2 (y ronda-3 de reserva para desempate) · juicio global · "
              f"{proporcion_cambiada(tv, tn):.0%} cambiado\n"
              "El juez escribe ronda-N/veredicto.md con la línea `GANADOR: A|B`.")
    else:
        print(f"{rel(d)}/ronda-1 y ronda-2 · {len(hs)} pasajes distintos · {proporcion_cambiada(tv, tn):.0%} cambiado\n"
              "El juez escribe ronda-N/veredicto.md con `GANADOR: A|B|EMPATE` y una línea `H01: A|B|IGUAL` por pasaje.")
    return {"dir": rel(d), "pasajes": pasajes}


def leer_veredicto(ruta, hunks_esperados):
    """Lectura tolerante: `GANADOR: A`, `**GANADOR:** B`, `- H01: B`, `**H01:** A`, `H1: IGUAL`.
    Devuelve (global, {hid: voto}); voto ∈ A, B, IGUAL. Falla si falta el archivo o la línea GANADOR."""
    if not ruta.exists():
        raise Fallo(f"Falta el veredicto {rel(ruta)} (¿el juez murió?).")
    t = re.sub(r"[*_`>#]", "", leer(ruta))
    g = re.findall(r"^\W*GANADOR\W*?[:=\-–—]?\s*(?:el\s+)?(?:texto\s+)?(A|B|EMPATE|IGUAL)\b", t, re.M | re.I)
    if not g:
        raise Fallo(f"{rel(ruta)} no tiene una línea `GANADOR: A|B|EMPATE` legible.")
    global_ = g[-1].upper().replace("IGUAL", "EMPATE")
    votos = {}
    for num, x in re.findall(r"^\W*H0*(\d+)\W*?[:=\-–—]?\s*(A|B|IGUAL|EMPATE)\b", t, re.M | re.I):
        hid = f"H{int(num):02d}"
        if hid in hunks_esperados:
            votos[hid] = x.upper().replace("EMPATE", "IGUAL")
    faltan = [h for h in hunks_esperados if h not in votos]
    if faltan:
        raise Fallo(f"{rel(ruta)}: faltan votos para {', '.join(faltan)}.")
    return global_, votos


def cmd_veredicto(i, va, vb, global_=False, corte=False, nueva_div=False):
    vieja, nueva = sorted((num_version(va), num_version(vb)))
    d = dir_juicio(i, vieja, nueva)
    if not (d / "clave.json").exists():
        raise Fallo(f"No hay juicio preparado en {rel(d)}: corré primero `juicio {i} v{vieja} v{nueva}`.")
    clave = json.loads((d / "clave.json").read_text(encoding="utf-8"))
    if bool(clave.get("global")) != global_:
        raise Fallo(f"El juicio de {rel(d)} se preparó {'con' if clave.get('global') else 'sin'} --global.")
    hids = sorted(clave["hunks"]) if not global_ else []
    elegidos, por_hunk = [], defaultdict(list)
    for r in (1, 2):
        g, votos = leer_veredicto(d / f"ronda-{r}" / "veredicto.md", hids)
        k = clave[f"ronda-{r}"]
        elegidos.append(k[g] if g in "AB" else None)
        for hid, x in votos.items():
            orden_h = clave["hunks"][hid] if r == 1 else clave["hunks"][hid][::-1]
            por_hunk[hid].append(None if x == "IGUAL" else orden_h["AB".index(x)])
    consistente = elegidos[0] == elegidos[1] and elegidos[0] is not None
    salida = ruta_juez(i, vieja, nueva)
    rondas_txt = "; ".join(f"ronda {r}: {'v' + str(x) if x else 'empate'}" for r, x in enumerate(elegidos, 1))

    if global_:
        if consistente:
            ganador, nota = elegidos[0], "las dos rondas eligieron lo mismo"
        else:
            r3 = d / "ronda-3" / "veredicto.md"
            if not r3.exists():
                print(f"Voto dividido ({rondas_txt}): hace falta el tercer juez en {rel(r3.parent)}/.")
                return {"ganador": None, "aceptados": [], "total": 0, "consistente": False, "desempate": True,
                        "dir_desempate": rel(r3.parent)}
            g3, _ = leer_veredicto(r3, [])
            if g3 not in "AB":
                raise Fallo(f"{rel(r3)}: el tercer juez tiene que elegir A o B, no EMPATE.")
            elegidos.append(clave["ronda-3"][g3])
            cuenta = Counter(x for x in elegidos if x)
            ganador = cuenta.most_common(1)[0][0]
            nota = f"voto dividido; desempató el tercer juez (v{clave['ronda-3'][g3]})"
            rondas_txt += f"; ronda 3: v{clave['ronda-3'][g3]}"
        escribir(salida,
                 f"# Juicio global {i} v{vieja} vs v{nueva}\n\n- Votos: {rondas_txt}.\n- {nota}.\n\n"
                 f"Razones: ver `.trabajo/{d.name}/ronda-*/veredicto.md`.\n\nGANADOR: v{ganador}\nMARGEN: global\n")
        print(f"{rel(salida)} · GANADOR v{ganador} ({nota})")
        return {"ganador": ganador, "aceptados": [], "total": 0, "consistente": consistente, "margen": "global",
                "ruta": rel(salida)}

    # Por pasajes: un pasaje nuevo entra salvo que alguna ronda prefiera el viejo.
    # IGUAL en las dos rondas también deja entrar lo nuevo: IGUAL nunca descarta una corrección.
    tv, tn = leer_version(i, vieja), leer_version(i, nueva)
    pv, pn, hs = hunks(tv, tn)
    if len(hs) != len(hids):
        raise Fallo(f"Las versiones cambiaron desde que se preparó el juicio ({len(hs)} pasajes, la clave tiene "
                    f"{len(hids)}). Volvé a correr `juicio`.")
    resultado, aceptados, rechazados, previo = [], [], [], 0
    for n, (i1, i2, j1, j2) in enumerate(hs, 1):
        hid = f"H{n:02d}"
        resultado += pv[previo:i1]
        dividido = vieja in por_hunk[hid] and nueva in por_hunk[hid]
        mas_corto = len(" ".join(pn[j1:j2]).split()) < len(" ".join(pv[i1:i2]).split())
        if vieja in por_hunk[hid] and not ((corte and dividido and mas_corto) or (nueva_div and dividido)):
            resultado += pv[i1:i2]
            rechazados.append(hid)
        else:
            resultado += pn[j1:j2]
            aceptados.append(hid)
        previo = i2
    resultado += pv[previo:]
    total = len(hs)
    if not total:
        ganador, margen, nota = vieja, "empate", "las versiones son idénticas en sus párrafos"
    elif len(aceptados) == total:
        ganador, margen, nota = nueva, "pasajes", "entraron todos los pasajes nuevos"
    elif not aceptados:
        ganador, margen, nota = vieja, "pasajes", "ningún pasaje nuevo entró"
    else:
        destino = versiones(i)[-1] + 1
        escribir(ruta_version(i, destino), "\n\n".join(resultado) + "\n")
        ganador, margen = destino, "ensamblada"
        nota = f"v{destino} ensamblada: entraron {', '.join(aceptados)} de {total}"
    escribir(salida,
             f"# Juicio {i} v{vieja} vs v{nueva}\n\n"
             f"- Veredicto global: {rondas_txt} "
             f"({'consistente' if consistente else 'inconsistente: sesgo de posición o diferencia mínima'}).\n"
             f"- Pasajes: {total}; nuevos que entraron (ninguna ronda prefirió el viejo): {', '.join(aceptados) or 'ninguno'}; "
             f"rechazados: {', '.join(rechazados) or 'ninguno'}.\n- {nota}.\n\n"
             f"Regresiones y razones: ver `.trabajo/{d.name}/ronda-*/veredicto.md`.\n\n"
             f"GANADOR: v{ganador}\nMARGEN: {margen}\n")
    print(f"{rel(salida)} · GANADOR v{ganador} ({nota})")
    return {"ganador": ganador, "aceptados": aceptados, "total": total, "consistente": consistente,
            "margen": margen, "ruta": rel(salida)}


def cmd_cerrar(i, v):
    x = num_version(v)
    origen = ruta_version(i, x)
    if not no_vacio(origen):
        raise Fallo(f"No existe o está vacío {rel(origen)}.")
    destino = ruta_canon(i)
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(origen, destino)
    if destino.read_bytes() != origen.read_bytes():
        raise Fallo(f"La copia {rel(destino)} no coincide con {rel(origen)}.")
    n = contar_palabras(leer(destino))
    bitacora(f"{i}: cerrado con v{x} ({n} palabras)")
    print(f"{rel(destino)} ← {rel(origen)} · {n} palabras")
    return {"ok": True, "ruta": rel(destino), "v": x, "palabras": n}


def cmd_versiones_finales():
    ids = orden()
    if not ids:
        raise Fallo("El orden de lectura está vacío.")
    filas, sin_version, total = [], [], 0
    for i in ids:
        canon = ruta_canon(i)
        if not canon.exists():
            sin_version.append(i)
            filas.append(f"| {i} | (sin cerrar) | | |")
            continue
        t = leer(canon)
        vs = [v for v in versiones(i) if leer(ruta_version(i, v)) == t]
        n = contar_palabras(t)
        total += n
        if not vs:
            sin_version.append(i)
        filas.append(f"| {i} | {'v' + str(vs[-1]) if vs else '(editado a mano)'} | {n} | "
                     f"{hashlib.sha256(canon.read_bytes()).hexdigest()[:12]} |")
    escribir(RAIZ / "informes" / "versiones-finales.md",
             f"# Versiones finales\n\nGenerado por `herramientas/libro.py versiones-finales` el "
             f"{datetime.now().strftime('%Y-%m-%d %H:%M')}. Cambios posteriores: `informes/notas-de-fran.md`.\n\n"
             f"**Palabras:** {total}\n\n| ID | versión | palabras | sha256 |\n|---|---|---|---|\n" + "\n".join(filas) + "\n")
    print(f"informes/versiones-finales.md · {len(ids)} capítulos · {total} palabras"
          + (f" · sin versión: {', '.join(sin_version)}" if sin_version else ""))
    return {"ruta": "informes/versiones-finales.md", "capitulos": len(ids), "palabras": total,
            "sin_version": sin_version}


# ---------------------------------------------------------------------------
# Quién sabe qué

def filas_sabe(i, personaje=None):
    """(cabecera, filas previas a i, filas sin ID). Filtra solo por la columna «lo aprende en»."""
    ids = orden()
    if i not in ids:
        raise Fallo(f"{i} no está en el orden de lectura (escaleta/orden.md).")
    f = RAIZ / "quien-sabe-que.md"
    if not f.exists():
        return [], [], []
    filas = tabla(leer(f))
    if not filas:
        return [], [], []
    col = columna(filas, "aprende")
    if not col:
        raise Fallo("quien-sabe-que.md no tiene la columna «lo aprende en».")
    col_p = columna(filas, "personaje")
    crudo = next(l for l in leer(f).splitlines() if l.strip().startswith("|"))
    cabecera = [c.strip() for c in crudo.strip().strip("|").split("|")]
    previos = set(ids[:ids.index(i)])
    res, sin_id = [], []
    for fl in filas:
        cap = id_de_celda(fl.get(col, ""), ids)
        if not cap:
            sin_id.append(fl)
            continue
        if cap in previos and (not personaje or sin_tildes(personaje).lower() in sin_tildes(fl.get(col_p, "")).lower()):
            res.append(fl)
    return cabecera, res, sin_id


def cmd_sabe(i, *personaje):
    personaje = " ".join(personaje) or None
    cab, filas, sin_id = filas_sabe(i, personaje)
    lineas = [" | ".join(fl.values()) for fl in filas]
    for linea in lineas:
        print(linea)
    for fl in sin_id:
        print(f"FILA SIN ID en «lo aprende en»: {' | '.join(fl.values())}")
    sufijo = re.sub(r"[^\w]+", "-", sin_tildes(personaje).lower()) if personaje else ""
    nombre = f"sabe-{i}" + (f"-{sufijo}" if sufijo else "")
    salida = TRABAJO / f"{nombre}.md"
    cuerpo = (f"# Quién sabe qué antes de {i}" + (f" ({personaje})" if personaje else "") + "\n\n"
              + (("| " + " | ".join(cab) + " |\n|" + "---|" * len(cab) + "\n" + "\n".join(f"| {l} |" for l in lineas))
                 if lineas else "(nada registrado antes de este capítulo)") + "\n")
    escribir(salida, cuerpo)
    print(f"{len(filas)} filas → {rel(salida)}")
    return {"filas": len(filas), "sin_id": len(sin_id), "ruta": rel(salida)}


# ---------------------------------------------------------------------------
# Ledger: siembras, anclas y densidad

def epigrafes():
    """{ID: texto del epígrafe}, solo de epigrafes/parte-N.md (no de notas, pistas ni informes)."""
    res = {}
    for f in sorted((RAIZ / "epigrafes").glob("parte-*.md"), key=lambda p: p.name):
        if not re.fullmatch(r"parte-\d+", f.stem):
            continue
        partes = re.split(rf"^##\s+({RX_ID})\s*$", leer(f), flags=re.M)
        for k in range(1, len(partes), 2):
            res[partes[k]] = partes[k + 1].strip()
    return res


def anclas_de(celda):
    """Frases ancla de una celda: entre «», “” o "". Sin comillas, la celda entera (si no está vacía)."""
    res = [a or b or c for a, b, c in re.findall(r"«([^«»]+)»|“([^“”]+)”|\"([^\"]+)\"", celda)]
    if not res:
        limpio = re.sub(r"[*_`]", "", celda).strip()
        if limpio and not re.fullmatch(r"[-—–?·.\s]*|(?i:pendiente|sin ancla|ninguna)", limpio):
            res = [limpio]
    return [a.strip() for a in res if a.strip()]


def fuentes_de_siembra(celda):
    """[(etiqueta, ruta)] de los textos donde debe estar la siembra: capítulos y epígrafes."""
    res = []
    epis = epigrafes()
    for m in re.finditer(r"ep[ií]grafe\s+(?:de\s+(?:la\s+)?)?(parte-\d+)(?:\s*\(([^)]*)\))?", celda, re.I):
        caps = re.findall(RX_ID, m.group(2) or "")
        if caps and any(c in epis for c in caps):
            for c in caps:
                if c in epis:
                    res.append((f"epígrafe {c}", ("epigrafe", c)))
        else:
            res.append((f"epígrafe {m.group(1)}", RAIZ / "epigrafes" / f"{m.group(1)}.md"))
    resto = re.sub(r"ep[ií]grafe\s+(?:de\s+(?:la\s+)?)?parte-\d+(?:\s*\([^)]*\))?", " ", celda, flags=re.I)
    for c in re.findall(RX_ID, resto):
        res.append((c, c))
    return res


def texto_de_fuente(fuente):
    if isinstance(fuente, tuple):
        return epigrafes().get(fuente[1])
    if isinstance(fuente, Path):
        return leer(fuente) if fuente.exists() else None
    f = texto_vigente(fuente)
    return leer(f) if f else None


def filas_ledger():
    f = RAIZ / "ledger.md"
    if not f.exists():
        raise Fallo("No existe ledger.md.")
    filas = tabla(leer(f))
    return filas, columna(filas, "promesa"), columna(filas, "siembra"), columna(filas, "pago"), \
        columna(filas, "estado"), columna(filas, "ancla")


def id_promesa(fila, col_p):
    celda = fila.get(col_p, "") if col_p else next(iter(fila.values()), "")
    m = re.search(r"P-\d+", celda)
    return m.group(0) if m else celda[:40]


def cmd_siembras():
    filas, col_p, col_s, col_pago, col_e, col_a = filas_ledger()
    perdidas, sin_ancla, pendientes = [], [], 0
    for fl in filas:
        pid = id_promesa(fl, col_p)
        fuentes = fuentes_de_siembra(fl.get(col_s, "")) if col_s else []
        textos = [(et, texto_de_fuente(fu)) for et, fu in fuentes]
        escritos = [(et, t) for et, t in textos if t]
        anclas = anclas_de(fl.get(col_a, "")) if col_a else []
        if not escritos:
            pendientes += 1
            continue
        if not anclas:
            sin_ancla.append(pid)
            continue
        unido = normalizar("\n".join(t for _, t in escritos))
        for a in anclas:
            if not esta_en(a, unido):
                perdidas.append({"promesa": pid, "ancla": a[:80], "en": [et for et, _ in escritos]})
    densidad = densidad_ledger(filas, col_p, col_s, col_pago)
    lin = ["# Siembras", "", "Generado por `herramientas/libro.py siembras`. Una siembra perdida es bloqueante: el escritor "
           "la restaura como corrección.", "",
           f"- Promesas: {len(filas)} · siembras perdidas: {len(perdidas)} · sin ancla (con texto ya escrito): "
           f"{len(sin_ancla)} · sin texto todavía: {pendientes}"
           + ("" if col_a else " · **el ledger no tiene columna «ancla»**"), "", "## Perdidas", ""]
    lin += [f"- {p['promesa']}: «{p['ancla']}» no está en {', '.join(p['en'])}" for p in perdidas] or ["Ninguna."]
    lin += ["", "## Sin ancla", "", (", ".join(sin_ancla) or "Ninguna."), ""]
    lin += densidad["lineas"]
    escribir(RAIZ / "informes" / "siembras.md", "\n".join(lin) + "\n")
    for p in perdidas:
        print(f"FALTA {p['promesa']} · «{p['ancla']}» no está en {', '.join(p['en'])}")
    if not col_a:
        print("El ledger no tiene columna «ancla».")
    print(f"{len(perdidas)} siembras perdidas · {len(sin_ancla)} promesas sin ancla · informes/siembras.md")
    return {"perdidas": perdidas, "sin_ancla": len(sin_ancla), "exceso": densidad["exceso"],
            "huecos": len(densidad["huecos"])}


def densidad_ledger(filas, col_p, col_s, col_pago):
    """Siembras y pagos por capítulo, capítulos sin siembras o con más de seis, y huecos largos por promesa."""
    ids = orden()
    pos = {i: k for k, i in enumerate(ids)}
    siembras_cap, pagos_cap, huecos = Counter(), Counter(), []
    for fl in filas:
        pid = id_promesa(fl, col_p)
        celda_s = fl.get(col_s, "") if col_s else ""
        sembradas = re.findall(RX_ID, celda_s)
        pagos = re.findall(RX_ID, fl.get(col_pago, "")) if col_pago else []
        progreso = re.findall(RX_ID, " ".join(re.findall(r"progreso:([^)]*)", fl.get(col_p, "") if col_p else "")))
        siembras_cap.update(set(sembradas))
        pagos_cap.update(set(pagos))
        toques = sorted({pos[c] for c in sembradas + progreso + pagos if c in pos})
        for a, b in zip(toques, toques[1:]):
            if b - a > 12:
                huecos.append((pid, ids[a], ids[b], b - a))
    cero = [i for i in ids if not siembras_cap[i]]
    exceso = [i for i in ids if siembras_cap[i] > 6]
    lineas = ["## Densidad", "", "| ID | siembras | pagos |", "|---|---|---|"]
    lineas += [f"| {i} | {siembras_cap[i]} | {pagos_cap[i]} |" for i in ids]
    lineas += ["", f"- Capítulos sin siembras: {', '.join(cero) or 'ninguno'}",
               f"- Capítulos con más de seis siembras: {', '.join(exceso) or 'ninguno'}", "",
               "## Huecos de más de 12 capítulos entre toques de una promesa", ""]
    lineas += [f"- {p}: de {a} a {b} ({n} capítulos sin tocarla)" for p, a, b, n in huecos] or ["Ninguno."]
    return {"lineas": lineas, "cero": cero, "exceso": exceso, "huecos": huecos}


# ---------------------------------------------------------------------------
# Personajes y nombres

RANGOS = set("""capitan capitana corbeta navio fragata contraalmirante almirante vicealmirante teniente cabo
suboficial marinero doctor doctora dr dra don dona senor senora sr sra general coronel comandante ss
sturmbannfuhrer ss-sturmbannfuhrer obersteuermann lider la el los las de del y e r""".split())


def tokens_de_nombre(nombre):
    nombre = re.sub(r"\([^)]*\)", " ", nombre)
    res = []
    for w in re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", nombre):
        if len(w) >= 3 and w[0].isupper() and sin_tildes(w).lower() not in RANGOS:
            res.append(w)
    return res


def personajes():
    """[{"nombre", "tokens", "voz"}] de biblia/personajes.md: encabezados ### y viñetas `- **Nombre**`."""
    f = RAIZ / "biblia" / "personajes.md"
    if not f.exists():
        return []
    res, actual = [], None
    for linea in leer(f).splitlines():
        m = re.match(r"#{3,}\s+(.+)", linea)
        if m:
            actual = None
            titulo = m.group(1).strip()
            if not re.match(r"\d", titulo):
                actual = {"nombre": re.sub(r"\s*\(.*", "", titulo), "tokens": tokens_de_nombre(titulo), "voz": []}
                res.append(actual)
            continue
        if re.match(r"#{1,2}\s", linea):
            actual = None
            continue
        m = re.match(r"- \*\*(.+?)\*\*(.*)", linea)
        if not m:
            continue
        etiqueta = m.group(1).strip()
        if actual and re.match(r"(Voz|Manías)", etiqueta):
            actual["voz"].append(linea.strip())
            continue
        if actual or re.search(r"[.:]$", etiqueta):
            continue
        toks = tokens_de_nombre(etiqueta.split(":", 1)[-1])
        if toks:
            res.append({"nombre": " ".join(toks), "tokens": toks, "voz": [linea.strip()[:600]]})
    return res


def terminos_glosario():
    f = RAIZ / "biblia" / "glosario.md"
    if not f.exists():
        return []
    filas = tabla(leer(f))
    col = columna(filas, "grafia") or columna(filas, "termino")
    return [fl.get(col, "") for fl in filas if fl.get(col, "").strip()] if col else []


def levenshtein(a, b):
    previa = list(range(len(b) + 1))
    for x, ca in enumerate(a, 1):
        actual = [x]
        for y, cb in enumerate(b, 1):
            actual.append(min(previa[y] + 1, actual[y - 1] + 1, previa[y - 1] + (ca != cb)))
        previa = actual
    return previa[-1]


def parecidos(a, b):
    x, y = sin_tildes(a).lower(), sin_tildes(b).lower()
    if x == y:
        return None
    if x[0] == y[0] and sum((Counter(x[:3]) & Counter(y[:3])).values()) >= 2:
        return "misma inicial y comienzo"
    if min(len(x), len(y)) >= 4 and levenshtein(x, y) <= 2:
        return f"distancia {levenshtein(x, y)}"
    return None


def cmd_nombres():
    entradas = [(p["nombre"], p["tokens"]) for p in personajes()]
    entradas += [(t, tokens_de_nombre(t)) for t in terminos_glosario()]
    origen = defaultdict(set)
    for nombre, toks in entradas:
        for t in toks:
            origen[t].add(nombre)
    excepciones = []
    dec = RAIZ / "decisiones.md"
    if dec.exists():
        excepciones = [sin_tildes(l).lower() for l in leer(dec).splitlines() if "excepci" in sin_tildes(l).lower()]
    toks = sorted(origen, key=lambda t: sin_tildes(t).lower())
    pares = []
    for k, a in enumerate(toks):
        for b in toks[k + 1:]:
            motivo = parecidos(a, b)
            if not motivo or origen[a] == origen[b]:
                continue
            if any(sin_tildes(a).lower() in l and sin_tildes(b).lower() in l for l in excepciones):
                continue
            pares.append((a, b, motivo))
    for a, b, motivo in pares:
        print(f"{a} / {b} ({motivo}) · {', '.join(sorted(origen[a]))} / {', '.join(sorted(origen[b]))}")
    print(f"{len(pares)} pares de nombres parecidos entre {len(toks)} nombres")
    return {"pares": [[a, b] for a, b, _ in pares]}


# ---------------------------------------------------------------------------
# Medidas por capítulo

def cuerpo_de(t):
    """Párrafos de prosa: sin título, encabezados ni separadores de escena."""
    return [p for p in parrafos(t) if not p.startswith("#") and not re.fullmatch(r"[*\s]+|-{3,}", p)]


def es_dialogo(p):
    return p.lstrip().startswith(("—", "–", "- "))


def escenas_de(t):
    trozos = re.split(r"^\s*\*\s*\*\s*\*\s*$", t, flags=re.M)
    return [contar_palabras("\n".join(cuerpo_de(x))) for x in trozos if cuerpo_de(x)]


def lexico_estilo():
    """{término: regex} del §1.2 de biblia/estilo.md, con flexiones (verbos por raíz, adjetivos por género y número)."""
    f = RAIZ / "biblia" / "estilo.md"
    terminos = []
    if f.exists():
        m = re.search(r"^###\s*1\.2.*?$(.*?)(?=^#{2,3}\s)", leer(f), re.M | re.S)
        for linea in (m.group(1).splitlines() if m else []):
            if not linea.strip().startswith("- "):
                continue
            tipo = sin_tildes(linea.split(":")[0]).lower()
            for t in re.findall(r"\*([^*]+)\*", linea):
                terminos.append((t.strip(), tipo))
    if not terminos:
        terminos = [(t, "adverbios") for t in ("acaso", "quizá", "apenas", "harto", "otrora", "sendos")]
    res = {}
    for t, tipo in terminos:
        b = sin_tildes(t).lower()
        if " " in b:
            rx = r"\b" + r"\s+".join(map(re.escape, b.split())) + r"\b"
        elif "adverbio" in tipo:
            rx = rf"\b{b}s?\b"
        elif "verbo" in tipo and re.search(r"(ar|er|ir)$", b) and len(b) >= 5:
            rx = rf"\b{b[:-2]}\w*"
        elif "adjetivo" in tipo and b.endswith("o"):
            rx = rf"\b{b[:-1]}(?:o|a|os|as)\b"
        else:
            rx = rf"\b{b}(?:s|es)?\b"
        res[t] = rx
    return res


EXCLUSIONES_LEXICO = [r"\bentrevist\w*"]
FIN_DE_ORACION = set(".!?¿¡—«\"“:\n>")


def contar_patron(rx, t_sin_tildes, original):
    """Cuenta coincidencias sin distinguir mayúsculas, salvo nombres propios a mitad de oración (la Comunidad del Umbral)."""
    n = 0
    for m in re.finditer(rx, t_sin_tildes, re.I):
        if any(re.match(e, t_sin_tildes[m.start():], re.I) for e in EXCLUSIONES_LEXICO):
            continue
        if original[m.start()].isupper():
            previo = original[:m.start()].rstrip(" \t")
            if previo and previo[-1] not in FIN_DE_ORACION:
                continue
        n += 1
    return n


CAUTELAS = {"acaso": r"\bacaso\b", "quizá": r"\bquizas?\b", "tal vez": r"\btal\s+vez\b",
            "parecía": r"\bparecian?\b", "casi": r"\bcasi\b", "creo": r"\bcreo\b"}
RX_SIMIL = r"\bcomo\s+(?:si|un|una)\b"
NO_MENTE = {"clemente", "inclemente", "vehemente", "demente"}


def tipo_borde(p, final=False):
    s = p.strip()
    if s.startswith(">"):
        tipo = "documento"
    elif es_dialogo(s):
        tipo = "diálogo"
    else:
        tipo = "narración"
    if final:
        os_ = oraciones(s)
        ult = os_[-1] if os_ else s
        if re.search(r"\?[»”\"]*\s*$", s):
            tipo += "+pregunta"
        if contar_palabras(ult) < 8:
            tipo += "+corta"
    return tipo


def medir_texto(t, obj=None, lexico=None):
    t = unicodedata.normalize("NFC", t)
    ps = cuerpo_de(t)
    prosa = "\n\n".join(ps)
    n = contar_palabras(prosa)
    narr = [p for p in ps if not es_dialogo(p) and not p.startswith(">")]
    largos_or = [contar_palabras(o) for p in narr for o in oraciones(p)]
    largos_par = [contar_palabras(p) for p in ps]
    dialogo = sum(contar_palabras(p) for p in ps if es_dialogo(p))
    st = sin_tildes(prosa)
    st_narr = sin_tildes("\n\n".join(narr))
    lexico = lexico if lexico is not None else lexico_estilo()
    lex = {w: contar_patron(rx, st, prosa) for w, rx in lexico.items()}
    lex = {w: x for w, x in lex.items() if x}
    cautelas = {w: len(re.findall(rx, st_narr, re.I)) for w, rx in CAUTELAS.items()}
    cautelas = {w: x for w, x in cautelas.items() if x}
    similes = len(re.findall(RX_SIMIL, st, re.I))
    mente = len([w for w in re.findall(r"\b\w{3,}mente\b", st.lower()) if w not in NO_MENTE])
    mil = n / 1000 if n else 1
    escenas = escenas_de(t)
    return {
        "palabras": contar_palabras(t),
        "oracion_media": redondo(media(largos_or), 1), "oracion_cv": redondo(cv(largos_or)),
        "parrafo_media": redondo(media(largos_par), 1), "parrafo_cv": redondo(cv(largos_par)),
        "dialogo": redondo(dialogo / n if n else 0.0),
        "similes": similes, "similes_1k": redondo(similes / mil),
        "lexico": sum(lex.values()), "lexico_1k": redondo(sum(lex.values()) / mil),
        "cautelas": sum(cautelas.values()), "cautelas_1k": redondo(sum(cautelas.values()) / mil),
        "mente": mente, "mente_1k": redondo(mente / mil),
        "objetivo": obj, "vs_objetivo": redondo(contar_palabras(t) / obj) if obj else None,
        "escenas": len(escenas), "escena_min": min(escenas) if escenas else 0,
        "apertura": tipo_borde(ps[0]) if ps else None, "cierre": tipo_borde(ps[-1], final=True) if ps else None,
        "_lexico": lex, "_cautelas": cautelas,
    }


MEDIDAS_DERIVA = ["oracion_media", "oracion_cv", "parrafo_media", "parrafo_cv", "dialogo", "similes_1k",
                  "lexico_1k", "cautelas_1k", "mente_1k"]


def referencia_humana():
    """Medidas de los pasajes pegados en biblia/referencias-humanas.md (None si todavía no hay texto)."""
    f = RAIZ / "biblia" / "referencias-humanas.md"
    if not f.exists():
        return None
    bloques = re.split(r"^###\s+Pasaje.*$", leer(f), flags=re.M)[1:]
    textos = []
    for b in bloques:
        b = re.split(r"^#{1,2}\s", b, flags=re.M)[0]
        lineas = [l for l in b.splitlines()
                  if not re.match(r"\s*(Obra y p[aá]ginas|\(pegar aqu[ií])", l, re.I) and l.strip() != "---"]
        cuerpo = "\n".join(lineas).strip()
        if contar_palabras(cuerpo) >= 50:
            textos.append(cuerpo)
    if not textos:
        return None
    m = medir_texto("\n\n".join(textos))
    return {k: m[k] for k in MEDIDAS_DERIVA} | {"palabras": m["palabras"], "pasajes": len(textos)}


def medir_libro(ids=None):
    ids = ids if ids is not None else orden()
    lexico = lexico_estilo()
    caps = {}
    for i in ids:
        f = texto_vigente(i)
        if f:
            caps[i] = medir_texto(leer(f), objetivo(i), lexico)
    medias = {k: media([m[k] for m in caps.values()]) for k in MEDIDAS_DERIVA}
    desvios = {k: desvio([m[k] for m in caps.values()]) for k in MEDIDAS_DERIVA}
    ref = referencia_humana()
    for i, m in caps.items():
        al = []
        if len(caps) >= 4:
            for k in MEDIDAS_DERIVA:
                if desvios[k] and abs(m[k] - medias[k]) > 2 * desvios[k]:
                    al.append(f"{k}{'↑' if m[k] > medias[k] else '↓'}")
                if ref and desvios[k] and abs(m[k] - ref[k]) > 2 * desvios[k]:
                    al.append(f"ref:{k}{'↑' if m[k] > ref[k] else '↓'}")
        if m["vs_objetivo"] and m["vs_objetivo"] < 0.7:
            al.append("extensión<70%")
        if m["vs_objetivo"] and m["vs_objetivo"] > 1.2:
            al.append("extensión>120%")
        al += [f"léxico:{w}×{x}" for w, x in m["_lexico"].items() if x > 1]
        m["alertas"] = al
    lex_libro = Counter()
    for m in caps.values():
        lex_libro.update(m["_lexico"])
    return {"capitulos": caps, "medias": {k: redondo(v) for k, v in medias.items()},
            "desvios": {k: redondo(v) for k, v in desvios.items()}, "referencia": ref, "lexico_libro": lex_libro}


def publico(m):
    return {k: v for k, v in m.items() if not k.startswith("_")}


def cmd_metricas(i=None):
    ids = orden()
    if i and i not in ids:
        raise Fallo(f"{i} no está en el orden de lectura.")
    if i and not texto_vigente(i):
        raise Fallo(f"{i} no tiene texto todavía.")
    med = medir_libro(ids)
    caps, ref = med["capitulos"], med["referencia"]
    cols = ["palabras", "vs_objetivo"] + MEDIDAS_DERIVA + ["escenas", "escena_min", "apertura", "cierre"]
    lin = ["# Métricas", "", "Generado por `herramientas/libro.py metricas`. Cuentan, no juzgan: una medida a más de 2σ de la "
           "media del libro (o de la referencia humana) es una señal para el editor editorial y el editor de estilo, "
           "nunca un bloqueo. Oraciones medidas en la narración; cautelas (acaso, quizá, tal vez, parecía, casi, creo) "
           "en la narración; tasas por 1.000 palabras.", "",
           "| ID | " + " | ".join(cols) + " | alertas |", "|" + "---|" * (len(cols) + 2)]
    for j, m in caps.items():
        lin.append(f"| {j} | " + " | ".join(str(m[c]) if m[c] is not None else "" for c in cols)
                   + f" | {', '.join(m['alertas'])} |")
    lin.append("| **media** | | | " + " | ".join(str(med["medias"][k]) for k in MEDIDAS_DERIVA) + " | | | | | |")
    lin.append("| **σ** | | | " + " | ".join(str(med["desvios"][k]) for k in MEDIDAS_DERIVA) + " | | | | | |")
    lin.append("| **referencia humana** | | | " + (" | ".join(str(ref[k]) for k in MEDIDAS_DERIVA) if ref
                                                    else " | ".join("" for _ in MEDIDAS_DERIVA)) + " | | | | | |")
    lin += ["", "## Léxico del §1.2 en el libro (más de 8 usos en total es demasiado)", ""]
    lin += [f"- {w}: {x}{' ⚠' if x > 8 else ''}" for w, x in med["lexico_libro"].most_common()] or ["(ninguno)"]
    lin += ["", "## Léxico y cautelas por capítulo", ""]
    for j, m in caps.items():
        if m["_lexico"] or m["_cautelas"]:
            lin.append(f"- {j}: léxico {', '.join(f'{w}×{x}' for w, x in m['_lexico'].items()) or '-'} · "
                       f"cautelas {', '.join(f'{w}×{x}' for w, x in m['_cautelas'].items()) or '-'}")
    if not ref:
        lin += ["", "La referencia humana todavía no tiene pasajes pegados (`biblia/referencias-humanas.md`)."]
    escribir(RAIZ / "informes" / "metricas.md", "\n".join(lin) + "\n")
    print(f"informes/metricas.md · {len(caps)} capítulos medidos"
          + ("" if ref else " · sin referencia humana todavía"))
    libro = {"medias": med["medias"], "desvios": med["desvios"], "referencia": ref,
             "lexico_mas_de_8": {w: x for w, x in med["lexico_libro"].items() if x > 8}}
    if i:
        m = caps[i]
        print(f"{i}: " + ", ".join(f"{k}={m[k]}" for k in cols) + (f" · alertas: {', '.join(m['alertas'])}" if m["alertas"] else ""))
        return {"id": i, **publico(m), "lexico_detalle": m["_lexico"], "cautelas_detalle": m["_cautelas"], "libro": libro}
    # Sin ID, el JSON va corto (lo copia un agente): palabras y alertas por capítulo; el detalle está en el informe.
    return {"ruta": "informes/metricas.md",
            "capitulos": {j: {"palabras": m["palabras"], "alertas": m["alertas"]} for j, m in caps.items()},
            "libro": {"medias": med["medias"], "desvios": med["desvios"]}}


# ---------------------------------------------------------------------------
# Repeticiones

FAMILIAS_IMAGEN = {
    "luz y sombra": r"\b(luz|luces|sombras?|penumbras?|oscuridad|brillo|resplandor|destellos?|claridad)\b",
    "aliento y respiración": r"\b(aliento|respiracion|exhal\w*|inhal\w*|suspir\w*)\b",
    "peso": r"\b(peso|pesad[oa]s?|pesaba|pesadez)\b",
    "metal": r"\b(metal|metalic[oa]s?|acero|hierro|oxido)\b",
    "silencio y quietud": r"\b(silencios?|silencios[oa]s?|quietud|inmovil\w*)\b",
    "hilos y tejido": r"\b(hilos?|telas?|tejidos?|tramas?|urdimbre|costuras?)\b",
    "eco y vibración": r"\b(ecos?|vibra\w*|zumbidos?|latidos?|pulso)\b",
    "frío": r"\b(frio|fria|helad[oa]s?|escarcha)\b",
    "ceniza y polvo": r"\b(cenizas?|polvo)\b",
}
# Marcas de personaje de biblia/personajes.md (Manías): si cambian allá, se cambian acá.
MARCAS_PERSONAJE = {
    "Lucía: cronómetro": r"\bcronometr\w*",
    "Pedro: guardia de cuatro": r"\bguardia de (las )?cuatro\b",
    "Pedro: caldo gallego": r"\bcaldo\b",
    "Tomás: relojes": r"\brelo(j|jes)\b",
    "Tomás: la Chola": r"\bChola\b",
}
GESTOS = ["asintió", "suspiró", "sonrió", "frunció", "tragó saliva", "se encogió de hombros", "parpadeó", "carraspeó",
          "ladeó la cabeza", "apretó la mandíbula", "dejó escapar", "arqueó una ceja", "entrecerró los ojos",
          "se le cortó la respiración", "una pequeña sonrisa", "sus labios se curvaron", "contuvo el aliento",
          "soltó el aire", "se mordió el labio"]
FRASES_TIC = ["no sin", "no ignoraba", "no es imposible", "a la sazón", "antes bien", "una mezcla de",
              "algo así como", "de algún modo", "de alguna manera"]


def nombres_conocidos():
    res = set()
    for p in personajes():
        res.update(sin_tildes(t).lower() for t in p["tokens"])
    for t in terminos_glosario():
        res.update(sin_tildes(w).lower() for w in palabras(t))
    return res


def es_ngrama_util(ws, conocidos):
    contenido = [w for w in ws if w.lower() not in STOP]
    if len(contenido) < 2:
        return False
    return not all(w[0].isupper() or sin_tildes(w).lower() in conocidos for w in contenido)


def ecos(textos, conocidos, n=5):
    """Frases de n o más palabras que aparecen en dos o más textos: [(frase, [textos])], fundiendo n-gramas solapados."""
    donde = defaultdict(set)
    tokens = {k: palabras(t) for k, t in textos.items()}
    for k, ws in tokens.items():
        bajas = [w.lower() for w in ws]
        for j in range(len(ws) - n + 1):
            if es_ngrama_util(ws[j:j + n], conocidos):
                donde[" ".join(bajas[j:j + n])].add(k)
    compartidos = {g for g, s in donde.items() if len(s) >= 2}
    res = {}
    for k, ws in tokens.items():
        bajas = [w.lower() for w in ws]
        j = 0
        while j <= len(ws) - n:
            g = " ".join(bajas[j:j + n])
            if g not in compartidos:
                j += 1
                continue
            fin, otros = j, set(donde[g])
            while fin + 1 <= len(ws) - n and " ".join(bajas[fin + 1:fin + 1 + n]) in compartidos:
                fin += 1
                otros |= donde[" ".join(bajas[fin:fin + n])]
            frase = " ".join(bajas[j:fin + n])
            if not any(frase in f for f in res):
                res[frase] = sorted(otros)
            j = fin + 1
    return sorted(res.items(), key=lambda x: (-len(x[1]), -len(x[0])))


def textos_recurrentes():
    """Textos de la tabla «Textos que se repiten iguales» de biblia/hoja-de-estilo.md."""
    f = RAIZ / "biblia" / "hoja-de-estilo.md"
    if not f.exists():
        return []
    m = re.search(r"^##\s*Textos que se repiten.*?$(.*?)(?=^##\s|\Z)", leer(f), re.M | re.S)
    filas = tabla(m.group(1)) if m else []
    col = columna(filas, "texto")
    return [re.sub(r"[«»“”\"*_]", "", fl.get(col, "")).strip() for fl in filas if col and fl.get(col, "").strip()]


def variantes(texto, capitulo):
    """(exactas, variantes) de un texto recurrente en un capítulo: ventanas del mismo largo con 75-99 % de parecido."""
    w = palabras(sin_tildes(texto).lower())
    cw = palabras(sin_tildes(capitulo).lower())
    if len(w) < 3:
        return 0, []
    candidatas = []
    for j in range(len(cw) - len(w) + 1):
        if cw[j] not in w[:3] and cw[j + len(w) - 1] not in w[-3:]:
            continue
        r = difflib.SequenceMatcher(None, w, cw[j:j + len(w)], autojunk=False).ratio()
        if r >= 0.75:
            candidatas.append((r, j))
    exactas, vistas, ocupadas = 0, [], []
    for r, j in sorted(candidatas, key=lambda x: (-x[0], x[1])):  # la mejor ventana tapa a sus vecinas corridas
        if any(abs(j - k) < len(w) for k in ocupadas):
            continue
        ocupadas.append(j)
        if r == 1:
            exactas += 1
        else:
            vistas.append(" ".join(cw[j:j + len(w)]))
    return exactas, vistas[:5]


def cmd_repeticiones():
    ids = orden()
    textos = {i: leer(texto_vigente(i)) for i in ids if texto_vigente(i)}
    epis = epigrafes()
    if epis:
        textos["epígrafes"] = "\n".join(epis.values())
    if not textos:
        raise Fallo("No hay capítulos todavía.")
    conocidos = nombres_conocidos()
    total, conteo, ngramas = 0, Counter(), defaultdict(lambda: defaultdict(int))
    for i, t in textos.items():
        ws = palabras(t)
        total += len(ws)
        conteo.update(sin_tildes(w).lower() for w in ws)
        for k in (3, 4):
            for j in range(len(ws) - k + 1):
                if es_ngrama_util(ws[j:j + k], conocidos):
                    ngramas[" ".join(w.lower() for w in ws[j:j + k])][i] += 1
    lin = ["# Repeticiones en el libro", "", f"Generado por `herramientas/libro.py repeticiones`. Textos: {len(textos)}. "
           f"Palabras: {total}. Cuentan, no juzgan: los lee el editor de estilo y el editor estructural.", "",
           "## Ecos de cinco o más palabras entre textos", "",
           "Frases de 5+ palabras que aparecen en dos o más textos (sin nombres propios ni términos del glosario).", ""]
    lista_ecos = ecos(textos, conocidos)
    lin += [f"- «{f}»: {', '.join(d)}" for f, d in lista_ecos[:200]] or ["Ninguno."]
    lin += ["", "## Frases cortas repetidas (3 y 4 palabras, en 2+ textos y 3+ veces)", ""]
    cands = sorted(((sum(c.values()), g, c) for g, c in ngramas.items() if len(c) >= 2 and sum(c.values()) >= 3),
                   key=lambda x: (-x[0], -len(x[1])))
    vistos = []
    for tot, g, c in cands:
        if any(g in v for _, v in vistos):
            continue
        vistos.append((tot, g))
        lin.append(f"- «{g}»: {tot} veces ({', '.join(f'{i}×{x}' if x > 1 else i for i, x in c.items())})")
        if len(vistos) >= 100:
            break

    biblia = {n: RAIZ / "biblia" / f"{n}.md" for n in ("lecciones", "estilo", "referencias-humanas")}
    copias = []
    for nombre, f in biblia.items():
        if f.exists():
            for frase, donde in ecos({**{i: t for i, t in textos.items()}, f"biblia/{nombre}": leer(f)}, conocidos):
                if f"biblia/{nombre}" in donde:
                    copias.append(f"- «{frase}» (biblia/{nombre}.md): {', '.join(d for d in donde if not d.startswith('biblia'))}")
    lin += ["", "## Copias de la biblia (lecciones, guía de estilo, referencias humanas)", ""] + (copias or ["Ninguna."])

    lin += ["", "## Textos que se repiten iguales (hoja de estilo)", ""]
    for rt in textos_recurrentes():
        partes_rt = []
        for i, t in textos.items():
            ex, var = variantes(rt, t)
            if ex or var:
                partes_rt.append(f"{i}: {ex} exactas" + (f", variantes: {' | '.join(var)}" if var else ""))
        lin.append(f"- «{rt}»: {'; '.join(partes_rt) or 'no aparece'}")

    lexico = lexico_estilo()
    lin += ["", "## Léxico del §1.2 (máximo uno por capítulo; más de 8 en el libro es demasiado)", ""]
    lex_libro = Counter()
    for i, t in textos.items():
        st = sin_tildes(t)
        c = {w: contar_patron(rx, st, t) for w, rx in lexico.items()}
        c = {w: x for w, x in c.items() if x}
        lex_libro.update(c)
        rep = {w: x for w, x in c.items() if x > 1}
        if rep:
            lin.append(f"- {i}: " + ", ".join(f"{w}×{x}" for w, x in rep.items()))
    lin.append("- En el libro: " + (", ".join(f"{w} {x}{' ⚠' if x > 8 else ''}" for w, x in lex_libro.most_common()) or "-"))

    lin += ["", "## Cautelas y símiles por capítulo (por 1.000 palabras)", ""]
    for i, t in textos.items():
        m = medir_texto(t, lexico=lexico)
        lin.append(f"- {i}: cautelas {m['cautelas']} ({m['cautelas_1k']}) "
                   f"[{', '.join(f'{w}×{x}' for w, x in m['_cautelas'].items()) or '-'}] · "
                   f"símiles {m['similes']} ({m['similes_1k']}) · -mente {m['mente']}")

    unido = sin_tildes(" ".join(t.lower() for t in textos.values()))
    lin += ["", "## Familias de imágenes (por 10.000 palabras; capítulos con más usos)", ""]
    for fam, rx in FAMILIAS_IMAGEN.items():
        por_cap = {i: len(re.findall(rx, sin_tildes(t.lower()))) for i, t in textos.items()}
        tot = sum(por_cap.values())
        top = sorted(por_cap.items(), key=lambda x: -x[1])[:3]
        lin.append(f"- {fam}: {tot} ({10000 * tot / total:.1f}) · " + ", ".join(f"{i}×{x}" for i, x in top if x))

    lin += ["", "## Marcas de personaje (más de 2 en un capítulo se nota)", ""]
    for marca, rx in MARCAS_PERSONAJE.items():
        por_cap = {i: len(re.findall(rx, sin_tildes(t), re.I if marca != "Tomás: la Chola" else 0)) for i, t in textos.items()}
        lin.append(f"- {marca}: {sum(por_cap.values())} · " + (", ".join(f"{i}×{x}{' ⚠' if x > 2 else ''}"
                                                                         for i, x in por_cap.items() if x) or "-"))

    lin += ["", "## Gestos y frases de manual en el libro (por 10.000 palabras)", ""]
    for g in GESTOS + FRASES_TIC:
        x = len(re.findall(rf"\b{sin_tildes(g)}\b", unido))
        if x:
            lin.append(f"- {g}: {x} ({10000 * x / total:.1f}){' ⚠' if 10000 * x / total > 3 else ''}")
    escribir(RAIZ / "informes" / "repeticiones.md", "\n".join(lin) + "\n")
    print(f"informes/repeticiones.md · {len(lista_ecos)} ecos de 5+ palabras · {len(vistos)} frases cortas · "
          f"{len(copias)} copias de la biblia")
    return {"ruta": "informes/repeticiones.md", "ecos": len(lista_ecos), "frases": len(vistos), "copias": len(copias)}


# ---------------------------------------------------------------------------
# Citas de los informes y relevos

RX_CITAS = r"«([^«»]+)»|“([^“”]+)”|\"([^\"\n]+)\""


def cmd_citas(informe, texto):
    fi, ft = RAIZ / informe, RAIZ / texto
    for f in (fi, ft):
        if not f.exists():
            raise Fallo(f"No existe {f}.")
    ti = leer(fi)
    destino = normalizar(leer(ft))
    total, faltan, excluidas = 0, [], 0
    for m in re.finditer(RX_CITAS, ti):
        cita = next(g for g in m.groups() if g)
        if contar_palabras(cita) < 6:
            continue
        antes = ti[max(0, m.start() - 25):m.start()].lower()
        if re.search(r"(→|->|=>|\bpor\s*$|propuesta\W*$|sugerencia\W*$|reescritura\W*$)", antes):
            excluidas += 1
            continue
        total += 1
        trozos = [t for t in re.split(r"…|\.\.\.|\[…\]|\[\.\.\.\]|\(…\)", cita) if contar_palabras(t) >= 2]
        if not trozos or not all(esta_en(t, destino) for t in trozos):
            faltan.append(cita.strip()[:80])
    prop = round(len(faltan) / total, 3) if total else 0.0
    for c in faltan:
        print(f"NO ESTÁ: «{c}»")
    print(f"{informe}: {total} citas de 6+ palabras · {len(faltan)} no están en {texto} ({prop:.0%})"
          + (f" · {excluidas} propuestas de reemplazo no contadas" if excluidas else ""))
    return {"total": total, "no_encontradas": len(faltan), "proporcion": prop, "faltan": faltan[:10]}


def cmd_verificar_relevo(notas, parte):
    f = RAIZ / notas
    if not f.exists():
        raise Fallo(f"No existe {notas}.")
    esperados = cmd_ids(parte)["ids"]
    leidos, segmentos = set(), 0
    lineas = leer(f).splitlines()
    for k, linea in enumerate(lineas):
        m = re.match(r"^\W*LE[IÍ]DOS\W*:(.*)$", linea, re.I)
        if not m:
            continue
        segmentos += 1
        trozo = [m.group(1)]
        for l2 in lineas[k + 1:]:
            if not re.match(r"\s*[-*]\s", l2):
                break
            trozo.append(l2)
        leidos.update(re.findall(RX_ID, " ".join(trozo)))
    faltan = [i for i in esperados if i not in leidos]
    print(f"{notas}: {segmentos} líneas LEIDOS · leídos {len(leidos & set(esperados))} de {len(esperados)}"
          + (f" · faltan: {', '.join(faltan)}" if faltan else ""))
    return {"faltan": faltan, "segmentos": segmentos}


# ---------------------------------------------------------------------------
# Contexto previo del escritor y de los revisores

def primeras_lineas(t, n):
    res = [l.strip() for l in t.splitlines() if l.strip() and not l.strip().startswith("#")]
    return [l[:300] for l in res[:n]]


def promesas_que_paga(i):
    f = ruta_ficha(i)
    if not f.exists():
        return []
    sec = seccion(leer(f), "Promesas que paga") or ""
    return list(dict.fromkeys(re.findall(r"P-\d+", sec)))


def bloque_siembras(i):
    pids = promesas_que_paga(i)
    if not pids:
        return ["(la ficha no paga promesas)"]
    try:
        filas, col_p, col_s, _, _, col_a = filas_ledger()
    except Fallo:
        return ["(no hay ledger.md)"]
    res = []
    for pid in pids:
        fila = next((fl for fl in filas if id_promesa(fl, col_p) == pid), None)
        if not fila:
            res.append(f"### {pid}\n\n(no está en el ledger)")
            continue
        anclas = anclas_de(fila.get(col_a, "")) if col_a else []
        trozos = []
        for et, fu in fuentes_de_siembra(fila.get(col_s, "")) if col_s else []:
            t = texto_de_fuente(fu)
            if not t:
                continue
            for a in anclas:
                for p in parrafos(t):
                    if esta_en(a, normalizar(p)):
                        trozos.append(f"En {et}:\n\n> " + p.replace("\n", "\n> "))
                        break
        cuerpo = "\n\n".join(dict.fromkeys(trozos)) or (
            "(sin ancla en el ledger)" if not anclas else f"(ancla «{anclas[0]}» no encontrada en el texto de siembra)")
        titulo = re.sub(rf"^\s*{pid}\s*", "", fila.get(col_p, ""))[:120]
        res.append(f"### {pid}: {titulo}\n\n{cuerpo}\n")
    return res


def aparece(p, texto, todos):
    """¿Aparece el personaje? Por su nombre completo o por un nombre que no comparte con nadie
    (Etchart no sirve: es de Lucía y de Marta)."""
    if re.search(rf"\b{re.escape(p['nombre'])}\b", texto):
        return True
    cuenta = Counter(t for q in todos for t in set(q["tokens"]))
    return any(cuenta[t] == 1 and re.search(rf"\b{re.escape(t)}\b", texto) for t in p["tokens"])


def cmd_contexto(i):
    ids = orden()
    if i not in ids:
        raise Fallo(f"{i} no está en el orden de lectura (escaleta/orden.md).")
    previos = ids[:ids.index(i)]
    previo = previos[-1] if previos else None
    con_resumen = [j for j in previos if (RAIZ / "resumenes" / f"{j}.md").exists()]
    completos, comprimidos = con_resumen[-3:], con_resumen[:-3]
    ficha = leer(ruta_ficha(i)) if ruta_ficha(i).exists() else ""

    def armar(lineas_por_resumen):
        b = [f"# Contexto previo de {i}", "",
             f"Generado por `herramientas/libro.py contexto {i}`. Todo lo de acá es estado ANTES de {i}, en orden de lectura.", ""]
        b += ["## Resúmenes anteriores, comprimidos", ""]
        for j in comprimidos:
            b.append(f"- **{j}**: " + " / ".join(primeras_lineas(leer(RAIZ / "resumenes" / f"{j}.md"), lineas_por_resumen)))
        if not comprimidos:
            b.append("(ninguno)")
        b += ["", "## Últimos resúmenes", ""]
        for j in completos:
            b += [f"### {j}", "", sin_encabezado(leer(RAIZ / "resumenes" / f"{j}.md")), ""]
        if not completos:
            b.append("(ninguno)")
        b += ["", f"## Estado de los hilos después de {previo or '—'}", ""]
        snap = RAIZ / "escaleta" / "estado-hilos" / f"{previo}.md" if previo else None
        b.append(leer(snap).strip() if snap and snap.exists() else
                 (f"(falta escaleta/estado-hilos/{previo}.md)" if previo else "(primer capítulo)"))
        b += ["", f"## Quién sabe qué antes de {i}", ""]
        cab, filas, _ = filas_sabe(i)
        b += (["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)] + ["| " + " | ".join(fl.values()) + " |" for fl in filas]
              if filas else ["(nada registrado)"])
        b += ["", "## Siembras que paga este capítulo (texto canónico de la siembra)", ""] + bloque_siembras(i)
        b += ["", "## Voces de los personajes del capítulo", ""]
        todos = personajes()
        en_ficha = [p for p in todos if aparece(p, ficha, todos)]
        for p in en_ficha:
            if p["voz"]:
                b += [f"**{p['nombre']}**", *p["voz"], ""]
        b += ["", "## Recordatorios: personajes de la ficha ausentes hace más de cinco capítulos", ""]
        textos_prev = [(j, leer(texto_vigente(j))) for j in previos if texto_vigente(j)]
        recordar = []
        for p in en_ficha:
            ult = None
            for k, (j, t) in enumerate(textos_prev):
                if aparece(p, t, todos):
                    ult = k
            if ult is not None and len(textos_prev) - ult > 5:
                recordar.append(f"- {p['nombre']}: última aparición en {textos_prev[ult][0]} "
                                f"(hace {len(textos_prev) - ult} capítulos)")
        b += recordar or ["(ninguno)"]
        b += ["", "## Imágenes ya usadas en los últimos cinco capítulos: no repetir", ""]
        imagenes = []
        for j, t in textos_prev[-5:]:
            for m in re.finditer(r"\bcomo (?:si|un|una)\b[^.;:!?\n—»]{3,60}", t):
                imagenes.append(f"- {j}: «{m.group(0).strip()}»")
        b += list(dict.fromkeys(imagenes))[:40] or ["(ninguna)"]
        return "\n".join(b) + "\n"

    texto = armar(3)
    if len(texto) // 4 > OBJETIVO_TOKENS:
        texto = armar(1)
    tokens = len(texto) // 4
    salida = TRABAJO / f"contexto-previo-{i}.md"
    escribir(salida, texto)
    print(f"{rel(salida)} · ~{tokens} tokens" + (f" · SUPERA el objetivo de {OBJETIVO_TOKENS}" if tokens > OBJETIVO_TOKENS else ""))
    return {"ruta": rel(salida), "tokens_aprox": tokens}


# ---------------------------------------------------------------------------
# Bordes, preguntas y manuscrito

def separar_titulo(t, defecto):
    lineas = t.strip().split("\n")
    if lineas and re.match(r"#\s", lineas[0]):
        return lineas[0].lstrip("# ").strip(), "\n".join(lineas[1:]).strip()
    return defecto, t.strip()


def cmd_bordes():
    ids = orden()
    lin = ["# Bordes de los capítulos", "", "Generado por `herramientas/libro.py bordes`: título, primer y último párrafo de "
           "cada capítulo en orden de lectura, con un conteo burdo (tipo de apertura y de cierre, pregunta, última oración "
           "de menos de 8 palabras). Lo leen el editor estructural y el editor editorial.", "", "## Títulos", ""]
    cuerpos, n = [], 0
    for i in ids:
        f = texto_vigente(i)
        if not f:
            continue
        n += 1
        titulo, cuerpo = separar_titulo(leer(f), "(sin título)")
        ps = cuerpo_de(cuerpo)
        if not ps:
            continue
        lin.append(f"- {i}: {titulo}")
        cuerpos += [f"## {i}: {titulo}", "",
                    f"Apertura: {tipo_borde(ps[0])} · cierre: {tipo_borde(ps[-1], final=True)}", "",
                    "**Primer párrafo**", "", ps[0], "", "**Último párrafo**", "", ps[-1], ""]
    escribir(RAIZ / "informes" / "bordes.md", "\n".join(lin + [""] + cuerpos) + "\n")
    print(f"informes/bordes.md · {n} capítulos")
    return {"ruta": "informes/bordes.md", "capitulos": n}


MARCAS_PREGUNTA = r"\b(NO VERIFICADO|DUDA|PROPUESTA|PENDIENTE FRAN)\b"
INFORMES_GENERADOS = {"tablero.md", "bordes.md", "metricas.md", "repeticiones.md", "siembras.md", "bitacora.md",
                      "preguntas-para-fran.md", "versiones-finales.md", "critica-workflow.md",
                      "disposicion-auditorias.md", "pendientes.md"}


def archivos_para_preguntas():
    res = []
    for d in ("dossiers", "investigacion", "escaleta", "capitulos", "epigrafes"):
        res += sorted((RAIZ / d).rglob("*.md"))
    res += [f for f in sorted((RAIZ / "informes").glob("*.md")) if f.name not in INFORMES_GENERADOS]
    if (RAIZ / "decisiones.md").exists():
        res.append(RAIZ / "decisiones.md")
    for i in orden():
        c = carpetas().get(i)
        if not c:
            continue
        v = mejor_version(i)
        d = RAIZ / "borradores" / c
        res += sorted(d.glob(f"{i}-v{v}-*.md")) if v else []
        res += [d / f"{i}-{x}.md" for x in ("plan", "problemas") if (d / f"{i}-{x}.md").exists()]
    return res


def cmd_preguntas():
    grupos = defaultdict(list)
    for f in archivos_para_preguntas():
        for k, linea in enumerate(leer(f).splitlines(), 1):
            m = re.search(MARCAS_PREGUNTA, linea)
            if m and not re.search(r"RESUELT|APLICAD|~~", linea, re.I):
                grupos[m.group(1)].append(f"- `{rel(f)}:{k}`: {linea.strip()[:300]}")
    pend = RAIZ / "informes" / "pendientes.md"
    if pend.exists():
        for k, linea in enumerate(leer(pend).splitlines(), 1):
            if re.search(RX_ID, linea) and linea.strip().startswith(("-", "*", "|")) and not re.search(r"RESUELT|~~", linea, re.I):
                grupos["BLOQUEANTE PENDIENTE"].append(f"- `informes/pendientes.md:{k}`: {linea.strip()[:300]}")
    orden_g = ["BLOQUEANTE PENDIENTE", "NO VERIFICADO", "DUDA", "PENDIENTE FRAN", "PROPUESTA"]
    lin = ["# Preguntas para Fran", "", "Generado por `herramientas/libro.py preguntas`: todo lo marcado NO VERIFICADO, cada "
           "DUDA del corrector sin resolver, cada bloqueante pendiente y cada PROPUESTA. Una línea resuelta se marca "
           "RESUELTO en su archivo y desaparece de acá.", ""]
    for g in orden_g:
        lin += [f"## {g} ({len(grupos[g])})", ""] + (grupos[g] or ["Ninguna."]) + [""]
    escribir(RAIZ / "informes" / "preguntas-para-fran.md", "\n".join(lin))
    total = sum(len(v) for v in grupos.values())
    print(f"informes/preguntas-para-fran.md · {total} preguntas")
    return {"ruta": "informes/preguntas-para-fran.md", "total": total, "por_marca": {g: len(grupos[g]) for g in orden_g}}


CREDITOS = ("Esta es una obra de ficción. Los nombres, personajes, lugares y sucesos son producto de la imaginación "
            "del autor o se usan de manera ficticia. Las personas y los hechos históricos reales que aparecen se tratan "
            "como se explica en la nota del autor, al final del libro, que separa lo documentado de la leyenda y de la "
            "invención.")


def limpiar_titulo(t):
    t = re.sub(r"^\s*(?:alternativa\s*)?\d+\s*[.:)\-–—]?\s*", "", t, flags=re.I)
    t = re.split(r"\s+[—–-]\s+|\s*\(|:\s", t)[0]
    return re.sub(r"[*_`«»\"“”]", "", t).strip()


def titulo_elegido():
    """Título de la línea `ELEGIDA:` de escaleta/alternativas/titulo.md. Si dice un número, el encabezado N."""
    f = RAIZ / "escaleta" / "alternativas" / "titulo.md"
    if not f.exists():
        return None
    t = leer(f)
    m = re.findall(r"^\W*ELEGIDA\W*:\s*(.+)$", t, re.M)
    if not m:
        return None
    eleccion = m[-1].strip()
    n = re.fullmatch(r"(?:alternativa\s*)?(\d+)\W*", eleccion, re.I)
    if n:
        opciones = [l.lstrip("#").strip() for l in t.splitlines() if re.match(r"#{2,}\s", l)]
        k = int(n.group(1))
        return limpiar_titulo(opciones[k - 1]) if 0 < k <= len(opciones) else None
    return limpiar_titulo(eleccion) or None


def titulo_del_libro():
    """El título elegido en escaleta/alternativas/titulo.md; una línea `TÍTULO: ...` en decisiones.md
    (la última) lo reemplaza. Si no hay ninguno, «Anomalía»."""
    titulo = titulo_elegido() or "Anomalía"
    fuentes = [RAIZ / "decisiones.md"]
    for f in fuentes:
        if f.exists():
            for m in re.finditer(r"^[^\n]*?\bT[IÍ]TULO[*_]*\s*:\s*(.+)$", leer(f), re.M):
                titulo = re.sub(r"[*_`«»\"]", "", m.group(1)).strip() or titulo
    return titulo


def sin_encabezado(t):
    return re.sub(r"\A\s*#[^\n]*\n", "", t).strip()


def como_cita(t):
    return "\n".join(l if l.startswith(">") else ("> " + l if l.strip() else ">") for l in t.strip().split("\n"))


def cmd_compilar(borrador=False):
    ids = orden()
    if not ids:
        raise Fallo("El orden de lectura está vacío (escaleta/orden.md).")
    sin_cerrar = [i for i in ids if not ruta_canon(i).exists()]
    if sin_cerrar and not borrador:
        raise Fallo(f"Faltan capítulos cerrados: {', '.join(sin_cerrar)}. Usá --borrador para compilar igual.")
    finales = {"Nota del autor": RAIZ / "capitulos" / "nota-del-autor.md",
               "Personajes": RAIZ / "capitulos" / "personajes.md"}
    faltan_finales = [rel(f) for f in finales.values() if not no_vacio(f)]
    if faltan_finales and not borrador:
        raise Fallo(f"Faltan {', '.join(faltan_finales)}. Usá --borrador para compilar igual.")
    titulo_libro = titulo_del_libro()
    epis = epigrafes()
    creditos_f = RAIZ / "capitulos" / "creditos.md"
    creditos = sin_encabezado(leer(creditos_f)) if no_vacio(creditos_f) else CREDITOS

    caps, sin_texto = [], []
    c = carpetas()
    for i in ids:
        f = texto_vigente(i)
        if not f:
            sin_texto.append(i)
            continue
        titulo, cuerpo = separar_titulo(leer(f), i)
        caps.append((i, c.get(i, ""), titulo, cuerpo))

    indice, cuerpo_libro, ya = [], [], set()
    for i, carp, titulo, cuerpo in caps:
        if carp in NOMBRES_PARTE and carp not in ya:
            ya.add(carp)
            cuerpo_libro.append(f"# {NOMBRES_PARTE[carp]}\n")
            indice.append(f"- {NOMBRES_PARTE[carp]}" + (f": {titulo}" if carp in ("prologo", "epilogo") else ""))
        if carp not in ("prologo", "epilogo"):
            indice.append(f"  - {titulo}")
        cuerpo_libro.append(f"## {titulo}\n")
        if i in epis:
            cuerpo_libro.append(como_cita(epis[i]) + "\n")
        cuerpo_libro.append(cuerpo + "\n")
    for nombre, f in finales.items():
        if no_vacio(f):
            indice.append(f"- {nombre}")
            cuerpo_libro.append(f"# {nombre}\n\n{sin_encabezado(leer(f))}\n")

    salida = [f"# {titulo_libro}\n", "---\n", creditos + "\n", "---\n", "# Índice\n", "\n".join(indice) + "\n", "---\n"]
    salida += cuerpo_libro
    destino = RAIZ / "manuscrito" / "anomalia.md"
    texto = "\n".join(salida)
    escribir(destino, texto)
    n = contar_palabras(texto)
    aviso = []
    if sin_cerrar:
        aviso.append(f"borrador: {', '.join(sin_cerrar)} sin cerrar")
    if sin_texto:
        aviso.append(f"sin texto: {', '.join(sin_texto)}")
    if faltan_finales:
        aviso.append(f"faltan {', '.join(faltan_finales)}")
    print(f"manuscrito/anomalia.md · «{titulo_libro}» · {len(caps)} capítulos · {n} palabras"
          + (f" ({'; '.join(aviso)})" if aviso else ""))
    return {"ruta": "manuscrito/anomalia.md", "titulo": titulo_libro, "capitulos": len(caps), "palabras": n,
            "borrador": borrador, "sin_cerrar": sin_cerrar, "sin_texto": sin_texto, "faltan_finales": faltan_finales}


# ---------------------------------------------------------------------------
# Línea de comandos

COMANDOS = {
    # nombre: (función, mínimo de argumentos, máximo (None = sin tope), banderas aceptadas)
    "ids": (cmd_ids, 1, 1, set()),
    "inventario": (cmd_inventario, 1, 1, set()),
    "estado-paso": (cmd_estado_paso, 2, 2, set()),
    "marcar": (cmd_marcar, 2, 2, set()),
    "fase-lista": (cmd_fase_lista, 1, 1, set()),
    "bitacora": (cmd_bitacora, 1, None, set()),
    "estado": (cmd_estado, 0, 0, set()),
    "tablero": (cmd_tablero, 0, 0, set()),
    "nueva-version": (cmd_nueva_version, 1, 2, set()),
    "diff": (cmd_diff, 3, 3, set()),
    "juicio": (cmd_juicio, 3, 3, {"--global"}),
    "veredicto": (cmd_veredicto, 3, 3, {"--global", "--corte", "--nueva"}),
    "cerrar": (cmd_cerrar, 2, 2, set()),
    "versiones-finales": (cmd_versiones_finales, 0, 0, set()),
    "contexto": (cmd_contexto, 1, 1, set()),
    "sabe": (cmd_sabe, 1, None, set()),
    "siembras": (cmd_siembras, 0, 0, set()),
    "metricas": (cmd_metricas, 0, 1, set()),
    "repeticiones": (cmd_repeticiones, 0, 0, set()),
    "citas": (cmd_citas, 2, 2, set()),
    "verificar-relevo": (cmd_verificar_relevo, 2, 2, set()),
    "nombres": (cmd_nombres, 0, 0, set()),
    "bordes": (cmd_bordes, 0, 0, set()),
    "preguntas": (cmd_preguntas, 0, 0, set()),
    "compilar": (cmd_compilar, 0, 0, {"--borrador"}),
}


def emitir(obj):
    sys.stdout.flush()
    print("JSON: " + json.dumps(obj, ensure_ascii=False, separators=(",", ":"), default=str), flush=True)


def main(argv):
    if not argv or argv[0] not in COMANDOS:
        print(__doc__)
        emitir({"error": f"comando desconocido: {argv[0] if argv else '(ninguno)'}"})
        return 2
    nombre, resto = argv[0], argv[1:]
    fn, minimo, maximo, validas = COMANDOS[nombre]
    banderas = {a for a in resto if a.startswith("--")} if nombre != "bitacora" else set()
    args = [a for a in resto if a not in banderas]
    if banderas - validas or len(args) < minimo or (maximo is not None and len(args) > maximo):
        print(__doc__)
        emitir({"error": f"argumentos inválidos para {nombre}: {' '.join(resto)}"})
        return 2
    kw = {}
    if "--global" in banderas:
        kw["global_"] = True
    if "--corte" in banderas:
        kw["corte"] = True
    if "--nueva" in banderas:
        kw["nueva_div"] = True
    if "--borrador" in banderas:
        kw["borrador"] = True
    try:
        res = fn(*args, **kw)
    except Fallo as e:
        print(f"ERROR: {e}")
        emitir({"error": str(e)})
        return 1
    except Exception as e:  # un error inesperado también sale con código distinto de cero y su JSON
        traceback.print_exc(file=sys.stdout)
        emitir({"error": f"{type(e).__name__}: {e}"})
        return 1
    emitir(res)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
