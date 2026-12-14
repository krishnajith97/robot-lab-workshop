import os
from PIL import Image, ImageDraw, ImageFont
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
OUT = "/mnt/project-files/day0/images"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F = lambda s: ImageFont.truetype(SANSB, s)
RED = (230, 50, 50); YEL = (255, 200, 40)

def callout(img, box, text, at, col=YEL):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, radius=8, outline=col, width=5)
    f = F(26); tw = d.textlength(text, font=f)
    x, y = at
    d.rounded_rectangle([x - 12, y - 10, x + tw + 12, y + 40], radius=8, fill=col)
    d.text((x, y), text, font=f, fill=(20, 20, 20))

im = Image.open("/tmp/vs_sync.png").convert("RGB")
callout(im, [355, 72, 1010, 98], "1. Type uv sync and press Enter", (560, 150))
callout(im, [355, 512, 1010, 552], "2. Check MuJoCo: you should see a version number", (560, 600))
im.save(f"{OUT}/W1_uv_sync_mujoco.png")

im = Image.open("/tmp/vs_check.png").convert("RGB")
callout(im, [365, 190, 960, 305], "Six OK lines", (980, 230))
callout(im, [365, 322, 840, 342], "Your success code", (980, 315))
callout(im, [780, 380, 1482, 922], "The simulator window", (1100, 860))
im.save(f"{OUT}/W2_check_passed.png")

im = Image.open("/tmp/vs_warm.png").convert("RGB")
callout(im, [355, 88, 1380, 200], "Editor: type your program here", (760, 260))
callout(im, [355, 665, 640, 705], "Terminal: type uv run warmup.py, the answer appears below", (560, 760))
im.save(f"{OUT}/W3_vscode_run.png")

im = Image.open("/tmp/vs_err.png").convert("RGB")
callout(im, [425, 112, 850, 134], "Line 2 has no spaces in front", (900, 112), RED)
callout(im, [365, 740, 1100, 762], "Read the last line: it says what went wrong", (560, 810), RED)
im.save(f"{OUT}/W4_indentation_error.png")

fig, ax = plt.subplots(figsize=(10, 4.6), dpi=130); ax.set_xlim(0, 9); ax.set_ylim(0, 4.6); ax.axis("off")
ax.add_patch(FancyBboxPatch((0.1, 0.1), 8.8, 4.4, boxstyle="round,pad=0.02,rounding_size=0.15", fc="#f7f8fa", ec="#9aa3ad", lw=1.5))
ax.add_patch(Rectangle((0.12, 3.85), 8.76, 0.6, fc="#e3e7ec", ec="none"))
ax.text(0.4, 4.15, "Documents  >  robot-lab", fontsize=14, va="center", color="#333")
rows = [("folder", "model", "robot arm, table and puck"), ("folder", "results", "pictures saved by the check"),
        ("file", "check.py", "the setup test"), ("file", "pyproject.toml", "list of what uv installs"),
        ("launch", "Start-Windows.bat", "double-click to run the check"), ("file", "uv.lock", "exact versions, the same for everyone"),
        ("file", "warmup.py", "Part B: your first program")]
for i, (kind, name, note) in enumerate(rows):
    y = 3.45 - i * 0.46
    if kind == "launch": ax.add_patch(Rectangle((0.25, y - 0.2), 8.5, 0.4, fc="#fff3c4", ec="#e0b400", lw=1.2))
    icon = "#f2b233" if kind == "folder" else "#8aa1b8" if kind == "file" else "#2e8b57"
    ax.add_patch(FancyBboxPatch((0.45, y - 0.13), 0.26, 0.26, boxstyle="round,pad=0.01", fc=icon, ec="none"))
    ax.text(0.9, y, name, fontsize=13, va="center", color="#111", fontweight="bold" if kind == "launch" else "normal")
    ax.text(8.6, y, note, fontsize=11.5, va="center", ha="right", color="#555", style="italic")
fig.savefig(f"{OUT}/W0_course_folder.png", bbox_inches="tight"); plt.close(fig)
print("ok")
