# Sound credits

## Recordings

The engine, gun, buffet and flaps recordings come from the **FlightGear Supermarine Spitfire** (author: Vivian Meazza). They are distributed in FlightGear's FGAddon repository under the **GNU GPL v2 or later**. FGAddon requires all content to be GPL-compatible; see https://www.flightgear.org/about/policy/. The GPL text is in `original/COPYING-GPL-2.0.txt`.

Source: https://sourceforge.net/p/flightgear/fgaddon/HEAD/tree/trunk/Aircraft/Spitfire/Sounds/

| File here | Made from (in `original/`) | What it is |
|---|---|---|
| merlin_low.wav | merlin_rpm1.wav | Merlin at ~1075 rpm, looped |
| merlin_mid.wav | spita.wav | Merlin at ~1507 rpm, looped |
| merlin_high.wav | merlin_rpm4.wav | Merlin at ~2210 rpm, looped |
| buffet.wav | stall-a.wav | Low airframe rumble, looped |
| gunshot.wav | gunshot.wav | A single shot (20 mm; pitched up in the game for the .303s) |
| flaps.wav | flaps.wav | Flaps moving |

## Processing

`tools/build_sounds.py` turns the originals into the files used by the game. It:

- removes DC and resamples to 44.1 kHz;
- measures each recording's firing frequency to find its native rpm, which it writes to `sounds.txt`;
- cuts loops of a whole number of engine cycles and crossfades the seam;
- levels the loudness.

Rerunning the script rebuilds every file here from `original/`.

## Synthesised in the game

These layers are synthesised in `src/app/audio.cpp`, not recorded: supercharger whine, exhaust crackle, propeller beat, wind and canopy whistle, cockpit reverb, Doppler, near-miss cracks and hit clangs.
