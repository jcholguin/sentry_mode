# sentry_mode

A small Windows utility that keeps your machine looking "active" by clicking the
mouse at a fixed interval for a set number of minutes, then beeps to let you know
the time is up.

Useful for keeping a status indicator green or stopping a screensaver / idle lock
from kicking in while you're away from the keyboard.

## Requirements

- **Windows.** The script uses `winsound` for the finish alert, which ships with
  CPython but only exists on Windows. It will fail on import on macOS or Linux.
- **Python 3.x** with `pip`.

## Setup

```powershell
git clone <repo-url>
cd sentry_mode

python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell refuses to run `Activate.ps1` ("running scripts is disabled on this
system"), either relax the policy for the current shell only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

...or skip activation entirely and call the venv's interpreter directly:

```powershell
.\.venv\Scripts\python.exe main.py 15
```

The venv is optional — `pip install -r requirements.txt` against your global
Python works too — but it keeps these two packages out of your other projects.

## Usage

```powershell
python main.py [minutes]
```

The argument is how long to run, in minutes. It defaults to `1` if omitted.

```powershell
python main.py        # 1 minute
python main.py 15     # 15 minutes
python main.py 240    # 4 hours
```

What happens:

1. You get a **5 second countdown** to move the mouse where you want it. The
   script clicks wherever the cursor happens to be, so park it somewhere
   harmless — empty desktop space, not a "Delete" button.
2. It clicks once every **25 seconds** until the time is up.
3. When finished it beeps **five times** (440 Hz, 1 second each).

Press **`Esc`** at any point to cancel. The script prints `Time cancelled` and
exits without the beeps.

> **Note:** the `Esc` cancel relies on a global keyboard hook. On some Windows
> setups that hook only receives keypresses when the process is elevated, so if
> `Esc` seems to do nothing, run your terminal as Administrator.

## Configuration

The timing constants live at the top of `main.py`:

| Variable         | Default | Meaning                                  |
| ---------------- | ------- | ---------------------------------------- |
| `time_intervals` | `25`    | Seconds between clicks                   |
| `seconds_set`    | `5`     | Countdown before the first click         |
| `time_to_wait`   | `1`     | Default runtime in minutes, if no argument |
| `freq`           | `440`   | Finish-beep pitch, in Hz                 |
| `duration`       | `1000`  | Finish-beep length, in milliseconds       |

## Dependencies

- [`pyautogui`](https://pypi.org/project/PyAutoGUI/) — issues the mouse clicks
- [`keyboard`](https://pypi.org/project/keyboard/) — watches for the `Esc` cancel

Everything else the script imports (`sys`, `time`, `winsound`, `threading`) is
part of the standard library.
