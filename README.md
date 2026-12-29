# duncehat500

**The Akai MPC500 on your desktop: see and edit what's in your MPC, live, while it plays.**

duncehat500 is a desktop app (Python + Qt) that talks to a real MPC500 over a plain MIDI cable. It needs two things on
the MPC: [Open500](https://github.com/M45K/open500) by M45K, which adds new pages to the MPC500 from WAV files without
a hardware mod, and the add-ons from **[duncehatOS](https://github.com/Rufus7787/duncehat_os)**, my fork of it.

| Repo | What |
|---|---|
| **duncehat500** (this one) | the app on your computer |
| **[duncehatOS](https://github.com/Rufus7787/duncehat_os)** | the add-ons that run on the MPC itself |

The idea: sequences recorded the old-school way on the MPC, made visible and editable on a big screen. No exporting or
importing. **The MPC is the boss**: the app reads its memory and writes small, checked changes back into it.

> Work in progress by Rufus Frederiks. I test on my own MPC500, but it's a hobby project and the newest parts have had
> the least testing: keep backups of your card.

## What it does

- **MPC MODE:** the MPC500's front panel, drawn after photos of my own unit. The pads, buttons, cursor keys and DATA
  wheel are clickable and drive the real MPC. The LCD is mirrored in the app.
- **SEQ + TRACK:** the MPC's current sequence, live.
  - Every note in a grid with the MPC's playhead, per track, on the right pads for that track's program.
  - Edit notes: velocity, length, pad, time, pitch (piano roll per pad), Pencil, copy / paste, quantize.
  - Tracks: mute, solo, rename, choose the program, import a MIDI file.
  - Sequences: switch, queue the next one, make, copy, delete, rename, tempo, length.
- **SAMPLE + PROG:** the programs in the MPC's memory with their pads and samples, editable live. Or open a WAV, chop
  it, put the slices on pads and bounce it to the MPC as a program.
- **EFFECTS:** the MPC's effect sets, master compressor and EQ.
- **SONG:** build and play the MPC's songs.
- **SYNTH:** knobs and a keyboard for the Mono Synth add-on. Parked: it still has a stuck-note bug.
- **LOAD / SAVE:** the MPC's card as a list of folders, and the card as a drive in Windows without pulling the cable.
- **HISTORY:** what you did. `Ctrl+Z` / `Ctrl+Y` undo and redo most changes on the MPC too (not effects or trims).

### How changes stay safe

- **LIVE EDIT is off at every start.** Until you switch it on, the app doesn't edit the MPC's memory. The buttons, pads
  and LOAD / SAVE do work: they press the MPC's own keys.
- Edits to sequences, tracks and songs are checked: the app compares what's in memory with what it expects, writes only
  what changes, and reads it back. If something doesn't match, it stops and tells you.
- Adding, removing and reordering notes only happens while the MPC is stopped.
- While the MPC records, the app sends nothing in the background (the MPC would record it as SysEx).
- Changes go into the MPC's memory, **never into its flash**. Save to keep them on the card.

## What you need

- An Akai MPC500 with Open500 installed (OS 1.31 patched with the
  [Open500 installer](https://github.com/M45K/open500): no hardware mod, fully reversible).
- `HUB.WAV` from Open500, and **`MIDISCR.WAV` v22 from [duncehatOS](https://github.com/Rufus7787/duncehat_os)**. It is
  Open500's MIDI Screen plus the commands this app uses. With an older version the app still works, with less in it.
- A MIDI interface connected both ways (MPC MIDI OUT → PC, PC → MPC MIDI IN). I use a CME U2MIDI Pro.
- A computer with Python 3. I use Windows; other systems are untested, and the card-as-a-drive part is Windows only.

## Getting started

```
git clone https://github.com/Rufus7787/duncehat500.git
cd duncehat500/app
pip install PySide6 mido python-rtmidi numpy
python duncehat.py --demo     # try it first with the virtual MPC, no hardware needed
python duncehat.py            # the real MPC
```

On the MPC: load `HUB.WAV`, then the duncehatOS `MIDISCR.WAV`. In the app, pick your MIDI ports in the MIDI menu (top
right). The status bar shows `link up · MIDI Screen v22` when everything is connected.

Only one program can use the MIDI port at a time: close Open500's `screen.html` or other MIDI tools first.

| Option | What it does |
|---|---|
| `--demo` | virtual MPC, no hardware |
| `--live-writes` | start with LIVE EDIT switched on |
| `--wav FILE` | open a WAV in SAMPLE + PROG |
| `--daw` | also show the parked DAW mode |
| `--seq-debug`, `--led-debug` | print what the app sees on the MPC |

Keys: `Ctrl+1` … `Ctrl+7` switch tabs, `Ctrl+L` LOAD / SAVE, `Ctrl+,` options, `F11` full screen.

Your settings, bounces and card copies are in `Documents/duncehatOS`: the app had that name first.

### Building MIDISCR.WAV

The WAV isn't in git, so build it from the source in duncehatOS:

```
git clone https://github.com/Rufus7787/duncehat_os.git
cd duncehat_os
python sdk/addons/wav_midiscreen.py
```

This writes `sdk/MIDISCR.WAV` first. After that the script runs its emulator tests, which need a patched MPC500 OS. If
you only want the WAV, you can ignore what happens after it's written. Copy it to the MPC's card.

## Tests (no hardware needed)

```
cd app
python test_live_edit.py
```

Every `test_*.py` runs by itself, offscreen, against the virtual MPC.

## Folder layout

| Path | What |
|---|---|
| `app/` | the desktop app (see [app/README.md](app/README.md) for how it talks to the MPC) |
| `mcp/` | lets Claude start and test the app (see [mcp/README.md](mcp/README.md)) |
| `tools/` | probe scripts used to find things in the MPC's memory |
| `notes/` | early test log |

## Known limits

- Some edits made on the MPC itself (a step-edited velocity, for example) only show up after **Read again**.
- If you press REC on the MPC while the app is busy, its SysEx messages can end up in the recording.
- MAIN VOLUME, REC GAIN and the Q-link slider can't be controlled from the app.
- **DAW mode** (`--daw`) is parked: app-only patterns and project files.

## Credits

- **JJ and JJOS**, the king. His alternative OS for the MPC1000 and MPC2500 (grid editor and all) showed
  what an MPC can become, and is the big inspiration for this project.
- [Open500](https://github.com/M45K/open500) by M45K: the loader, the SDK, the emulator and MIDI Screen. None
  of this would exist without it.
- LA-2500's [Open500-LA](https://github.com/LA-2500/Open500-LA) and [MPC Maid](https://github.com/cyriux/mpcmaid)
  helped confirm memory addresses and program/pad offsets.
- Built together with Claude (Anthropic); commits made together carry a `Co-Authored-By` line.

Until 29 December 2026 this app lived in the `duncehat/` folder of duncehat_os. Its commits came along, with new ids.

## License

GPL v3, like Open500 (see [LICENSE](LICENSE)). This repository contains no Akai code: you need your own copy of the
official MPC500 OS.
