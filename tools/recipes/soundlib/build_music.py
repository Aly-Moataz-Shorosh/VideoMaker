"""
NOTE (2026-12-19): already built; _raw/music + _raw/stems were deleted afterwards (identical to music/).
Suno music picks -> brand/sound-library/music/<code>_<slug>/ (full wav, 30/60 s reel cuts, stems).

  python tools/recipes/soundlib/build_music.py

Reads brand/sound-library/_raw/music/<code>_*.wav and _raw/stems/<code>_<instrument>.mp3 (silent stems already removed).
Reel cuts = the first 30 / 60 s with a 2.5 s fade-out (clean ending for a reel). Writes music/music.json.
"""
import json, shutil, sys
from pathlib import Path
import numpy as np
import soundfile as sf

sys.stdout.reconfigure(encoding='utf-8')
LIB = Path(__file__).resolve().parents[3] / 'brand' / 'sound-library'

TRACKS = {
    'M01': ('cairo_rooftop_lofi', 'Cairo Rooftop Lo-fi', 'لو-فاي هادي (سطوح القاهرة)', 'شرح، تيوتوريال، كلام هادي'),
    'M02': ('nile_documentary', 'Nile Documentary', 'وثائقي أوركسترا (النيل)', 'تاريخ، جغرافيا، وثائقي'),
    'M03': ('curious_machines', 'Curious Machines', 'إلكتروني خفيف فضولي', 'شرح تقني، AI، برمجة'),
    'M04': ('drawn_memories', 'Drawn Memories', 'بيانو حنين (ذكريات مرسومة)', 'حكايات، ذكريات، ستايل 33'),
    'M05': ('hijaz_mystery', 'Hijaz Mystery', 'مقام حجاز غامض', 'تاريخ، دين، غموض، أسرار'),
    'M06': ('electro_chaabi', 'Electro Chaabi Fun', 'إلكترو شعبي مرح', 'ريلز مرحة، ترند، رياضة'),
    'M07': ('vhs_dreams', 'VHS Dreams', 'سينث ويف ريترو', 'تكنولوجيا قديمة، نوستالجيا'),
    'M08': ('weekly_pulse', 'Weekly Pulse', 'خلفية نشرة أخبار سريعة', 'فاتك إيه، أخبار، قوائم'),
    'M09': ('rise_of_legends', 'Rise of Legends', 'تريلر ملحمي', 'هوك قوي، افتتاحية، إعلان'),
    'M10': ('pizzicato_mischief', 'Pizzicato Mischief', 'كوميدي شقي (بيتزيكاتو)', 'مواقف مضحكة، مقالب'),
    'M11': ('deep_thoughts', 'Deep Thoughts', 'تأمل هادي (عود + بيانو)', 'فلسفة، تنمية ذاتية، علاقات'),
}


def cut(y, sr, sec, fade=2.5):
    n = min(len(y), int(sec * sr))
    x = y[:n].copy()
    f = int(fade * sr)
    x[-f:] *= np.linspace(1, 0, f)[:, None] ** 2
    x[:int(0.01 * sr)] *= np.linspace(0, 1, int(0.01 * sr))[:, None]
    return x


def main():
    raw, stems, out = LIB / '_raw' / 'music', LIB / '_raw' / 'stems', LIB / 'music'
    meta = {}
    for code, (slug, title, ar, use) in TRACKS.items():
        src = next(raw.glob(f'{code}_*.wav'))
        d = out / f'{code}_{slug}'
        (d / 'stems').mkdir(parents=True, exist_ok=True)
        full = d / f'{slug}_full.wav'
        shutil.copy2(src, full)
        y, sr = sf.read(str(src), always_2d=True)
        cuts = []
        for sec in (30, 60):
            if len(y) / sr > sec + 5:
                f = d / f'{slug}_reel{sec}.wav'
                sf.write(str(f), cut(y, sr, sec), sr, subtype='PCM_16')
                cuts.append(f.name)
        st = []
        for s in sorted(stems.glob(f'{code}_*.mp3')):
            inst = s.stem.split('_', 1)[1]
            dst = d / 'stems' / f'{slug}_{inst}.mp3'
            shutil.copy2(s, dst)
            st.append(dst.name)
        meta[code] = {'slug': slug, 'title': title, 'ar': ar, 'use': use, 'dur': round(len(y) / sr, 2),
                      'full': full.name, 'cuts': cuts, 'stems': st, 'folder': d.name}
        print(code, slug, f'{len(y) / sr:.0f}s', 'cuts', len(cuts), 'stems', len(st))
    json.dump(meta, open(out / 'music.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
