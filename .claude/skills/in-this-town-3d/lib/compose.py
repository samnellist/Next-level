# Final edit in Blender's sequencer: rendered picture + narration + one-word captions.
#   blender -b --factory-startup -P scripts/compose.py -- <video.mp4> <voice.wav> <words.json> <out.mp4> [seconds]
import bpy, sys, json, os, re
a = sys.argv[sys.argv.index('--') + 1:]
VIDEO, VOICE, WORDS, OUT = a[:4]; LIMIT = float(a[4]) if len(a) > 4 else None
FPS = 60
FONT = '/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf'

sc = bpy.context.scene
sc.render.fps = FPS; sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = 100
# the picture is already tone-mapped (AgX in the 3D render): pass it through untouched, or it comes out washed out
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = 0; sc.view_settings.gamma = 1
se = sc.sequence_editor_create()
strips = se.strips if hasattr(se, 'strips') else se.sequences
mv = strips.new_movie('pic', VIDEO, channel=1, frame_start=1)
snd = strips.new_sound('voice', VOICE, channel=2, frame_start=1)
end = int(mv.frame_final_duration)
if LIMIT: end = min(end, int(LIMIT * FPS))
sc.frame_start, sc.frame_end = 1, end

words = json.load(open(WORDS))  # [[start, end, text], ...]
MIN_F = 7  # a caption shorter than this is merged with the next word


def caption_cues(words):
    """[(f0, f1, text)] that never overlap: each caption ends where the next one starts."""
    ws = [[w[0], w[1], re.sub(r'[",.;:!]', '', w[2]).strip()] for w in words]
    ws = [w for w in ws if w[2]]
    # spread words whisper stacked on one start time, then force starts to only go forward
    i = 0
    while i < len(ws):
        j = i
        while j + 1 < len(ws) and abs(ws[j + 1][0] - ws[i][0]) < 0.02: j += 1
        if j > i:
            nxt = ws[j + 1][0] if j + 1 < len(ws) else ws[j][1]
            span = max(0.12 * (j - i + 1), nxt - ws[i][0]) if nxt > ws[i][0] else 0.12 * (j - i + 1)
            for k in range(i, j + 1): ws[k][0] = ws[i][0] + span * (k - i) / (j - i + 1)
        i = j + 1
    for k in range(1, len(ws)):  # a word never starts sooner than 0.08 s after the previous one
        ws[k][0] = max(ws[k][0], ws[k - 1][0] + 0.08); ws[k][1] = max(ws[k][1], ws[k][0] + 0.05)
    cues = []
    for w in ws:
        f0 = int(w[0] * FPS) + 1
        cues.append([f0, int(w[1] * FPS) + 1, w[2]])
    # merge captions too short to read into the following word ("a smile", "Is that")
    out = []
    for k, c in enumerate(cues):
        nxt = cues[k + 1][0] if k + 1 < len(cues) else c[1] + int(0.6 * FPS)
        if out and out[-1][3] and len(out[-1][2]) + len(c[2]) <= 14:
            out[-1][2] += ' ' + c[2]; out[-1][1] = c[1]; out[-1][3] = False; continue
        out.append([c[0], c[1], c[2], nxt - c[0] < MIN_F])
    res = []
    for k, c in enumerate(out):
        f1 = out[k + 1][0] if k + 1 < len(out) else c[1] + int(0.6 * FPS)
        if k + 1 < len(out) and f1 - c[1] > int(0.9 * FPS): f1 = max(c[1] + int(0.25 * FPS), c[0] + MIN_F)  # do not hold across a long pause
        if k + 1 < len(out): f1 = min(f1, out[k + 1][0])
        res.append((c[0], max(f1, c[0] + 1), c[2]))
    return res


font = bpy.data.fonts.load(FONT)
for n, (f0, f1, txt) in enumerate(caption_cues(words)):
    if f0 > end: break
    try: t = strips.new_effect('w%03d' % n, 'TEXT', channel=3 + n % 2, frame_start=f0, length=f1 - f0)
    except TypeError: t = strips.new_effect('w%03d' % n, 'TEXT', channel=3 + n % 2, frame_start=f0, frame_end=f1)
    t.text = txt; t.font = font; t.font_size = 100
    t.color = (1, 1, 1, 1)
    for k, v in (('use_outline', True), ('outline_color', (0, 0, 0, 1)), ('outline_width', 0.16), ('use_shadow', True), ('shadow_color', (0, 0, 0, 0.55)),
                 ('shadow_offset', 0.03), ('shadow_blur', 0.25)):
        try: setattr(t, k, v)
        except Exception as e: print('skip', k, e)
    try: t.location = (0.5, 0.3)
    except Exception: pass
    for k, v in (('anchor_x', 'CENTER'), ('anchor_y', 'CENTER'), ('alignment_x', 'CENTER')):
        try: setattr(t, k, v)
        except Exception: pass
r = sc.render
try: r.image_settings.media_type = 'VIDEO'
except Exception as e: print('media_type', e)
r.image_settings.file_format = 'FFMPEG'
r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.ffmpeg_preset = 'GOOD'
r.ffmpeg.audio_codec = 'AAC'; r.ffmpeg.audio_bitrate = 192; r.ffmpeg.audio_channels = 'STEREO'; r.ffmpeg.audio_mixrate = 48000
r.filepath = OUT; r.use_sequencer = True
bpy.ops.render.render(animation=True)
print('DONE', OUT)
