# Robot Lab Day 1: Set up your laptop and write your first Python

Robot Lab · Day 1 student guide

## Welcome

Today you get your Windows laptop ready for Robot Lab. You will open a robot simulator and write your first Python program.

You do not need to know programming. School maths is enough.

Day 1 has two parts. Do them in order.

| Part | What you do | Time |
| --- | --- | --- |
| A. Set up your laptop | Install four tools, download the course files, run a check | 45 to 75 minutes |
| B. Python in thirty minutes | Write small programs and read an error | 30 minutes |

Try to finish Part A **before the workshop starts**. Then there is time to get help if something fails.

### All the links you need

Keep this page open. Every link in this guide is also here.

| What | Link |
| --- | --- |
| Course files (download this) | [github.com/krishnajith97/robot-lab-workshop/releases/latest](https://github.com/krishnajith97/robot-lab-workshop/releases/latest) |
| Direct ZIP download | [robot-lab.zip](https://github.com/krishnajith97/robot-lab-workshop/releases/latest/download/robot-lab.zip) |
| Course home page (code and this guide) | [github.com/krishnajith97/robot-lab-workshop](https://github.com/krishnajith97/robot-lab-workshop) |
| Python | [python.org/downloads/windows](https://www.python.org/downloads/windows/) |
| uv (install command in step 1.2) | [docs.astral.sh/uv](https://docs.astral.sh/uv/getting-started/installation/) |
| VS Code | [code.visualstudio.com/download](https://code.visualstudio.com/download) |
| Day 1 submission form | **\[submission form link\]** |

### What you need

- A laptop with **Windows 10 or Windows 11**.
- About **2 GB** of free space on the laptop.
- Internet. Wi-Fi or a mobile hotspot both work. The downloads together are about 500 MB.
- 45 to 75 minutes without breaks.
- Your normal Windows account. You never need "Run as administrator".

### How to read this guide

**Grey box: type this.** A grey box holds a command or code. Type it exactly, or copy and paste it. Then press Enter. For example:

```
python --version
```

**Bold words: click this.** Bold words are buttons or menus on your screen. For example: click **Install Now**.

**Red IMPORTANT: do not skip.** For example:

<strong class="imp">IMPORTANT:</strong> Tick **Add python.exe to PATH**.

**Predict first: guess before you run.** Write down your guess, then run the program and compare. For example:

**Predict first.** What will `print(2 + 3)` show? Write your guess first.

A wrong guess is fine. Comparing is how you learn.

**Answers** are on the last page. Try first, then look.

### New words

| Word | Meaning |
| --- | --- |
| PowerShell | A Windows window where you type commands |
| Python | The programming language you use in this course |
| uv | A tool that installs the exact Python packages the course needs |
| VS Code | The app where you write and run your code |
| MuJoCo | A physics simulator. It works out how the robot moves |
| Terminal | A command box inside VS Code. It works like PowerShell |

## Part A. Set up your laptop

### Step 1. Install four things

Install them in this order. Each one needs the one before it.

| Step | What | Why |
| --- | --- | --- |
| 1.1 | Python | Runs your programs |
| 1.2 | uv | Installs the course packages, the same for everyone |
| 1.3 | VS Code | Where you write and run code |
| 1.4 | Course files and MuJoCo | The robot and the simulator |

#### 1.1 Install Python

1. Open [python.org/downloads/windows](https://www.python.org/downloads/windows/).
2. Under **Stable Releases**, find the newest **Python 3.14**. Under it, click **Windows installer (64-bit)**.

![python.org Stable Releases list with Python 3.14.11 and its Windows installer (64-bit) link in red boxes](images/17_python_org_download.png)

*Pick Python 3.14 and the Windows installer (64-bit). Your numbers after 3.14 may be newer.*

3. Open the file you downloaded.
4. On the first screen, tick **Add python.exe to PATH**. This box is at the bottom.

<strong class="imp">IMPORTANT:</strong> Do not miss **Add python.exe to PATH**. Without it, Python will not work in PowerShell.
5. Click **Install Now**. Wait for "Setup was successful". Click **Close**.

**\[Screenshot needed\]** The first screen of the Python installer, with Add python.exe to PATH ticked.

**Check it.**

1. Click the Start button. Type **PowerShell**. Open **Windows PowerShell**.
2. Type this and press Enter:

```
python --version
```

3. You should see `Python 3.14` and more numbers, like this:

![PowerShell showing python --version and the answer Python 3.13.9](images/18_python_version.png)

*This laptop has Python 3.13.9. Any Python 3.12 or newer works.*

Keep this window open.

#### 1.2 Install uv

1. Look at the top of the PowerShell window. It must **not** say Administrator.
2. Copy the line below. Right-click inside PowerShell to paste it. Press Enter.

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

3. Wait until it finishes.
4. **Close PowerShell.** uv only works in a new window.

![PowerShell after the uv installer finishes](images/03_uv_install_powershell.png)

*PowerShell after uv installs. A red conda error above it is harmless. See "If something goes wrong".*

**Check it.** Open a new PowerShell window. Type:

```
uv --version
```

You should see `uv` and a version number. Any number is fine.

![PowerShell on Windows 11 showing python --version and uv --version with their answers](images/15_powershell_versions.png)

*Both checks working. Your version numbers may be different. That is fine.*

#### 1.3 Install VS Code

1. Open [code.visualstudio.com/download](https://code.visualstudio.com/download). Click the **Windows** download button.
2. Open the downloaded file. Accept the agreement. Click **Next**.
3. On the **Select Additional Tasks** screen, tick both **Add "Open with Code" action** boxes.
4. Check that **Add to PATH** is ticked.

<strong class="imp">IMPORTANT:</strong> **Add to PATH** must be ticked. Without it, VS Code cannot run your commands.

5. Click **Next**, then **Install**, then **Finish**.

**\[Screenshot needed\]** The VS Code installer's Select Additional Tasks screen with the boxes ticked.

**Add Python to VS Code.**

1. Open VS Code.
2. Click the **Extensions** icon on the left. It looks like four small squares. Or press **Ctrl + Shift + X**.
3. Search for **Python**.
4. Pick the one by **Microsoft** (blue tick). Click **Install**.

![VS Code with the Extensions icon and the Python extension by Microsoft highlighted](images/16_vscode_python_extension.png)

*The Python extension by Microsoft. After it installs, Install changes to Disable and Uninstall.*

#### 1.4 Download the course files and install MuJoCo

1. Open the course download page: [github.com/krishnajith97/robot-lab-workshop/releases/latest](https://github.com/krishnajith97/robot-lab-workshop/releases/latest)
2. Under **Assets**, click **robot-lab.zip**. Do not click "Source code".

![GitHub release page with robot-lab.zip highlighted and the Source code links marked Not these](images/14_github_release.png)

*Click robot-lab.zip. The Source code files are for teachers, not for you.*

3. Open your **Downloads** folder. Right-click **robot-lab.zip**. Choose **Extract All**.
4. Click **Browse**, choose **Documents**, then click **Extract**. You now have a folder **Documents\\robot-lab**.
5. Right-click the **robot-lab** folder. Choose **Open with Code**. If you do not see it, click **Show more options** first.
6. If VS Code asks "Do you trust the authors?", click **Yes, I trust the authors**.

![The robot-lab folder and its files, with Start-Windows.bat highlighted](images/04_course_folder.png)

*Your course folder. A .venv folder appears after the next step. Leave it alone.*

7. In VS Code, click the menu **Terminal**, then **New Terminal**. A panel opens at the bottom.
8. Type this and press Enter. It takes a few minutes the first time.

```
uv sync
```

9. Check that MuJoCo is installed:

```
uv run python -c "import mujoco; print(mujoco.__version__)"
```

You should see a version number like `4.1.0`.

![VS Code terminal after uv sync installs MuJoCo and its packages, then prints the MuJoCo version 4.1.0](images/05_uv_sync_mujoco.png)

*uv sync installs the packages, then MuJoCo prints its version. On Windows the line starts with PS C:\\Users\\yourname\\Documents\\robot-lab>.*

> **Already use git?** This is optional. You can clone the course instead of downloading the ZIP. In PowerShell, run these three lines, then continue from step 5 with the folder **Documents\\robot-lab-workshop\\course-kit\\robot-lab**.
>
> ```
> cd $HOME\Documents
> git clone https://github.com/krishnajith97/robot-lab-workshop.git
> cd robot-lab-workshop\course-kit\robot-lab
> ```

### Step 2. Run the setup check

In the VS Code terminal, type:

```
uv run check.py
```

The simulator window opens and the arm moves. In the terminal, check two things:

- Every check line starts with **OK**.
- The last lines show **your success code**, like `RL-` and six letters or numbers.

![VS Code terminal showing six OK lines and a success code, with the simulator window open beside it](images/06_check_passed.png)

*A passed check. Your success code will be different. That is fine.*

| Check | What it proves |
| --- | --- |
| Load the robot model | The course files are complete |
| Open the simulator window | Your graphics work |
| Move the arm and bring it back | The physics works |
| Reset twice | The scene starts the same way every time |
| Render a picture, Save the result | Your laptop can save results |

The check saves a picture in **results\\first\_run.png**. Click it in the VS Code file list. It should look like this:

![The picture saved by the check, a top view of the arm](images/07_first_run.png)

**Another way to start it.** Double-click **Start-Windows.bat** in the robot-lab folder. It runs the same check. If a blue box says "Windows protected your PC", click **More info**, then **Run anyway**.

### Step 3. Reset, run again and submit

1. Click inside the simulator window. Press **Backspace**. The arm goes back to the start.
2. Close the simulator window.
3. Run `uv run check.py` again. This time it opens in a few seconds.
4. Copy your success code into the Day 1 form: **\[submission form link\]**.

If a step fails, do not keep trying. Take a screenshot of the error and send it with the form.

### What success looks like

You are done with Part A when you see all of this:

- A window with a robot arm on a table. The arm swings, stops and comes back.
- Six **OK** lines and a success code in the VS Code terminal.
- The picture **results\\first\_run.png** in your course folder.

![The arm at its start pose, swinging, and back at the start pose](images/01_success_frames.png)

*A working setup: the arm starts straight, swings, then returns to where it started.*

![VS Code terminal showing six OK lines and a success code, with the simulator window open beside it](images/06_check_passed.png)

*The success output: six OK lines and your success code.*

![Top view of the scene with each part labelled](images/02_scene_parts.png)

*The scene from above. x points right and y points up, like graph paper.*

| Part | What it is |
| --- | --- |
| Dark circle on the left | The shoulder joint. It is fixed to the table. |
| Blue bar | The first link, 20 cm long |
| Green bar | The second link, 20 cm long. It joins the blue bar at the elbow. |
| Small black disc | The pusher. It touches the puck. |
| Orange disc | The puck. You push it during the course. |
| Yellow circle | The goal |

### If something goes wrong

Find what you see in the left column. Try the fix once. If it still fails, send the form with a screenshot of the error. Crop out your name.

| What you see | What to do |
| --- | --- |
| PowerShell's title says Administrator, or the line starts with `PS C:\WINDOWS\system32>` | Close it. Open Windows PowerShell from the Start menu the normal way. |
| A red error about conda or Miniconda | An old Anaconda on your laptop prints this. It is harmless. To remove it, run `conda init --reverse powershell` in Anaconda Prompt. |
| "python is not recognized" | Python was installed without Add python.exe to PATH. Run the Python installer again, choose **Modify**, tick that box. Open a new PowerShell. |
| "uv is not recognized" | Close all PowerShell and VS Code windows. Open a new one. If it still fails, repeat step 1.2. |
| "Open with Code" is missing | In VS Code, click **File**, then **Open Folder**, and pick **Documents\\robot-lab**. |
| "No pyproject.toml found" | VS Code is open on the wrong folder. Open the **robot-lab** folder that has check.py inside it. |
| FAIL on "Load the robot model" | The ZIP was not fully extracted. Extract the whole ZIP into Documents and open that folder. |
| "Failed to download", or uv sync stops | Check your internet and free space. Run `uv sync` again. It continues from where it stopped. |
| FAIL on "Open the simulator window", or a black window | Update Windows (Settings, Windows Update) and restart the laptop. |
| FAIL on "Save the result" | The folder is inside OneDrive or is read-only. Move **robot-lab** to Documents on your laptop and try again. |

## Part B. Python in thirty minutes

A robot program does three things again and again:

1. It compares where the arm **is** with where it **should be**.
2. It **decides** what to do.
3. It **repeats**.

In 30 minutes you will write each of these in Python.

### How to write and run code

You write every program in this part in the file **warmup.py**.

1. Open the robot-lab folder in VS Code.
2. Click **warmup.py** in the file list on the left.
3. Type your code. Save with **Ctrl + S**.
4. If there is no terminal at the bottom, click **Terminal**, then **New Terminal**.
5. In the terminal, type this and press Enter:

```
uv run warmup.py
```

![VS Code with warmup.py in the editor and the terminal showing uv run warmup.py and the answer 8](images/08_vscode_run.png)

*Code at the top, result at the bottom.*

**Tip.** To run again, save with Ctrl + S. Click in the terminal. Press the **Up arrow** key, then Enter.

Before each new exercise, delete the old code. Type the new code yourself. Do not copy and paste. Typing helps you remember.

### Minutes 0 to 10. A variable is a named value

Type this into warmup.py. Save and run.

```python
target = 30
measured = 22
error = target - measured
print(error)
```

What it means:

- The arm should be at 30 degrees. That is the **target**.
- A sensor says it is at 22 degrees. That is **measured**.
- The difference is the **error**.
- **print** shows the error in the terminal.

![Three labelled boxes: target holds 30, measured holds 22, error holds 8](images/09_variables.png)

*Each variable is a box with a name and a value.*

The terminal shows **8**. The arm is 8 degrees short of its target.

**Predict first.** Change target to 17. Save and run. What will it print? Write your guess first.

You get **-5**.

- The **sign** tells you which way to turn. Plus means "not there yet". Minus means "gone past".
- The **size** tells you how far away you are. Here it is 5 degrees.

![Two number lines: an arrow of +8 from 22 to 30, and an arrow of -5 from 22 back to 17](images/10_error_sign.png)

*Plus means turn forward. Minus means turn back.*

### Minutes 10 to 20. Repeat a decision

A real sensor gives many readings every second. This program checks four readings, one by one.

```python
readings = [22, 28, 30, 33]
for measured in readings:
    error = 30 - measured
    if abs(error) <= 2:
        print("close")
    else:
        print("adjust")
```

New ideas:

| Idea | What it does |
| --- | --- |
| List `[22, 28, 30, 33]` | Stores many values in square brackets |
| `for` loop | Takes each value in turn. First measured is 22, then 28, and so on. |
| `if` and `else` | Chooses one of two actions. Small error: print close. Otherwise: print adjust. |
| `abs` | Removes the minus sign. `abs(-3)` is 3. |
| Indentation | The 4 spaces at the start of a line. They show which lines belong together. Press **Tab** in VS Code to add them. |

![The loop code with its indented blocks shaded and labelled](images/11_loop_indentation.png)

*The indented lines belong to the line above them.*

**Predict first.** Write down the four words the program will print. Then run it and compare.

### Minutes 20 to 30. Give the check a name

You will ask "is it close enough?" many times in this course. A **function** lets you write that check once and use it again.

```python
def close_enough(target, measured, tolerance):
    return abs(target - measured) <= tolerance

print(close_enough(30, 32, 2))
```

| Part | What it means |
| --- | --- |
| `def` | Starts a function named close\_enough |
| `target, measured, tolerance` | The **inputs**. You fill them in each time. |
| `return` | Sends the answer back: True or False |
| Last line | **Calls** the function with 30, 32 and 2 |

![Three inputs flow into the close\_enough box, which returns True](images/12_function.png)

*Inputs go in, one answer comes out.*

Run it. It prints **True**. The error is 2. The tolerance is 2. "Less than or equal to" includes 2.

**Predict first.** Change the tolerance from 2 to 1. Will it print True or False? Why?

### Try it yourself

1. Your target is 30 degrees. Write two calls to close\_enough. One must print **True** for a reading of 28. The other must print **False** for a reading of 27. You choose the tolerance.
2. Break the code on purpose. Delete the 4 spaces before `return`. Save and run. Python shows an error. Read the **last line** first. It says what went wrong. The line above shows where.

![VS Code showing the return line without indentation and an IndentationError in the terminal](images/13_indentation_error.png)

*Read the last line of an error first.*

Put the 4 spaces back. Save and run again. Errors are normal. Every programmer reads them every day.

### Before Day 2, check that you can

- [ ] Run `uv run check.py` and see six OK lines and a success code
- [ ] Submit your success code in the Day 1 form
- [ ] Change a number in warmup.py, run it, and explain the new result
- [ ] Predict what the loop prints before you run it
- [ ] Write one close\_enough call that gives True and one that gives False
- [ ] Read the last line of an error and find the line it points to

## Answers

Try every exercise before you read this page.

**Target of 17.** It prints -5, because 17 - 22 = -5. The arm is 5 degrees past the target.

**The loop.** It prints adjust, close, close, adjust.

| Reading | error = 30 - reading | abs(error) | Printed |
| --- | --- | --- | --- |
| 22 | 8 | 8 | adjust |
| 28 | 2 | 2 | close |
| 30 | 0 | 0 | close |
| 33 | -3 | 3 | adjust |

Why abs? A reading of 33 is 3 degrees too high. Without abs, the test `error <= 2` says close, because -3 is less than 2. That is a common mistake.

**Tolerance of 1.** It prints False. The error is 2, and 2 is not less than or equal to 1.

**Try it yourself, question 1.** Use a tolerance of 2.

```python
print(close_enough(30, 28, 2))
print(close_enough(30, 27, 2))
```

It prints True, then False. 28 is 2 away from 30, inside the tolerance. 27 is 3 away, outside it.

**Try it yourself, question 2.** The last line says `IndentationError: expected an indented block after function definition on line 1`. The line above points at `return` on line 2. Lines inside a function must be indented.
