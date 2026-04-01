# PyCharm File Watcher Configuration — Spine Live Update Bridge

Exact field-by-field setup for **Settings → Tools → File Watchers**.

---

## Step-by-Step

1. Open PyCharm → **Settings / Preferences** → **Tools** → **File Watchers**
2. Click the **+** (Add) button → select **Custom**
3. Fill in the fields exactly as shown below:

---

## Configuration Fields

| Field | Value |
|---|---|
| **Name** | `Spine Live Update Bridge` |
| **File type** | `Python` |
| **Scope** | `Project Files` *(tracks only files inside your workspace)* |
| **Program** | `C:\Spine2DAnimation\spine2D\ScriptExamples\spine_bridge.bat` |
| **Arguments** | `$FilePath$` |
| **Output paths to refresh** | `$ProjectFileDir$\main_character.spine` |
| **Working directory** | `$ProjectFileDir$` |

> [!IMPORTANT]
> The **Program** path must be the absolute path to `spine_bridge.bat` on your machine.
> `$FilePath$` passes the exact path of the Python file you just saved to the wrapper script.
> `$ProjectFileDir$` ensures relative paths in both your script and the CLI resolve from your project root.

---

## Advanced Options (Crucial)

| Option | Recommended Setting | Why |
|---|---|---|
| **Auto-save edited files to trigger the watcher** | ✅ Check for continuous mode, ❌ Uncheck for manual `Ctrl+S` only | Controls whether every auto-save triggers the full pipeline |
| **Trigger the watcher on external changes** | ❌ Unchecked | Prevents re-triggering when the Spine CLI writes its output |
| **Show console** | **On Error** | Keeps UI clean — console only appears if Python fails or Spine throws a compilation error |

---

## How It Works

```
You save rig_generator.py in PyCharm
           │
           ▼
PyCharm File Watcher detects the .py save
           │
           ▼
Executes:  spine_bridge.bat  $FilePath$
           │
           ├──[1/2] python rig_generator.py
           │         └─► writes generated_data.json
           │
           ├── checks %ERRORLEVEL% → aborts on failure
           │
           └──[2/2] Spine -i generated_data.json -o main_character.spine -r
                      └─► imports JSON into .spine project
                          └─► Spine Editor detects disk change → prompts reload
```

---

## macOS / Linux Users

Replace the **Program** field with the path to `spine_bridge.sh` and ensure it is executable:

```bash
chmod +x spine_bridge.sh
```
