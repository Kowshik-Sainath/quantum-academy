# Course Manim Animations (Modules 1 & 2)

All course animations are built with **Manim Community Edition** using a shared colorblind-safe palette (`animations/theme.py`) and Pango Unicode text (`Text`) so contributors do **not** need a multi-gigabyte LaTeX installation. Module 1 (`animations/lesson_1_*.py`) and Module 2 (`animations/lesson_2_*.py`) share this pipeline.

## Setup

```bash
python -m venv .venv-anim
# Windows PowerShell:
.venv-anim\Scripts\Activate.ps1
# macOS / Linux:
# source .venv-anim/bin/activate

pip install -r requirements-animations.txt
```

You also need `ffmpeg` available on your `PATH` (for example, `winget install Gyan.FFmpeg.Essentials` on Windows, `brew install ffmpeg` on macOS, or `sudo apt install ffmpeg` on Ubuntu).

## Render a Single Scene

Preview (fast, `480p15`):

```bash
manim -pql animations/lesson_1_1_complex.py ComplexPlane
```

Final quality (`720p30`, compact web target):

```bash
manim -qm --fps 30 animations/lesson_1_1_complex.py ComplexPlane
```

## Render All Scenes + Poster PNGs

Run the helper script from the repository root to render every Module 1 scene, optimize H.264 MP4s for web playback (`-crf 24`, `-movflags +faststart`), and extract a poster PNG frame for each video into `docs/assets/animations/`:

```bash
python scripts/render_all.py
```

For quick draft previews (`480p15`), or to render only Module 2 scenes (`2_`):

```bash
python scripts/render_all.py --preview
python scripts/render_all.py --only 2_
```

## Adding a New Animation

1. Import palette and layout helpers (`apply_theme`, `make_title`, `make_text`, `swap_caption`) from `animations/theme.py`.
2. Call `apply_theme()` in `construct(self)` so background colors stay consistent.
3. Keep all labels inside safe margins, end with `self.wait(2)` for a held final frame, and keep scene length between 30 and 90 seconds.
4. Register the new `(module_file, SceneClass, output_slug)` tuple in `scripts/render_all.py`.
