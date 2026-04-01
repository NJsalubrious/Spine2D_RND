# Spine Live Update Bridge — ScriptExamples

A complete **PyCharm → Spine 2D** live update pipeline that simulates a live Python API for Spine by chaining a File Watcher, a Python JSON generator, and the Spine CLI.

---

## Architecture

Because Spine lacks a live Python API or open port, this bridge uses an **asynchronous, compiler-driven model**:

1. **You save** a Python script in PyCharm (e.g. `rig_generator.py`)
2. **PyCharm's File Watcher** detects the save and executes `spine_bridge.bat`
3. **Stage 1** — the wrapper runs your Python script → outputs `generated_data.json`
4. **Stage 2** — the wrapper invokes the Spine CLI → imports the JSON into `main_character.spine`
5. **Spine Editor** detects the disk change → prompts you to reload

---

## Files

| File | Purpose |
|---|---|
| [`rig_generator.py`](./rig_generator.py) | Example Python script — builds a biped skeleton and writes valid Spine JSON |
| [`spine_bridge.bat`](./spine_bridge.bat) | Windows wrapper — chains Python execution + Spine CLI import with error checking |
| [`spine_bridge.sh`](./spine_bridge.sh) | macOS/Linux wrapper — identical logic in bash |
| [`PYCHARM_FILE_WATCHER_SETUP.md`](./PYCHARM_FILE_WATCHER_SETUP.md) | Exact PyCharm File Watcher dialog configuration |

---

## Prerequisites

- **Python 3.x** on your system PATH
- **Spine Editor** with CLI access (`Spine` or `Spine.exe` on PATH, or use absolute path in the wrapper)
- **PyCharm** (Professional or Community) with the File Watchers plugin

---

## Quick Start

1. Open this folder as a PyCharm project (or add it to an existing project)
2. Follow [`PYCHARM_FILE_WATCHER_SETUP.md`](./PYCHARM_FILE_WATCHER_SETUP.md) to configure the File Watcher
3. Edit `rig_generator.py` and press **Ctrl+S**
4. Watch the console — the wrapper runs both stages automatically
5. Open `main_character.spine` in the Spine Editor (if it's already open, reload when prompted)

---

## Spine CLI Reference

```bash
# Standard import
Spine -i generated_data.json -o main_character.spine -r

# Version-locked import (recommended for production)
Spine -u 4.2.xx -i generated_data.json -o main_character.spine -r
```

| Flag | Meaning |
|---|---|
| `-i` | Input JSON file (Python-generated skeleton data) |
| `-o` | Output `.spine` project file to inject into |
| `-r` | Perform a skeleton import (not a standard export) |
| `-u` | Lock to a specific Spine editor version |

---

## Customization

- **Different Python script** — the wrapper accepts `%1` / `$1` as the script path, so the File Watcher can trigger any `.py` file
- **Different output path** — pass `--output custom_name.json` to `rig_generator.py` and update the CLI `-i` flag in the wrapper
- **Multiple Spine projects** — duplicate the wrapper with different `-o` targets, or parameterize with environment variables
