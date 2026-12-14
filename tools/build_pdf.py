"""Build a student guide PDF from its Markdown with Microsoft Edge (Windows).

    uv run --no-project --with markdown python tools/build_pdf.py docs/day0/day0-student-guide.md
"""
import re, subprocess, sys
from pathlib import Path
import markdown

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
CSS = """
@page { size: A4; margin: 16mm 15mm; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 11pt; line-height: 1.45; color: #1a1a1a; }
h1 { font-size: 21pt; color: #0b4f8a; margin: 0 0 4px; }
h2 { font-size: 16pt; color: #0b4f8a; border-bottom: 2px solid #0b4f8a; padding-bottom: 3px; margin-top: 22px; }
h2.newpage { page-break-before: always; }
h3 { font-size: 13pt; margin-top: 18px; }
h4 { font-size: 12pt; margin-top: 16px; color: #333; }
pre { background: #eeeeee; border-radius: 6px; padding: 8px 12px; margin: 2px 0 12px; font-size: 10.5pt; white-space: pre-wrap; page-break-inside: avoid; }
code { font-family: Consolas, monospace; background: #eeeeee; padding: 0 3px; border-radius: 3px; }
pre code { padding: 0; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; page-break-inside: avoid; font-size: 10.5pt; }
th, td { border: 1px solid #c8c8c8; padding: 5px 8px; text-align: left; vertical-align: top; }
th { background: #e3edf7; }
img { max-width: 100%; max-height: 120mm; display: block; margin: 8px auto 2px; border: 1px solid #ddd; page-break-inside: avoid; }
p > em:only-child { display: block; text-align: center; color: #555; font-size: 10pt; }
blockquote { border-left: 4px solid #0b4f8a; background: #f3f7fb; margin: 10px 0; padding: 4px 12px; }
a { color: #0b5cad; }
.byline { color: #666; }
ol, ul { margin-bottom: 4px; }
ol + pre, ul + pre { margin-left: 26px; }
ol + p > img, ol + p:has(img) { margin-top: 4px; }
.imp { color: #fff; background: #d32020; padding: 1px 6px; border-radius: 4px; }
"""

src = Path(sys.argv[1]).resolve()
text = src.read_text(encoding="utf-8-sig")
text = re.sub(r"^- \[ \] ", "- &#9744; ", text, flags=re.M)          # checkboxes
body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
body = body.replace("<h2>Part A", '<h2 class="newpage">Part A', 1)
body = body.replace("<h2>Part B", '<h2 class="newpage">Part B', 1)
body = body.replace("<h2>Answers", '<h2 class="newpage">Answers', 1)
body = body.replace("<p>Robot Lab · ", '<p class="byline">Robot Lab · ', 1)
html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
tmp = src.with_suffix(".print.html")
tmp.write_text(html, encoding="utf-8")
pdf = src.with_suffix(".pdf")
out = src.with_name(src.stem + ".new.pdf")
subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={out}", tmp.as_uri()], check=True, capture_output=True)
tmp.unlink()
out.replace(pdf)
print(pdf, pdf.stat().st_size, "bytes")
