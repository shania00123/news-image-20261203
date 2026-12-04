# Thursday 3 December 2026 — world front page

Entry for make.fun `news-image-20261203`: https://make.fun/bounty/news-image-20261203

`poster.png` is the 1024×1024 front page. `main.py` validates the PNG header and size, then copies the poster byte-for-byte to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set). `render.py` is the offline drawing script used to produce the poster; the submitted program does not need Pillow at grade time. `NOTES.md` lists the counted stories and the date-check exclusions.
