"""Free voice (instead of ElevenLabs) for the 56-topic montage (Aly 2026-12-04: «مكتبة لتوليد الاصوات مجانية», «بديل لـ eleven labs»).
edge-tts (free, no account) says each topic's English name; female voice so it is not mixed up with the Claude character's voice.
Every clip <= MAXD s (atempo if longer). Writes <out>/topics.json {voice, items: [{row, text, local, dur}]}.
Usage: python topic_voice.py <out dir> [voice]"""
import asyncio, json, os, subprocess, sys
import edge_tts
out = sys.argv[1]; VOICE = sys.argv[2] if len(sys.argv) > 2 else 'en-US-AvaMultilingualNeural'; MAXD = 1.15
os.makedirs(out, exist_ok=True)
T = ['Graphic design history', 'What is motion graphics?', 'Design rules', 'Software and references', 'Resolution and frame rate',
     'The interface', 'Composition settings', 'Import and preview', 'Timeline and layers', 'Anchor point',
     'Keyframes', 'Motion path', 'Rendering', 'FFmpeg', 'First task',
     'Raster and vector', 'Photoshop for motion', 'Illustrator for motion', 'Mood board', 'Keyframe types',
     'The Graph Editor', 'Motion blur', 'Summary', 'Arabic text', 'Effects and presets',
     'Text on a path', 'Typewriter', 'Task review', 'Text animators', 'Parenting',
     'Shape layers', 'Morphing', 'Fill and stroke', 'Repeater', 'Breakdown',
     'Track mattes', 'Masks', 'Harry Potter breakdown', 'Audio waveform', 'Time remapping',
     'Character rigging', 'Principles of animation', 'Chroma key', 'Roto brush', 'Paint',
     'Three D layers', 'Three D plugins', 'Precompose', 'Lip sync', 'Blending modes',
     'Layer styles', 'Production steps', 'Plugins', 'Content-aware fill', 'Tracking', 'Stabilizer']
assert len(T) == 56
TRIM = 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'


def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)


async def main():
    res = []
    for i, t in enumerate(T):
        raw = os.path.join(out, '%02d_raw.mp3' % (i + 1)); fn = os.path.join(out, '%02d.wav' % (i + 1))
        await edge_tts.Communicate(t, VOICE, rate='+8%').save(raw)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', TRIM, '-ar', '48000', '-ac', '1', fn])  # silence off both ends
        d = dur(fn)
        if d > MAXD:  # speed up only what is still too long for its 1.45 s topic
            tmp = fn + '.t.wav'; os.replace(fn, tmp)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'atempo=%.3f' % (d / MAXD), fn]); os.remove(tmp); d = dur(fn)
        os.remove(raw); res.append({'row': i + 1, 'text': t, 'local': os.path.basename(fn), 'dur': round(d, 2)}); print(i + 1, t, round(d, 2), flush=True)
    json.dump({'voice': VOICE, 'items': res}, open(os.path.join(out, 'topics.json'), 'w', encoding='utf-8'), indent=1)

asyncio.run(main())
