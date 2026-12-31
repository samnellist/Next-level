"""Zack-style shots with Juggernaut XL Lightning (see wwhi/ZACK.md).
  /tmp/wwhi-ai/bin/python wwhi/pipeline/zimg.py <shots.json> <out_dir> [--only a,b] [--seeds 1,2] [--steps 6] [--cfg 1.3]
shots.json = {"key": "prompt", ...} or {"key": {"p": "prompt", "pose": "pushup_top", "cfg": 1.8}}
or {"key": {"p": "...", "init": "assets/.../x.png", "strength": 0.5}} (redraw over a picture: keeps pose, changes face/clothes; fast).
Pose control is slow on CPU (~25 min a picture): make one good pose picture, then vary it with "init".
Prompts accept Compel weights, e.g. "(eyes squeezed shut in pain)1.5". "pose" uses OpenPose ControlNet (poses.py).
Writes <key>__s<seed>.png; existing files are skipped."""
import os, sys, json, time, argparse, torch
from diffusers import StableDiffusionXLPipeline, StableDiffusionXLControlNetPipeline, StableDiffusionXLImg2ImgPipeline, ControlNetModel, DPMSolverMultistepScheduler
from PIL import Image
from compel import Compel, ReturnedEmbeddingsType
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poses
torch.set_num_threads(4)
STYLE = ('3d animated cgi render, unreal engine cinematic, smooth clean shading, natural human proportions, '
         'soft even lighting, clean simple set, natural colours')
MAN = 'a friendly man in his early 30s with short brown hair and a short brown beard, wearing a plain white t-shirt and blue jeans'
NEG = ('deformed, distorted, disfigured, bad anatomy, extra limbs, extra arms, extra legs, extra fingers, missing fingers, '
       'fused fingers, mutated hands, twisted body, bent backwards, floating, levitating, duplicate person, cloned face, '
       'two-tone shirt, dark panel on shirt, red patches, colour blotches, oversharpened, hdr, text, letters, words, watermark, logo, signature, glow, neon, sparkles, lens flare, blurry, lowres, cartoon, anime, '
       'painting, photo noise, frame, border, split screen')
ap = argparse.ArgumentParser(); ap.add_argument('shots'); ap.add_argument('out')
ap.add_argument('--only', default=''); ap.add_argument('--seeds', default='11,22'); ap.add_argument('--steps', type=int, default=6)
ap.add_argument('--cfg', type=float, default=1.3); ap.add_argument('--w', type=int, default=768); ap.add_argument('--h', type=int, default=1344)
A = ap.parse_args()
shots = json.load(open(A.shots)); os.makedirs(A.out, exist_ok=True)
only = [x for x in A.only.split(',') if x]; seeds = [int(x) for x in A.seeds.split(',') if x]
todo = {k: (v if isinstance(v, dict) else {'p': v}) for k, v in shots.items() if not only or k in only}
M = 'RunDiffusion/Juggernaut-XL-Lightning'   # original weights are fp32
# Full precision (fp32): this CPU runs bf16 ~5x slower. Two stages keep memory under ~11 GB:
# 1) text encoders -> all prompt embeddings, then unload; 2) unet + vae only.
import gc
from transformers import CLIPTextModel, CLIPTextModelWithProjection, CLIPTokenizer
tk1 = CLIPTokenizer.from_pretrained(M, subfolder='tokenizer'); tk2 = CLIPTokenizer.from_pretrained(M, subfolder='tokenizer_2')
te1 = CLIPTextModel.from_pretrained(M, subfolder='text_encoder', torch_dtype=torch.float32)
te2 = CLIPTextModelWithProjection.from_pretrained(M, subfolder='text_encoder_2', torch_dtype=torch.float32)
cp = Compel(tokenizer=[tk1, tk2], text_encoder=[te1, te2], returned_embeddings_type=ReturnedEmbeddingsType.PENULTIMATE_HIDDEN_STATES_NON_NORMALIZED,
            requires_pooled=[False, True], truncate_long_prompts=False)
EMB = {}
with torch.no_grad():
    n, pn = cp(NEG)
    for k, v in todo.items():
        c, pc = cp(v['p'].replace('{MAN}', MAN) + ', ' + STYLE)
        c, nn = cp.pad_conditioning_tensors_to_same_length([c, n]); EMB[k] = (c, pc, nn, pn)
del cp, te1, te2; gc.collect()
need_pose = any('pose' in v for v in todo.values())
if need_pose:   # slow on CPU (~25 min a picture) and needs a lot of memory: one good pose picture, then vary it with "init"
    cn = ControlNetModel.from_pretrained('xinsir/controlnet-openpose-sdxl-1.0', torch_dtype=torch.float32)
    pipe = StableDiffusionXLControlNetPipeline.from_pretrained(M, controlnet=cn, text_encoder=None, text_encoder_2=None, torch_dtype=torch.float32)
else:
    pipe = StableDiffusionXLPipeline.from_pretrained(M, text_encoder=None, text_encoder_2=None, torch_dtype=torch.float32)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config, algorithm_type='sde-dpmsolver++', use_karras_sigmas=True)
pipe.set_progress_bar_config(disable=True)
i2i = None if need_pose else StableDiffusionXLImg2ImgPipeline(**pipe.components)   # shares the same weights
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for k, v in todo.items():
    c, pc, n, pn = EMB[k]
    kw = dict(prompt_embeds=c, pooled_prompt_embeds=pc, negative_prompt_embeds=n, negative_pooled_prompt_embeds=pn,
              num_inference_steps=A.steps, guidance_scale=v.get('cfg', A.cfg), width=A.w, height=A.h)
    if 'pose' in v:
        kw.update(image=poses.draw(v['pose'], A.w, A.h), controlnet_conditioning_scale=v.get('pose_k', 0.9))
    run = pipe
    if 'init' in v:
        for x in ('width', 'height'): kw.pop(x)
        kw.update(image=Image.open(os.path.join(ROOT, v['init'])).convert('RGB').resize((A.w, A.h)), strength=v.get('strength', 0.5))
        kw['num_inference_steps'] = max(A.steps, int(round(A.steps / kw['strength'])))   # keep ~A.steps real denoising steps
        run = i2i
    for sd in seeds:
        f = os.path.join(A.out, f'{k}__s{sd}.png')
        if os.path.exists(f): continue
        t = time.time()
        im = run(**kw, generator=torch.Generator().manual_seed(sd)).images[0]
        im.save(f); print(k, sd, f'{time.time()-t:.0f}s', flush=True)
print('ZIMG_DONE')
