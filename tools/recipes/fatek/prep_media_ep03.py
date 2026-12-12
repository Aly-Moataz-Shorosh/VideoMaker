"""ep03 review 1 note 2 («فيديوهات وصور للمنتج»): the official product videos (research/videos, fetched with yt-dlp) -> public/projects/fatek/ep03/vid/
as H.264 30 fps + AAC 48 kHz (yt-dlp gives AV1/VP9 sometimes; one codec for Remotion). Skips files already converted."""
import os, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__)); VM = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SRC = os.path.join(VM, 'projects', 'النشرة الأسبوعية', '2026-12-12 ep03', 'research', 'videos')
DST = os.path.join(VM, 'motion-library', 'public', 'projects', 'fatek', 'ep03', 'vid')
os.makedirs(DST, exist_ok=True)
for f in sorted(os.listdir(SRC)):
    if not f.endswith('.mp4'): continue
    out = os.path.join(DST, f)
    if os.path.exists(out): print('have', f); continue
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(SRC, f), '-vf', 'scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-g', '30',
                        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', out], timeout=900)
    print('ok' if r.returncode == 0 else 'FAIL', f)
