#!/usr/bin/env python3
"""Choose the my-kde colour theme in VS Code's user settings, and put the old choice back.

    vscode.py apply STATE EDITOR LABEL    EDITOR: code, code-insiders or codium; LABEL: the theme's name
    vscode.py restore STATE               every editor this changed, back as it was

The extension itself is installed by the editor's own command line (install.sh). This only sets
"workbench.colorTheme" in settings.json. The file may hold comments and trailing commas (VS Code
allows them); a file this cannot read as plain JSON is left alone and the theme is picked by hand
(Ctrl+K Ctrl+T). The value it replaces is saved once under STATE/vscode/ for restore.

Standard library only. Prints a short word for install.sh: "set", "kept" or "skipped".
"""

import json
import os
import sys

KEY = "workbench.colorTheme"
DIRS = {"code": "Code", "code-insiders": "Code - Insiders", "codium": "VSCodium"}


def settings_path(editor):
    conf = os.environ.get("XDG_CONFIG_HOME") or os.path.expanduser("~/.config")
    return os.path.join(conf, DIRS[editor], "User", "settings.json")


def load(path):
    """The settings as a dict; {} for a missing or empty file; None when it is not plain JSON."""
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not text.strip():
        return {}
    try:
        data = json.loads(text)
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def save(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".my-kde.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(data, indent=4, ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def apply(state, editor, label):
    path = settings_path(editor)
    data = load(path)
    if data is None:
        return "skipped"
    if data.get(KEY) == label:
        return "kept"
    backup = os.path.join(state, "vscode", editor + ".json")
    if not os.path.exists(backup):
        os.makedirs(os.path.dirname(backup), exist_ok=True)
        with open(backup, "w", encoding="utf-8", newline="\n") as f:
            json.dump({"had": KEY in data, "value": data.get(KEY)}, f)
    data[KEY] = label
    save(path, data)
    return "set"


def restore(state):
    folder = os.path.join(state, "vscode")
    if not os.path.isdir(folder):
        return
    for name in sorted(os.listdir(folder)):
        editor = name[:-5]
        if not name.endswith(".json") or editor not in DIRS:
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            old = json.load(f)
        path = settings_path(editor)
        data = load(path)
        if data is None:
            continue
        if old["had"]:
            data[KEY] = old["value"]
        else:
            data.pop(KEY, None)
        save(path, data)


def main(argv):
    if len(argv) == 4 and argv[0] == "apply" and argv[2] in DIRS:
        print(apply(argv[1], argv[2], argv[3]))
        return 0
    if len(argv) == 2 and argv[0] == "restore":
        restore(argv[1])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
