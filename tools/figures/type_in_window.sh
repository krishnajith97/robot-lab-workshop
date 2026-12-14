#!/bin/bash
export DISPLAY=:99
xdotool type --delay 25 "$1"; xdotool key Return
