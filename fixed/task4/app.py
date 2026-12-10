import json
import tempfile
from pathlib import Path

# Use the OS temp directory so the path works on Windows, macOS, and Linux
DATAFILE = Path(tempfile.gettempdir()) / "fixed_task4.json"


def save(obj):
    # Ensure parent directory exists before writing
    DATAFILE.parent.mkdir(parents=True, exist_ok=True)

    # Serialize data to JSON instead of pickle (no arbitrary object/code execution)
    payload = json.dumps(obj)
    DATAFILE.write_text(payload, encoding="utf-8")


def load_and_use():
    # Return None if no saved file exists yet
    if not DATAFILE.exists():
        return None

    # Read UTF-8 text and parse strictly as JSON data (never calling obj.run())
    raw = DATAFILE.read_text(encoding="utf-8")
    return json.loads(raw)