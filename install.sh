#!/bin/bash

sudo apt update

sudo apt install -y \
python3 \
python3-pip \
python3-venv \
libxcb-xinerama0 \
libxkbcommon-x11-0 \
libgl1-mesa-glx

pip install ultralytics
pip install PyQt5
pip install opencv-python

sudo dpkg -i object-detection-app.deb
