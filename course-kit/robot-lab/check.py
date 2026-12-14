"""Robot Lab Day 0 check: physics, graphics, reset and saving.

Run with the launcher for your system, or:  uv run --locked check.py
"""
import hashlib, os, platform, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE / "model" / "arm_puck.xml"
RESULTS = HERE / "results"
HOME_POSE = (0.0, 0.0)
TEST_POSE = (0.6, 0.9)          # radians: shoulder, elbow


def step(name, fn):
    try:
        detail = fn()
    except Exception as exc:                                  # noqa: BLE001
        print(f"[FAIL] {name}\n       {type(exc).__name__}: {exc}")
        print("\nSomething went wrong. Take a cropped screenshot of this window")
        print("and send it to the support form, with your operating system.")
        sys.exit(1)
    print(f"[ OK ] {name}" + (f"  ({detail})" if detail else ""))
    return detail


def main(headless: bool):
    print("Robot Lab setup check\n" + "-" * 40)
    print(f"Python {platform.python_version()} on {platform.system()} {platform.release()}")

    import mujoco
    import numpy as np
    print(f"MuJoCo {mujoco.__version__}\n")

    state = {}

    def load():
        if not MODEL.exists():
            raise FileNotFoundError(f"{MODEL.name} is missing. Extract the whole ZIP and try again.")
        state["m"] = m = mujoco.MjModel.from_xml_path(str(MODEL))
        state["d"] = mujoco.MjData(m)
        return f"{m.njnt} joints, {m.nu} motors"

    def move(target, seconds=1.5):
        m, d = state["m"], state["d"]
        d.ctrl[:] = target
        for _ in range(int(seconds / m.opt.timestep)):
            mujoco.mj_step(m, d)
            if "viewer" in state:
                state["viewer"].sync()
                time.sleep(m.opt.timestep)
        return np.array(d.qpos[:2])

    def physics():
        q = move(TEST_POSE)
        if np.max(np.abs(q - TEST_POSE)) > 0.05:
            raise RuntimeError(f"arm reached {q.round(2)} instead of {TEST_POSE}")
        q = move(HOME_POSE)
        if np.max(np.abs(q - HOME_POSE)) > 0.05:
            raise RuntimeError("arm did not return to its starting pose")
        return "arm moved and came back"

    def reset():
        m, d = state["m"], state["d"]
        snaps = []
        for _ in range(2):
            mujoco.mj_resetData(m, d)
            mujoco.mj_forward(m, d)
            snaps.append(np.concatenate([d.qpos, d.qvel, [d.time]]))
        if not np.allclose(snaps[0], snaps[1]):
            raise RuntimeError("two resets gave different starting states")
        return "same start twice"

    def graphics():
        m, d = state["m"], state["d"]
        r = mujoco.Renderer(m, 480, 640)
        cam = mujoco.MjvCamera()
        cam.lookat[:] = [0.12, 0.08, 0]; cam.distance = 0.95
        cam.elevation = -90; cam.azimuth = 90
        d.ctrl[:] = TEST_POSE
        for _ in range(750):
            mujoco.mj_step(m, d)
        r.update_scene(d, cam)
        state["img"] = r.render()
        r.close()
        return "picture rendered"

    def save():
        from PIL import Image
        RESULTS.mkdir(exist_ok=True)
        path = RESULTS / "first_run.png"
        Image.fromarray(state["img"]).save(path)
        return f"saved {path.relative_to(HERE)}"

    step("Load the robot model", load)
    if not headless:
        import mujoco.viewer
        def open_window():
            v = mujoco.viewer.launch_passive(state["m"], state["d"], show_left_ui=False, show_right_ui=False)
            with v.lock():
                v.cam.lookat[:] = [0.15, 0.08, 0.0]
                v.cam.distance = 0.95
                v.cam.elevation = -60
                v.cam.azimuth = 90
            state["viewer"] = v
            time.sleep(1.0)
            return "window open"
        step("Open the simulator window", open_window)
    step("Move the arm and bring it back", physics)
    step("Reset twice", reset)
    step("Render a picture", graphics)
    step("Save the result", save)

    raw = f"{platform.system()}|{mujoco.__version__}|{platform.python_version()}"
    code = "RL-" + hashlib.sha1(raw.encode()).hexdigest()[:6].upper()
    print("-" * 40)
    print(f"All checks passed. Your success code is: {code}")
    print("Copy this code into the Day 0 submission form.")
    if "viewer" in state:
        print("\nThe simulator window stays open. Close it when you are done.")
        while state["viewer"].is_running():
            time.sleep(0.1)


if __name__ == "__main__":
    main(headless="--headless" in sys.argv)
