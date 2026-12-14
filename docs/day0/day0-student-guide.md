# Robot Lab Day 0: Open the simulator and Python in thirty minutes

Robot Lab · Day 0 student guide

## Welcome to Day 0

By the end of Day 0, your Windows laptop will be set up for the course: the robot simulator will be running and you will have written your first lines of Python. You do not need any programming experience. School algebra is enough.

Day 0 has two parts. Do them in order.

| Part | What you do | Time |
| --- | --- | --- |
| A. Set up your laptop | Install the course tools, download the course files and run a check | 45 to 75 minutes |
| B. Python in thirty minutes | Change values, repeat a decision and write a small function | 30 minutes |

Finish Part A at least one day before Day 1. If something fails, you still have time to get help.

### What you will get familiar with

These are the tools and ideas you will use every day of the course. Today you meet each one for the first time.

| Tool or idea | What it is | What you do with it today |
| --- | --- | --- |
| PowerShell | The Windows window where you type commands | Install uv and check that installs worked |
| Python | The programming language of the course | Install it, then write your first programs |
| uv | A tool that installs the exact Python packages the course needs | Install MuJoCo and run programs with uv run |
| VS Code | The editor where you write and run code | Open the course folder, edit files and use its terminal |
| MuJoCo | A physics simulator: it calculates how the robot moves | Open the simulator window and watch the arm move |
| The course robot | A 2-link arm on a table, with a puck to push | Learn its parts: shoulder, elbow, links, pusher, puck |
| Python basics | Variables, lists, loops, if and else, functions | Write a program that decides if a reading is close enough |
| Error messages | Python's way of telling you what went wrong | Break a program on purpose and read the error |

**How to use this guide.** Grey boxes are things you type. Wherever you see **Predict first**, write down your guess before you run the program. Guessing wrong is fine. Comparing your guess with the real result is how you learn.

## Part A. Set up your laptop

### What success looks like

When everything works, a window opens with a two-link robot arm on a table. The arm swings once, stops and returns to its starting pose. VS Code then shows six OK lines and a success code. Look at this now, so you can tell a working setup from a window that merely opened.

![The arm at its start pose, swinging, and back at the start pose](images/01_success_frames.png)

*A working setup: the arm starts straight, swings, then returns to exactly where it started.*

![Top view of the scene with each part labelled](images/02_scene_parts.png)

*The scene seen from above. x points right and y points up, as on graph paper.*

| Part of the scene | What it is |
| --- | --- |
| Dark circle on the left | The shoulder joint. It stays fixed to the table. |
| Blue bar | The first link, 20 cm long. |
| Green bar | The second link, 20 cm long, joined to the blue one at the elbow. |
| Small black disc at the end | The pusher, the tool that touches the puck. |
| Orange disc | The puck you will push during the course. |
| Yellow circle | The goal area. |

### Before you start

- A laptop with Windows 10 or Windows 11.
- About 2 GB of free disk space.
- A working internet connection.
- 45 to 75 minutes when you will not be interrupted.
- Your normal Windows account. You do not need to run anything as Administrator.

### Step 1. Install the basics

You will install four things, in this order. Each one is used by the next.

| Order | What | Why you need it |
| --- | --- | --- |
| 1.1 | Python | Runs the programs you write |
| 1.2 | uv | Installs the exact packages the course needs, the same for everyone |
| 1.3 | VS Code | The editor where you write and run code |
| 1.4 | MuJoCo | The robot simulator. uv installs it from the course folder |

#### 1.1 Install Python

1. Go to [python.org/downloads/windows](https://www.python.org/downloads/windows/).
2. Under Stable Releases, find the newest **Python 3.14** release and click **Download Windows installer (64-bit)**.
3. Open the downloaded file. On the first screen, tick **Add python.exe to PATH**. This box is easy to miss and it matters.
4. Click **Install Now** and wait until it says Setup was successful. Click Close.

**\[Screenshot needed\]** The first screen of the Python installer, with Add python.exe to PATH ticked and highlighted.

**Check it.** Open the Start menu, type PowerShell and open **Windows PowerShell**. Type this and press Enter:

```
python --version
```

You should see Python 3.14 and a number after it. Keep this window open for the next step.

**\[Screenshot needed\]** PowerShell showing python --version and the answer.

#### 1.2 Install uv

uv is a small tool that installs the Python packages for this course, including the simulator.

1. Use a normal PowerShell window, like the one from 1.1. The title bar must not say Administrator. If it does, close it and open PowerShell again from the Start menu without choosing Run as administrator.
2. Copy this line, paste it into PowerShell with a right-click, and press Enter:

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

3. Wait until it says everything is installed. Then **close PowerShell completely**. The new command only works in a new window.

![PowerShell after the uv installer finishes](images/03_uv_install_powershell.png)

*PowerShell after uv has installed. If you see a red error about conda above these lines, read "If something goes wrong" at the end of Part A. uv still installed correctly.*

**Check it.** Open a new PowerShell window and type:

```
uv --version
```

You should see uv followed by a version number. Any number is fine.

#### 1.3 Install VS Code

1. Go to [code.visualstudio.com](https://code.visualstudio.com/) and click **Download for Windows**.
2. Open the downloaded file and accept the agreement.
3. On the Select Additional Tasks screen, tick **Add "Open with Code" action** (both boxes) and make sure **Add to PATH** is ticked. Click Next, then Install.
4. Open VS Code. Click the Extensions icon on the left (four small squares) or press Ctrl + Shift + X. Search for **Python** and install the one published by **Microsoft**. It colours your code and underlines mistakes.

**\[Screenshot needed\]** The VS Code installer's Select Additional Tasks screen with the boxes ticked.

**\[Screenshot needed\]** The VS Code Extensions panel with Python by Microsoft and its Install button.

#### 1.4 Download the course files and install MuJoCo

1. Download the course ZIP from the link your instructor sends you: **\[course ZIP link\]**.
2. Right-click the ZIP, choose **Extract All**, choose your **Documents** folder and click Extract. Do not open files from inside the ZIP without extracting.
3. Right-click the new robot-lab folder and choose **Open with Code**. If VS Code asks whether you trust the authors of the files, click **Yes, I trust the authors**.

![The robot-lab folder and its files, with Start-Windows.bat highlighted](images/04_course_folder.png)

*What is inside the course folder. A .venv folder appears after you run uv sync. Leave it alone; uv manages it.*

4. In VS Code, open the menu **Terminal > New Terminal**. A terminal panel opens at the bottom. It is already inside the robot-lab folder.
5. Type this and press Enter. Keep your internet on. The first time takes a few minutes.

```
uv sync
```

6. Check that MuJoCo is installed:

```
uv run python -c "import mujoco; print(mujoco.__version__)"
```

You should see a version number such as 4.1.0.

![VS Code terminal after uv sync installs MuJoCo and its packages, then prints the MuJoCo version 4.1.0](images/05_uv_sync_mujoco.png)

On Windows the terminal line starts with PS C:\\Users\\yourname\\Documents\\robot-lab> instead of robot-lab>. Everything else looks the same.

### Step 2. Run the setup check

In the VS Code terminal, type:

```
uv run check.py
```

The simulator window opens and the arm moves. In the terminal, every line of the check must start with OK, and the last lines show your success code.

![VS Code terminal showing six OK lines and a success code, with the simulator window open beside it](images/06_check_passed.png)

*A successful check. Your success code and the Python line will be different on Windows. That is fine.*

| Check | What it proves |
| --- | --- |
| Load the robot model | The course files are complete |
| Open the simulator window | Your graphics work |
| Move the arm and bring it back | The physics works |
| Reset twice | The scene restarts the same way every time |
| Render a picture, Save the result | Your laptop can save results into the course folder |

The check also saves a picture to results\\first\_run.png. Open it from the VS Code file list. It should look like this.

![The picture saved by the check, a top view of the arm](images/07_first_run.png)

**Another way to start it.** You can also double-click **Start-Windows.bat** in the robot-lab folder. It runs the same check. If a blue box says "Windows protected your PC", click More info and then Run anyway.

### Step 3. Reset, reopen and submit

1. Click inside the simulator window and press **Backspace**. The scene resets to its start pose. Press Backspace again and check that the view is exactly the same.
2. Close the simulator window.
3. Run uv run check.py once more. This time it should open within a few seconds.
4. Copy the success code from the last lines into the Day 0 form: **\[submission form link\]**.

If any step fails, do not keep retrying. Take a cropped screenshot of the error and send it through the form.

### If something goes wrong

Find the message you see in the left column. Try the fix once. If it still fails, send the form with the step that failed and a cropped screenshot of the last few lines of the error. Crop out your name and any personal folder names.

| What you see | What to do |
| --- | --- |
| PowerShell's title bar says Administrator, or the line starts with PS C:\\WINDOWS\\system32> | You opened PowerShell as Administrator. Close it and open Windows PowerShell from the Start menu normally. |
| A red error mentioning conda or Miniconda, often ending with ModuleNotFoundError: No module named 'requests' | An older Anaconda or Miniconda on your laptop prints this every time PowerShell opens. It does not stop the course tools. To make it go away, run conda init --reverse powershell in the Anaconda Prompt, then open a new PowerShell. |
| "python is not recognized" | Python was installed without Add python.exe to PATH. Run the Python installer again, choose Modify or reinstall, and tick that box. Then open a new PowerShell. |
| "uv is not recognized" | Close every PowerShell and VS Code window and open a new one. Type uv --version. If it still fails, repeat 1.2. |
| "Open with Code" is missing when you right-click | Open VS Code, choose File > Open Folder and pick Documents\\robot-lab. |
| FAIL on "Load the robot model", or "model is missing" | You ran it from inside the ZIP, or only part of it was extracted. Extract the whole ZIP into Documents and open the extracted folder. |
| "Failed to download" or uv sync stops | Check your internet and that you have 2 GB free. Run uv sync again; it continues where it stopped. If it fails again, include the name of the package in the error. |
| FAIL on "Open the simulator window", or the window stays black | Update your graphics driver through Windows Update and restart the laptop. |
| FAIL on "Save the result" | The folder is read-only, for example inside OneDrive. Move the whole robot-lab folder into Documents on your laptop and run it from there. Do not turn off any security settings. |

## Part B. Python in thirty minutes

A robot program does three things again and again: it compares where the arm is with where it should be, it decides what to do, and it repeats. In 30 minutes you will write each of those in Python.

### Write and run code in VS Code

You write every program in this part in the file warmup.py, inside the robot-lab folder.

1. In VS Code, open the robot-lab folder if it is not open already (right-click the folder, Open with Code).
2. Click **warmup.py** in the file list on the left. It opens in the editor.
3. Type your code in the editor and save with **Ctrl + S**.
4. If no terminal panel is open at the bottom, choose **Terminal > New Terminal**.
5. In the terminal, type the line below and press Enter. The result appears under it.

```
uv run warmup.py
```

![VS Code with warmup.py in the editor and the terminal showing uv run warmup.py and the answer 8](images/08_vscode_run.png)

To run the program again after a change, save with Ctrl + S, click in the terminal and press the Up arrow key. The last command comes back. Press Enter.

After each exercise, delete the old code in the editor and type the new code. Type it yourself instead of pasting. Your fingers learn faster than your eyes.

### Minutes 0 to 10. A variable gives a value a name

Type this into warmup.py, save and run it.

```python
target = 30
measured = 22
error = target - measured
print(error)
```

Read it like a robot would. The arm should be at 30 degrees (target). A sensor says it is at 22 degrees (measured). The difference is the error. print shows the error in the terminal.

![Three labelled boxes: target holds 30, measured holds 22, error holds 8](images/09_variables.png)

The terminal shows 8. The arm is 8 degrees short of its target.

**Predict first.** Change target to 17, save and run again. What will the last line show? Write your guess down first.

You should get -5. The error now has a minus sign.

- The **sign** tells you which way to turn. Plus means the arm has not reached the target yet. Minus means it has gone past it.
- The **size**, 5, tells you how far apart the two angles are.

![Two number lines: an arrow of +8 from 22 to 30, and an arrow of -5 from 22 back to 17](images/10_error_sign.png)

### Minutes 10 to 20. Repeat a decision

A real sensor gives a new reading many times a second. Here is a program that checks four readings, one after another.

```python
readings = [22, 28, 30, 33]
for measured in readings:
    error = 30 - measured
    if abs(error) <= 2:
        print("close")
    else:
        print("adjust")
```

New ideas in this program:

- **A list** stores several values in square brackets: \[22, 28, 30, 33\].
- **A for loop** gives each value a turn. On the first turn measured is 22, on the second it is 28, and so on.
- **if and else** choose between two actions. If the error is small, print close. Otherwise, print adjust.
- **abs** removes the minus sign. abs(-3) is 3. This lets one test work on both sides of the target.
- **Indentation**, the 4 spaces at the start of a line, shows which lines belong together. Python uses it instead of brackets. In VS Code, pressing Tab adds 4 spaces.

![The loop code with its indented blocks shaded and labelled](images/11_loop_indentation.png)

**Predict first.** Before you run it, write down the four words the program will print. Then run it and compare. The answers are on the last page.

### Minutes 20 to 30. Give the check a name

You will use the "is it close enough?" test many times in this course. A function lets you write it once and reuse it.

```python
def close_enough(target, measured, tolerance):
    return abs(target - measured) <= tolerance

print(close_enough(30, 32, 2))
```

- **def** starts a function. Its name is close\_enough.
- target, measured and tolerance are its **inputs**. You fill them in each time you use it.
- **return** sends the answer back. Here the answer is True or False.
- The last line **calls** the function with 30, 32 and 2.

![Three inputs flow into the close\_enough box, which returns True](images/12_function.png)

Run it. The terminal shows True. The error is 2 and the tolerance is 2, and "less than or equal to" includes the edge.

**Predict first.** Change the tolerance from 2 to 1. Will it print True or False? Why?

### Try it yourself

1. You are aiming for 30 degrees. Write two calls to close\_enough. The first must print True for a reading of 28. The second must print False for a reading of 27. You choose the tolerance.
2. Now break something on purpose. Delete the 4 spaces in front of return, save and run. Python prints an error in the terminal. Read its **last line**. It tells you what went wrong, and the line above it shows where.

![VS Code showing the return line without indentation and an IndentationError in the terminal](images/13_indentation_error.png)

Put the 4 spaces back, save and run again before you continue. Errors are normal. Reading the last line of an error is a skill you will use every day of this course.

**Before Day 1, check that you can:**

- [ ] Run uv run check.py and see six OK lines and a success code
- [ ] Submit your success code in the Day 0 form
- [ ] Change a number in warmup.py, run it, and explain what changed in the result
- [ ] Predict the output of the loop before running it
- [ ] Write a call to close\_enough that returns True and one that returns False
- [ ] Read the last line of an error message and find the line it points to

## Answers

Try every exercise before you read this page.

**Target of 17.** The program prints -5, because 17 - 22 = -5. The arm is 5 degrees past the target.

**The loop.** It prints adjust, close, close, adjust.

| Reading | error = 30 - reading | abs(error) | Printed |
| --- | --- | --- | --- |
| 22 | 8 | 8 | adjust |
| 28 | 2 | 2 | close |
| 30 | 0 | 0 | close |
| 33 | -3 | 3 | adjust |

A reading of 33 is 3 degrees too high. Without abs, the test error <= 2 would say close, because -3 is smaller than 2. That is a common mistake: it accepts any reading that is too high, however far off it is.

**Tolerance of 1.** It prints False. The error is 2, and 2 is not less than or equal to 1.

**Try it yourself, question 1.** Use a tolerance of 2.

```python
print(close_enough(30, 28, 2))
print(close_enough(30, 27, 2))
```

This prints True, then False. 28 is 2 away from 30, which is inside the tolerance. 27 is 3 away, which is outside.

**Try it yourself, question 2.** The last line says IndentationError: expected an indented block after function definition on line 1. The line above it points at return on line 2. Python expected the lines after def to be indented, because they belong to the function.
