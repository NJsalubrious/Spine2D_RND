#!/bin/bash
echo "[1/2] Executing Python Rig Generator..."
# $1 takes the file path passed from PyCharm
python3 "$1"

if [ $? -ne 0 ]; then
    echo "Python execution failed. Spine import aborted."
    exit 1
fi

echo "[2/2] Injecting JSON into Spine Project..."
# Replace with your actual Spine executable path, e.g., /Applications/Spine.app/Contents/MacOS/Spine
# For version-locked production use:  Spine -u 4.2.xx -i generated_data.json -o main_character.spine -r
Spine -i generated_data.json -o main_character.spine -r

echo "Pipeline complete!"
