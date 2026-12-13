"""Settings: built-in defaults overridden by the keys found in the settings file."""
import json
from pathlib import Path

DEFAULTS = {
    "input_dir": "data",
    "output_dir": "out",
    "delimiter": ";",
    "columns": ["time", "meter", "kwh"],
}


def load_config(path):
    """Return DEFAULTS updated with the keys from the file. A missing file means defaults only."""
    config = dict(DEFAULTS)
    file = Path(path)
    if file.is_file():
        config.update(json.loads(file.read_text(encoding="utf-8")))
    return config
