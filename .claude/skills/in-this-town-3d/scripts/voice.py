#!/usr/bin/env python3
"""story.txt -> voice/narration.mp3, voice/narration_raw.wav, then voice/narration.wav in the hits' fast high voice
(scripts/voice_fx.py: about 260 words a minute, pitch a little up; VOICE_STYLE=calm keeps the plain narrator).
   python3 scripts/voice.py <story_dir>
The key is read from ~/.config/elevenlabs/key (or $ELEVENLABS_API_KEY) and sent only to api.elevenlabs.io.
Costs about one ElevenLabs character per letter of the story (a 55 s Short of ~230 words is about 1,200)."""
import json, os, subprocess, sys, urllib.request

story = os.path.abspath(sys.argv[1])
text = ' '.join(open(os.path.join(story, 'story.txt')).read().split())
voice = os.environ.get('VOICE_ID', '24EI9FmmGvJruwUi7TJM')  # "Lowy": young, calm narrator
kp = os.path.expanduser('~/.config/elevenlabs/key')
key = os.environ.get('ELEVENLABS_API_KEY') or (open(kp).read().strip() if os.path.exists(kp) else None)
if not key: sys.exit('No ElevenLabs key: put it in ~/.config/elevenlabs/key, or record the story yourself as voice/narration.wav')
H = {'xi-api-key': key, 'Content-Type': 'application/json'}


def left():
    try:
        q = urllib.request.Request('https://api.elevenlabs.io/v1/user/subscription', headers=H)
        s = json.load(urllib.request.urlopen(q, timeout=30)); return s['character_limit'] - s['character_count']
    except Exception:
        return None


before = left()
if before is not None and before < len(text): sys.exit(f'Not enough ElevenLabs characters: {before} left, the story needs {len(text)}')
body = {'text': text, 'model_id': os.environ.get('VOICE_MODEL', 'eleven_multilingual_v2'),
        'voice_settings': {'stability': 0.45, 'similarity_boost': 0.8, 'style': 0.2, 'speed': float(os.environ.get('VOICE_SPEED', '1.15')),
                           'use_speaker_boost': True}}
req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128',
                             data=json.dumps(body).encode(), headers={**H, 'Accept': 'audio/mpeg'})
vd = os.path.join(story, 'voice'); os.makedirs(vd, exist_ok=True)
mp3 = os.path.join(vd, 'narration.mp3'); wav = os.path.join(vd, 'narration_raw.wav')
open(mp3, 'wb').write(urllib.request.urlopen(req, timeout=180).read())
trim = 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,adelay=60'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', mp3, '-af', trim, '-ar', '48000', '-ac', '1', wav], check=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav],
                           capture_output=True, text=True).stdout)
after = left()
print(f'VOICE {wav}  {dur:.2f} s  {len(text)} characters' + (f', {after} ElevenLabs characters left' if after is not None else ''))
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voice_fx.py'), story], check=True)
