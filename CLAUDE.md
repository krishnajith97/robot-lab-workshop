# Robot Lab workshop: study material and course kit

This repo holds the student study material and the course kit for **Robot Lab**, a 7-day beginner robotics
workshop taught with Python and MuJoCo. Students program a simulated 2-link arm to push a puck into a goal.
Krishna is preparing the material. The curriculum comes from `docs/reference/robot-lab-teaching-handbook.pdf`,
a teaching handbook written by a friend. Treat the handbook as the spec for what each day teaches.

## Decisions already made (do not reopen without asking Krishna)

- **Windows only.** Students use Windows 10/11. No Linux or macOS instructions or launchers.
- **Local setup, not Colab.** Students install Python 3.14 (python.org installer, "Add python.exe to PATH"),
  uv, VS Code with Microsoft's Python extension, then MuJoCo through `uv sync` in the course folder.
- **VS Code is the editor.** Students write code in VS Code and run it in the VS Code terminal with
  `uv run <file>.py`. IDLE was tried and dropped.
- **One generic beginner track.** No separate school and BTech tracks. Assume no programming background,
  school algebra only.
- **Every student-facing document has real images.** Render the MuJoCo scene, take real screenshots,
  draw diagrams. Mark only what can't be made with a clear `[Screenshot needed]` line, and list those.
- Day 0 is done (see below). Next is Day 1 and Lab 1, then one day at a time.

## Layout

```
course-kit/robot-lab/    What students download as the course ZIP (zip this folder)
  model/arm_puck.xml     MuJoCo scene: 2-link arm (0.2 m + 0.2 m), pusher, puck at (0.2, 0.2), goal circle
  check.py               Day 0 setup check: load, viewer, move and return, reset twice, render, save, success code
  warmup.py              Day 0 Part B starter file
  Start-Windows.bat      Double-click launcher: uv run --locked check.py (CRLF line endings)
  pyproject.toml, uv.lock  Pinned deps: mujoco 4.1, numpy, pillow, matplotlib. No .python-version pin on purpose,
                         so uv uses the Python the student installed (3.12 or newer)
docs/day0/               Day 0 student guide: Markdown source, PDF, images/
docs/reference/          The teaching handbook (source curriculum)
tools/figures/           Scripts that made the Day 0 images (see tools/figures/README.md)
```

## Model conventions (from the handbook's implementation agreement, page 22)

- Metres and radians inside the model and code. Convert to cm and degrees only at clearly labelled boundaries.
- Shoulder at the world origin. +x right, +y up in the top view, positive rotation counterclockwise.
- Both links point right at zero angles. The `tip` site is at the pusher centre.
- Joints: `shoulder`, `elbow` (hinge, z axis). Actuators: position servos with the same names.

## Helpers Days 1 to 7 will need (not built yet)

Handbook pages 6 to 19 and 22 specify a `robot` helper module the kit must provide, for example:
`robot.reset()`, `robot.set_angles_deg(q1, q2)`, `robot.run_for(seconds)`, `robot.measured_angles_deg()`,
`solve_ik`, `move_checked`, `push_line`, `score_last_second`, plus per-day checkpoint files and layouts.
Build each piece when its day is written, keep starter files and solutions separate, and test on the model.

## Writing style for student documents

- Plain words, short sentences (under 25 words), short paragraphs. Second person ("you").
- Lead with what the student will do or see. Numbered steps for actions, tables for lookups.
- Keep the handbook's teaching rhythm: **Predict first** before running, then compare and explain.
- Grey code blocks for everything typed. Answers go on a separate last page.
- Every image gets alt text. Captions in italics, one sentence.
- Krishna exports the guide to PDF for students. A Claude Doc version of Day 0 also exists:
  https://claude.ai/artifact/HxYczhdZPNUC8B3Mci5QHU (the Markdown here was exported from it on 14 Dec 2026).

## Publishing

- Public repo: https://github.com/krishnajith97/robot-lab-workshop. The handbook PDF is gitignored
  (a friend's work, kept local).
- Students download `robot-lab.zip` from the GitHub release (stable link:
  `.../releases/latest/download/robot-lab.zip`). After changing `course-kit/robot-lab`, rebuild the ZIP so it
  extracts to a top-level `robot-lab/` folder without `.venv` or `results`, and upload it to a new release.
- Rebuild a guide PDF: `uv run --no-project --with markdown python tools/build_pdf.py docs/day0/day0-student-guide.md`.

## Day 0 open items

- Two Windows screenshots still marked `[Screenshot needed]`: the Python installer with Add to PATH, and the
  VS Code installer's Select Additional Tasks screen.
- Fill in the Day 0 submission form link (two places in the guide).
- `uv run check.py` passed on Windows 11 with Python 3.13 (14 Dec 2026). Still to test: Python 3.14,
  Start-Windows.bat, and that pressing Backspace in the simulator window resets it.
- The VS Code screenshots in the guide were taken on Linux (the terminal prompt shows `robot-lab>`, and the
  check prints "Linux"). Replace them with Windows captures if wanted.

## Commands

```
cd course-kit/robot-lab
uv sync                      # install deps
uv run check.py              # setup check with the viewer window
uv run check.py --headless   # same without a window (CI or servers; set MUJOCO_GL=egl on Linux)
```
