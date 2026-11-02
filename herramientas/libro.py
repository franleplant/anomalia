#!/usr/bin/env python3
"""Herramientas de libro completo para Anomalía.

Uso:
    python3 herramientas/libro.py tablero        → informes/tablero.md
    python3 herramientas/libro.py repeticiones   → informes/repeticiones.md
    python3 herramientas/libro.py compilar       → manuscrito/anomalia.md

Convenciones que estas herramientas leen:
- Ficha:      escaleta/<prologo|parte-N|epilogo>/cap-NN.md
- Dossier:    dossiers/cap-NN.md
- Borrador:   borradores/<carpeta>/cap-NN-vX.md
- Notas:      borradores/<carpeta>/cap-NN-vX-notas-<lector>.md, con una línea
              `PUNTAJES: tension=8 claridad=7 ...` y otra `VEREDICTO: PASA|VUELVE`
- Capítulo cerrado (texto canónico): capitulos/cap-NN.md (el epílogo es cap-99)
- Epígrafes:  epigrafes/parte-N.md con secciones `## cap-NN`
"""
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "herramientas"))
import lint  # noqa: E402

NOMBRES_PARTE = {
    "prologo": "Prólogo", "parte-1": "Parte Uno", "parte-2": "Parte Dos", "parte-3": "Parte Tres",
    "parte-4": "Parte Cuatro", "parte-5": "Parte Cinco", "epilogo": "Epílogo",
}
ORDEN_PARTE = list(NOMBRES_PARTE)


def num(path):
    m = re.search(r"cap-(\d+)", path.name)
    return int(m.group(1)) if m else None


def mapa_capitulos():
    """{nro: carpeta} según la escaleta; si no hay ficha, según capitulos/ o borradores/."""
    mapa = {}
    for f in (RAIZ / "escaleta").glob("*/cap-*.md"):
        if re.fullmatch(r"cap-\d+\.md", f.name):
            mapa[num(f)] = f.parent.name
    for f in list((RAIZ / "capitulos").glob("cap-*.md")) + list((RAIZ / "borradores").glob("*/cap-*-v*.md")):
        n = num(f)
        if n is not None and n not in mapa:
            mapa[n] = f.parent.name if f.parent.name != "capitulos" else "?"
    return dict(sorted(mapa.items()))


def ultimo_borrador(n, carpeta):
    vs = []
    for f in (RAIZ / "borradores" / carpeta).glob(f"cap-{n:02d}-v*.md"):
        m = re.fullmatch(rf"cap-{n:02d}-v(\d+)\.md", f.name)
        if m:
            vs.append((int(m.group(1)), f))
    return max(vs)[1] if vs else None


def notas(n, carpeta):
    """Puntajes y veredictos de las notas del borrador más reciente que tenga notas."""
    res = defaultdict(dict)
    for f in (RAIZ / "borradores" / carpeta).glob(f"cap-{n:02d}-v*-notas-*.md"):
        m = re.fullmatch(rf"cap-{n:02d}-v(\d+)-notas-(.+)\.md", f.name)
        if not m:
            continue
        v, lector = int(m.group(1)), m.group(2)
        t = f.read_text(encoding="utf-8")
        p = re.search(r"^PUNTAJES:(.*)$", t, re.M)
        d = re.search(r"^VEREDICTO:\s*(\S+)", t, re.M)
        res[v][lector] = (
            {k: int(x) for k, x in re.findall(r"(\w+)=(\d+)", p.group(1))} if p else {},
            d.group(1) if d else "?",
        )
    if not res:
        return None, {}
    v = max(res)
    return v, res[v]


def tablero():
    filas, total = [], 0
    for n, carpeta in mapa_capitulos().items():
        ficha = (RAIZ / "escaleta" / carpeta / f"cap-{n:02d}.md").exists()
        dossier = (RAIZ / "dossiers" / f"cap-{n:02d}.md").exists()
        cerrado = RAIZ / "capitulos" / f"cap-{n:02d}.md"
        texto = cerrado if cerrado.exists() else ultimo_borrador(n, carpeta)
        palabras = errores = avisos = dens = "-"
        if texto:
            inf, palabras, _ = lint.revisar(texto)
            errores, avisos = len(inf.errores), len(inf.avisos)
            dens = round(1000 * (errores + avisos) / palabras, 1) if palabras else 0
            total += palabras
        v, ns = notas(n, carpeta)
        puntajes = []
        for lector, (pts, ver) in sorted(ns.items()):
            minimo = min(pts.values()) if pts else "?"
            puntajes.append(f"{lector}: mín {minimo} {ver}")
        filas.append(
            f"| {n:02d} | {NOMBRES_PARTE.get(carpeta, carpeta)} | {'✓' if ficha else ''} | {'✓' if dossier else ''} "
            f"| {texto.name if texto else ''} | {'✓' if cerrado.exists() else ''} | {palabras} | {errores} | {avisos} "
            f"| {dens} | {'; '.join(puntajes)} |"
        )
    salida = RAIZ / "informes" / "tablero.md"
    salida.parent.mkdir(exist_ok=True)
    salida.write_text(
        "# Tablero\n\nGenerado por `herramientas/libro.py tablero`.\n\n"
        f"**Palabras totales:** {total}\n\n"
        "| cap | parte | ficha | dossier | texto vigente | cerrado | palabras | errores | avisos | densidad | lectores (última versión) |\n"
        "|---|---|---|---|---|---|---|---|---|---|---|\n" + "\n".join(filas) + "\n",
        encoding="utf-8",
    )
    print(salida.read_text(encoding="utf-8"))


def textos_libro():
    """Texto vigente de cada capítulo: el cerrado si existe, si no el último borrador."""
    res = {}
    for n, carpeta in mapa_capitulos().items():
        cerrado = RAIZ / "capitulos" / f"cap-{n:02d}.md"
        f = cerrado if cerrado.exists() else ultimo_borrador(n, carpeta)
        if f:
            res[n] = f.read_text(encoding="utf-8")
    return res


# Palabras del registro culto que se vuelven tic si se abusa de ellas (umbral: veces cada 10.000 palabras).
TICS = {
    "acaso": 4, "quizá": 4, "apenas": 6, "harto": 2, "otrora": 1, "sendos": 1, "sendas": 1,
    "columbrar": 1, "columbró": 1, "herrumbre": 1, "umbral": 2, "crepúsculo": 1, "minucioso": 1,
    "minuciosa": 1, "vasto": 1, "vasta": 1, "ínfimo": 1, "ínfima": 1, "exacto": 2, "exacta": 2,
    "indescifrable": 1, "pertinaz": 1, "lóbrego": 1, "lóbrega": 1, "aciago": 1,
}
FRASES_TIC = ["no sin", "no ignoraba", "no es imposible", "a la sazón", "antes bien"]


def repeticiones():
    textos = textos_libro()
    if not textos:
        print("No hay capítulos todavía.")
        return
    total = 0
    ngramas = defaultdict(lambda: defaultdict(int))
    conteo = Counter()
    for n, t in textos.items():
        ws = [w.lower() for w in lint.palabras(t)]
        total += len(ws)
        conteo.update(ws)
        for k in (3, 4, 5):
            for i in range(len(ws) - k + 1):
                g = ws[i:i + k]
                if sum(w not in lint.STOP for w in g) >= 2:
                    ngramas[" ".join(g)][n] += 1
    lineas = ["# Repeticiones en el libro\n", f"Capítulos analizados: {len(textos)}. Palabras: {total}.\n"]

    lineas.append("## Frases repetidas entre capítulos\n")
    lineas.append("Grupos de 3 a 5 palabras que aparecen en 2 o más capítulos y 3 o más veces en total. "
                  "Los nombres propios y las frases de época pueden estar bien; las imágenes y gestos repetidos, no.\n")
    candidatos = [(sum(c.values()), g, c) for g, c in ngramas.items() if len(c) >= 2 and sum(c.values()) >= 3]
    # quedarse con el n-grama más largo cuando uno contiene a otro con el mismo conteo
    candidatos.sort(key=lambda x: (-x[0], -len(x[1])))
    vistos = []
    for tot, g, c in candidatos:
        if any(g in v and tot <= vt for vt, v in vistos):
            continue
        vistos.append((tot, g))
        caps = ", ".join(f"{n:02d}×{x}" if x > 1 else f"{n:02d}" for n, x in sorted(c.items()))
        lineas.append(f"- «{g}»: {tot} veces (caps {caps})")
        if len(vistos) >= 150:
            break

    lineas.append("\n## Tics del registro culto\n")
    lineas.append("Veces cada 10.000 palabras, contra el umbral tolerado.\n")
    for w, umbral in TICS.items():
        x = conteo[w]
        tasa = 10000 * x / total
        if tasa > umbral:
            lineas.append(f"- **{w}**: {x} veces ({tasa:.1f} cada 10.000; umbral {umbral})")
    unido = " ".join(lint.palabras(" ".join(textos.values()))).lower()
    for f in FRASES_TIC:
        x = unido.count(f)
        if 10000 * x / total > 2:
            lineas.append(f"- **{f}**: {x} veces")

    lineas.append("\n## Gestos y verbos de relleno (libro entero)\n")
    for w in ["asintió", "suspiró", "sonrió", "frunció", "tragó", "encogió", "miró", "parpadeó", "carraspeó"]:
        lineas.append(f"- {w}: {conteo[w]}")

    salida = RAIZ / "informes" / "repeticiones.md"
    salida.parent.mkdir(exist_ok=True)
    salida.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(salida.read_text(encoding="utf-8"))


def epigrafes():
    res = {}
    for f in (RAIZ / "epigrafes").glob("parte-*.md"):
        partes = re.split(r"^##\s+cap-(\d+)\s*$", f.read_text(encoding="utf-8"), flags=re.M)
        for i in range(1, len(partes), 2):
            res[int(partes[i])] = partes[i + 1].strip()
    return res


def compilar():
    mapa = mapa_capitulos()
    epis = epigrafes()
    faltan = [n for n in mapa if not (RAIZ / "capitulos" / f"cap-{n:02d}.md").exists()]
    salida = ["% Anomalía\n"]
    parte_actual = None
    for n, carpeta in mapa.items():
        f = RAIZ / "capitulos" / f"cap-{n:02d}.md"
        if not f.exists():
            continue
        if carpeta != parte_actual and carpeta.startswith("parte-"):
            salida.append(f"\n# {NOMBRES_PARTE[carpeta]}\n")
        parte_actual = carpeta
        texto = f.read_text(encoding="utf-8").strip()
        # El título del capítulo es la primera línea con '#'; el epígrafe va justo debajo.
        lineas = texto.split("\n")
        if lineas and lineas[0].startswith("#"):
            titulo, cuerpo = lineas[0].lstrip("# ").strip(), "\n".join(lineas[1:]).strip()
        else:
            titulo, cuerpo = NOMBRES_PARTE.get(carpeta, f"Capítulo {n}"), texto
        salida.append(f"\n## {titulo}\n")
        if n in epis:
            salida.append("\n".join("> " + l if l.strip() else ">" for l in epis[n].split("\n")) + "\n")
        salida.append(cuerpo + "\n")
    destino = RAIZ / "manuscrito" / "anomalia.md"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text("\n".join(salida), encoding="utf-8")
    print(f"Manuscrito: {destino.relative_to(RAIZ)}")
    if faltan:
        print(f"Capítulos sin cerrar (no incluidos): {', '.join(f'{n:02d}' for n in faltan)}")
    try:
        subprocess.run(["pandoc", str(destino), "-o", str(destino.with_suffix(".epub"))], check=True)
        print(f"EPUB: {destino.with_suffix('.epub').relative_to(RAIZ)}")
    except (FileNotFoundError, subprocess.CalledProcessError):
        pass


if __name__ == "__main__":
    comandos = {"tablero": tablero, "repeticiones": repeticiones, "compilar": compilar}
    if len(sys.argv) != 2 or sys.argv[1] not in comandos:
        print(__doc__)
        sys.exit(2)
    comandos[sys.argv[1]]()
