PyCharm to Spine: Live Update Setup

Testing script changes in Spine requires too much manual importing. We can fully automate this.

Once set up, hitting Ctrl+S in PyCharm instantly builds and injects the JSON into your active Spine project. If your Python code breaks, the process stops before corrupting your Spine file.
1. The Batch Script

Save this as spine_live_update.bat in your script folder (e.g., \Spine2DAnimation\spine2D\ScriptExamples\):
DOS

@echo off
:: Run the Python script passed by PyCharm
python %1

:: Stop if Python crashes
if %ERRORLEVEL% neq 0 exit /b %ERRORLEVEL%

:: Push data to Spine (Update 'Spine.exe' to your actual install path)
Spine.exe -i generated_data.json -o main_character.spine -r

(Mac/Linux: Use a .sh file with python3 "$1" and Spine -i ...)
2. PyCharm Settings

Go to Settings > Tools > File Watchers. Click + to add a Custom watcher with these exact settings:

    Name: Spine Live Update

    File type: Python

    Scope: Project Files

    Program: $ProjectFileDir$\ScriptExamples\spine_live_update.bat

    Arguments: $FilePath$

    Output paths to refresh: $ProjectFileDir$\ScriptExamples\generated_data.json

    Working directory: $ProjectFileDir$\ScriptExamples

Crucial toggles:

    Auto-save edited files: Uncheck this (so it only runs on manual saves).

    Trigger on external changes: Uncheck this.

    Show console: Set to On Error (keeps it hidden unless your script breaks).

3. Test It

Open your Python rig generator in PyCharm, move a coordinate, and save. The character in your open Spine window will update immediately.