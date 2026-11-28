# 🎯 Focus Meter: a Fenn plugin

Measures how often you jump from one app to another: from "total focus" to "squirrel mode", with your focus streak.

*[Leer en español](README.es.md)*

Plugin for the [Fenn](https://fenn.click) notch (Windows). Plugin id: `vd-foco`.

## What it does

It doesn't measure **how long** you spend in each app, but **how** you work: how often you switch windows.

| Switches in 10 min | State |
|---|---|
| fewer than 10 | 🟢 **TOTAL FOCUS** |
| 10 – 24 | 🔵 **FOCUSED** |
| 25 – limit | 🟠 **SCATTERED** |
| from the limit (40) | 🔴 **SQUIRREL MODE** |

- **Tile**: a ring with the switches of the last 10 minutes and your current focus streak.
- **Page**: state, switches per minute over the last hour, which app you're in and since when,
  **best streak of the day** (when and in which app), today's switches and where you spend most time.
- **Nudge**: if you hit the limit, the notch opens with a gentle nudge (at most once every 15 min).

## Details

- **Focus streak**: time in a row with 6 switches or fewer every 5 minutes. It breaks if you get scattered or leave for more than 5 min.
- Nudge limit: 25, 40 or 60 switches. Nudges can be turned off.
- The taskbar, the Start menu and Fenn itself don't count.

## Language

The interface is in **English** and **Spanish**. It follows your Windows display language
(Spanish if Windows is in Spanish, English otherwise), and you can switch it any time with the
**English / Español** chips at the bottom of the plugin's page.

## Requirements

- Windows 10 or 11 with [Fenn](https://fenn.click) 0.6 or later.
- [Python 3.8+](https://www.python.org/downloads/windows/) available as `python` on the PATH.
- Nothing else: it only uses Python's standard library.

## Install

**From Fenn (recommended)**

1. In Fenn, open **Plugins** and choose to install from a GitHub link.
2. Paste this repository's address: `https://github.com/adrielmajo/fenn-medidor-dispersion`.
3. Accept the notice: plugins run with your permissions, like any program.

**By hand**

1. Download the ZIP of the latest version (**Releases**) or click **Code → Download ZIP**.
2. Copy the folder to `%APPDATA%\Fenn\plugins\vd-foco` (the folder must be named `vd-foco`).
3. Fenn picks it up within a few seconds. If not, restart Fenn.

To uninstall, delete `%APPDATA%\Fenn\plugins\vd-foco` and its data in `%APPDATA%\Fenn\plugin-data\vd-foco`.

## Files

| File | What for |
|---|---|
| `LICENSE` | GNU GPL v3.0 |
| `README.es.md` | This document in Spanish |
| `README.md` | This document |
| `THIRD-PARTY-NOTICES.txt` | MIT license of the `fenn.py` SDK |
| `fenn.py` | Fenn's Python plugin SDK (MIT) |
| `i18n.py` | English / Spanish interface texts |
| `main.py` | The plugin (logic and notch views) |
| `plugin.toml` | Manifest Fenn reads (name, icon, command, size) |
| `win.py` | Windows helpers with ctypes (windows, idle time, clipboard, Recycle Bin) |

## Privacy

It only stores app names and counters, on your PC. No network connections.

## License

Code under **GNU GPL v3.0** (see [LICENSE](LICENSE)). `fenn.py` is Fenn's plugin SDK,
distributed under the MIT license (see [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)).

Unofficial plugin: not affiliated with Fenn or its authors.
