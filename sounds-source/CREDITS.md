# Sound credits

## Recordings

| File here | Made from (in `original/`) | What it is | Licence |
|---|---|---|---|
| merlin_low.wav, merlin_mid.wav, merlin_high.wav | hahnweide_2011_spitfire_xvi.ogg | The Packard Merlin 266 of Spitfire Mk XVI G-MXVI in flight (three steady stretches, looped) | CC BY 3.0 |
| db605_low.wav, db605_mid.wav, db605_high.wav | hahnweide_2011_bf109_g4.ogg | The Daimler-Benz DB 605 of Messerschmitt Bf 109 G-4 D-FWME in flight (three steady stretches, looped) | CC BY 3.0 |
| cannon.wav | autocannon_25mm_burst.mp3 | One round of an autocannon (the last of a three-round burst) | CC0 |
| cannon109.wav | autocannon_25mm_burst.mp3 | The round before it in the same burst, cut short (the Messerschmitt's cannon) | CC0 |
| mg.wav | browning_50cal.mp3 | One round of a Browning .50 machine gun | CC0 |
| buffet.wav | stall-a.wav | Low airframe rumble, looped | GPL v2 or later |
| flaps.wav | flaps.wav | Flaps moving | GPL v2 or later |

### The engines

Both engine recordings are the sound tracks of two videos by **LEJ.approach/dvldi**, filmed at the Hahnweide Vintage Air Show 2011 (Kirchheim unter Teck, Germany) and published on Wikimedia Commons under the **Creative Commons Attribution 3.0 Unported** licence (https://creativecommons.org/licenses/by/3.0/). They were changed for the game as described under Processing.

- "Hahnweide Vintage Air Show 2011 - Supermarine Spitfire": https://commons.wikimedia.org/wiki/File:Hahnweide_Vintage_Air_Show_2011_-_Supermarine_Spitfire.ogv
- "Hahnweide Vintage Air Show 2011 - Messerschmitt Bf-109": https://commons.wikimedia.org/wiki/File:Hahnweide_Vintage_Air_Show_2011_-_Messerschmitt_Bf-109.ogv

### The guns

Both come from Freesound, uploaded by **qubodup** and dedicated to the public domain (**CC0 1.0**); they were taken from videos made by the United States armed forces. The files in `original/` are Freesound's MP3 previews.

- "Autocannon Three Shot Burst" (probably a 25 mm M242): https://freesound.org/people/qubodup/sounds/854186/
- "50 Caliber MG": https://freesound.org/people/qubodup/sounds/183656/

Neither is the gun of a Spitfire or a Messerschmitt: no freely licensed recording of a Hispano, a .303 Browning, an MK 108 or an MG 131 was found. They are real guns of the nearest kind.

### Buffet and flaps

From the **FlightGear Supermarine Spitfire** (author: Vivian Meazza), distributed in FlightGear's FGAddon repository under the **GNU GPL v2 or later**. FGAddon requires all content to be GPL-compatible; see https://www.flightgear.org/about/policy/. The GPL text is in `original/COPYING-GPL-2.0.txt`.

Source: https://sourceforge.net/p/flightgear/fgaddon/HEAD/tree/trunk/Aircraft/Spitfire/Sounds/

(`original/unused/` holds the FlightGear Merlin and gun recordings the game used up to version 1.7.)

## Processing

`tools/build_sounds.py` turns the originals into the files used by the game. For each engine loop it:

- takes a stretch of the display where the note stands still and nobody speaks;
- removes DC and rumble, and evens the loudness out over the stretch;
- measures the engine's cycle frequency to find the rpm that is heard there, which it writes to `sounds.txt`;
- cuts a loop of a whole number of engine cycles and crossfades the seam;
- levels the loudness.

The gun shots are cut from the last round of a burst, faded out and normalised. Rerunning the script rebuilds every file here from `original/` (it needs ffmpeg for the Ogg and MP3 sources).

## Synthesised in the game

These layers are synthesised in `src/app/audio.cpp`, not recorded: supercharger whine, exhaust crackle, propeller beat, wind and canopy whistle, cockpit reverb, Doppler, near-miss cracks and hit clangs.
