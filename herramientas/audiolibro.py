"""Audiolibro de manuscrito/anomalia.md con piper.

uso: python audiolibro.py MANUSCRITO OUTDIR [--solo N] [--workers K]
Genera OUTDIR/wav/NN.wav por pista, OUTDIR/mp3/NN - Título.mp3 y OUTDIR/<libro>.m4b con capítulos.
"""
import io, json, os, re, subprocess, sys, wave
from concurrent.futures import ProcessPoolExecutor

TTS = os.path.dirname(os.path.abspath(__file__))
VOZ = {"es": os.path.join(TTS, "es_AR-daniela-high.onnx"),
       "en": os.path.join(TTS, "en_US-ryan-high.onnx")}
RATE = 22050
PAUSA = {"par": 0.45, "titulo": 1.2, "escena": 1.6, "epigrafe": 0.9, "pista": 1.0}

MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
EN_STOP = set("the of and to was is in on at by for from with that this has have been were he she it which report reports said source".split())
ES_STOP = set("el la los las de del y que en un una por con para se no es fue era su al lo como".split())


# ---------- parseo ----------
def pistas(md):
    """Devuelve [(titulo, [bloques])]; bloque = (tipo, texto, lang)."""
    lines = md.split("\n")
    out, cur, parte, skip = [], None, None, False
    # portada
    cur = ["Para su destrucción", [("titulo", "Para su destrucción.", "es")]]
    out.append(cur)
    buf = []

    def flush():
        nonlocal buf
        if buf and cur is not None and not skip:
            add_bloque(cur[1], buf)
        buf = []

    for ln in lines[1:]:
        if ln.startswith("# "):
            flush()
            h = ln[2:].strip()
            skip = h == "Índice"
            if skip:
                continue
            if h.startswith("Parte") or h in ("Prólogo", "Epílogo"):
                parte = h
                continue
            # Nota del autor, Personajes: pista propia
            cur = [h, [("titulo", h + ".", "es")]]
            out.append(cur)
            parte = None
            continue
        if ln.startswith("## "):
            flush()
            h = ln[3:].strip()
            if parte:  # capítulo
                cur = [h, [("titulo", f"{parte}.", "es"), ("titulo", h + ".", "es")]]
                out.append(cur)
                parte = None
                continue
            if cur and cur[0] in ("Nota del autor", "Personajes"):
                cur[1].append(("titulo", h + ".", "es"))
                continue
            cur = [h, [("titulo", h + ".", "es")]]
            out.append(cur)
            continue
        if skip:
            continue
        if ln.strip() in ("---", "* * *", "***"):
            flush()
            if cur and len(cur[1]) > 2:
                cur[1].append(("escena", "", "es"))
            continue
        if ln.strip() == "":
            flush()
            continue
        buf.append(ln)
    flush()
    # limpiar escenas finales
    for t in out:
        while t[1] and t[1][-1][0] == "escena":
            t[1].pop()
    return [t for t in out if any(b[0] != "titulo" for b in t[1]) or t[0] == "Para su destrucción"]


_header = None


def add_bloque(bloques, buf):
    global _header
    cita = all(l.startswith(">") for l in buf)
    txt = " ".join(re.sub(r"^>\s?", "", l).strip() for l in buf).strip()
    if not txt:
        return
    if txt.startswith("- ") or txt.startswith("  - "):
        for it in re.split(r"\s*(?:^|\s)- ", " " + txt):
            if it.strip():
                bloques.append(("par", limpiar(it.strip(), "es"), "es"))
        return
    if "|" in txt:
        celdas = [c.strip() for c in txt.split("|")]
        if all(re.fullmatch(r"[\w ]+", c) for c in celdas) and not any(c[0].isdigit() for c in celdas if c):
            _header = celdas
            bloques.append(("epigrafe", limpiar(", ".join(celdas) + ".", "es"), "es"))
            return
        if _header and len(celdas) == len(_header):
            partes = [f"{h}: {v}" for h, v in zip(_header, celdas) if v not in ("—", "-", "")]
            bloques.append(("epigrafe", limpiar(". ".join(partes) + ".", "es"), "es"))
            return
        txt = txt.replace("|", ",")
    lang = idioma(txt) if cita else "es"
    bloques.append(("epigrafe" if cita else "par", limpiar(txt, lang), lang))


def idioma(t):
    w = re.findall(r"[a-záéíóúñ]+", t.lower())
    en = sum(x in EN_STOP for x in w)
    es = sum(x in ES_STOP for x in w)
    return "en" if en > es else "es"


# ---------- normalización ----------
def coord(m):
    g, mi, h = m.group(1), m.group(2), m.group(3)
    hs = {"S": "sur", "N": "norte", "E": "este", "W": "oeste", "O": "oeste"}[h]
    return f"{int(g)} grados {int(mi)} minutos {hs}"


UNI = {"min": "minutos", "kg": "kilos", "km": "kilómetros", "cm": "centímetros", "mm": "milímetros",
       "g": "gramos", "m": "metros", "s": "segundos", "h": "horas"}


RUMBO = {"NE": "noreste", "SE": "sudeste", "SO": "sudoeste", "NO": "noroeste", "N": "norte", "S": "sur", "E": "este", "O": "oeste"}


def unidad(m):
    n, u = m.group(1), UNI[m.group(2)]
    if u.endswith("s") and m.string[max(0, m.start()-1):m.start()+1].strip() in ("1",) and not m.string[max(0, m.start()-1):m.start()].isdigit():
        u = {"kilos": "kilo", "gramos": "gramo", "metros": "metro", "minutos": "minuto", "segundos": "segundo", "horas": "hora"}.get(u, u)
    return f"{n} {u}"


def limpiar(t, lang):
    t = re.sub(r"\*\*|\*|(?<!\w)_|_(?!\w)", "", t)
    t = re.sub(r"\[(.*?)\]\((.*?)\)", r"\1", t)
    t = t.replace("[…]", " ").replace("[...]", " ")
    t = t.replace("[TACHADO]", "redacted" if lang == "en" else "tachado")
    t = re.sub(r"\[([^\]]+)\]", r"\1", t)
    if lang == "es":
        t = re.sub(r"(\d+)°\s?(\d+)′\s?([NSEWO])", coord, t)
        t = t.replace("°", " grados ").replace("′", " minutos ").replace("″", " segundos ")
        t = re.sub(r"\b(\d{1,2})/(\d{1,2})/(\d{2,4})\b", lambda m: f"{int(m.group(1))} de {MESES[int(m.group(2))-1]} del {m.group(3)}" if 1 <= int(m.group(2)) <= 12 else m.group(0), t)
        t = re.sub(r"\b(\d{1,2})/(\d{1,2})\b(?!/)", lambda m: f"{int(m.group(1))} de {MESES[int(m.group(2))-1]}" if 1 <= int(m.group(2)) <= 12 else m.group(0), t)
        t = re.sub(r"\b([01]?\d|2[0-3])\.([0-5]\d)\b(?!\.\d)", lambda m: f"{int(m.group(1))} y {int(m.group(2))}" if m.group(2) != "00" else f"{int(m.group(1))} horas", t)
        t = re.sub(r"(\d)\s?(min|kg|km|cm|mm|g|m|s|h)\b", unidad, t)
        t = re.sub(r"[−–-](?=\d)", "menos ", t) if re.search(r"[−]\d", t) else t
        t = re.sub(r"grados C\b", "grados", t)
        t = re.sub(r"\b[Vv]iento (NE|SE|SO|NO|N|S|E|O)\b", lambda m: "viento " + RUMBO[m.group(1)], t)
        t = re.sub(r"\bP\. F\.", "Pedro Freire", t)
        t = re.sub(r"\(R\)", "retirado", t)
        t = re.sub(r"\bSr\.", "señor", t)
        t = re.sub(r"\bD\. (?=[A-Z])", "don ", t)
    t = t.replace("«", "").replace("»", "")
    t = re.sub(r"\s+", " ", t).strip()
    return t


# ---------- síntesis ----------
_voces = {}


def voz(lang):
    if lang not in _voces:
        from piper import PiperVoice
        _voces[lang] = PiperVoice.load(VOZ[lang])
    return _voces[lang]


def sintetizar(texto, lang, escala):
    from piper.config import SynthesisConfig
    b = io.BytesIO()
    with wave.open(b, "wb") as w:
        voz(lang).synthesize_wav(texto, w, syn_config=SynthesisConfig(length_scale=escala))
    b.seek(0)
    with wave.open(b, "rb") as r:
        assert r.getframerate() == RATE, r.getframerate()
        return r.readframes(r.getnframes())


def silencio(seg):
    return b"\x00\x00" * int(RATE * seg)


def hacer_pista(args):
    n, titulo, bloques, outdir = args
    dest = os.path.join(outdir, "wav", f"{n:02d}.wav")
    if os.path.exists(dest):
        return dest
    pcm = [silencio(0.6)]
    for tipo, txt, lang in bloques:
        if tipo == "escena":
            pcm.append(silencio(PAUSA["escena"]))
            continue
        if not txt:
            continue
        escala = 1.05 if tipo == "epigrafe" else 1.0
        pcm.append(sintetizar(txt, lang, escala))
        pcm.append(silencio(PAUSA[tipo]))
    pcm.append(silencio(PAUSA["pista"]))
    tmp = dest + ".tmp"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        w.writeframes(b"".join(pcm))
    os.replace(tmp, dest)
    return dest


def dur(path):
    with wave.open(path, "rb") as r:
        return r.getnframes() / r.getframerate()


def main():
    md_path, outdir = sys.argv[1], sys.argv[2]
    solo = int(sys.argv[sys.argv.index("--solo") + 1]) if "--solo" in sys.argv else None
    workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 4
    md = open(md_path, encoding="utf-8").read()
    ps = pistas(md)
    os.makedirs(os.path.join(outdir, "wav"), exist_ok=True)
    os.makedirs(os.path.join(outdir, "mp3"), exist_ok=True)
    with open(os.path.join(outdir, "pistas.json"), "w") as f:
        json.dump([[t, b] for t, b in ps], f, ensure_ascii=False, indent=1)
    trabajos = [(i, t, b, outdir) for i, (t, b) in enumerate(ps) if solo is None or i == solo]
    with ProcessPoolExecutor(workers) as ex:
        for d in ex.map(hacer_pista, trabajos):
            print("ok", d, flush=True)
    if solo is not None:
        return
    # mp3 por pista
    libro = "Para su destrucción"
    for i, (t, _) in enumerate(ps):
        w = os.path.join(outdir, "wav", f"{i:02d}.wav")
        safe = re.sub(r"[/:]", "-", t)
        m = os.path.join(outdir, "mp3", f"{i:02d} - {safe}.mp3")
        if not os.path.exists(m):
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w, "-codec:a", "libmp3lame", "-b:a", "64k",
                            "-metadata", f"title={t}", "-metadata", f"album={libro}", "-metadata", f"track={i+1}/{len(ps)}",
                            "-metadata", "artist=Anomalía", m], check=True)
    # m4b con capítulos
    lista = os.path.join(outdir, "concat.txt")
    meta = os.path.join(outdir, "capitulos.txt")
    with open(lista, "w") as f:
        for i in range(len(ps)):
            f.write(f"file '{os.path.join(os.path.abspath(outdir), 'wav', f'{i:02d}.wav')}'\n")
    t0 = 0.0
    with open(meta, "w") as f:
        f.write(f";FFMETADATA1\ntitle={libro}\nalbum={libro}\nartist=Anomalía\ngenre=Audiobook\n")
        for i, (t, _) in enumerate(ps):
            d = dur(os.path.join(outdir, "wav", f"{i:02d}.wav"))
            f.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(t0*1000)}\nEND={int((t0+d)*1000)}\ntitle={t}\n")
            t0 += d
    m4b = os.path.join(outdir, f"{libro}.m4b")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-i", meta,
                    "-map_metadata", "1", "-map_chapters", "1", "-codec:a", "aac", "-b:a", "64k", "-movflags", "+faststart",
                    m4b], check=True)
    print(f"m4b {m4b} · {len(ps)} pistas · {t0/3600:.2f} h")


if __name__ == "__main__":
    main()
