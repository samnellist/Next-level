"""Head To Head fighter/background images: SSD-1B (Apache-2.0) + LCM-LoRA, 4 steps, ~30 s each on 4 CPUs.
Setup once: python3 -m venv /tmp/wwhi-ai && . /tmp/wwhi-ai/bin/activate && pip install torch diffusers transformers accelerate peft safetensors pillow "rembg[cpu]"
Add new fighters to F (prompt, w, h), run, then crop: see hh_crop() below. Existing files are skipped.
Keep humans generic (kit colours, no real faces)."""
import os, time, json, torch
from diffusers import DiffusionPipeline, LCMScheduler
torch.set_num_threads(4)
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'hh'); os.makedirs(OUT, exist_ok=True)
STYLE = 'epic 3d animated movie style, pixar quality, vibrant colours, dramatic rim lighting, plain flat grey background'
NEG = 'blurry, text, watermark, logo, deformed, extra limbs, cropped, frame, border'
F = {  # name: (prompt, w, h)
 'gorilla': ('a huge angry silverback gorilla roaring, beating its chest, full body, ' + STYLE, 768, 768),
 'men': ('a large crowd of determined muscular men running forward together, many people, full bodies, ' + STYLE, 896, 640),
 'swimmer': ('an olympic swimmer wearing blue swim shorts, a white swim cap and goggles on his forehead, bare chest, standing confidently, full body, ' + STYLE, 640, 896),
 'sprinter': ('a tall muscular sprinter in a yellow and green running vest, sprinting pose, full body, ' + STYLE, 640, 896),
 'tennis': ('a tennis player in white serving a tennis ball, racket high above head, full body, ' + STYLE, 640, 896),
 'pitcher': ('a baseball pitcher in a white and red uniform throwing a fastball, full body, ' + STYLE, 640, 896),
 'header': ('a footballer in a red kit leaping high to head a football, full body in mid air, ' + STYLE, 640, 896),
 'dunker': ('a tall basketball player in a purple and gold jersey slam dunking, full body in mid air, ' + STYLE, 640, 896),
 'footballer': ('a fit footballer in a red kit dribbling a football, full body, ' + STYLE, 640, 896),
 'rugby': ('a huge muscular rugby player in a green kit holding a rugby ball, charging, full body, ' + STYLE, 640, 896),
 'cyclist': ('a professional racing cyclist in a yellow jersey riding a road bike, side view, full body, ' + STYLE, 896, 640),
 'runner': ('a lean marathon runner in a blue vest with a race number, running, full body, ' + STYLE, 640, 896),
 'lion': ('a majestic male lion roaring, full body side view facing right, ' + STYLE, 896, 640),
 'tiger': ('a powerful bengal tiger snarling, full body side view facing left, ' + STYLE, 896, 640),
 'shark': ('a great white shark with jaws wide open, full body side view facing right, ' + STYLE, 896, 640),
 'croc': ('a huge saltwater crocodile lying low on the ground on four short legs, long flat body and tail, jaws wide open, side view, ' + STYLE, 1024, 576),
}
F.update({
 'man1': ('a determined muscular cartoon man in a red t-shirt and jeans charging forward, running towards the right, full body, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 640, 896),
 'man2': ('a determined stocky cartoon man in a blue vest and shorts running forward with fists up, full body, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 640, 896),
 'man3': ('a determined tall cartoon man in a green hoodie running forward shouting, full body, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 640, 896),
 'gorilla_atk': ('a huge angry silverback gorilla charging forward on all fours, mouth open roaring, full body side view facing right, epic 3d animated movie style, pixar quality, vibrant colours, plain flat grey background', 896, 640),
 'tiger_atk': ('a bengal tiger pouncing through the air to attack, claws out, snarling, full body side view facing left, epic 3d animated movie style, pixar quality, vibrant colours, plain flat grey background', 896, 640),
 'shark_atk': ('a great white shark lunging forward with jaws wide open, splash, side view facing right, epic 3d animated movie style, pixar quality, vibrant colours, plain flat grey background', 896, 640),
 'croc_atk': ('a saltwater crocodile lunging forward low with jaws wide open, splash, side view facing left, epic 3d animated movie style, pixar quality, vibrant colours, plain flat grey background', 896, 640),
 'footballer_atk': ('a footballer in a red kit striking a football with a powerful kick, full body, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 640, 896),
 'rugby_atk': ('a huge rugby player in a green kit diving into a tackle, full body side view facing left, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 896, 640),
 'sprinter_atk': ('a sprinter in a yellow and green vest exploding out of the starting blocks, full body side view facing left, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 640, 896),
 'tennis_atk': ('a tennis player in white smashing a serve, racket swinging down, full body, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 640, 896),
 'pitcher_atk': ('a baseball pitcher in white and red following through after throwing, leg kick, full body side view facing left, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 640, 896),
 'cyclist_atk': ('a racing cyclist in a yellow jersey sprinting out of the saddle on a road bike, side view facing right, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 896, 640),
})
F.update({
 'man_fly': ('a cartoon man in a red t-shirt flying through the air flailing, arms and legs spread, surprised face, full body, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 768, 768),
 'man_hurt': ('a cartoon man in a blue vest sitting on the ground dazed holding his head, cartoon bump, full body, stylised 3d animated movie character, modern animated film quality, appealing cartoon proportions, clean shading, vibrant colours, plain flat grey background', 768, 768),
 'gorilla_tired': ('an exhausted silverback gorilla hunched over panting, tongue out, sweating, full body, epic 3d animated movie style, pixar quality, vibrant colours, plain flat grey background', 768, 768),
})
BG = {
 'bg_arena': ('a huge empty grassy colosseum arena in daylight, sand and grass floor, crowd stands far in the distance, cinematic, 3d animated movie style, no people in the foreground', 768, 1344),
 'bg_stadium': ('an epic empty sports stadium at night, bright floodlights, smoke, blue and red lights, dramatic, cinematic, 3d render, no people', 768, 1344),
 'bg_jungle': ('an epic jungle clearing arena at sunset, dramatic god rays, mist, cinematic, 3d animated movie style, no animals', 768, 1344),
 'bg_ocean': ('a dramatic river mouth meeting the ocean at sunset, half underwater view, cinematic, 3d animated movie style, no animals', 768, 1344),
}
pipe = DiffusionPipeline.from_pretrained("segmind/SSD-1B", torch_dtype=torch.float32, use_safetensors=True)
pipe.load_lora_weights("latent-consistency/lcm-lora-ssd-1b"); pipe.fuse_lora()
pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
from rembg import remove, new_session
sess = new_session('u2net')
for name, (p, w, h) in list(F.items()) + list(BG.items()):
    if os.path.exists(f'{OUT}/{name}.png'): continue
    t = time.time(); g = torch.Generator().manual_seed(21 if name in ('croc','swimmer') else 7)
    img = pipe(p, negative_prompt=NEG, num_inference_steps=4, guidance_scale=1.0, width=w, height=h, generator=g).images[0]
    if not name.startswith('bg_'): img = remove(img, session=sess)
    img.save(f'{OUT}/{name}.png'); print(name, round(time.time() - t), 's', flush=True)
print('ALL_DONE')


def hh_crop():
    from PIL import Image; import glob
    for f in glob.glob(OUT + '/*.png'):
        if os.path.basename(f).startswith('bg_'): continue
        im = Image.open(f).convert('RGBA'); bb = im.split()[3].point(lambda v: 255 if v > 40 else 0).getbbox()
        if bb and bb != (0, 0) + im.size: im.crop(bb).save(f)


hh_crop()
