"""Zack-style shots with Juggernaut XL Lightning (see wwhi/ZACK.md).
  /tmp/wwhi-ai/bin/python wwhi/pipeline/zimg.py <shots.json> <out_dir> [--only a,b] [--seeds 1,2] [--steps 6]
shots.json = {"key": "prompt", ...}. Writes <key>__s<seed>.png; existing files are skipped."""
import os, sys, json, time, argparse, torch
from diffusers import StableDiffusionXLPipeline, DPMSolverMultistepScheduler
torch.set_num_threads(4)
STYLE = ('3d animated cgi render, unreal engine cinematic, smooth clean shading, natural human proportions, '
         'soft even lighting, clean simple set, natural colours')
MAN = 'a friendly man in his early 30s with short brown hair and a short brown beard, wearing a plain white t-shirt and blue jeans'
NEG = ('deformed, distorted, disfigured, bad anatomy, extra limbs, extra arms, extra legs, extra fingers, missing fingers, '
       'fused fingers, mutated hands, twisted body, bent backwards, floating, levitating, duplicate person, cloned face, '
       'red patches, colour blotches, oversharpened, hdr, text, letters, words, watermark, logo, signature, glow, neon, sparkles, lens flare, blurry, lowres, cartoon, anime, '
       'painting, photo noise, frame, border, split screen')
ap = argparse.ArgumentParser(); ap.add_argument('shots'); ap.add_argument('out')
ap.add_argument('--only', default=''); ap.add_argument('--seeds', default='11,22'); ap.add_argument('--steps', type=int, default=6)
ap.add_argument('--cfg', type=float, default=1.3); ap.add_argument('--w', type=int, default=768); ap.add_argument('--h', type=int, default=1344)
A = ap.parse_args()
shots = json.load(open(A.shots)); os.makedirs(A.out, exist_ok=True)
only = [x for x in A.only.split(',') if x]; seeds = [int(x) for x in A.seeds.split(',') if x]
pipe = StableDiffusionXLPipeline.from_pretrained('RunDiffusion/Juggernaut-XL-Lightning', torch_dtype=torch.bfloat16)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config, algorithm_type='sde-dpmsolver++', use_karras_sigmas=True)
pipe.set_progress_bar_config(disable=True)
for k, p in shots.items():
    if only and k not in only: continue
    prompt = p.replace('{MAN}', MAN) + ', ' + STYLE
    for sd in seeds:
        f = os.path.join(A.out, f'{k}__s{sd}.png')
        if os.path.exists(f): continue
        t = time.time()
        im = pipe(prompt, negative_prompt=NEG, num_inference_steps=A.steps, guidance_scale=A.cfg, width=A.w, height=A.h,
                  generator=torch.Generator().manual_seed(sd)).images[0]
        im.save(f); print(k, sd, f'{time.time()-t:.0f}s', flush=True)
print('ZIMG_DONE')
