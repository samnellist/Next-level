# WWHI pipeline (Blender)

## Make a video
1. Voice + word timings: `py -3.12 pipeline\voice.py videos\06_bolt_vs_cheetah.json`
2. Check stills: `blender -b -P videos\06_bolt_vs_cheetah\build.py -- --stills 2.0,17.3,26.0,28.2`
3. Render (one MP4 per shot, resumable): `blender -b -P videos\06_bolt_vs_cheetah\build.py -- --shots all --resume`
4. Captions, overlays, music, SFX, final MP4: `py -3.12 pipeline\compose.py videos\06_bolt_vs_cheetah.json`
   Output goes to `%USERPROFILE%\Videos\WWHI\out\`.

Re-render one shot: `-- --shots S09` then re-run step 4.
Test speed: `-- --bench` (prints seconds per frame and minutes for a 35 s video).

## Files
- `pipeline/` shared code: `max_build.py` (Max rig + 8 poses -> `assets/max.blend`), `blib.py` (Blender helpers),
  `voice.py` (Kokoro am_adam + faster-whisper), `compose.py` (captions, hook, end card, audio mix).
- `videos/<nn>_<name>.json` script, hook, end question, overlays, sound cues.
- `videos/<nn>_<name>/build.py` the Blender scene and shot list.
- `assets/CREDITS.txt` model/texture credits (CC BY models need a credit line in the description).
