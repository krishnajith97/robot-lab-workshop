#!/bin/bash
# start VS Code as student
export DISPLAY=:99
pkill -x code 2>/dev/null; pkill -f "/usr/share/code/code" 2>/dev/null; sleep 1
su student -c "cd /home/student/Documents/robot-lab && DISPLAY=:99 HTTPS_PROXY=$HTTPS_PROXY https_proxy=$HTTPS_PROXY code --no-sandbox --user-data-dir /home/student/vsc --extensions-dir /home/student/vsc-ext --disable-gpu /home/student/Documents/robot-lab $1 >/tmp/code_s.log 2>&1 &"
sleep 14
W=$(xdotool search --name "Visual Studio Code" | tail -1)
xdotool windowsize $W 1500 950 windowmove $W 0 0; sleep 1
xdotool windowactivate --sync $W
echo $W > /tmp/vsw
