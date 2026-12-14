"""Crop and add callouts to the Windows screenshots (raw_*.png -> numbered images)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

IMG = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/day0/images")
YEL, RED = (255, 196, 0), (230, 40, 40)
def font(size):
    for f in ("C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"):
        try: return ImageFont.truetype(f, size)
        except OSError: pass
    return ImageFont.load_default()

def label(d, xy, text, color, size=26):
    f = font(size); x, y = xy
    l, t, r, b = d.textbbox((x, y), text, font=f)
    d.rectangle((l - 8, t - 6, r + 8, b + 6), fill=color)
    d.text((x, y), text, font=f, fill=(0, 0, 0) if color == YEL else (255, 255, 255))

# 1. GitHub release page
if (IMG / "raw_release.png").exists():
  im = Image.open(IMG / "raw_release.png").convert("RGB").crop((0, 170, 1280, 680))
  d = ImageDraw.Draw(im)
  d.rounded_rectangle((52, 350, 1228, 392), 6, outline=YEL, width=5)
  label(d, (300, 352), "Click robot-lab.zip to download", YEL, 24)
  d.rounded_rectangle((52, 393, 1228, 458), 6, outline=RED, width=3)
  label(d, (300, 410), "Not these", RED, 20)
  im.save(IMG / "14_github_release.png")

# 2. PowerShell version check
if (IMG / "raw_ps_versions.png").exists():
  im = Image.open(IMG / "raw_ps_versions.png").convert("RGB").crop((0, 30, 640, 118))
  im.save(IMG / "15_powershell_versions.png")

# 3. VS Code Python extension
if (IMG / "raw_vscode_ext.png").exists():
  im = Image.open(IMG / "raw_vscode_ext.png").convert("RGB").crop((0, 0, 1340, 300))
  d = ImageDraw.Draw(im)
  d.rounded_rectangle((8, 258, 46, 298), 6, outline=YEL, width=4)        # Extensions icon
  d.rounded_rectangle((758, 90, 940, 146), 6, outline=YEL, width=4)      # Python by Microsoft
  label(d, (955, 48), "Python by Microsoft", YEL, 22)
  d.rounded_rectangle((60, 75, 220, 272), 6, outline=YEL, width=3)       # course files
  label(d, (230, 230), "Your course files", YEL, 20)
  im.save(IMG / "16_vscode_python_extension.png")

# 4. python.org downloads page (screenshot supplied by Krishna): red box on the 64-bit installer
if (IMG / "raw_python_org.png").exists():
    im = Image.open(IMG / "raw_python_org.png").convert("RGB")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((306, 146, 498, 172), 5, outline=RED, width=3)      # Python 3.14.x heading
    d.rounded_rectangle((326, 219, 570, 245), 5, outline=RED, width=4)      # Windows installer (64-bit)
    label(d, (590, 220), "Click this one", RED, 18)
    im.save(IMG / "17_python_org_download.png")
print("done")
