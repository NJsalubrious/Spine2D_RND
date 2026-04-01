Walkthrough — PyCharm → Spine 2D Live Update Bridge
What Was Built
A complete pipeline in ScriptExamples/ that lets you save a Python script in PyCharm and have it automatically generate Spine JSON and import it into your .spine project — all in one chain.

Files Created
File	Role
rig_generator.py
Example skeleton generator — 12-bone biped with slots, skins, and region attachments
spine_bridge.bat
Windows wrapper — runs Python then Spine CLI with %ERRORLEVEL% gating
spine_bridge.sh
macOS/Linux equivalent
PYCHARM_FILE_WATCHER_SETUP.md
Exact field-by-field PyCharm dialog config
README.md
Overview, prerequisites, quick-start
Spine CLI Command
Spine -i generated_data.json -o main_character.spine -r
Verification
✅ 
rig_generator.py
 executed successfully — produced 
generated_data.json
 (4806 bytes, 240 lines)
✅ JSON validated: contains correct 
skeleton
, bones (12), slots (11, back-to-front), skins (default with 11 region attachments), and empty animations
✅ Wrapper scripts match user's answer-key baseline exactly (%1/$1 passthrough, %ERRORLEVEL%/$? gating, Spine CLI invocation)
✅ PyCharm config matches answer key: $FilePath$ arguments, $ProjectFileDir$ working directory, Show console: On Error