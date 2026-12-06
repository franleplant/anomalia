# Audiobook

How the *Anomalía* audiobook is made: about 12 hours, one narrator voice from start to finish, generated locally on a Mac (Apple Silicon) with no cloud TTS.

## Pipeline

```
manuscrito/anomalia.md
  └─ audiolibro.py · pistas()      → splits into 41 tracks (title page, chapters, author's note, characters)
     └─ audiolibro.py · limpiar()  → normalises text for speech (coordinates, dates, times, units, wind bearings, [TACHADO])
        └─ audiolibro_qwen.py      → Qwen3-TTS clones voz/narrador.wav, chunk by chunk → wav + m4a per track
           └─ audiolibro_m4b.py    → one .m4b with chapters (stream copy) + a .m4a copy for the iOS Files app
```

| file | what it does |
|---|---|
| `audiolibro.py` | Parsing and text normalisation (`pistas`, `limpiar`). It also has the first, discarded engine (Piper, `es_AR-daniela-high`), kept for reference. |
| `audiolibro_qwen.py` | Synthesis with **Qwen3-TTS 1.7B Base** (`mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16`) by voice cloning. Text goes in chunks of up to 45 words, split at sentence ends, or at `;`/`:` when a sentence is too long. Each chunk gets up to 3 tries if its duration falls outside 0.22–0.75 s per word, which catches skipped or looping output. Loudness is levelled by RMS and silence is trimmed. Pauses are 0.35 s between chunks, 0.6 s between paragraphs, 1.3 s after titles, 1.8 s at scene breaks and 0.9 s after epigraphs. English epigraphs and memos are read with `language="English"`. |
| `audiolibro_m4b.py` | Joins the tracks into `<title>.m4b`, with one chapter per track and no re-encoding. |
| `voz/narrador.wav` + `voz/narrador.txt` | The reference voice: a 17.6 s clip and its exact transcript. All of the audiobook clones this clip. |

## Setup

Requirements: macOS on Apple Silicon and `ffmpeg`/`ffprobe` (`brew install ffmpeg`).

```bash
python3.12 -m venv .venv-tts
.venv-tts/bin/pip install "mlx-audio[tts]" "mistral-common[audio]" soundfile numpy
# versions used: mlx 0.32.5, mlx-audio 0.6.9, mistral-common 1.13.1, soundfile 0.14.0, numpy 2.3.5
export HF_HUB_DISABLE_XET=1   # the Hugging Face xet downloader failed here; plain HTTP works
```

The model, about 3.5 GB, downloads from Hugging Face on the first run.

## Run

```bash
H=herramientas
.venv-tts/bin/python $H/audiolibro_qwen.py manuscrito/anomalia.md audiolibro-qwen \
    $H/voz/narrador.wav $H/voz/narrador.txt [--icloud "<iCloud Drive folder>"] [--desde N] [--hasta N]
python3 $H/audiolibro_m4b.py audiolibro-qwen --titulo "Anomalía" [--icloud "<iCloud Drive folder>"]
```

- The script resumes on its own: a track whose `m4a` already exists is skipped, so after a cut you relaunch the same command.
- `--desde`/`--hasta` limit the run to a range of tracks.
- On an M-series Mac the whole book takes about 6.5 hours of processing for 12 hours of audio. The output folders (`audiolibro-qwen*/`) are gitignored.
- With `--icloud`, each track is copied to iCloud Drive as soon as it finishes. Apple Books on iOS doesn't open an `.m4b` from the Files app, so for the phone use the `(libro entero).m4a` copy, the per-track files, AirDrop to Books, or an audiobook player such as BookPlayer.

## How the voice was chosen

The final voice came from listening tests, all run locally.

1. **Piper** (`es_AR-daniela-high`), 2026-12-02. It was fast and the voice was Argentine, but it was rejected as robotic: «no respira, no se entiende».
2. **macOS `say`** (Isabella Enhanced), slowed down with `atempo`, was rejected.
3. **Chatterbox** multilingual was too slow and sounded poor.
4. **Voxtral 4B TTS** (`mlx-community/Voxtral-4B-TTS-2603-mlx-bf16`): the female voice was rejected and the male one was acceptable. Its license is CC-BY-NC.
5. **Qwen3-TTS VoiceDesign**, where you describe the voice in text. The "cálido / pausado" (warm, unhurried) narrator was the best, but the voice drifted from one paragraph to the next.
6. **The fix:** take one 17.6 s stretch of the warm narrator's output, transcribe it with Whisper (`mlx-whisper`), and clone it with the **Base** model for the whole book. That clip is `voz/narrador.wav`, and the result is one stable voice throughout.

Each audiobook is tied to a manuscript tag. The first full version read `manuscrito-v4`; the current one reads `manuscrito-v12`.
