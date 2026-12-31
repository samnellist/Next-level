"""Full-scene AI shots (no cut-outs): one complete picture per shot, 768x1344 portrait.
  /tmp/wwhi-ai/bin/python wwhi/pipeline/scene_images.py <set>[,<set>...] [seed] [suffix]
Shots are defined in SETS below; existing files are skipped (delete one to remake it)."""
import os, sys, time, torch
from diffusers import DiffusionPipeline, LCMScheduler
torch.set_num_threads(4)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = ('still from a 3d animated movie, cinematic lighting, dramatic composition, rich colours, highly detailed, '
         'sharp focus, vertical frame')
NEG = 'blurry, text, watermark, logo, deformed, extra limbs, disfigured, ugly, low quality, cropped, frame, border, split screen'
SETS = {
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
 'lion_tiger': {
  '01_hook': 'one huge orange bengal tiger with black stripes charging at the camera through dust, roaring with open jaws, jungle at sunset, epic action',
  '02_lion': 'portrait of a huge male lion with a thick golden mane roaring, african savanna at sunset, low angle hero shot',
  '03_tiger': 'portrait of a huge orange bengal tiger with black stripes snarling, dark misty jungle, low angle hero shot',
 },
 'header_dunk': {
  '01_hook': 'a packed floodlit stadium at night seen from the pitch, a football flying through the air towards the camera, dramatic light beams',
  '02_header': 'a male soccer player in a plain red soccer kit jumping high in the air heading a white soccer ball with his forehead, soccer stadium at night, waist up action shot',
  '03_dunk': 'a male basketball player in a plain blue basketball kit slam dunking a basketball into the hoop, one hand on the rim, indoor arena, low angle action shot',
 },
 'shark_croc': {
  '01_hook': 'side view of a great white shark swimming in deep blue ocean, whole body, light rays',
  '02_shark': 'a great white shark with open jaws bursting out of stormy ocean water, huge splash, epic action',
  '03_croc': 'a huge saltwater crocodile with open jaws and big teeth at the edge of a muddy river, front view, mangrove swamp',
 },
 'swim_sprint': {
  '01_hook': 'an olympic swimming pool with big water splashes in lanes, stadium lights, dramatic low angle',
  '02_swimmer': 'a male swimmer racing butterfly stroke towards the camera, front view, head and shoulders out of the water, blue swim cap and mirrored racing goggles, mouth open, huge water splash, olympic pool',
  '03_sprinter': 'portrait of a muscular male sprinter in a plain yellow and green running vest on a red athletics track, stadium at night, hero shot',
 },
 'foot_rugby': {
  '01_hook': 'a packed floodlit stadium at night with a green grass pitch, smoke and light beams, dramatic low angle',
  '02_footballer': 'portrait of an athletic male soccer player in a plain blue soccer kit, a full size black and white soccer ball in front of his chest, floodlit stadium at night, hero shot',
  '03_rugby': 'portrait of a huge muscular bearded male rugby player in a red and black hooped rugby shirt, muddy, arms folded, floodlit rugby stadium in the rain with tall white H shaped goal posts behind, hero shot',
 },
 'serve_pitch': {
  '01_hook': 'a glowing tennis ball flying at extreme speed towards the camera with motion trails, stadium at night, epic action',
  '02_tennis': 'a male tennis player in a white shirt hitting a powerful serve with a tennis racket, yellow tennis ball, tennis stadium at night, waist up action shot',
  '03_pitcher': 'a male baseball pitcher in a plain red cap and plain white jersey throwing a baseball towards the camera, baseball stadium at night, waist up action shot',
 },
 'tour_marathon': {
  '01_hook': 'a steep winding mountain road in the alps with crowds of cheering fans on both sides, dramatic sunlight',
  '02_cyclist': 'a male road cyclist in a plain yellow jersey and helmet riding a racing bike up a mountain road, front view, alps, hero shot',
  '03_runner': 'a slim male marathon runner in a plain orange running vest running on a city street lined with crowds, front view, waist up, hero shot',
 },
 'resolution': {
  '02_disc_portrait': 'portrait of an athletic man with short black hair, short beard and a plain grey hoodie, calm determined face, arms folded, city street at dawn in the rain, hero shot',
  '03_disc_run': 'an athletic man with short black hair, short beard and a plain grey hoodie running towards the camera on a wet city street at dawn, front view, waist up, rain, determined',
  '04_disc_gym': 'portrait of an athletic man with short black hair, short beard and a plain grey hoodie, sweating, focused face, dark gym with barbells behind, dramatic rim light',
  '05_disc_win': 'portrait of an athletic man with short black hair, short beard and a plain grey hoodie, proud smile, on a hilltop at golden sunrise, fireworks in the sky, hero shot',
  '06_tom_hype': 'portrait of a young man with messy curly ginger hair, an orange headband and a plain bright orange t-shirt, extremely excited, shouting with mouth wide open, bright colourful gym behind, waist up',
  '07_tom_sofa': 'a young man with messy curly ginger hair, an orange headband and a plain bright orange t-shirt slumped on a sofa, exhausted face in pain, messy living room, front view, waist up',
  '08_tom_sleep': 'a young man with messy curly ginger hair, an orange headband and a plain bright orange t-shirt asleep in bed with mouth open, head on the pillow, blanket, morning light, close up',
  '09_tom_shoes': 'a young man with messy curly ginger hair, an orange headband and a plain bright orange t-shirt grinning at a shiny new white running shoe in a shoe box, living room, waist up',
  '10_tom_shock': 'close up portrait of a young man with messy curly ginger hair, an orange headband and a plain bright orange t-shirt, shocked regretful face, christmas tree and fireworks through the window behind',
 },
}
HQ = '--hq' in sys.argv   # full-quality mode, ~7 min per image: use for people holding kit (rackets, bats, hoops)
if HQ: sys.argv.remove('--hq')
name = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
pipe = DiffusionPipeline.from_pretrained("segmind/SSD-1B", torch_dtype=torch.float32, use_safetensors=True)
if not HQ: pipe.load_lora_weights("latent-consistency/lcm-lora-ssd-1b"); pipe.fuse_lora()
if not HQ: pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
for name, k, p in [(n, k, p) for n in name.split(',') for k, p in SETS[n].items()]:
    out = os.path.join(ROOT, 'assets', 'hh', 'scenes', name); os.makedirs(out, exist_ok=True)
    f = os.path.join(out, k + '.png')
    if os.path.exists(f): continue
    if len(sys.argv) > 3: f = f.replace('.png', sys.argv[3] + '.png')   # optional suffix: make alternatives to pick from
    t = time.time()
    im = pipe(p + ', ' + STYLE, negative_prompt=NEG, num_inference_steps=22 if HQ else 4, guidance_scale=7.0 if HQ else 1.0, width=768, height=1344,
              generator=torch.Generator().manual_seed(seed)).images[0]
    im.save(f); print(name, k, round(time.time() - t), 's', flush=True)
print('ALL_DONE')
