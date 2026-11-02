#!/usr/bin/env python3
"""Linter de prosa para Anomalía.

Uso:
    python3 herramientas/lint.py ARCHIVO [ARCHIVO...]

Imprime un informe en markdown. Termina con una línea
`RESUMEN archivo=... palabras=... errores=... avisos=... densidad=...`
(densidad = errores + avisos cada 1000 palabras). Sale con código 1 si hay errores.

ERROR: viola una regla dura de biblia/estilo.md (se corrige siempre).
AVISO: patrón sospechoso que un humano o el editor tiene que mirar.
"""
import re
import statistics
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Listas

VETADAS = [
    r"un tapiz de", r"una danza de", r"una sinfon[ií]a de", r"un testimonio de",
    r"un recordatorio de", r"el aire estaba cargado", r"silencio (era )?ensordecedor",
    r"como si el tiempo se (hubiera|hubiese) detenido", r"el tiempo pareci[óo] detenerse",
    r"aire que no sab[ií]a que", r"no pudo evitar", r"sin poder evitar(lo)?",
    r"algo cambi[óo] en su mirada", r"sus ojos se oscurecieron",
    r"sonrisa que no lleg[óo] a sus ojos", r"una mezcla de \w+ y \w+",
    r"en un mundo (donde|en el que)", r"en ese (mismo )?momento", r"de alguna manera",
    r"(^|[.;] )y entonces", r"\bcrucial(es)?\b", r"\bintrincad[oa]s?\b",
    r"\bfascinante(s)?\b", r"\bvibrantes?\b", r"\bnaveg(ar|ó|aba|ando)\b",
    r"\bdesentra[ñn]", r"profundiz(ar|ó|aba) en", r"sumergi(rse|ó|da|do) en",
    r"a pesar de todo", r"despu[ée]s de todo", r"por primera vez en mucho tiempo",
    r"\bresuen(a|an)\b", r"\bresonó\b", r"\bresonaba(n)?\b",
    r"un escalofr[ií]o (le )?recorri[óo]", r"una oleada de",
    r"contuvo el aliento", r"solt[óo] (el|un) (aire|suspiro)",
]

CALCOS = [
    r"tom(ar|ó|aba|a) lugar", r"hac(er|e|ía) sentido", r"\ba nivel de\b",
    r"\bes por eso que\b", r"\ben base a\b", r"jug(ar|ó|aba|a) un (rol|papel) (clave|crucial|fundamental)",
    r"aplic(ar|ó) (para|a un puesto)", r"\beventualmente\b", r"\bal final del d[ií]a\b",
]

PENINSULARES = [r"\bcoches?\b", r"\bordenador(es)?\b", r"\bgafas\b", r"\bzumos?\b",
                r"\baparc(ar|ó|aba|ado)\b", r"\btío\b(?! (abuelo|segundo))", r"\bvale\b[,.!]"]

PARTES_CUERPO = (r"mano|manos|cabeza|ojos|brazo|brazos|pierna|piernas|boca|labios|dedos|"
                 r"hombros|hombro|cara|rostro|pie|pies|frente|cuello|espalda|pelo|nariz")
VERBOS_GESTO = (r"levant|baj|mov|cerr|abr|apret|frot|pas|alz|extend|met|sac|gir|lade|inclin|"
                r"sacud|rasc|tap|cruz|estir|agach|hund")
POSESIVO_CUERPO = rf"\b({VERBOS_GESTO})\w*\s+(su|sus)\s+({PARTES_CUERPO})\b"

EMOCION_NOMBRADA = (r"\b(sinti[óo]|sent[ií]a|experiment[óo]|la invadi[óo]|lo invadi[óo]|"
                    r"la embarg[óo]|lo embarg[óo])\s+(un |una )?(miedo|rabia|tristeza|alegr[ií]a|"
                    r"culpa|verg[üu]enza|alivio|angustia|terror|p[áa]nico|ira|nostalgia|"
                    r"felicidad|desesperaci[óo]n|ansiedad)")

RELLENO_GESTOS = r"\b(asinti[óo]|asent[ií]a|suspir[óo]|trag[óo] saliva|se encogi[óo] de hombros|pon[ií]a los ojos en blanco|puso los ojos en blanco)\b"

CONTRASTE_NEGADO = [
    # "No era X. Era Y." / "No es X, es Y."
    r"\bno (es|era|fue|son|eran|ser[áa])\b[^.;!?\n]{1,80}[.;,]\s*(es|era|fue|son|eran|ser[áa])\b",
    # "No se trataba de X, sino de Y"
    r"\bno se trat(a|aba|ó) de\b[^.\n]{1,80}\bsino\b",
    # "Más que X, era Y"
    r"^\s*m[áa]s que\b[^.\n]{1,60},\s*(es|era|fue)\b",
    r"\bno\b[^.;\n]{1,60}\bsino\b",
]

STOP = set("""a al algo algún alguna alguno algunos ante antes aquel aquella aquello aquí así aun aún
bajo bien cada casi como cómo con contra cual cuál cuando cuándo de del desde donde dónde dos
el él ella ellas ello ellos en entre era eran es esa ese eso esta este esto estaba estaban fue
fueron ha había habían hace hacia hasta hay la las le les lo los más me mi mí mientras mismo
muy nada ni no nos nunca o otra otro otros para pero poco por porque que qué quien quién se sea
ser si sí sido sin sobre solo su sus también tan tanto te tenía tiene todo todos tras tu tú un
una uno unos vez y ya yo había habían hubo estar estaba estuvo dijo""".split())

# ---------------------------------------------------------------------------

def parrafos(texto):
    """Devuelve [(nro_linea, parrafo)] ignorando encabezados, separadores y citas de markdown."""
    res, buf, inicio = [], [], None
    for i, linea in enumerate(texto.split("\n"), 1):
        l = linea.strip()
        if not l or l.startswith("#") or re.fullmatch(r"[*\-_ ]{3,}", l):
            if buf:
                res.append((inicio, " ".join(buf)))
            buf, inicio = [], None
            continue
        if inicio is None:
            inicio = i
        buf.append(l)
    if buf:
        res.append((inicio, " ".join(buf)))
    return res


def es_dialogo(p):
    return p.lstrip("> ").startswith("—")


def narracion_de(p):
    """Para un párrafo de diálogo, devuelve solo las acotaciones del narrador."""
    if not es_dialogo(p):
        return p
    trozos = p.lstrip("> ").split("—")
    return " ".join(t for k, t in enumerate(trozos) if k % 2 == 0)


def palabras(t):
    return re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", t)


def recorte(t, m, ancho=60):
    a, b = max(0, m.start() - 20), min(len(t), m.end() + 20)
    return ("…" if a else "") + t[a:b].replace("\n", " ") + ("…" if b < len(t) else "")


class Informe:
    def __init__(self):
        self.errores, self.avisos = [], []

    def e(self, linea, codigo, msg):
        self.errores.append((linea, codigo, msg))

    def a(self, linea, codigo, msg):
        self.avisos.append((linea, codigo, msg))


def revisar(ruta):
    texto = Path(ruta).read_text(encoding="utf-8")
    inf = Informe()
    ps = parrafos(texto)
    total_palabras = sum(len(palabras(p)) for _, p in ps)

    for n, p in ps:
        dial = es_dialogo(p)
        narr = narracion_de(p)

        # --- Puntuación y tipografía
        if "—" in p and not dial and not re.search(r":\s*—", p):
            inf.e(n, "RAYA", f"raya fuera de diálogo: {recorte(p, re.search('—', p))}")
        if dial:
            # En diálogo, las rayas de acotación deben ir en pares (o cerrar al final).
            # Una raya pegada a palabra a ambos lados indica un inciso mal usado.
            for m in re.finditer(r"\w—\w", p):
                inf.a(n, "RAYA", f"raya pegada entre palabras: {recorte(p, m)}")
        for m in re.finditer(r"–|--", p):
            inf.e(n, "GUION", f"guion corto o doble en lugar de raya: {recorte(p, m)}")
        if re.match(r"^[-–] ", p):
            inf.e(n, "DIALOGO", "diálogo con guion en lugar de raya (—)")
        if re.search(r"^—\s", p):
            inf.e(n, "DIALOGO", "espacio después de la raya de apertura")
        for m in re.finditer(r'"', p):
            inf.e(n, "COMILLAS", f"comillas rectas; usar « » (y “ ” dentro): {recorte(p, m)}")
            break
        for m in re.finditer(r"  +", p):
            inf.e(n, "ESPACIO", "espacios dobles")
            break
        for m in re.finditer(r"\s[,.;:?!)»]", p):
            inf.e(n, "ESPACIO", f"espacio antes de signo: {recorte(p, m)}")
        if p.count("¿") != p.count("?"):
            inf.e(n, "SIGNOS", "¿ y ? desparejos")
        if p.count("¡") != p.count("!"):
            inf.e(n, "SIGNOS", "¡ y ! desparejos")
        if p.count("«") != p.count("»"):
            inf.e(n, "COMILLAS", "« y » desparejas")
        if "!" in narr:
            inf.e(n, "EXCLAMACION", "exclamación en la narración")
        if re.search(r"\.\.\.|…", narr):
            inf.a(n, "SUSPENSIVOS", "puntos suspensivos en la narración")
        if re.search(r"\.\.\.", p):
            inf.e(n, "SUSPENSIVOS", "usar el carácter … en lugar de tres puntos")
        if re.search(r"¿[^?]*\?", narr):
            inf.a(n, "PREGUNTA", "pregunta en la narración (¿retórica del narrador?)")

        # --- Construcciones vetadas
        for rx in CONTRASTE_NEGADO:
            for m in re.finditer(rx, p, re.I | re.M):
                # En boca de un personaje es un aviso; en la narración, error.
                leve = dial or ("sino" in rx and "trat" not in rx)
                (inf.a if leve else inf.e)(n, "CONTRASTE", f"contraste negado: {recorte(p, m)}")
        for rx in VETADAS:
            for m in re.finditer(rx, p, re.I):
                inf.e(n, "VETADA", f"frase vetada: {recorte(p, m)}")
        for rx in CALCOS:
            for m in re.finditer(rx, p, re.I):
                inf.e(n, "CALCO", f"calco: {recorte(p, m)}")
        for rx in PENINSULARES:
            for m in re.finditer(rx, p, re.I):
                inf.a(n, "PENINSULAR", f"peninsularismo: {recorte(p, m)}")
        for m in re.finditer(POSESIVO_CUERPO, narr, re.I):
            inf.e(n, "POSESIVO", f"posesivo con parte del cuerpo: {recorte(narr, m)}")
        for m in re.finditer(EMOCION_NOMBRADA, narr, re.I):
            inf.a(n, "EMOCION", f"emoción nombrada: {recorte(narr, m)}")
        for m in re.finditer(RELLENO_GESTOS, narr, re.I):
            inf.a(n, "GESTO", f"gesto de relleno: {recorte(narr, m)}")
        for m in re.finditer(r"\bsólo\b|\b(éste|ésta|ése|ésa|aquél|aquélla|éstos|éstas|ésos|ésas)\b", p, re.I):
            inf.e(n, "TILDE", f"tilde que la RAE ya no usa: {m.group(0)}")
        for m in re.finditer(r"\b\w+(ándose|iéndose)\b", narr):
            inf.a(n, "GERUNDIO", f"posible gerundio de posterioridad: {recorte(narr, m)}")
        for m in re.finditer(r"\b(fue|fueron|era|eran|ha sido|había sido)\s+\w+(ado|ada|ados|adas|ido|ida|idos|idas)\s+por\b", narr, re.I):
            inf.a(n, "PASIVA", f"pasiva con agente: {recorte(narr, m)}")

        # --- Repetición cercana de palabras con contenido
        ws = palabras(narr)
        ultimos = {}
        for k, w in enumerate(ws):
            lw = w.lower()
            if len(lw) < 6 or lw in STOP or w[0].isupper():
                continue
            if lw in ultimos and k - ultimos[lw] <= 40:
                inf.a(n, "REPETICION", f"«{lw}» repetida a {k - ultimos[lw]} palabras")
            ultimos[lw] = k

    # --- Párrafos consecutivos con la misma primera palabra (narración)
    prev = None
    for n, p in ps:
        if es_dialogo(p):
            prev = None
            continue
        w = (palabras(p) or [""])[0].lower()
        if w and w == prev:
            inf.a(n, "INICIO", f"párrafo que empieza igual que el anterior: «{w}»")
        prev = w

    # --- Serie de párrafos cortos de narración (efecto dramático)
    racha = 0
    for n, p in ps:
        if not es_dialogo(p) and len(palabras(p)) <= 12:
            racha += 1
            if racha == 2:
                inf.a(n, "CORTOS", "dos o más párrafos cortos seguidos de narración")
        else:
            racha = 0

    # --- Oraciones: monotonía y comienzos repetidos
    narrativa = " ".join(narracion_de(p) for _, p in ps)
    oraciones = [o for o in re.split(r"(?<=[.!?…])\s+", narrativa) if palabras(o)]
    largos = [len(palabras(o)) for o in oraciones]
    estad = {}
    if len(largos) > 10:
        media = statistics.mean(largos)
        desv = statistics.pstdev(largos)
        estad = {"oraciones": len(largos), "media": round(media, 1), "cv": round(desv / media, 2)}
        if desv / media < 0.45:
            inf.a(0, "MONOTONIA", f"largo de oraciones demasiado parejo (cv={desv / media:.2f}, buscar ≥ 0.45)")
    racha, prev = 1, None
    for o in oraciones:
        w = palabras(o)[0].lower()
        racha = racha + 1 if w == prev else 1
        if racha == 3:
            inf.a(0, "INICIO", f"tres oraciones seguidas empiezan con «{w}»: «{o[:50]}…»")
        prev = w

    # --- Densidades
    if total_palabras:
        mente = len(re.findall(r"\b\w+mente\b", narrativa))
        por_mil = 1000 * mente / total_palabras
        estad["mente_x1000"] = round(por_mil, 1)
        if por_mil > 6:
            inf.a(0, "MENTE", f"{mente} adverbios en -mente ({por_mil:.1f} cada 1000 palabras; máximo 6)")
        triadas = len(re.findall(r"\b\w+, \w+ y \w+\b", narrativa))
        estad["triadas_x1000"] = round(1000 * triadas / total_palabras, 1)
        if 1000 * triadas / total_palabras > 3:
            inf.a(0, "TRIADA", f"{triadas} enumeraciones de tres («X, Y y Z») cada {total_palabras} palabras: revisar si son reflejo")

    # --- Extensión de capítulo
    nombre = Path(ruta).name
    if re.match(r"cap-\d+", nombre) and not re.search(r"-(notas|sistema|continuidad|problemas|hechos)", nombre):
        if total_palabras < 3000:
            inf.a(0, "EXTENSION", f"{total_palabras} palabras: por debajo de 3000")
        elif total_palabras > 7000:
            inf.a(0, "EXTENSION", f"{total_palabras} palabras: por encima de 7000")


    return inf, total_palabras, estad


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    hubo_errores = False
    for ruta in args:
        inf, total, estad = revisar(ruta)
        hubo_errores |= bool(inf.errores)
        print(f"# Lint: {ruta}\n")
        print(f"Palabras: {total}. " + ", ".join(f"{k}={v}" for k, v in estad.items()) + "\n")
        for titulo, lista in (("Errores", inf.errores), ("Avisos", inf.avisos)):
            print(f"## {titulo} ({len(lista)})\n")
            for linea, cod, msg in sorted(lista):
                print(f"- L{linea} [{cod}] {msg}" if linea else f"- [{cod}] {msg}")
            print()
        dens = round(1000 * (len(inf.errores) + len(inf.avisos)) / total, 1) if total else 0
        print(f"RESUMEN archivo={ruta} palabras={total} errores={len(inf.errores)} "
              f"avisos={len(inf.avisos)} densidad={dens}\n")
    sys.exit(1 if hubo_errores else 0)


if __name__ == "__main__":
    main()
