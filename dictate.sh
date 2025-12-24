#!/bin/bash
cd ~/tools/stt-dictation || exit 1
source /home/hectorsa/tools/stt-dictation/.venv/bin/activate
python /home/hectorsa/tools/stt-dictation/dictate.py
