---
name: ai-art
description: Make good-looking, consistent AI images (characters, animals, athletes, backgrounds) for Sam's Shorts on the cloud machine with the free SSD-1B model, cut them out and check them. Use whenever a video needs new pictures or a character looks bad.
---

# AI art: characters that don't look cheap

## Setup (once per chat, ~3 min)
```bash
python3 -m venv /tmp/wwhi-ai && /tmp/wwhi-ai/bin/pip install torch diffusers transformers accelerate peft safetensors pillow "rembg[cpu]"
```
Model: `segmind/SSD-1B` (Apache-2.0, fine for monetised channels) + `latent-consistency/lcm-lora-ssd-1b`, 4 steps,
guidance 1.0. ~30 s per 768px image on 4 CPUs. Generator: `wwhi/pipeline/hh_images.py` (dicts `F` for cut-outs,
`BG` for backgrounds; existing files are skipped; backgrounds are removed with rembg u2net, then everything is cropped).

## Prompt recipe
`<subject + action/pose + facing direction>, full body, <style>, plain flat grey background`
- Humans (CART): `stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions,
  clean shading, vibrant colours, plain flat grey background` → appealing, not uncanny, not cheap.
- Animals (PIX): `epic 3d animated movie style, pixar quality, vibrant colours, dramatic rim lighting, plain flat grey background`.
- Backgrounds: 768x1344, `cinematic, 3d animated movie style, no people` (`bg_arena`, `bg_stadium`, `bg_jungle`, `bg_ocean`).
- Negative: `blurry, text, watermark, logo, deformed, extra limbs, cropped, frame, border`.
- Sizes: standing people 640x896; animals side-on 896x640; long animals 1024x576.
- **Real people:** never a lookalike face. Generic athlete in kit colours, the name goes on screen.

## Every fighter needs poses
`name` (idle/standing) + `name_atk` (attack: charging, pouncing, tackling, kicking) and, for fight sequences,
extra beats like `man_fly`, `man_hurt`, `gorilla_tired`. Crowds = 3 varied single characters (`man1-3`) duplicated in code
(`CROWD` in `cartoon/vs2.py`), never one generated crowd image (it comes out as a blurry strip).

## Always check (this is where quality is won)
Make a contact sheet and look at every image before using it. Regenerate (change the seed or prompt) anything with:
extra or missing limbs, wrong animal anatomy (crocodiles standing up, lions with wings), odd clothing, the wrong facing,
cut-off bodies. Known failures: "leaping lion", "swimmer in action", "gorilla lying down", "runner in action": use idle + code motion instead
(rotate a cut-out with `draw_img(rot=…)` for falls). Delete bad files AND remove their prompt, or the generator remakes them.
Left fighter faces right, right faces left (`flip=` in scenes).
