"""Full-scene AI shots (no cut-outs): one complete picture per shot, 768x1344 portrait.
  /tmp/wwhi-ai/bin/python wwhi/pipeline/scene_images.py <set> [seed]
Shots are defined in SETS below; existing files are skipped (delete one to remake it)."""
import os, sys, time, torch
from diffusers import DiffusionPipeline, LCMScheduler
torch.set_num_threads(4)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = ('still from a 3d animated movie, cinematic lighting, dramatic composition, rich colours, highly detailed, '
         'sharp focus, vertical frame')
NEG = 'blurry, text, watermark, logo, deformed, extra limbs, disfigured, ugly, low quality, cropped, frame, border, split screen'
SETS = {
 'lightning': {'01_storm': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans standing alone in an open grass field under a huge dark thunderstorm, lightning crackling in the clouds above him, wide shot', '02_strike': 'a giant bright lightning bolt striking a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans in an open field at night, blinding white light, sparks, his body glowing, dramatic', '03_xray': 'x-ray view of a human skeleton glowing bright blue with electricity surging through the bones, dark background, sparks', '04_bolt': 'extreme close up of a huge jagged lightning bolt crackling with energy, purple and white plasma, dark storm clouds', '05_sun': 'a blazing lightning bolt next to the burning surface of the sun in space, glowing plasma, dramatic comparison', '06_shoes': 'a pair of smoking burnt sneakers lying in wet grass after a lightning strike, smoke rising, night, close up', '07_skin': "close up of a man's back with red fern-like branching lightning patterns on the skin, lichtenberg figure, medical photo style", '08_heart': 'x-ray view of a human chest with a glowing red heart, electric sparks around it, medical 3d render, dark background', '09_hospital': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans sitting up in a hospital bed smiling with a thumbs up, doctor beside him, bright hospital room', '10_run': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans running towards a house to shelter from a thunderstorm, rain, lightning in the sky, motion', '11_clouds': 'towering dark thunderstorm clouds at dusk with lightning flashing inside them, ominous, wide shot', '12_ground': 'a lightning bolt hitting the ground in an open field, an explosion of sparks and dirt, night, dramatic'},
 'gorilla': {
  '01_hook': 'a giant angry silverback gorilla in the middle of a colosseum arena surrounded by a crowd of men charging at it, men flying through the air, dust clouds, epic action',
  '02_gorilla': 'a giant silverback gorilla roaring and beating its chest in a colosseum arena, low angle hero shot',
  '03_men': 'a huge crowd of one hundred determined men standing shoulder to shoulder in a colosseum arena, ready to fight, wide shot',
  '04_scale': 'a giant silverback gorilla standing on a huge metal weighing scale with a big dial, in a colosseum arena',
  '05_strength': 'a silverback gorilla lifting a huge boulder above its head, muscles straining, arena',
  '06_bite': 'extreme close up of a roaring silverback gorilla face showing huge sharp fangs, dramatic lighting',
  '07_crowd': 'aerial wide shot of a huge crowd of hundreds of men filling a colosseum arena floor',
  '08_many_gorillas': 'dozens of silverback gorillas standing in neat rows in a colosseum arena, wide shot',
  '09_charge': 'a crowd of men sprinting across an arena towards a giant gorilla, motion blur, dust, low angle, epic',
  '10_thrown': 'a giant silverback gorilla swinging its arm and sending several men flying through the air, epic action shot, dust',
  '11_pile': 'dozens of men piling on top of a giant gorilla, chaotic brawl, dust cloud, arena',
  '12_tired': 'an exhausted silverback gorilla down on one knee panting, surrounded by men closing in, arena, dust',
  '13_down': 'a giant gorilla pinned flat on the ground under a pile of men, arena, dust settling',
  '14_win': 'a crowd of men cheering with fists raised in a colosseum arena, celebration, golden light, confetti',
 },
}
name = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
STYLE = 'realistic 3d CGI animation render, like a modern animated explainer film, realistic skin and lighting, cinematic, dramatic, highly detailed, sharp focus, vertical frame' if name == 'lightning' else STYLE
out = os.path.join(ROOT, 'assets', 'hh', 'scenes', name); os.makedirs(out, exist_ok=True)
pipe = DiffusionPipeline.from_pretrained("segmind/SSD-1B", torch_dtype=torch.float32, use_safetensors=True)
pipe.load_lora_weights("latent-consistency/lcm-lora-ssd-1b"); pipe.fuse_lora()
pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
for k, p in SETS[name].items():
    f = os.path.join(out, k + '.png')
    if os.path.exists(f): continue
    t = time.time()
    im = pipe(p + ', ' + STYLE, negative_prompt=NEG, num_inference_steps=4, guidance_scale=1.0, width=768, height=1344,
              generator=torch.Generator().manual_seed(seed)).images[0]
    im.save(f); print(k, round(time.time() - t), 's', flush=True)
print('ALL_DONE')
