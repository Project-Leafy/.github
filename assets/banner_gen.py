"""Leafy 애니메이션 배너 생성기 (픽셀아트, SVG SMIL)."""
import random, subprocess, io, math
from PIL import Image

W, H = 1280, 340
random.seed(7)
out = []
A = out.append

def runs(grid, px, ox, oy, palette):
    """grid: list of strings. 같은 색이 이어지면 rect 하나로 합친다."""
    s = []
    for y, row in enumerate(grid):
        x = 0
        while x < len(row):
            c = row[x]
            if c in '. ':
                x += 1; continue
            x2 = x
            while x2 < len(row) and row[x2] == c:
                x2 += 1
            s.append(f'<rect x="{ox + x*px}" y="{oy + y*px}" width="{(x2-x)*px}" height="{px}" fill="{palette[c]}"/>')
            x = x2
    return ''.join(s)

def mirror(grid):
    w = max(len(r) for r in grid)
    return [r.ljust(w, '.')[::-1] for r in grid]

# ---------- 배경 ----------
A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
  'aria-label="Leafy: 사진 한 장으로 식물을 알아보고 AI로 진단하는 반려식물 케어 서비스" shape-rendering="crispEdges">')
A('<title>Leafy</title>')
A('''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A2016"/><stop offset="1" stop-color="#123826"/></linearGradient>
<radialGradient id="glow" cx="0.14" cy="0.45" r="0.32"><stop offset="0" stop-color="#7BE0A0" stop-opacity="0.30"/><stop offset="1" stop-color="#7BE0A0" stop-opacity="0"/></radialGradient>
<radialGradient id="sun" cx="0.93" cy="-0.05" r="0.45"><stop offset="0" stop-color="#FFE7A3" stop-opacity="0.22"/><stop offset="1" stop-color="#FFE7A3" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="1" height="1" fill="#FFFFFF" fill-opacity="0.05"/></pattern>
<clipPath id="round"><rect width="1280" height="340" rx="22"/></clipPath>
</defs>''')
A('<g clip-path="url(#round)">')
A(f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>')
A(f'<rect width="{W}" height="{H}" fill="url(#glow)" shape-rendering="auto"/>')
A(f'<rect width="{W}" height="{H}" fill="url(#sun)" shape-rendering="auto"><animate attributeName="opacity" values="0.7;1;0.7" dur="6s" repeatCount="indefinite"/></rect>')

# 햇빛 먼지(반짝임)
for _ in range(46):
    x, y = random.randrange(8, W-8, 4), random.randrange(8, 250, 4)
    col = random.choice(['#FFE9A8', '#CFF7DC', '#FFFFFF'])
    lo = round(random.uniform(0.08, 0.2), 2); hi = round(random.uniform(0.45, 0.8), 2)
    A(f'<rect x="{x}" y="{y}" width="4" height="4" fill="{col}" opacity="{lo}"><animate attributeName="opacity" '
      f'values="{lo};{hi};{lo}" dur="{random.uniform(2.6,4.8):.1f}s" begin="{random.uniform(0,4):.1f}s" repeatCount="indefinite"/></rect>')

# 떠다니는 잎 (구름 대신)
LEAF = ["...LL", "..LLL", ".LLL.", "LLL..", "S...."]
for y, dur, beg, px, op in [(36, 60, -8, 6, 0.16), (128, 75, -40, 5, 0.12), (214, 90, -66, 4, 0.10)]:
    A(f'<g opacity="{op}"><g transform="translate(1300 {y})">'
      f'<animateTransform attributeName="transform" type="translate" values="1300 {y};1260 {y+6};-60 {y+40}" keyTimes="0;0.1;1" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
      + runs(LEAF, px, 0, 0, {'L': '#B8F5CF', 'S': '#B8F5CF'}) + '</g></g>')

# 뒤쪽 덤불 실루엣
bush = []
x = 0
while x < W:
    h = random.choice([16, 20, 24, 28, 24, 20])
    bush.append(f'<rect x="{x}" y="{296-h}" width="16" height="{h}" fill="#0E2C1E"/>')
    x += 16
A(''.join(bush))

# 땅
A('<rect x="0" y="296" width="1280" height="44" fill="#173B28"/><rect x="0" y="296" width="1280" height="4" fill="#2C6B45"/>'
  '<rect x="0" y="318" width="1280" height="22" fill="#1C4630"/>')
A(''.join(f'<rect x="{x}" y="328" width="12" height="4" fill="#2C6B45"/>' for x in range(4, W, 24)))
A(''.join(f'<rect x="{x}" y="{292 if (x//28)%2 else 290}" width="4" height="{6 if (x//28)%2 else 8}" fill="#3E8A58"/>' for x in range(10, W, 28)))

# ---------- 화분 ----------
POT = {'P': '#C8643B', 'p': '#9E4A2A', 'R': '#E07B4E'}
pot_body = ["RRRRRRRRRR", "PPPPPPPPPP", ".PPPPPPPP.", ".PPPPPPPp.", "..PPPPPp..", "..ppppp..."]
def pot(x, y_bottom, plant, pal, px=4):
    top = y_bottom - len(pot_body)*px
    s = runs(pot_body, px, x, top, POT)
    s += runs(plant, px, x + (10*px - len(plant[0])*px)//2, top - len(plant)*px, pal)
    return s
GP = {'g': '#5BC27E', 'G': '#3E9A5E', 'd': '#2D7A4A', 'F': '#FF9EC4', 'Y': '#FFD86B', 'c': '#69B46A', 'C': '#4E9450', 'w': '#E8F7D9'}
monstera = ["..gg..GG..", ".gggGGGGG.", "ggg.gGG.GG", "gggggGGGGG", ".gg.d.GG..", "...dd.....", "....d....."]
cactus = ["...cC...", "c..cC..C", "c..cCw.C", "cc.cC.CC", ".cccCCC.", "...cC...", "...cC..."]
fern = ["g...G...g", ".g..G..g.", "..g.G.g..", "G.gGGGg.G", ".GggGggG.", "...dGd...", "....d...."]
A(pot(40, 300, monstera, GP))
A(pot(1090, 300, cactus, GP))
A(pot(1188, 300, fern, GP))

# 자라는 식물 (4단계) + 물방울 알림 핀
stages = [
    ["....", "....", "....", "....", "....", "....", ".gG.", ".dd.", "..d."],
    ["....", "....", "....", "....", "g..G", "gg.G", ".gGG", "..d.", "..d."],
    ["....", "....", "g..G", "gg.G", ".gGG", "g.dG", "gg.d", ".gd.", "..d."],
    [".FF.", "FYYF", ".FF.", "g.dG", "ggdG", ".gGG", "g.dG", "gg.d", "..d."],
]
gx, gb = 960, 300
A(runs(pot_body, 4, gx, gb - 24, POT))
n = len(stages)
for i, st in enumerate(stages):
    vals = ';'.join('1' if j == i else '0' for j in range(n))
    kt = ';'.join(f'{j/n:.3f}' for j in range(n))
    A(f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" values="{vals}" keyTimes="{kt}" calcMode="discrete" dur="8s" repeatCount="indefinite"/>'
      + runs(st, 4, gx + 12, gb - 24 - len(st)*4, GP) + '</g>')
DROP = ["...B...", "..BBB..", ".BBBBB.", "BBwBBBB", "BwBBBBB", "BBBBBBB", ".BBBBB.", "..BBB.."]
A(f'<g transform="translate({gx+6} 190)">' + runs(DROP, 4, 0, 0, {'B': '#5DB8F0', 'w': '#FFFFFF'})
  + f'<animateTransform attributeName="transform" type="translate" values="{gx+6} 190;{gx+6} 182;{gx+6} 190" keyTimes="0;0.5;1" dur="1.4s" calcMode="discrete" repeatCount="indefinite"/></g>')

# ---------- 물뿌리개 든 정원사 (4프레임 걷기) ----------
WP = {'h': '#3B2A1E', 's': '#F2C39B', 'e': '#1B1B1B', 'g': '#4FBF7A', 'G': '#2F8A55', 'p': '#5B4636',
      'b': '#2B1D14', 'C': '#7FC4F0', 'c': '#4C93C9', 'y': '#FFD86B'}
upper = [
    "...yyyy.........",
    "..yyyyyy........",
    ".yyyyyyyy.......",
    "...hssss........",
    "..hsssess.......",
    "..hssssss.......",
    "...ssss.........",
    "..gggggg........",
    ".ggggggss..cc...",
    ".ggGgggg.sCCCC.c",
    ".ggGgggg..CCCCcc",
    "..GGGGGG..CCCC..",
]
legs = [
    ["..pp..pp........", ".pp....pp.......", ".bb.....bb......"],
    ["...pppp.........", "...pp.pp........", "...bb.bb........"],
    ["...pp.pp........", "..pp...pp.......", "..bb....bb......"],
    ["...pppp.........", "...pppp.........", "...bbbb........."],
]
def walker(flip):
    s = ''
    for i, lg in enumerate(legs):
        g = upper + lg
        if flip: g = mirror(g)
        vals = ';'.join('1' if j == i else '0' for j in range(4))
        s += (f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" values="{vals}" keyTimes="0;0.25;0.5;0.75" '
              f'calcMode="discrete" dur="0.56s" repeatCount="indefinite"/>' + runs(g, 4, -32, -60, WP) + '</g>')
    # 물줄기
    sx = 34 if not flip else -38
    for k in range(3):
        s += (f'<rect x="{sx}" y="-20" width="4" height="4" fill="#9FDBFF" opacity="0"><animate attributeName="y" values="-20;-8;4" dur="0.6s" '
              f'begin="{k*0.2:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.9;0.6;0" dur="0.6s" begin="{k*0.2:.1f}s" repeatCount="indefinite"/></rect>')
    return s
A('<g transform="translate(330 332)"><animateTransform attributeName="transform" type="translate" values="330 332;1130 332;330 332" keyTimes="0;0.5;1" dur="26s" repeatCount="indefinite"/>'
  '<g><animate attributeName="opacity" values="1;0" keyTimes="0;0.5" calcMode="discrete" dur="26s" repeatCount="indefinite"/>' + walker(False) + '</g>'
  '<g opacity="0"><animate attributeName="opacity" values="0;1" keyTimes="0;0.5" calcMode="discrete" dur="26s" repeatCount="indefinite"/>' + walker(True) + '</g></g>')
A('</g>')  # clip

# ---------- 픽셀 아이콘 (Leafy 로고 래스터화, 잎이 살랑) ----------
N, PX, IX, IY = 42, 5, 70, 44
def sprout_mask(angle):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{N}" height="{N}" viewBox="0 0 64 64">
<g transform="translate(32 32) scale(0.95) translate(-34 -34)">
<path d="M32 52V36" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
<g transform="rotate({angle} 32 36)">
<path d="M32 36C32 28 26 22 20 22C20 28 24 34 32 36Z" fill="#fff" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>
<path d="M32 36C32 25 38 16 48 16C48 24 42 32 32 36Z" fill="#fff" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>
</g></g></svg>'''
    png = subprocess.run(['rsvg-convert', '-w', str(N), '-h', str(N)], input=svg.encode(), capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(png)).convert('RGBA')
    return [[im.getpixel((x, y))[3] > 110 for x in range(N)] for y in range(N)]
def icon(angle):
    m = sprout_mask(angle)
    grid = []
    r = 9
    for y in range(N):
        row = ''
        for x in range(N):
            cx = min(x, N-1-x); cy = min(y, N-1-y)
            if cx < r and cy < r and (r-cx-0.5)**2 + (r-cy-0.5)**2 > r*r:
                row += '.'; continue
            if m[y][x]:
                row += 'W'; continue
            band = (x + y) // 11
            row += 'abcd'[min(band, 3) if (x + y) < 66 else 3]
        grid.append(row)
    return runs(grid, PX, IX, IY, {'W': '#FFFFFF', 'a': '#6AB57F', 'b': '#5AA470', 'c': '#4C9363', 'd': '#427F56'})
A('<g>' + icon(0) + '</g>')
A('<g opacity="0"><animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.25;0.5;0.75" calcMode="discrete" dur="2.4s" repeatCount="indefinite"/>' + icon(-7) + '</g>')
A('<g opacity="0"><animate attributeName="opacity" values="0;0;0;1" keyTimes="0;0.25;0.5;0.75" calcMode="discrete" dur="2.4s" repeatCount="indefinite"/>' + icon(5) + '</g>')
# 아이콘 옆 해
SUN = [".YYY.", "YYYYY", "YYYYY", "YYYYY", ".YYY."]
A(f'<g>{runs(SUN, 6, 262, 30, {"Y": "#FFD86B"})}<animate attributeName="opacity" values="1;0.75;1" dur="2s" repeatCount="indefinite"/></g>')

# ---------- 제목 (픽셀 폰트) ----------
GL = {
 'L': ["X....", "X....", "X....", "X....", "X....", "X....", "XXXXX", ".....", "....."],
 'e': [".....", ".....", ".XXX.", "X...X", "XXXXX", "X....", ".XXXX", ".....", "....."],
 'a': [".....", ".....", ".XXX.", "....X", ".XXXX", "X...X", ".XXXX", ".....", "....."],
 'f': ["..XX", ".X..", "XXXX", ".X..", ".X..", ".X..", ".X..", "....", "...."],
 'y': [".....", ".....", "X...X", "X...X", "X...X", ".XXXX", "....X", "X...X", ".XXX."],
}
def word(text, x, y, px, col, shadow):
    s = ''
    for ch in text:
        g = GL[ch]
        s += runs([r.replace('X', 'S') for r in g], px, x + px, y + px, {'S': shadow})
        s += runs(g, px, x, y, {'X': col})
        x += (len(g[0]) + 1) * px
    return s
A('<g shape-rendering="crispEdges">' + word('Leafy', 334, 62, 8, '#9FF2BE', '#1E5A3A') + '</g>')

# ---------- 글 ----------
FONT = "'Segoe UI', 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', 'Helvetica Neue', Arial, sans-serif"
A(f'<g font-family="{FONT}" shape-rendering="auto">'
  '<text x="334" y="176" font-size="22" font-weight="700" fill="#A6F5C4" letter-spacing="2">SNAP · DIAGNOSE · GROW · CARE</text>'
  '<text x="334" y="216" font-size="20" fill="#A9C7B4">사진 한 장으로 식물을 알아보고, AI로 진단하고, 때맞춰 챙겨 주는 서비스</text>'
  '<text x="334" y="246" font-size="20" fill="#A9C7B4">AI 식별 · 건강 진단 · 성장 일지 · 물주기 알림 · 맞춤 추천</text></g>')
A(f'<g font-family="{FONT}" font-size="15" font-weight="600" shape-rendering="auto">'
  '<rect x="1046" y="34" width="196" height="34" rx="17" fill="#FFFFFF" fill-opacity="0.08" stroke="#A6F5C4" stroke-opacity="0.35"/>'
  '<text x="1144" y="56" text-anchor="middle" fill="#A6F5C4">Plant Care · Since 2025</text></g>')
A('</svg>')
open('banner.svg', 'w').write('\n'.join(out))
print(len('\n'.join(out)))
