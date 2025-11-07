
# ADGen — Audio Description Generator (MVP)

## Quick Start (Windows / PowerShell)

```powershell
git clone https://github.com/<your-username>/adgen.git
cd adgen
.\setup.ps1                # 一次性安装依赖
.\run.ps1 -Video ".\CSIRO.mp4" -Srt ".\CSIRO.srt" -Out "AD.docx"

A runnable Python template that generates **audio descriptive transcripts** from a video by:
1) splitting scenes,
2) sampling keyframes,
3) analyzing visual content (objects + on‑screen text),
4) aligning with subtitles to find narration gaps,
5) writing WCAG‑style descriptions,
6) exporting a DOCX transcript.

> This is a minimal, CPU-friendly baseline. You can swap in stronger models later.

## Quick Start

```bash
# 1) Create and activate a venv (recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install
pip install -r requirements.txt
# Note: You also need system Tesseract for OCR:
#   macOS (brew):    brew install tesseract
#   Ubuntu/Debian:   sudo apt-get install tesseract-ocr
#   Windows:         https://github.com/UB-Mannheim/tesseract/wiki

# 3) Run
python main.py --video path/to/video.mp4 --srt path/to/subtitles.srt --out "AD Transcript (auto).docx"
```

If you don't have subtitles, omit `--srt` and the tool will narrate inside each scene as a whole.

## Project Layout
```
adgen/
  main.py
  requirements.txt
  README.md
  io/
    loaders.py
    exporters.py
  video/
    scenes.py
    keyframes.py
    motion.py
  vision/
    detect.py
    ocr.py
  nlp/
    align.py
    planner.py
    writer.py
  utils/
    ffmpeg.py
    timing.py
```

## Notes
- **Scene detection**: PySceneDetect (content detector). For tougher videos, replace with TransNetV2.
- **Objects**: YOLOv8n via `ultralytics`. The first run will download small weights automatically.
- **OCR**: Tesseract via `pytesseract`. Make sure Tesseract binary is installed on your system.
- **Export**: Word document via `python-docx`. You can add exporters for WebVTT/TTML later.
- **Gaps**: The writer will try to place description in *subtitle gaps* to avoid clashing with dialogue.
- **WCAG flavor**: Objective, concise, action-first phrasing; reads on-screen text when meaningful.

---

Made for local experimentation — tweak thresholds in `video/scenes.py` and template rules in `nlp/writer.py`.
