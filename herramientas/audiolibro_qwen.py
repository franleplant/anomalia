"""Audiolibro con Qwen3-TTS (clonado de una voz de referencia), en orden, pista por pista.

uso: python audiolibro_qwen.py MANUSCRITO OUTDIR REF_WAV REF_TXT [--icloud DIR] [--desde N] [--hasta N]
Cada pista: OUTDIR/wav/NN.wav, OUTDIR/m4a/NN - Título.m4a (y copia a --icloud si se da).
"""
import os, re, sys, time, json, subprocess
import numpy as np, soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audiolibro as base  # parseo y normalización

MODELO = "mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16"
PAUSA = {"par": 0.6, "titulo": 1.3, "escena": 1.8, "epigrafe": 0.9}
MAX_PAL = 45  # palabras por bloque de síntesis


def trozos(txt):
    """Parte un párrafo largo en grupos de oraciones de hasta ~MAX_PAL palabras."""
    if len(txt.split()) <= MAX_PAL:
        return [txt]
    ors = re.split(r"(?<=[.!?…])\s+(?=[—¿¡A-ZÁÉÍÓÚÑ«])", txt)
    out, cur = [], ""
    for o in ors:
        if cur and len((cur + " " + o).split()) > MAX_PAL:
            out.append(cur); cur = o
        else:
            cur = (cur + " " + o).strip()
    if cur:
        out.append(cur)
    # oraciones gigantes: cortar en ; o :
    fin = []
    for c in out:
        if len(c.split()) > MAX_PAL * 1.6:
            partes = re.split(r"(?<=[;:])\s+", c)
            acc = ""
            for p in partes:
                if acc and len((acc + " " + p).split()) > MAX_PAL:
                    fin.append(acc); acc = p
                else:
                    acc = (acc + " " + p).strip()
            if acc:
                fin.append(acc)
        else:
            fin.append(c)
    return fin


def nivelar(a, rms_obj=0.06):
    r = float(np.sqrt(np.mean(a ** 2))) if len(a) else 0
    if r > 1e-4:
        a = a * (rms_obj / r)
    return np.clip(a, -0.98, 0.98)


def recortar(a, sr, umbral=0.01):
    idx = np.flatnonzero(np.abs(a) > umbral)
    if len(idx) == 0:
        return a
    i0 = max(0, idx[0] - int(0.05 * sr)); i1 = min(len(a), idx[-1] + int(0.15 * sr))
    return a[i0:i1]


class Voz:
    def __init__(self, ref_wav, ref_txt):
        from mlx_audio.tts.utils import load_model
        self.m = load_model(MODELO)
        self.ref_wav, self.ref_txt = ref_wav, ref_txt
        self.sr = None

    def decir(self, txt, lang):
        n = max(1, len(txt.split()))
        mejor = None
        for intento in range(3):
            parts = []
            for r in self.m.generate(text=txt, ref_audio=self.ref_wav, ref_text=self.ref_txt,
                                     language="English" if lang == "en" else "Spanish",
                                     temperature=0.6 if intento == 0 else 0.5,
                                     max_tokens=int(12 * (0.8 * n + 5))):  # tope: evita generaciones desbocadas (12 tokens/s)
                parts.append(np.array(r.audio, dtype=np.float32)); self.sr = r.sample_rate
            a = recortar(np.concatenate(parts) if parts else np.zeros(1, np.float32), self.sr)
            d = len(a) / self.sr
            ok = 0.22 * n <= d <= 0.75 * n + 2.5  # castellano narrado ~0.4 s/palabra
            if ok:
                return nivelar(a)
            if mejor is None or abs(d - 0.42 * n) < abs(len(mejor) / self.sr - 0.42 * n):
                mejor = a
            print(f"    reintento {intento+1}: {d:.1f}s para {n} palabras", flush=True)
        return nivelar(mejor)


def main():
    md, outdir, ref_wav, ref_txt = sys.argv[1:5]
    arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
    icloud = arg("--icloud"); desde = int(arg("--desde", 0)); hasta = int(arg("--hasta", 999))
    ps = base.pistas(open(md, encoding="utf-8").read())
    libro = ps[0][0]
    for d in ("wav", "m4a"):
        os.makedirs(os.path.join(outdir, d), exist_ok=True)
    if icloud:
        os.makedirs(icloud, exist_ok=True)
    v = Voz(ref_wav, open(ref_txt).read().strip())
    t0 = time.time()
    for i, (titulo, bloques) in enumerate(ps):
        if not (desde <= i <= hasta):
            continue
        w = os.path.join(outdir, "wav", f"{i:02d}.wav")
        safe = re.sub(r"[/:]", "-", titulo)
        m4a = os.path.join(outdir, "m4a", f"{i:02d} - {safe}.m4a")
        if os.path.exists(m4a):
            continue
        ti = time.time()
        pcm = []
        for tipo, txt, lang in bloques:
            if tipo == "escena":
                pcm.append(np.zeros(int(24000 * PAUSA["escena"]), np.float32)); continue
            if not txt:
                continue
            for tr in trozos(txt):
                a = v.decir(tr, lang)
                pcm.append(a)
                pcm.append(np.zeros(int(v.sr * 0.35), np.float32))
            pcm.append(np.zeros(int(v.sr * PAUSA[tipo]), np.float32))
        audio = np.concatenate([np.zeros(int(v.sr * 0.5), np.float32)] + pcm)
        sf.write(w, audio, v.sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", w, "-c:a", "aac", "-b:a", "96k",
                        "-metadata", f"title={titulo}", "-metadata", f"album={libro}",
                        "-metadata", f"track={i+1}/{len(ps)}", "-metadata", "artist=Anomalía",
                        m4a], check=True)
        if icloud:
            subprocess.run(["cp", m4a, icloud], check=True)
        dur = len(audio) / v.sr
        print(f"ok {i:02d} {titulo}: {dur/60:.1f} min en {(time.time()-ti)/60:.1f} min "
              f"(total {(time.time()-t0)/3600:.2f} h)", flush=True)


if __name__ == "__main__":
    main()
