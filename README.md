# Robot Lab workshop

A 7-day beginner robotics workshop. You program a simulated robot arm in Python and MuJoCo to push a puck into a goal. You need Windows 10 or 11. No programming experience needed.

## Students: start here

1. **Read the Day 1 guide:** [Day 1 student guide (PDF)](docs/day0/day0-student-guide.pdf). You can also [read it online](docs/day0/day0-student-guide.md).
2. **Download the course files:** [robot-lab.zip](https://github.com/krishnajith97/robot-lab-workshop/releases/latest/download/robot-lab.zip)
   (or open the [download page](https://github.com/krishnajith97/robot-lab-workshop/releases/latest)).
3. Extract the ZIP into your **Documents** folder and follow the guide from step 1.4.

Do not use GitHub's green **Code > Download ZIP** button. It gives you the whole project, not the course folder.

Already use git? You can clone instead:

```powershell
cd $HOME\Documents
git clone https://github.com/krishnajith97/robot-lab-workshop.git
cd robot-lab-workshop\course-kit\robot-lab
uv sync
uv run check.py
```

## For teachers and contributors

- `course-kit/robot-lab/`: the folder students get. The release ZIP `robot-lab.zip` is built from it (without `.venv` and `results`).
- `docs/day0/`: the Day 1 student guide (Markdown source, PDF, images).
- `tools/build_pdf.py`: rebuilds a guide PDF from its Markdown with Microsoft Edge.
- `tools/figures/`: scripts that made the guide images.
- `CLAUDE.md`: context, decisions and open items.
