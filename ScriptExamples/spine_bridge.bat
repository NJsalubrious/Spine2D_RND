@echo off
echo [1/2] Executing Python Rig Generator...
:: %1 takes the file path passed from PyCharm
python %1
if %ERRORLEVEL% neq 0 (
    echo Python execution failed. Spine import aborted.
    exit /b %ERRORLEVEL%
)

echo [2/2] Injecting JSON into Spine Project...
:: Replace "Spine" with your actual Spine executable path if it's not in your system environment variables
:: For version-locked production use:  Spine -u 4.2.xx -i generated_data.json -o main_character.spine -r
Spine -i generated_data.json -o main_character.spine -r

echo Pipeline complete!
