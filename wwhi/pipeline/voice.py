"""Kokoro am_adam voiceover + word-level timings (faster-whisper).
Usage: python voice.py <video.json>   (writes <out>/voice.wav and <out>/words.json)
"""
import json, sys, os, re
import numpy as np, soundfile as sf
from config import ROOT, MODELS, VOICE, LANG, SPEED

def tts(text, out_wav, speed=SPEED):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(MODELS, 'kokoro-v1.0.onnx'), os.path.join(MODELS, 'voices-v1.0.bin'))
    # one call per sentence-ish chunk, with short pauses, keeps pacing punchy
    parts = [p for p in re.split(r'(?<=[.?!…])\s+', text.strip()) if p]
    sr = 24000; audio = []
    for p in parts:
        a, sr = k.create(p, voice=VOICE, speed=speed, lang=LANG)
        audio += [a, np.zeros(int(sr * (0.32 if p.endswith(('…', '?')) else 0.18)), np.float32)]
    a = np.concatenate(audio)
    sf.write(out_wav, a, sr)
    return len(a) / sr

def words(wav, model='small.en'):
    from faster_whisper import WhisperModel
    m = WhisperModel(model, device='cpu', compute_type='int8')
    a, sr = sf.read(wav, dtype='float32')            # pass samples directly (no PyAV decoding)
    if a.ndim > 1: a = a.mean(1)
    if sr != 16000:
        n = int(len(a) * 16000 / sr); a = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
    segs, _ = m.transcribe(a, word_timestamps=True, beam_size=5)
    return [dict(w=w.word.strip(), a=round(w.start, 3), b=round(w.end, 3)) for s in segs for w in s.words]

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); out = os.path.join(ROOT, cfg['out_dir']); os.makedirs(out, exist_ok=True)
    wav = os.path.join(out, 'voice.wav')
    d = tts(cfg['spoken'], wav, cfg.get('speed', SPEED))
    W = words(wav)
    json.dump(dict(dur=d, words=W), open(os.path.join(out, 'words.json'), 'w'), indent=1)
    print(f'voice {d:.2f}s, {len(W)} words')
