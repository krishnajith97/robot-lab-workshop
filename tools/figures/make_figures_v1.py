import os, sys, numpy as np, mujoco
from PIL import Image, ImageDraw, ImageFont
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

OUT = "/mnt/project-files/day0/images"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F = lambda p, s: ImageFont.truetype(p, s)
RED = (214, 40, 40); BLUE = (33, 102, 204)

def terminal(lines, title="Terminal", width=1100, size=22, colors=None):
    lh = int(size * 1.45); pad = 22; bar = 40
    h = bar + pad * 2 + lh * len(lines)
    img = Image.new("RGB", (width, h), (30, 32, 38)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, width, bar], fill=(58, 60, 68))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([16 + i * 26, 13, 30 + i * 26, 27], fill=c)
    d.text((width // 2, bar // 2), title, font=F(SANS, 17), fill=(210, 210, 215), anchor="mm")
    for i, ln in enumerate(lines):
        col = (225, 228, 232)
        if colors: col = colors(ln) or col
        d.text((pad, bar + pad + i * lh), ln, font=F(MONO, size), fill=col)
    return img

def term_color(ln):
    if ln.startswith("[ OK ]"): return (120, 220, 140)
    if ln.startswith("All checks"): return (255, 214, 102)
    if ln.startswith("$") or ln.startswith(">"): return (140, 190, 255)

def save(img, name):
    p = os.path.join(OUT, name); img.save(p); print("saved", p, img.size)

# ---------- A1: what success looks like (three offscreen frames) ----------
m = mujoco.MjModel.from_xml_path(os.path.expanduser("~/kit/model/arm_puck.xml")); d = mujoco.MjData(m)
r = mujoco.Renderer(m, 600, 760)
cam = mujoco.MjvCamera(); cam.lookat[:] = [0.15, 0.08, 0]; cam.distance = 0.85; cam.elevation = -62; cam.azimuth = 90
def frame(target, secs):
    d.ctrl[:] = target
    for _ in range(int(secs / m.opt.timestep)): mujoco.mj_step(m, d)
    r.update_scene(d, cam); return Image.fromarray(r.render())
mujoco.mj_resetData(m, d); mujoco.mj_forward(m, d)
f1 = frame((0, 0), 0.01); f2 = frame((0.6, 0.9), 1.5); f3 = frame((0, 0), 1.5)
W = 760; H = 600; gap = 24; top = 70
strip = Image.new("RGB", (W * 3 + gap * 4, H + top + 20), "white"); dd = ImageDraw.Draw(strip)
caps = ["1. Start pose", "2. The arm swings", "3. Back to the start pose"]
for i, f in enumerate([f1, f2, f3]):
    x = gap + i * (W + gap); strip.paste(f, (x, top))
    dd.text((x + W // 2, top // 2), caps[i], font=F(SANSB, 30), fill=(30, 30, 30), anchor="mm")
    if i < 2:
        ax = x + W + 2; dd.polygon([(ax, top + H // 2 - 14), (ax + 20, top + H // 2), (ax, top + H // 2 + 14)], fill=(120, 120, 120))
save(strip, "A1_success_frames.png")

# labelled top view for the parts table
cam2 = mujoco.MjvCamera(); cam2.lookat[:] = [0.17, 0.09, 0]; cam2.distance = 0.75; cam2.elevation = -90; cam2.azimuth = 90
mujoco.mj_resetData(m, d); mujoco.mj_forward(m, d)
r2 = mujoco.Renderer(m, 700, 1000); r2.update_scene(d, cam2); top_img = Image.fromarray(r2.render())
def to_px(p):  # world xy -> pixel via projection of known points
    return None
# find pixel coordinates by projecting with a simple pinhole: compute using mjv camera matrices
def project(pt):
    fovy = m.vis.global_.fovy; Hh, Ww = 700, 1000
    f = 0.5 * Hh / np.tan(np.deg2rad(fovy) / 2)
    dx = pt[0] - cam2.lookat[0]; dy = pt[1] - cam2.lookat[1]; z = cam2.distance - pt[2]
    return (Ww / 2 + f * dx / z, Hh / 2 - f * dy / z)
fig, ax = plt.subplots(figsize=(10, 7), dpi=130); ax.imshow(top_img); ax.axis("off")
labels = [((0, 0, 0.06), "Shoulder joint", (-140, -120)), ((0.1, 0, 0.04), "Link 1 (blue), 20 cm", (-60, 130)),
          ((0.2, 0, 0.04), "Elbow joint", (40, -150)), ((0.3, 0, 0.04), "Link 2 (green), 20 cm", (0, 140)),
          ((0.4, 0, 0.03), "Pusher (tool)", (120, 60)), ((0.2, 0.2, 0.024), "Puck", (-150, 40)),
          ((0.3, 0.05, 0.0), "Goal area", (110, -150))]
for pt, txt, off in labels:
    x, y = project(pt)
    ax.annotate(txt, xy=(x, y), xytext=(x + off[0], y + off[1]), fontsize=13, fontweight="bold",
                ha="center", color="#222", bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#888"),
                arrowprops=dict(arrowstyle="-|>", color="#222", lw=1.6))
x0, y0 = project((0, 0, 0))
ax.annotate("", xy=(x0 + 90, y0 + 240), xytext=(x0, y0 + 240), arrowprops=dict(arrowstyle="-|>", color=(0.8, 0.1, 0.1), lw=2.5))
ax.annotate("", xy=(x0, y0 + 150), xytext=(x0, y0 + 240), arrowprops=dict(arrowstyle="-|>", color=(0.1, 0.5, 0.1), lw=2.5))
ax.text(x0 + 98, y0 + 248, "x", color=(0.8, 0.1, 0.1), fontsize=14, fontweight="bold")
ax.text(x0 - 22, y0 + 160, "y", color=(0.1, 0.5, 0.1), fontsize=14, fontweight="bold")
plt.tight_layout(); fig.savefig(os.path.join(OUT, "A1b_scene_parts.png"), bbox_inches="tight"); plt.close(fig); print("saved A1b")

# ---------- A2: uv --version ----------
save(terminal(["$ uv --version", "uv 0.11.32 (x86_64-unknown-linux-gnu)", "$"], width=820, colors=term_color), "A2_uv_version.png")

# ---------- A3: course folder ----------
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=130); ax.set_xlim(0, 9); ax.set_ylim(0, 6.2); ax.axis("off")
ax.add_patch(FancyBboxPatch((0.1, 0.1), 8.8, 6.0, boxstyle="round,pad=0.02,rounding_size=0.15", fc="#f7f8fa", ec="#9aa3ad", lw=1.5))
ax.add_patch(Rectangle((0.12, 5.45), 8.76, 0.6, fc="#e3e7ec", ec="none"))
ax.text(0.4, 5.75, "Documents  >  robot-lab", fontsize=14, va="center", color="#333")
rows = [("folder", "model", "robot arm, table and puck"), ("folder", "results", "pictures saved by the check"),
        ("file", ".python-version", ""), ("file", "check.py", "the setup test"),
        ("file", "Practice-Windows.bat (also -Linux, -Mac)", "Part B: Python editor"),
        ("file", "pyproject.toml", ""),
        ("launch", "Start-Linux.sh", "Ubuntu: run this"), ("launch", "Start-Mac.command", "macOS: run this"),
        ("launch", "Start-Windows.bat", "Windows: run this"), ("file", "uv.lock", ""), ("file", "warmup.py", "Part B: your first program")]
for i, (kind, name, note) in enumerate(rows):
    y = 5.05 - i * 0.44
    if kind == "launch": ax.add_patch(Rectangle((0.25, y - 0.19), 8.5, 0.38, fc="#fff3c4", ec="#e0b400", lw=1.2))
    icon = "#f2b233" if kind == "folder" else "#8aa1b8" if kind == "file" else "#2e8b57"
    ax.add_patch(FancyBboxPatch((0.45, y - 0.13), 0.26, 0.26, boxstyle="round,pad=0.01", fc=icon, ec="none"))
    ax.text(0.9, y, name, fontsize=13, va="center", color="#111", fontweight="bold" if kind == "launch" else "normal")
    if note: ax.text(8.6, y, note, fontsize=11.5, va="center", ha="right", color="#555", style="italic")
fig.savefig(os.path.join(OUT, "A3_course_folder.png"), bbox_inches="tight"); plt.close(fig); print("saved A3")

# ---------- A4: viewer window + check output ----------
out_lines = [l.rstrip("\n") for l in open("/tmp/viewer_out.txt") if "UV_NATIVE" not in l]
term = terminal(["$ bash Start-Linux.sh"] + out_lines, title="Terminal", width=980, size=19, colors=term_color)
win = Image.open("/tmp/w_4_t.png").convert("RGB")
canvas = Image.new("RGB", (win.width + 420, win.height + term.height - 220), (233, 237, 242))
canvas.paste(win, (0, 0)); canvas.paste(term, (canvas.width - term.width, canvas.height - term.height))
cd_ = ImageDraw.Draw(canvas)
cd_.rectangle([canvas.width - term.width - 2, canvas.height - term.height - 2, canvas.width - 1, canvas.height - 1], outline=(120, 120, 120), width=2)
save(canvas, "A4_window_and_check.png")

# ---------- A5: saved picture ----------
fr = Image.open(os.path.expanduser("~/kit/results/first_run.png")).convert("RGB")
c5 = Image.new("RGB", (fr.width + 20, fr.height + 60), "white"); c5.paste(fr, (10, 50))
ImageDraw.Draw(c5).text((10, 12), "results/first_run.png", font=F(MONOB, 24), fill=(40, 40, 40))
ImageDraw.Draw(c5).rectangle([10, 50, 10 + fr.width - 1, 50 + fr.height - 1], outline=(150, 150, 150), width=2)
save(c5, "A5_first_run.png")

# ---------- A6: reset button ----------
full = np.array(Image.open("/tmp/w_end.png").convert("RGB")).astype(int)
mask = full.sum(axis=2) > 15; ys, xs = np.where(mask); ox, oy = xs.min(), ys.min()
w6 = Image.open("/tmp/w_end.png").convert("RGB").crop((ox, oy, xs.max() + 1, ys.max() + 1))
# locate the Reset button: known position in the 1600x1000 screen grab (left panel, Simulation section)
arr = np.array(w6); d6 = ImageDraw.Draw(w6)
rx0, ry0, rx1, ry1 = 2 * 143 - ox, 2 * 329 - oy, 2 * 198 - ox, 2 * 338 - oy
d6.rounded_rectangle([rx0 - 8, ry0 - 8, rx1 + 8, ry1 + 8], radius=8, outline=RED, width=5)
bx, by = 330, ry0 - 40
d6.rounded_rectangle([bx, by, bx + 260, by + 80], radius=10, fill="white", outline=RED, width=3)
d6.text((bx + 16, by + 8), "Reset", font=F(SANSB, 30), fill=RED)
d6.text((bx + 16, by + 46), "click it twice", font=F(SANS, 22), fill=RED)
d6.line([(bx, by + 40), (rx1 + 10, (ry0 + ry1) // 2)], fill=RED, width=4)
save(w6, "A6_reset_button.png")

# ---------- B1: IDLE editor and shell ----------
b1 = Image.open("/tmp/b1_t.png").convert("RGB"); pad = 70
for corner in [(0, 0), (b1.width - 1, 0), (0, b1.height - 1), (b1.width - 1, b1.height - 1), (5, 450)]:
    ImageDraw.floodfill(b1, corner, (255, 255, 255), thresh=10)
c = Image.new("RGB", (b1.width, b1.height + pad + 60), "white"); c.paste(b1, (0, pad)); dc = ImageDraw.Draw(c)
dc.text((300, 30), "Editor: type your program here", font=F(SANSB, 24), fill=BLUE, anchor="mm")
dc.text((950, 30), "Shell: the results appear here", font=F(SANSB, 24), fill=(20, 130, 60), anchor="mm")
dc.rounded_rectangle([672, pad + 210, 712, pad + 236], radius=5, outline=RED, width=3)
dc.text((c.width // 2, c.height - 30), "Click in the editor and press F5. The answer, 8, appears in the shell.", font=F(SANSB, 22), fill=RED, anchor="mm")
save(c, "B1_idle_editor_shell.png")

# ---------- B2: variables as labelled boxes ----------
fig, ax = plt.subplots(figsize=(9, 3.1), dpi=130); ax.set_xlim(0, 9); ax.set_ylim(0, 3.1); ax.axis("off")
for x, name, val, col in [(0.4, "target", "30", "#2166cc"), (3.4, "measured", "22", "#e07b00"), (6.4, "error", "8", "#2e8b57")]:
    ax.add_patch(FancyBboxPatch((x, 0.6), 2.2, 1.3, boxstyle="round,pad=0.05", fc="white", ec=col, lw=3))
    ax.text(x + 1.1, 1.25, val, fontsize=30, ha="center", va="center", fontweight="bold", color=col)
    ax.text(x + 1.1, 2.3, name, fontsize=17, ha="center", family="monospace", color="#222")
ax.text(4.5, 0.22, "error = target - measured  =  30 - 22  =  8", ha="center", fontsize=14, family="monospace", color="#333")
ax.text(4.5, 2.85, "A variable is a labelled box that holds a value", ha="center", fontsize=14, color="#555", style="italic")
fig.savefig(os.path.join(OUT, "B2_variables.png"), bbox_inches="tight"); plt.close(fig); print("saved B2")

# ---------- B3: sign of the error on a number line ----------
fig, axs = plt.subplots(2, 1, figsize=(9.5, 4.2), dpi=130)
for ax, tgt, title in [(axs[0], 30, "target = 30, measured = 22  ->  error = +8 (not there yet)"),
                       (axs[1], 17, "target = 17, measured = 22  ->  error = -5 (gone past it)")]:
    ax.set_xlim(10, 36); ax.set_ylim(-1, 1.3); ax.axhline(0, color="#999", lw=1.5)
    for t in range(10, 37, 2): ax.plot([t, t], [-0.08, 0.08], color="#999", lw=1)
    for t in range(10, 37, 4): ax.text(t, -0.45, str(t), ha="center", fontsize=10, color="#666")
    ax.plot(22, 0, "o", ms=13, color="#e07b00"); ax.text(22, 0.35, "measured\n22", ha="center", fontsize=10, color="#e07b00")
    ax.plot(tgt, 0, "*", ms=19, color="#2166cc"); ax.text(tgt, 0.35, f"target\n{tgt}", ha="center", fontsize=10, color="#2166cc")
    col = "#2e8b57" if tgt > 22 else "#c62828"
    ax.annotate("", xy=(tgt, -0.75), xytext=(22, -0.75), arrowprops=dict(arrowstyle="-|>", lw=2.5, color=col))
    ax.text((tgt + 22) / 2, -0.98, f"{tgt-22:+d}", ha="center", fontsize=12, color=col, fontweight="bold", va="top")
    ax.set_title(title, fontsize=12, loc="left"); ax.axis("off")
plt.tight_layout(); fig.savefig(os.path.join(OUT, "B3_error_sign.png"), bbox_inches="tight"); plt.close(fig); print("saved B3")

# ---------- B4: the loop and its indentation ----------
code = ['readings = [22, 28, 30, 33]', 'for measured in readings:', '    error = 30 - measured',
        '    if abs(error) <= 2:', '        print("close")', '    else:', '        print("adjust")']
fig, ax = plt.subplots(figsize=(11, 4.6), dpi=130); ax.set_xlim(0, 11); ax.set_ylim(0, 4.6); ax.axis("off")
y0 = 4.1; lh = 0.52; cw = 0.155
ax.add_patch(Rectangle((0.55 + 4 * cw - 0.05, y0 - 6 * lh - 0.25), 4.7, 5 * lh + 0.05, fc="#e3efff", ec="none"))
ax.add_patch(Rectangle((0.55 + 8 * cw - 0.05, y0 - 4 * lh - 0.23), 3.2, lh - 0.04, fc="#dff3e4", ec="none"))
ax.add_patch(Rectangle((0.55 + 8 * cw - 0.05, y0 - 6 * lh - 0.23), 3.2, lh - 0.04, fc="#ffe9d6", ec="none"))
for i, ln in enumerate(code):
    ax.text(0.55, y0 - i * lh, ln, family="monospace", fontsize=15, va="center")
    ax.text(0.15, y0 - i * lh, str(i + 1), family="monospace", fontsize=11, va="center", color="#aaa")
def note(yi, txt, col):
    ax.annotate(txt, xy=(5.6, y0 - yi * lh), xytext=(6.4, y0 - yi * lh), fontsize=12.5, va="center", color=col, fontweight="bold",
                arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6))
note(2.5, "4 spaces: lines 3 to 7 run once\nfor every reading in the list", "#2166cc")
note(4, "8 spaces: runs only if the error is small", "#2e8b57")
note(6, "8 spaces: runs only otherwise", "#d06a00")
fig.savefig(os.path.join(OUT, "B4_loop_indentation.png"), bbox_inches="tight"); plt.close(fig); print("saved B4")

# ---------- B5: function as a machine ----------
fig, ax = plt.subplots(figsize=(10, 3.4), dpi=130); ax.set_xlim(0, 10); ax.set_ylim(0, 3.4); ax.axis("off")
for i, (n, v) in enumerate([("target", "30"), ("measured", "32"), ("tolerance", "2")]):
    y = 2.7 - i * 0.95
    ax.add_patch(FancyBboxPatch((0.2, y - 0.3), 2.2, 0.6, boxstyle="round,pad=0.03", fc="white", ec="#2166cc", lw=2))
    ax.text(1.3, y, f"{n} = {v}", ha="center", va="center", family="monospace", fontsize=13)
    ax.annotate("", xy=(3.3, 1.75), xytext=(2.45, y), arrowprops=dict(arrowstyle="-|>", color="#2166cc", lw=1.6))
ax.add_patch(FancyBboxPatch((3.3, 0.75), 3.6, 2.0, boxstyle="round,pad=0.05", fc="#f2f5fa", ec="#333", lw=2.5))
ax.text(5.1, 2.35, "close_enough", ha="center", fontsize=15, family="monospace", fontweight="bold")
ax.text(5.1, 1.6, "abs(30 - 32) <= 2", ha="center", fontsize=13, family="monospace")
ax.text(5.1, 1.1, "2 <= 2", ha="center", fontsize=13, family="monospace", color="#555")
ax.annotate("", xy=(8.0, 1.75), xytext=(6.95, 1.75), arrowprops=dict(arrowstyle="-|>", color="#2e8b57", lw=2.5))
ax.add_patch(FancyBboxPatch((8.05, 1.35), 1.7, 0.8, boxstyle="round,pad=0.03", fc="#dff3e4", ec="#2e8b57", lw=2))
ax.text(8.9, 1.75, "True", ha="center", va="center", fontsize=17, fontweight="bold", color="#2e8b57", family="monospace")
ax.text(1.3, 0.05, "inputs", ha="center", fontsize=12, color="#555", style="italic")
ax.text(8.9, 1.0, "return value", ha="center", fontsize=12, color="#555", style="italic")
fig.savefig(os.path.join(OUT, "B5_function.png"), bbox_inches="tight"); plt.close(fig); print("saved B5")

# ---------- B6: IndentationError in IDLE ----------
b6 = Image.open("/tmp/b6_t.png").convert("RGB")
for corner in [(0, 0), (b6.width - 1, 0), (0, b6.height - 1), (b6.width - 1, b6.height - 1), (5, 450)]:
    ImageDraw.floodfill(b6, corner, (255, 255, 255), thresh=10)
c = Image.new("RGB", (b6.width, b6.height + 70), "white"); c.paste(b6, (0, 70)); dc = ImageDraw.Draw(c)
dc.rounded_rectangle([138, 70 + 165, 472, 70 + 292], radius=6, outline=RED, width=4)
dc.text((20, 22), "The message says what is wrong. The red mark shows where.", font=F(SANSB, 24), fill=RED)
dc.ellipse([0, 70 + 60, 30, 70 + 90], outline=RED, width=4)
save(c, "B6_indentation_error.png")
