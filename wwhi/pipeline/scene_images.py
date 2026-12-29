"""Full-scene AI shots (no cut-outs): one complete picture per shot, 768x1344 portrait.
  /tmp/wwhi-ai/bin/python wwhi/pipeline/scene_images.py <set> [seed]
Shots are defined in SETS below; existing files are skipped (delete one to remake it)."""
import os, sys, time, torch
from diffusers import DiffusionPipeline, LCMScheduler
torch.set_num_threads(4)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE_FILM = ('still from a 3d animated movie, cinematic lighting, dramatic composition, rich colours, highly detailed, '
         'sharp focus, vertical frame')
STYLE = STYLE_FILM
NEG = ('blurry, text, watermark, logo, deformed, extra limbs, extra arms, extra legs, extra fingers, three arms, mutated hands, '
       'disfigured, ugly, low quality, cropped, frame, border, split screen, duplicate person')
SETS = {
 'flea': {'01_eye': 'a tiny distant figure of a man in a red hoodie leaping high in the sky above the London Eye ferris wheel and the river Thames, seen from far away, epic wide aerial shot, daytime', '02_flea': 'a small fluffy dog scratching behind its ear with its back leg on a sunny lawn, close up', '03_launch': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans launching straight up into the sky from a city street, cracked pavement and dust below, low angle', '04_height': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans tiny and high in the sky far above the London skyline, looking down, wide shot', '05_stadium': 'aerial view of a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans soaring high over a packed football stadium', '06_fall': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans falling head first from the sky, terrified face, clouds rushing past, speed', '07_impact': 'a huge dust explosion and crater on a grass field from something hitting the ground at high speed, debris flying', '08_flealand': 'extreme macro photo of a tiny flea landing safely on soft fabric, detailed', '09_dazed': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans sitting dazed in the middle of a dusty crater in a park, covered in dirt, unharmed', '10_normal': 'a happy man in his 30s with short brown hair and a short beard wearing a plain solid red hoodie and blue jeans, doing a small jump in a sunny park, full body'},
 'chilli': {'01_fire': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans breathing a huge blast of fire out of his mouth after eating a red chilli, eyes watering, dramatic kitchen', '02_pepperx': 'macro photo of a wrinkly bright red super-hot chilli pepper on black slate, wisps of steam, dramatic lighting', '03_jalapeno': 'a single green jalapeno pepper on a wooden chopping board, close up, soft light', '04_brain': 'x-ray view of a human head with the brain glowing red and orange like it is on fire, dark background', '05_sweat': 'extreme close up of the face of a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans, bright red and sweating, tears streaming, mouth wide open', '06_sick': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans bent over holding his stomach looking sick in a kitchen', '07_water': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans desperately gulping a glass of water, water splashing everywhere, kitchen', '08_milk': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans drinking a big glass of cold milk with relief, kitchen', '09_relief': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans smiling and relieved giving a thumbs up in a kitchen'},
 'breath': {'01_hold': 'close up of a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans holding his breath with puffed cheeks, face going red, determined, plain dark background', '02_strain': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans holding his breath with puffed cheeks, eyes squeezed shut, straining, side view', '03_lungs': 'x-ray view of human lungs glowing blue, medical 3d render, dark background', '04_co2': 'x-ray view of human lungs filling with dark purple gas, medical 3d render, dark background', '05_train': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans meditating calmly at the edge of a swimming pool at sunrise', '06_diver': 'a freediver gliding deep underwater in a clear blue ocean, sun rays from above', '07_record': 'a freediver floating motionless underwater holding his breath, calm, close up, blue water', '08_buddy': 'two freedivers at a swimming pool, one watching the other closely for safety', '09_exhale': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans letting out a huge breath and laughing with relief, plain background'},
 'sneeze': {'01_sneeze': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans mid-sneeze with his eyes wide open, a burst of droplets spraying from his nose, slow motion, dramatic', '02_eye': 'extreme close up of a human eye wide open, detailed iris, sharp', '03_laugh': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans laughing and shaking his head, plain background', '04_xray': 'x-ray side view of a human head showing air blasting out of the nose and the eye socket, medical 3d render', '05_blink': 'extreme close up of a human eye with the eyelid half closed, blinking', '06_open': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans sneezing with his eyes open, surprised expression', '07_germs': 'microscope view of glowing germs and droplets floating, dark background', '08_cloud': 'side view of a man sneezing with a huge visible spray cloud spreading across a room, slow motion', '09_tickle': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans looking at the camera with a tickle in his nose about to sneeze, scrunched face'},
 'newyear': {'01_fireworks': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans cheering with his arms up on new years eve with huge fireworks exploding over the London skyline at night', '02_quit': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans slumped on a sofa with junk food and an abandoned gym bag, gloomy January evening', '03_calendar': 'a wall calendar showing January with one date circled in red marker, close up', '04_run': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans jogging in a park at sunrise, determined, breath in the cold air', '05_easy': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans running easily and smiling on a sunny day, effortless', '06_brain': 'glowing human brain with neural pathways lighting up, medical 3d render, dark background', '07_books': 'a tall stack of twelve books on a cosy desk with a warm lamp', '08_road': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans walking along a very long road stretching to the horizon through a snowy landscape', '09_ask': 'a man in his 30s with short brown hair, a short beard, a red hoodie and blue jeans looking thoughtfully at the camera with fireworks behind him at night'},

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
import argparse
ap = argparse.ArgumentParser(); ap.add_argument('name'); ap.add_argument('seed', nargs='?', type=int, default=11)
ap.add_argument('--only', default=''); ap.add_argument('--seeds', default=''); ap.add_argument('--steps', type=int, default=4)
A = ap.parse_args(); name, seed = A.name, A.seed
STYLE = ('realistic 3d CGI animation render, like a modern animated explainer film, realistic skin and lighting, cinematic, dramatic, highly detailed, sharp focus, vertical frame' if name != 'gorilla' else STYLE)
out = os.path.join(ROOT, 'assets', 'hh', 'scenes', name); os.makedirs(out, exist_ok=True)
pipe = DiffusionPipeline.from_pretrained("segmind/SSD-1B", torch_dtype=torch.float32, use_safetensors=True)
pipe.load_lora_weights("latent-consistency/lcm-lora-ssd-1b"); pipe.fuse_lora()
pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
only = [x for x in A.only.split(',') if x]
seeds = [int(x) for x in A.seeds.split(',') if x]
if only:
    for k in only:
        for sd in seeds or [seed]:
            f = os.path.join(out, f'{k}__s{sd}.png')
            if os.path.exists(f): continue
            t = time.time()
            im = pipe(SETS[name][k] + ', ' + STYLE, negative_prompt=NEG, num_inference_steps=A.steps, guidance_scale=1.0, width=768, height=1344,
                      generator=torch.Generator().manual_seed(sd)).images[0]
            im.save(f); print(k, sd, round(time.time() - t), 's', flush=True)
    print('ALL_DONE'); sys.exit()
for k, p in SETS[name].items():
    f = os.path.join(out, k + '.png')
    if os.path.exists(f): continue
    t = time.time()
    im = pipe(p + ', ' + STYLE, negative_prompt=NEG, num_inference_steps=4, guidance_scale=1.0, width=768, height=1344,
              generator=torch.Generator().manual_seed(seed)).images[0]
    im.save(f); print(k, round(time.time() - t), 's', flush=True)
print('ALL_DONE')
