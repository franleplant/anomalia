"""Une las pistas m4a de audiolibro_qwen.py en un solo .m4b con capítulos (sin recodificar).

uso: python3 audiolibro_m4b.py OUTDIR [--titulo "Anomalía"] [--icloud DIR]
Lee OUTDIR/m4a/NN - Título.m4a en orden y escribe OUTDIR/<titulo>.m4b; con --icloud copia
también el .m4b y una copia .m4a del libro entero (que la app Archivos de iOS abre directo).
Requiere ffmpeg y ffprobe.
"""
import os, re, shutil, subprocess, sys, tempfile


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", f], capture_output=True, text=True, check=True).stdout)


def main():
    outdir = sys.argv[1]
    arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    titulo = arg("--titulo", "Anomalía"); icloud = arg("--icloud")
    d = os.path.join(outdir, "m4a")
    pistas = sorted(f for f in os.listdir(d) if re.match(r"\d\d - .*\.m4a$", f))
    tmp = tempfile.mkdtemp()
    lista = os.path.join(tmp, "lista.txt"); meta = os.path.join(tmp, "meta.txt")
    t = 0.0
    with open(lista, "w") as L, open(meta, "w") as M:
        M.write(";FFMETADATA1\ntitle=%s\nartist=%s\nalbum=%s\ngenre=Audiobook\n" % (titulo, titulo, titulo))
        for p in pistas:
            f = os.path.abspath(os.path.join(d, p))
            L.write("file '%s'\n" % f.replace("'", "'\\''"))
            s = dur(f)
            nombre = p[5:-4]
            M.write("[CHAPTER]\nTIMEBASE=1/1000\nSTART=%d\nEND=%d\ntitle=%s\n" % (t * 1000, (t + s) * 1000, nombre))
            t += s
    salida = os.path.join(outdir, titulo + ".m4b")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista,
                    "-i", meta, "-map_metadata", "1", "-map_chapters", "1", "-c", "copy", salida], check=True)
    print("%s: %d pistas, %.2f h" % (salida, len(pistas), t / 3600))
    if icloud:
        shutil.copy(salida, icloud)
        shutil.copy(salida, os.path.join(icloud, titulo + " (libro entero).m4a"))
        print("copiado a", icloud)


if __name__ == "__main__":
    main()
