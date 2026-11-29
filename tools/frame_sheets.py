"""Study a reference video frame by frame WITHOUT saving the video: ffmpeg reads the stream, writes small frames, then contact sheets.

Usage: python tools/frame_sheets.py <name> <stream_url> [fps=4] [width=300] [cols=6] [rows=8] [start=0] [dur=]
  -> references/style-sheets/<name>/sheet_NN.jpg  (each frame labelled with its second)
Frames go to a temp folder that is deleted after the sheets are built.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / 'references' / 'style-sheets'


def main():
    name, url = sys.argv[1], sys.argv[2]
    fps = float(sys.argv[3]) if len(sys.argv) > 3 else 4
    w = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    cols = int(sys.argv[5]) if len(sys.argv) > 5 else 6
    rows = int(sys.argv[6]) if len(sys.argv) > 6 else 8
    start = float(sys.argv[7]) if len(sys.argv) > 7 else 0
    dur = sys.argv[8] if len(sys.argv) > 8 else None
    if url.startswith('dir:'):            # frames already extracted (e.g. yt-dlp -o - | ffmpeg ...)
        tmp = Path(url[4:])
    else:
        tmp = Path(tempfile.mkdtemp(prefix='fs_'))
    cmd = ['ffmpeg', '-v', 'error'] + (['-referer', 'https://www.behance.net/'] if url.startswith('http') else [])
    if start:
        cmd += ['-ss', str(start)]
    cmd += ['-i', url]
    if dur:
        cmd += ['-t', dur]
    cmd += ['-vf', f'fps={fps},scale={w}:-2', '-q:v', '4', str(tmp / 'f_%05d.jpg')]
    if not url.startswith('dir:'):
        subprocess.run(cmd, check=True)
    frames = sorted(tmp.glob('f_*.jpg'))
    out = OUT / name
    out.mkdir(parents=True, exist_ok=True)
    font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 13)
    per = cols * rows
    for s in range(0, len(frames), per):
        chunk = [Image.open(f).convert('RGB') for f in frames[s:s + per]]
        h = chunk[0].height
        sheet = Image.new('RGB', (cols * (w + 2), ((len(chunk) - 1) // cols + 1) * (h + 2)), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for k, im in enumerate(chunk):
            x, y = (k % cols) * (w + 2), (k // cols) * (h + 2)
            sheet.paste(im, (x, y))
            t = start + (s + k) / fps
            d.rectangle([x, y, x + 46, y + 16], fill=(0, 0, 0))
            d.text((x + 3, y + 1), f'{t:5.2f}', fill=(255, 230, 0), font=font)
        sheet.save(out / f'sheet_{s // per + 1:02d}.jpg', quality=80)
    shutil.rmtree(tmp)
    print(name, len(frames), 'frames ->', out)


if __name__ == '__main__':
    main()
