# Contributing

This is a personal theme, written end to end in this repository. Issues and pull requests are
welcome, especially fixes for something that looks or behaves wrong on a current Fedora KDE.

## Ground rules

- **No external dependencies.** Only what Plasma 6 ships, bash, coreutils and `python3` with the
  standard library. No store themes, Kvantum, third-party widgets or compiled plugins.
- **The palette is the only place a colour is written.** Sources under `src/` use `{{tokens}}`;
  `tools/build.py` fills them in. `tools/check.py` fails on a hand-written colour.
- **Install stays idempotent and reversible.** Every file `install.sh` writes goes into the manifest,
  every setting it changes is backed up first, and `--uninstall` puts it all back.
- Everything is written in English: code, comments, docs and commit messages.

## Before a pull request

```bash
bash -n install.sh
shellcheck --severity=warning install.sh   # if installed
python3 tools/check.py                     # build twice, parse every output, palette-only colours
```

CI runs the same. A change that affects how something looks needs a screenshot from Plasma: CI can
only prove that the files are well formed. `tools/preview/` has windows that show every control and
every cursor at once (see README, "Development").

## Commit messages

One line in the imperative ("Add the login screen step"), a blank line, then what and why if it
is not obvious.
