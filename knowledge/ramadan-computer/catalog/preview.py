"""Preview of the finished computer, drawn TO SCALE, running the first program (28 + 14 = 42).
python preview.py          -> ../03_شكل_الكومبيوتر.png (last frame)
python preview.py --video  -> ../03_شكل_الكومبيوتر.mp4 (frames rendered with Edge, joined with ffmpeg)
Layout follows the module map of Ben Eater's build (theshamblog.com 'How the 8-bit computer works'):
left = clock, RAM, control; right = counter, A, ALU, B, display; bus in the middle.
Board size BB830 = 165.1 x 54.6 mm (DigiKey listing). The board count per column is approximate."""
import os
import random
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
W, H = 1920, 1080
MM = 1.9                      # pixels per millimetre
BW, BH = 165.1 * MM, 54.6 * MM
GAP = 20 * MM                 # bus space between the two columns
X0, Y0 = 92, 150
INK = "#1d2330"
FPS = 20

# ---------------- what the program does, step by step ----------------
CTRL = ["HLT", "MI", "RI", "RO", "IO", "II", "AI", "AO", "EO", "SU", "BI", "OI", "CE", "CO", "J", "FI"]


def run():
    ram = {0: 0x1E, 1: 0x2F, 2: 0xE0, 3: 0xF0, 14: 28, 15: 14}
    names = {1: "LDA", 2: "ADD", 14: "OUT", 15: "HLT"}
    st = dict(pc=0, mar=0, ir=0, a=0, b=0, out=0, bus=0, step=0, on=[], cap="Power on. Everything is 0.", line=-1)
    seq = [dict(st)]
    while True:
        # fetch
        st.update(step=0, bus=st["pc"], mar=st["pc"], on=["CO", "MI"], cap="FETCH 1 · counter → address register   (CO · MI)", line=st["pc"])
        seq.append(dict(st))
        st.update(step=1, ir=ram[st["mar"]], bus=ram[st["mar"]], on=["RO", "II", "CE"], cap="FETCH 2 · RAM → instruction register, counter + 1   (RO · II · CE)")
        st["pc"] += 1
        seq.append(dict(st))
        op, arg = st["ir"] >> 4, st["ir"] & 15
        nm = names[op]
        if nm in ("LDA", "ADD"):
            st.update(step=2, bus=arg, mar=arg, on=["IO", "MI"], cap=f"{nm} {arg} · step 3 · address {arg} → address register   (IO · MI)")
            seq.append(dict(st))
            v = ram[arg]
            if nm == "LDA":
                st.update(step=3, bus=v, a=v, on=["RO", "AI"], cap=f"LDA {arg} · step 4 · RAM[{arg}] = {v} → register A   (RO · AI)")
                seq.append(dict(st))
            else:
                st.update(step=3, bus=v, b=v, on=["RO", "BI"], cap=f"ADD {arg} · step 4 · RAM[{arg}] = {v} → register B   (RO · BI)")
                seq.append(dict(st))
                s = (st["a"] + st["b"]) & 255
                st.update(step=4, bus=s, on=["EO", "AI", "FI"], cap=f"ADD {arg} · step 5 · ALU: {st['a']} + {st['b']} = {s} → register A   (EO · AI · FI)")
                st["a"] = s
                seq.append(dict(st))
        elif nm == "OUT":
            st.update(step=2, bus=st["a"], out=st["a"], on=["AO", "OI"], cap=f"OUT · step 3 · register A → display: {st['a']}   (AO · OI)")
            seq.append(dict(st))
        else:
            st.update(step=2, on=["HLT"], cap="HLT · the clock stops. The answer stays on the display: 42")
            seq.append(dict(st))
            return seq, ram


SEQ, RAM = run()

# ---------------- drawing helpers ----------------


def board(x, y):
    s = f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="4" fill="#f4f1e8" stroke="#d8d2c2" stroke-width="1.5"/>'
    for ry, c in ((y + 6, "#e23b3b"), (y + 13, "#2D7FF9"), (y + BH - 13, "#e23b3b"), (y + BH - 6, "#2D7FF9")):
        s += f'<line x1="{x + 8}" y1="{ry - 3}" x2="{x + BW - 8}" y2="{ry - 3}" stroke="{c}" stroke-width=".8" opacity=".55"/>'
    s += f'<rect x="{x + 6}" y="{y + 17}" width="{BW - 12}" height="{BH - 34}" fill="url(#holes)"/>'
    s += f'<rect x="{x + 6}" y="{y + BH / 2 - 2}" width="{BW - 12}" height="4" fill="#e6e0d0"/>'
    return s


def chipr(x, y, label, pins=16):
    w = pins / 2 * 4.8 + 4
    s = f'<rect x="{x}" y="{y}" width="{w}" height="15" rx="1.5" fill="#23262d"/>'
    s += f'<circle cx="{x + 3.5}" cy="{y + 7.5}" r="1.6" fill="#4a4e57"/>'
    s += f'<text x="{x + w / 2}" y="{y + 10.5}" font-size="7" fill="#d9dbe0" text-anchor="middle" font-weight="700">{label}</text>'
    return s, w


def chips(x, y, labs):
    s, cx = "", x
    for lab in labs:
        pins = 20 if lab in ("74LS245", "74LS273") else 24 if lab == "28C16" else 8 if lab == "555" else 16 if lab in ("74LS173", "74LS161", "74LS157", "74LS283", "74189", "74LS138", "74LS139", "74LS107") else 14
        c, w = chipr(cx, y, lab, pins)
        s += c
        cx += w + 7
    return s


def leds(id_, x, y, n, col, gap=7.2):
    return "".join(f'<g id="{id_}{k}" data-col="{col}"><circle cx="{x + k * gap}" cy="{y}" r="2.6" fill="#3a2c2c" stroke="{col}" stroke-width=".8"/></g>' for k in range(n))


def wires(x, y, seed, n=14):
    r = random.Random(seed)
    cols = ["#e23b3b", "#2D7FF9", "#14A660", "#F5A300", "#8B5CF6", "#ffffff", "#ffd23f"]
    s = ""
    for _ in range(n):
        x1 = x + r.uniform(10, BW - 10)
        y1 = y + r.choice([20, 24, 29, BH - 20, BH - 24, BH - 29])
        x2 = min(x + BW - 8, max(x + 8, x1 + r.uniform(-60, 60)))
        y2 = y + r.choice([20, 24, 29, BH - 20, BH - 24])
        mid = (y1 + y2) / 2 + r.uniform(-6, 6)
        s += f'<path d="M{x1:.1f},{y1} Q{(x1 + x2) / 2:.1f},{mid:.1f} {x2:.1f},{y2}" fill="none" stroke="{r.choice(cols)}" stroke-width="1.4" opacity=".9"/>'
    return s


def label(x, y, t, col):
    return (f'<rect x="{x}" y="{y}" width="{len(t) * 6.4 + 12}" height="15" rx="7.5" fill="{col}" opacity=".95"/>'
            f'<text x="{x + 6}" y="{y + 11}" font-size="9.5" fill="#fff" font-weight="800">{t}</text>')


SEG = {"0": "abcdef", "1": "bc", "2": "abdeg", "3": "abcdg", "4": "bcfg", "5": "acdfg", "6": "acdefg", "7": "abc", "8": "abcdefg", "9": "abcdfg", " ": ""}


def seg_digit(id_, x, y):
    parts = {"a": (3, 0, 10, 2.4), "d": (3, 21, 10, 2.4), "g": (3, 10.5, 10, 2.4), "f": (1, 2, 2.4, 9), "b": (13, 2, 2.4, 9), "e": (1, 12.5, 2.4, 9), "c": (13, 12.5, 2.4, 9)}
    s = f'<rect x="{x - 3}" y="{y - 3}" width="22" height="30" rx="2" fill="#111"/>'
    for k, (dx, dy, w, h) in parts.items():
        s += f'<rect id="{id_}{k}" x="{x + dx}" y="{y + dy}" width="{w}" height="{h}" rx="1" fill="#3a1513"/>'
    return s


def computer():
    s = ""
    LX, RX = X0, X0 + BW + GAP
    rows = [Y0 + i * BH for i in range(7)]
    for i in range(7):
        s += board(LX, rows[i]) + board(RX, rows[i])
    for i in range(7):  # wires go UNDER the chips, LEDs and labels
        s += wires(LX, rows[i], 10 + i) + wires(RX, rows[i], 40 + i)
    # bus: 8 wires down the middle + 8 LEDs at the top
    bx = LX + BW + GAP / 2 - 8 * 3.4 / 2
    for k in range(8):
        s += f'<line x1="{bx + k * 3.4}" y1="{Y0 + 30}" x2="{bx + k * 3.4}" y2="{Y0 + 6 * BH + 20}" stroke="#ffd23f" stroke-width="1.6"/>'
    s += leds("bus", LX + BW + GAP / 2 - 3.5 * 4.4, Y0 + 14, 8, "#ff3b30", 4.4)
    # left column
    y = rows[0]
    s += chips(LX + 14, y + 20, ["555", "555", "555", "74LS04", "74LS08", "74LS32"])
    s += leds("clk", LX + 250, y + 40, 1, "#4aa3ff") + f'<circle cx="{LX + 275}" cy="{y + 40}" r="5" fill="#2b2f38"/><circle cx="{LX + 296}" cy="{y + 40}" r="6" fill="#2D7FF9" stroke="#123" stroke-width="1"/>'
    s += label(LX + 4, y + 2, "CLOCK", "#14A660")
    y = rows[1]
    s += chips(LX + 14, y + 20, ["74LS173", "74LS157"]) + leds("mar", LX + 170, y + 40, 4, "#ffd23f")
    s += '<rect x="%f" y="%f" width="38" height="12" rx="2" fill="#d93636"/>' % (LX + 220, y + 34) + label(LX + 4, y + 2, "ADDRESS (MAR)", "#2D7FF9")
    y = rows[2]
    s += chips(LX + 14, y + 20, ["74189", "74189", "74LS04", "74LS04"]) + '<rect x="%f" y="%f" width="70" height="12" rx="2" fill="#d93636"/>' % (LX + 220, y + 34)
    s += label(LX + 4, y + 2, "RAM 16 BYTES", "#2D7FF9")
    y = rows[3]
    s += chips(LX + 14, y + 20, ["74LS157", "74LS157", "74LS245"]) + leds("ram", LX + 200, y + 40, 8, "#ff3b30")
    y = rows[4]
    s += chips(LX + 14, y + 20, ["74LS173", "74LS173", "74LS245"]) + leds("iro", LX + 200, y + 40, 4, "#4aa3ff") + leds("ira", LX + 232, y + 40, 4, "#ffd23f")
    s += label(LX + 4, y + 2, "INSTRUCTION REG.", "#2D7FF9")
    y = rows[5]
    s += chips(LX + 14, y + 20, ["74LS161", "74LS138", "74LS04"]) + leds("stp", LX + 200, y + 40, 5, "#3ddc84")
    s += label(LX + 4, y + 2, "CONTROL UNIT (STEP)", "#2D7FF9")
    y = rows[6]
    s += chips(LX + 14, y + 20, ["28C16", "28C16"]) + leds("ctl", LX + 172, y + 40, 8, "#4aa3ff")
    s += label(LX + 4, y + 2, "CONTROL (MICROCODE)", "#2D7FF9")
    # right column
    y = rows[0]
    s += chips(RX + 14, y + 20, ["74LS161", "74LS245"]) + leds("pc", RX + 170, y + 40, 4, "#3ddc84") + label(RX + 4, y + 2, "PROGRAM COUNTER", "#2D7FF9")
    y = rows[1]
    s += chips(RX + 14, y + 20, ["74LS173", "74LS173", "74LS245"]) + leds("ra", RX + 200, y + 40, 8, "#ff3b30") + label(RX + 4, y + 2, "REGISTER A", "#2D7FF9")
    y = rows[2]
    s += chips(RX + 14, y + 20, ["74LS283", "74LS283", "74LS86", "74LS86"]) + leds("alu", RX + 236, y + 40, 8, "#ff3b30", 6.4) + label(RX + 4, y + 2, "ALU", "#2D7FF9")
    y = rows[3]
    s += chips(RX + 14, y + 20, ["74LS173", "74LS173"]) + leds("rb", RX + 200, y + 40, 8, "#ff3b30") + label(RX + 4, y + 2, "REGISTER B", "#2D7FF9")
    y = rows[4]
    s += chips(RX + 14, y + 20, ["74LS273", "28C16"]) + label(RX + 4, y + 2, "OUTPUT + DISPLAY", "#2D7FF9")
    for k in range(4):
        s += seg_digit(f"d{k}", RX + 190 + k * 25, y + 14)
    y = rows[5]
    s += chips(RX + 14, y + 20, ["555", "74LS107", "74LS139", "74LS173"]) + leds("flg", RX + 250, y + 40, 2, "#F26B1D", 9) + label(RX + 4, y + 2, "DISPLAY DRIVER + FLAGS", "#2D7FF9")
    y = rows[6]
    s += chips(RX + 14, y + 20, ["74LS08", "74LS02"]) + leds("ctm", RX + 140, y + 40, 8, "#4aa3ff") + label(RX + 4, y + 2, "CONTROL LINES", "#2D7FF9")
    return s


def dims():
    tw = 2 * BW + GAP
    th = 7 * BH
    s = ""
    y = Y0 - 26
    s += f'<line x1="{X0}" y1="{y}" x2="{X0 + tw}" y2="{y}" stroke="{INK}" stroke-width="2" marker-start="url(#a)" marker-end="url(#a)"/>'
    s += f'<rect x="{X0 + tw / 2 - 70}" y="{y - 15}" width="140" height="28" rx="14" fill="#FFFDF7"/><text x="{X0 + tw / 2}" y="{y + 7}" font-size="20" font-weight="800" text-anchor="middle" fill="{INK}">≈ {tw / MM / 10:.0f} cm</text>'
    x = X0 - 30
    s += f'<line x1="{x}" y1="{Y0}" x2="{x}" y2="{Y0 + th}" stroke="{INK}" stroke-width="2" marker-start="url(#a)" marker-end="url(#a)"/>'
    s += f'<g transform="rotate(-90 {x} {Y0 + th / 2})"><rect x="{x - 70}" y="{Y0 + th / 2 - 15}" width="140" height="28" rx="14" fill="#FFFDF7"/><text x="{x}" y="{Y0 + th / 2 + 7}" font-size="20" font-weight="800" text-anchor="middle" fill="{INK}">≈ {th / MM / 10:.0f} cm</text></g>'
    return s


def refs():
    s = ""
    ax, ay = 900, 260
    aw, ah = 210 * MM, 297 * MM
    s += f'<rect x="{ax}" y="{ay}" width="{aw}" height="{ah}" fill="#fff" stroke="#c9ced8" stroke-width="2"/>'
    for k in range(14):
        s += f'<line x1="{ax + 30}" y1="{ay + 60 + k * 30}" x2="{ax + aw - 30}" y2="{ay + 60 + k * 30}" stroke="#e7e9ee" stroke-width="2"/>'
    s += f'<text x="{ax + aw / 2}" y="{ay + ah / 2}" font-size="26" font-weight="800" text-anchor="middle" fill="#8a93a6">A4 paper</text>'
    s += f'<text x="{ax + aw / 2}" y="{ay + ah / 2 + 28}" font-size="17" text-anchor="middle" fill="#8a93a6">21 × 29.7 cm</text>'
    px, py = ax + aw + 40, ay + ah - 150 * MM
    pw, ph = 72 * MM, 150 * MM
    s += f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="16" fill="#23262d"/><rect x="{px + 6}" y="{py + 14}" width="{pw - 12}" height="{ph - 28}" rx="8" fill="#3c4a63"/>'
    s += f'<text x="{px + pw / 2}" y="{py + ph + 26}" font-size="17" font-weight="700" text-anchor="middle" fill="#8a93a6">a phone</text>'
    tx = 1500
    s += f'<text x="{tx}" y="270" font-size="34" font-weight="800" fill="{INK}" font-family="Baloo 2">The finished computer</text>'
    lines = [("≈ 35 × 38 cm on the table", INK, 24, 800), ("about one A3 sheet (= two A4 sheets)", "#445", 21, 400),
             ("14 breadboards · ~40 chips", "#445", 21, 400), ("~90 LEDs · 1 cm thick", "#445", 21, 400),
             ("Glue it on a wooden board so it", "#445", 21, 400), ("doesn't bend while you move it.", "#445", 21, 400)]
    for k, (t, c, fs, fw) in enumerate(lines):
        s += f'<text x="{tx}" y="{318 + k * 34}" font-size="{fs}" font-weight="{fw}" fill="{c}">{t}</text>'
    s += f'<text x="{tx}" y="548" font-size="15" fill="#8a93a6">Board: BB830 = 16.5 × 5.5 cm (DigiKey).</text>'
    s += f'<text x="{tx}" y="570" font-size="15" fill="#8a93a6">Module places: Ben Eater build map (theshamblog.com).</text>'
    s += f'<text x="{tx}" y="592" font-size="15" fill="#8a93a6">Drawn to scale; exact board count per column may differ.</text>'
    return s


def page():
    holes = ('<pattern id="holes" width="4.83" height="4.83" patternUnits="userSpaceOnUse"><rect x="1.3" y="1.3" width="2.1" height="2.1" fill="#bdb6a4"/></pattern>'
             f'<marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
             '<filter id="glow"><feGaussianBlur stdDeviation="2.2"/></filter>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Nunito"><defs>{holes}</defs>'
           f'<rect width="{W}" height="{H}" fill="#FFFDF7"/>'
           f'<text x="40" y="62" font-size="40" font-weight="800" fill="{INK}" font-family="Baloo 2">BUILD A COMPUTER FROM SCRATCH · what it will look like (to scale)</text>'
           f'<text x="{W - 40}" y="62" font-size="30" font-weight="700" fill="#556" text-anchor="end" font-family="Baloo Bhaijaan 2">شكل الكومبيوتر وحجمه الحقيقي</text>'
           f'{computer()}{dims()}{refs()}'
           f'<rect x="900" y="900" width="980" height="140" rx="20" fill="#1d2330"/>'
           f'<text x="930" y="944" font-size="18" font-weight="800" fill="#ffd23f">PROGRAM:  0 LDA 14 · 1 ADD 15 · 2 OUT · 3 HLT  |  RAM[14] = 28 · RAM[15] = 14</text>'
           f'<text id="cap" x="930" y="990" font-size="22" font-weight="800" fill="#fff"></text>'
           f'<text id="tick" x="930" y="1024" font-size="16" fill="#9aa3b8"></text></svg>')
    js = """
const SEQ = %s; const RAMV = %s; const CTRL = %s; const SEG = %s;
function setLed(id, on){ const g=document.getElementById(id); if(!g) return; const c=g.getAttribute('data-col');
  const k=g.firstElementChild; k.setAttribute('fill', on?c:'#3a2c2c');
  let h=g.querySelector('.h'); if(on&&!h){h=document.createElementNS('http://www.w3.org/2000/svg','circle');h.setAttribute('class','h');
  h.setAttribute('cx',k.getAttribute('cx'));h.setAttribute('cy',k.getAttribute('cy'));h.setAttribute('r','6');h.setAttribute('fill',c);h.setAttribute('opacity','.55');h.setAttribute('filter','url(#glow)');g.insertBefore(h,k);}
  if(!on&&h) h.remove(); }
function bits(id, v, n){ for(let k=0;k<n;k++) setLed(id+k, (v>>(n-1-k))&1); }
function digits(v){ const s=String(v).padStart(4,' '); for(let k=0;k<4;k++) for(const p of 'abcdefg'){ const e=document.getElementById('d'+k+p); if(e) e.setAttribute('fill', SEG[s[k]].includes(p)?'#ff3b30':'#3a1513'); } }
window.setT = function(t){
  const per=0.75, intro=1.2; let i = t<intro?0:Math.min(SEQ.length-1, 1+Math.floor((t-intro)/per));
  const st=SEQ[i]; const halt = st.on.includes('HLT');
  bits('bus', st.bus, 8); bits('mar', st.mar, 4); bits('ram', RAMV[st.mar]||0, 8); bits('iro', st.ir>>4, 4); bits('ira', st.ir&15, 4);
  bits('pc', st.pc, 4); bits('ra', st.a, 8); bits('rb', st.b, 8); bits('alu', (st.a+st.b)&255, 8);
  for(let k=0;k<5;k++) setLed('stp'+k, i>0 && st.step==k);
  for(let k=0;k<8;k++){ setLed('ctl'+k, st.on.includes(CTRL[k])); setLed('ctm'+k, st.on.includes(CTRL[k+8])); }
  setLed('flg0', 0); setLed('flg1', 0);
  setLed('clk0', !halt && i>0 && ((t-intro)%%per) < per/2);
  digits(st.out);
  document.getElementById('cap').textContent = st.cap;
  document.getElementById('tick').textContent = i==0 ? 'tick 0' : (halt ? 'stopped after ' + (i) + ' ticks' : 'tick ' + i + '  ·  slow on purpose, so you can see every step');
};
setT(0);
""" % (str(SEQ).replace("'", '"').replace("True", "true").replace("False", "false"), [RAM.get(k, 0) for k in range(16)], CTRL, str(SEG).replace("'", '"'))
    fonts = '<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;800&family=Baloo+Bhaijaan+2:wght@500;700&family=Nunito:wght@400;700;800&display=block" rel="stylesheet">'
    return f'<!doctype html><html><head><meta charset="utf-8">{fonts}<style>html,body{{margin:0}}</style></head><body>{svg}<script>{js}</script></body></html>'


def main():
    video = "--video" in sys.argv
    hp = os.path.join(HERE, "preview.html")
    open(hp, "w", encoding="utf-8").write(page())
    total = 1.2 + 0.75 * (len(SEQ) - 1) + 2.5
    png = os.path.join(ROOT, "03_شكل_الكومبيوتر.png")
    from playwright.sync_api import sync_playwright
    tmp = os.path.join(os.environ.get("TEMP", HERE), "rc_preview_frames")
    with sync_playwright() as pw:
        br = pw.chromium.launch(channel="msedge")
        pg = br.new_page(viewport={"width": W, "height": H})
        pg.goto("file:///" + hp.replace("\\", "/"))
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        if video:
            shutil.rmtree(tmp, ignore_errors=True)
            os.makedirs(tmp)
            n = int(total * FPS)
            for f in range(n):
                pg.evaluate(f"setT({f / FPS})")
                pg.screenshot(path=os.path.join(tmp, f"f{f:04d}.png"))
        pg.evaluate(f"setT({total})")
        pg.screenshot(path=png)
        br.close()
    print("PNG:", png, "| steps:", len(SEQ), "| seconds:", round(total, 1))
    if video:
        mp4 = os.path.join(ROOT, "03_شكل_الكومبيوتر.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%04d.png"),
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23", mp4], check=True)
        shutil.rmtree(tmp, ignore_errors=True)
        print("MP4:", mp4)


if __name__ == "__main__":
    main()
