<p align="center"><img src="docs/img/banner.svg" alt="duncehat500: see and edit your MPC500, live" width="100%"></p>

**The Akai MPC500 has 12 pads, a two-line screen and 48 tracks you can't see. duncehat500 puts all of it on your
monitor, live, while it plays.**

It's a desktop app (Python + Qt) that talks to a real MPC500 over a plain MIDI cable. It reads the MPC's own memory,
draws what's in there, and writes your edits straight back. No exporting, no importing, no second copy of your song that
gets out of sync. **The MPC is the boss.**

And there's an [MCP server](#claude-can-play-it-too) in it, so **Claude can use your MPC500 too**. Really.

![The sequence THE CRYPT in the grid: 16 bars at 200 BPM, 1675 notes on 42 tracks](docs/img/the-crypt.png)

<p align="center"><i>THE CRYPT: 16 bars at 200 BPM, 1675 notes on 42 tracks. Read live from my MPC500.<br>
On the MPC itself you'd get to see two lines of it.</i></p>

> [!NOTE]
> A hobby project by Rufus Frederiks, still in progress. It's tested on one MPC500: mine. The newest parts have had the
> least testing, so keep backups of your card.

**Jump to:** [What it does](#what-it-does) · [Claude can play it too](#claude-can-play-it-too) · [Is it safe?](#is-it-safe) · [What you need](#what-you-need) ·
[Getting started](#getting-started) · [How it works](#how-it-works) · [Credits](#credits)

## Why

The MPC500 is a great little box to make beats on, and a terrible one to find your way around in. Which program is on
track 14? Which pad is that snare? What did we do last night? Everything is in there, behind a 2 × 16 character screen.

I still want to record the old-school way, on the pads. I just want to *see* it afterwards, and fix that one late kick
without step edit.

## What it does

### SEQ + TRACK: the sequence, live

![A boom bap beat in the grid, with the sequences, tracks and pad settings around it](docs/img/seq-track.png)

Everything in the MPC's current sequence, with its playhead. Change something on the MPC and the app follows. Change
something in the app and you hear it on the MPC.

- **The grid:** every note on its own pad row. Each track's notes are matched to that track's program, so they land on
  the right pads. **Fold** leaves only the pads that are used.
- **Editing notes:** drag to move, drag the edge for the length, velocity lane, box select, copy and paste, quantize.
  The **Pencil** draws and erases, and a fill puts a 1/16 row down in one go.
- **Tracks:** all 48, with their program, mute and solo. Rename them, give them another program, move notes from one
  track to another, or import a MIDI file into one.
- **Sequences:** click one and the MPC switches to it. While it plays, it's queued as the next one. Make, copy, delete
  and rename them, and change tempo and length.
- **Swing and Timing Correct** are the MPC's own settings: the grid lines show them, and you can set them from the app.
- **Pads panel:** level, tune, attack, decay, filter, pan, mute group and effect send for all 48 pads and their 4 layers.

### A piano roll for every pad

![Piano roll of a bass sample](docs/img/piano-roll.png)

Double-click a pad's name and the grid turns into a piano roll for that one sample. Play it on the keys, drag notes to
the right pitch, write a bassline out of a single hit. The MPC can store about one octave up and down per note. With
the Octave Notes add-on from duncehatOS it goes to three.

### SAMPLE + PROG: chop a break, play it a minute later

![A drum break cut into 21 slices, spread over the pads](docs/img/sample-chop.png)

Drop a WAV in and it's cut on the hits, on the notes, in equal parts or on a beat grid. Cuts snap to the hits and to zero
crossings, so they don't click. Drag them if you disagree. Try the slices with your keyboard, then press **BOUNCE TO
MPC**: the samples and a finished program go to the card, and the MPC loads it.

![The programs in the MPC's memory, with the waveform of one pad](docs/img/programs.png)

The same tab lists every program in the MPC's memory and which tracks use it. Pick a pad to see its sample, and drag its
start and end: you hear it on the next hit.

### MPC MODE: the front panel

![The MPC500's front panel, drawn on screen](docs/img/mpc-mode.png)

The hardware, drawn after photos of my own unit. Click a pad, a button or the DATA wheel and the real MPC does it. The LCD
is mirrored, and your keyboard plays the pads.

### SONG and EFFECTS

![CRYPT SONG: eight sequences in a row, 1:26 long](docs/img/song.png)

**SONG** shows the MPC's 20 songs as a list of steps, with repeats, start times and the total length. Build one, reorder
it, press **Play song**.

![The EFFECTS tab: FX1, FX2 and the master section](docs/img/effects.png)

**EFFECTS** is the MPC's EFFECT mode on one page: all 20 effect sets, FX1, FX2, the master compressor and the EQ.

### And the rest

- **HISTORY** ([screenshot](docs/img/history.png)): a list of everything you did. `Ctrl+Z` works on the MPC itself: notes, mutes, tempo, names, songs. Click a
  row to jump back to that moment. (Effects and sample trims can't be undone yet.)
- **LOAD / SAVE:** the MPC's card as a list of folders. Load several programs at once, put a sample on a pad, or save
  everything to Autoload with one button.
- **Card → PC:** the card shows up as a drive in Windows, and goes back to the MPC without pulling the cable.
- **Options:** all settings of the app in one window, and the MPC's own settings too (MIDI / SYNC, metronome, pad
  sensitivity and so on).
- **SYNTH:** knobs and a keyboard for the Mono Synth add-on. Parked for now: a note can get stuck.

### Five more looks

![Four skins: Stage, Mixing Desk, LCD Lit and Night Glass](docs/img/skins.png)

These aren't just colours. **Stage** has buttons you can hit in a dark room full of friends, **Mixing Desk** gives every
track a fader, **LCD Lit** is one big LCD with the menus around it, and **Night Glass** is for late sessions.

![The Pad Jam skin: big pads, transport and 16 steps](docs/img/pad-jam.png)

And **Pad Jam** is all pads. You'll find them under Settings > Skin.

## Claude can play it too

This is the part I still can't quite believe. The app has an **MCP server** built in: a plug that lets an AI use a program.
Connect it to Claude, and Claude can see the app, click in it, and work on the real MPC500 on your desk.

```mermaid
flowchart LR
    you(["You: go nuts on this loop"]) --> claude["Claude"]
    claude <-->|MCP| app["duncehat500"]
    app <-->|MIDI cable| mpc["Your MPC500"]
    mpc -->|"what you hear"| you
```

A drum machine from the 2000s, with an AI on the other end of the MIDI cable. What we've done with it so far:

- **Made music.** THE CRYPT, at the top of this page, came out of a night like this. I said what I wanted, Claude wrote the
  parts as MIDI files and imported them into the MPC track by track, and I listened and told it what was wrong. Later I
  asked it to go nuts on an 8-bar loop, and got eight variations back, each in its own sequence.
- **Tested the app on real hardware.** Claude goes through a checklist on the MPC: click, read the MPC's screen, compare,
  undo. I sit next to it and say what I hear.
- **Hunted bugs.** It can also start a virtual MPC that misbehaves on purpose, with slow, lost and double messages, and
  see what breaks.
- **Took the screenshots on this page.**

Claude can't hear a thing, by the way. The ears are your job.

### What it gets

| | |
|---|---|
| **Eyes** | screenshots, the MPC's LCD, the sequence, the log, the HISTORY list |
| **Hands** | click, drag, type, press keys, answer dialogs, wait until something has happened |
| **A safe place to play** | the virtual MPC, which is where it starts unless you allow more |
| **A test bench** | runs the app's own tests and reads the results |

### Set it up

You need the Claude desktop app. In the `duncehat500` folder:

```
pip install mcp
python mcp/add_to_claude_config.py
```

The script makes a backup of Claude's config first, and only touches its own entry. Quit Claude completely, start it again,
and ask it to start duncehat500 in demo mode.

**You decide how far it can go.** Without an option, Claude only gets the virtual MPC:

| Run the script with | Claude can |
|---|---|
| nothing | use the virtual MPC |
| `--allow-real-mpc` | also read your real MPC and press its buttons |
| `--allow-live-writes` | also switch LIVE EDIT on there, and change what's in memory |

Pressing buttons includes the MPC's own LOAD, SAVE and delete pages, so save your work and have a backup before you hand
over the real one. All the tools are in [mcp/README.md](mcp/README.md). It's a normal MCP server, so other AI apps that
speak MCP should work too, but I've only used it with Claude.

## Is it safe?

The app writes into the memory of a running drum machine, so it's careful about it:

- **LIVE EDIT is off at every start.** Until you switch it on, the app doesn't edit the MPC's memory. Buttons, pads and
  LOAD / SAVE do work, because those press the MPC's own keys.
- **Edits to sequences, tracks and songs are checked.** The app compares what's in memory with what it expects, writes
  only what changes, and reads it back. If something doesn't match, it stops and tells you.
- **Adding and removing notes** only happens while the MPC is stopped.
- **While you record, the app keeps quiet.** The MPC would record its messages into your sequence.
- **It never writes to the MPC's flash.** Your changes are in memory until you save: switch the MPC off without saving
  and they're gone.

## What you need

- **An Akai MPC500 with [Open500](https://github.com/M45K/open500).** That's the official OS 1.31 with a loader for
  add-ons. No hardware mod, and fully reversible.
- **`HUB.WAV`** from Open500 and **`MIDISCR.WAV` v22** from [duncehatOS](https://github.com/Rufus7787/duncehatOS). That
  second one is the MPC's half of this app. Older versions work too, with fewer features.
- **A MIDI interface**, connected both ways. I use a CME U2MIDI Pro.
- **A computer with Python 3.** I use Windows. Other systems are untested, and the card as a drive is Windows only.

No MPC500 around? `--demo` starts the app with a virtual one.

## Getting started

```
git clone https://github.com/Rufus7787/duncehat500.git
cd duncehat500/app
pip install PySide6 mido python-rtmidi numpy

python duncehat.py --demo     # the virtual MPC, no hardware needed
python duncehat.py            # the real one
```

1. On the MPC, load `HUB.WAV` and then `MIDISCR.WAV`. Put both in your Autoload folder and they load by themselves.
2. In the app, choose your MIDI ports in the MIDI menu (top right).
3. The top bar says `link up · MIDI Screen v22`. Open SEQ + TRACK and your sequence is there.
4. Want to change something? Switch on **LIVE EDIT** in the top bar.

Only one program can use the MIDI port at a time, so close Open500's `screen.html` first.

<details>
<summary><b>Building MIDISCR.WAV</b></summary>

The WAV isn't in git, so build it from the source in duncehatOS:

```
git clone https://github.com/Rufus7787/duncehatOS.git
cd duncehatOS
python sdk/addons/wav_midiscreen.py
```

This writes `sdk/MIDISCR.WAV` first. After that the script runs its emulator tests, which need a patched MPC500 OS. If
you only want the WAV, you can ignore what happens after it's written.
</details>

<details>
<summary><b>Keys and start options</b></summary>

| Key | What it does |
|---|---|
| `Ctrl+1` … `Ctrl+7` | switch tabs |
| `Ctrl+Z` / `Ctrl+Y` | undo / redo |
| `Ctrl+L` | LOAD / SAVE |
| `Ctrl+,` | Options |
| `Z X C` `A S D` `Q W E` `1 2 3` | the 12 pads (in MPC MODE and SAMPLE + PROG) |
| `F11` | full screen |

The **?** button in the app explains every tab.

| Option | What it does |
|---|---|
| `--demo` | virtual MPC, no hardware |
| `--live-writes` | start with LIVE EDIT on |
| `--wav FILE` | open a WAV in SAMPLE + PROG |
| `--skin NAME` | try a skin without saving the choice |
| `--daw` | also show the parked DAW mode (app-only patterns) |
| `--seq-debug`, `--led-debug` | print what the app sees on the MPC |

Your settings, bounces and card copies are in `Documents/duncehatOS`: the app had that name first.
</details>

## How it works

The MPC500 has no protocol for any of this. MIDI Screen, an Open500 add-on, runs on the MPC and answers questions over
MIDI: read this piece of memory, press this button, add this note. The app asks, draws and edits.

What the app knows about that memory (where sequences, tracks, programs and songs live) was worked out by reading the
MPC500's OS and trying things on the hardware, on top of what the Open500 community had already found. Where it can, the
app lets the MPC do the work with the OS's own routines.

There's more in [app/README.md](app/README.md). The rest of the repo:

| Path | What |
|---|---|
| `app/` | the desktop app and its tests |
| `mcp/` | the MCP server: [Claude can play it too](#claude-can-play-it-too) |
| `tools/` | probe scripts used to find things in the MPC's memory |
| `notes/` | early test log |

Every `app/test_*.py` runs by itself against the virtual MPC, no hardware needed: `python test_live_edit.py`.

## Known limits

- Some edits made on the MPC itself, like a velocity in step edit, only show up after **Read again**.
- If you press REC on the MPC while the app is busy, its messages can end up in your recording.
- MAIN VOLUME, REC GAIN and the Q-link slider can't be controlled from the app.

## Credits

- **JJ and JJOS**, the king. His OS for the MPC1000 and MPC2500, grid editor and all, showed what an MPC can become. It's
  the big inspiration for this project.
- **[Open500](https://github.com/M45K/open500) by M45K:** the loader, the SDK, the emulator and MIDI Screen. None of this
  would exist without it.
- **LA-2500's [Open500-LA](https://github.com/LA-2500/Open500-LA)** and **[MPC Maid](https://github.com/cyriux/mpcmaid)**
  helped confirm where things are in memory.
- **[grandsgarconsmusic-tech](https://github.com/M45K/open500/issues/35)** made the Mono Synth.
- Built together with **Claude** (Anthropic). Commits we made together say so.

## License

GPL v3, like Open500 (see [LICENSE](LICENSE)). There's no Akai code in here: you need your own copy of the official
MPC500 OS. This project has nothing to do with Akai.
