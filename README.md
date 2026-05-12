# tonefix

A simple 3-band headphone equalizer for GNOME.

## What it does

Reduces "pointy" treble and boosts bass for headphones — and that's it.

## Design decisions

- GNOME GTK4/libadwaita standalone app
- Python, system dependencies only (no pip, no venv)
- Three modules: `app.py`, `ui.py`, `audio.py`
- PipeWire filter API via `ctypes` on `libpipewire`
- PipeWire event loop embedded in GLib main loop (single thread)
- Three biquad bands: low-shelf (100 Hz, Q 0.7), peak (1 kHz, Q 1.4), high-shelf (8 kHz, Q 0.7)
- ±12 dB gain per band
- Live slider tracking (changes apply as you drag)
- Headphone auto-detection via PipeWire node monitoring
- Auto-activate on plug, auto-bypass on unplug
- Bypass toggle — all gains go to 0 dB, sliders grey out
- Single-instance via D-Bus unique ID
- App close tears down filter node, audio reverts
- No persistence — starts neutral every session
- No files created outside the project directory

## Requirements

- Linux with PipeWire
- Python 3
- PyGObject (`gi`)
- libpipewire

## Run

```
python app.py
```
