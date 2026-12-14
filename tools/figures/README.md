# How the Day 0 images were made

These scripts ran on a Linux machine with a virtual display. They are kept for reference and to regenerate
images if the scene or the text changes. They have hard-coded paths (/tmp, /home/student, /mnt/project-files)
that you will need to adjust.

- `make_figures_v1.py`: offscreen MuJoCo renders (success strip, labelled top view, first_run picture) and the
  matplotlib diagrams (variables, error sign, loop indentation, function). It also made IDLE and Linux-only
  images that the Windows guide no longer uses.
- `make_figures_vscode.py`: adds yellow and red callouts to the VS Code screenshots and draws the course folder.
- `vscode_screenshot.sh`, `type_in_window.sh`: start VS Code under Xvfb and type commands with xdotool.

On Windows it is simpler to take new screenshots by hand (Win + Shift + S) and save them in
`docs/day0/images/` under the same file names.

Render the scene headless: `MUJOCO_GL=egl uv run python make_figures_v1.py` (Linux).

## Windows screenshots (14 to 16)

`capture_window.ps1` captures one window to PNG. `annotate_windows_shots.py` crops and adds callouts. It reads raw_release.png (Edge headless screenshot of the release page), raw_ps_versions.png and raw_vscode_ext.png from docs/day0/images. The raw files were deleted after use, so capture them again first.
