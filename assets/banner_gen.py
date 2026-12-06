"""Leafy 애니메이션 배너 생성기 (픽셀아트, SVG SMIL)."""
import random, subprocess, io, math, os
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
            f = f' fill="{palette[c]}"' if palette[c] else ''
            s.append(f'<rect x="{ox + x*px}" y="{oy + y*px}" width="{(x2-x)*px}" height="{px}"{f}/>')
            x = x2
    return ''.join(s)

def mirror(grid):
    w = max(len(r) for r in grid)
    return [r.ljust(w, '.')[::-1] for r in grid]

# ---------- 낮밤 순환 (60초) ----------
# 색은 (낮, 노을, 밤, 새벽) 4개. 0s 낮 → 노을 → 밤 → 새벽 → 낮
KT = "0;0.32;0.42;0.55;0.65;0.85;0.93;1"
STATIC = os.environ.get('PHASE')
STATIC = None if STATIC is None else int(STATIC)
def cyc(c): return [str(v) for v in (c[0], c[0], c[1], c[1], c[2], c[2], c[3], c[0])]
def first(c): return c[STATIC or 0]
def anim(attr, c):
    if STATIC is not None: return ''
    return f'<animate attributeName="{attr}" values="{";".join(cyc(c))}" keyTimes="{KT}" dur="60s" repeatCount="indefinite"/>'
def L(c, content): return f'<g fill="{first(c)}">{anim("fill", c)}{content}</g>'
def O(o, content): return f'<g opacity="{first(o)}">{anim("opacity", o)}{content}</g>'
def T(p, content):
    a = '' if STATIC is not None else f'<animateTransform attributeName="transform" type="translate" values="{";".join(cyc(p))}" keyTimes="{KT}" dur="60s" repeatCount="indefinite"/>'
    return f'<g transform="translate({first(p)})">{a}{content}</g>'
def rect(x, y, w, h, c=None):
    f = f' fill="{c}"' if c else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{f}/>'
def pine(cx, base, h):
    rows = h // 8; tier = max(3, rows // 3); s = ''
    for i in range(rows - 1):
        t, j = divmod(i, tier)
        half = 4 + (j + t) * 4
        s += rect(cx - half, base - h + i*8, 2*half, 8)
    return s + rect(cx - 4, base - 8, 8, 8)
def blob(cx, cy, r, c=None, step=8):
    s = ''
    for y in range(-r, r, step):
        w = int(math.sqrt(max(r*r - (y + step/2)**2, 0)) // 4 * 4)
        if w: s += rect(cx - w, cy + y, 2*w, step, c)
    return s
def ridge(base, peaks):
    s = ''
    for x in range(0, W, 8):
        for (x1, y1), (x2, y2) in zip(peaks, peaks[1:]):
            if x1 <= x < x2:
                y = y1 + (y2 - y1) * (x - x1) / (x2 - x1); break
        y = int(y // 4 * 4) + random.choice([0, 4])
        s += rect(x, y, 8, base - y)
    return s
def runsL(grid, px, ox, oy, pal):
    return ''.join(L(c4, runs([''.join(ch if ch == k else '.' for ch in row) for row in grid], px, ox, oy, {k: None}))
                   for k, c4 in pal.items())

A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
  'aria-label="Leafy: 사진 한 장으로 식물을 알아보고 AI로 진단하는 반려식물 케어 서비스" shape-rendering="crispEdges">')
A('<title>Leafy</title>')
SKY = [  # 위 → 아래 5단
    ('0',    ('#1B4A2E', '#241B47', '#070B1E', '#1E2A55')),
    ('0.22', ('#24603A', '#4A2C68', '#0D1430', '#3C3F78')),
    ('0.42', ('#357650', '#93466F', '#172045', '#7A5A8E')),
    ('0.58', ('#6FB27A', '#D9674C', '#23305A', '#E08A7A')),
    ('0.70', ('#A8DDA0', '#F59A45', '#2D3A66', '#F7B98A')),
]
A('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
  + ''.join(f'<stop offset="{o}" stop-color="{first(c)}">{anim("stop-color", c)}</stop>' for o, c in SKY)
  + f'<stop offset="1" stop-color="{first(SKY[-1][1])}">{anim("stop-color", SKY[-1][1])}</stop></linearGradient>'
  '<radialGradient id="dayglow" cx="0.78" cy="0" r="0.5"><stop offset="0" stop-color="#FFF1B8" stop-opacity="0.35"/><stop offset="1" stop-color="#FFF1B8" stop-opacity="0"/></radialGradient>'
  '<radialGradient id="sunglow" cx="0.78" cy="0.62" r="0.34"><stop offset="0" stop-color="#FFE29A" stop-opacity="0.55"/><stop offset="1" stop-color="#FFE29A" stop-opacity="0"/></radialGradient>'
  '<radialGradient id="moonglow" cx="0.88" cy="0.32" r="0.18"><stop offset="0" stop-color="#DDE6FF" stop-opacity="0.35"/><stop offset="1" stop-color="#DDE6FF" stop-opacity="0"/></radialGradient>'
  '<radialGradient id="glow" cx="0.14" cy="0.45" r="0.26"><stop offset="0" stop-color="#B8F5CF" stop-opacity="0.18"/><stop offset="1" stop-color="#B8F5CF" stop-opacity="0"/></radialGradient>'
  '<linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4C2" stop-opacity="0.22"/><stop offset="1" stop-color="#FFF4C2" stop-opacity="0"/></linearGradient>'
  '<pattern id="grid" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="1" height="1" fill="#FFFFFF" fill-opacity="0.04"/></pattern>'
  '<clipPath id="round"><rect width="1280" height="340" rx="22"/></clipPath></defs>')
A('<g clip-path="url(#round)">')
A(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
A(O((1, 0, 0, 0.3), f'<rect width="{W}" height="{H}" fill="url(#dayglow)" shape-rendering="auto"/>'))
A(O((0, 1, 0, 0.7), f'<rect width="{W}" height="{H}" fill="url(#sunglow)" shape-rendering="auto"/>'))
A(O((0, 0, 1, 0), f'<rect width="{W}" height="{H}" fill="url(#moonglow)" shape-rendering="auto"/>'))

# 별 (밤에만)
stars = ''
for _ in range(60):
    x, y = random.randrange(40, W - 40, 4), random.randrange(8, 170, 4)
    sz = random.choice([4, 4, 4, 8]) if random.random() < 0.8 else 4
    lo = round(random.uniform(0.2, 0.5), 2)
    stars += (f'<rect x="{x}" y="{y}" width="4" height="4" fill="#FFF8DC" opacity="{lo}"><animate attributeName="opacity" '
              f'values="{lo};1;{lo}" dur="{random.uniform(1.8, 4):.1f}s" begin="{random.uniform(0, 3):.1f}s" repeatCount="indefinite"/></rect>')
A(O((0, 0.15, 1, 0.25), stars))

# 구름
CLOUD = [(60, 120, ('#D8EFDA', '#F08A86', '#2A3360', '#F2A6A0')), (100, 200, ('#BEE3C4', '#C25A7E', '#222A52', '#C88AA8')),
         (44, 90, ('#E6F6E6', '#FFB27A', '#2E3866', '#FFC8A8')), (124, 160, ('#C8E8CC', '#E8707E', '#1E2648', '#E89A9A'))]
for i, (y, w, c4) in enumerate(CLOUD + [CLOUD[0], CLOUD[2]]):
    if i >= 4: y += 12
    x0 = 120 + i * 230; dur = 80 + i * 9
    sh = rect(0, 0, w, 8) + rect(24, -8, w - 60, 8) + rect(-20, 8, w - 10, 4)
    A(L(c4, f'<g opacity="0.75"><g transform="translate({x0} {y})"><animateTransform attributeName="transform" type="translate" values="{x0} {y};{x0-1400} {y}" dur="{dur}s" repeatCount="indefinite"/>{sh}</g>'
      f'<g transform="translate({x0+1400} {y})"><animateTransform attributeName="transform" type="translate" values="{x0+1400} {y};{x0} {y}" dur="{dur}s" repeatCount="indefinite"/>{sh}</g></g>'))

# 해 (위치·색이 시간에 따라)
SR = 44
sun = (L(('#FFF6D0', '#FFD27A', '#FFD27A', '#FFC98A'), blob(0, 0, SR, None, 4))
       + L(('#FFFFFF', '#FFE7A8', '#FFE7A8', '#FFE2B8'), blob(0, -6, SR - 12, None, 4))
       + L(('#FFF6D0', '#F59A45', '#F59A45', '#F7B98A'), ''.join(rect(-SR, yy, 2*SR, 2 + k) for k, yy in enumerate(range(6, SR, 10)))))
A(T(('1000 70', '1000 190', '1000 330', '1000 236'), sun))
# 달
MOON = ["..mmmm..", ".mmmmmmm", "mmmcmmmm", "mmmmmmcm", "mcmmmmmm", "mmmmcmmm", ".mmmmmm.", "..mmmm.."]
A(T(('1130 340', '1130 340', '1130 92', '1130 340'), runs(MOON, 5, 0, 0, {'m': '#FFFBE6', 'c': '#E2DDC0'})))

# 산
A(L(('#3F7A55', '#7A4F8C', '#28325E', '#5A4E86'), ridge(260, [(0, 176), (120, 150), (260, 184), (420, 140), (560, 176), (700, 158), (860, 196), (1000, 222), (1120, 172), (1280, 150)])))
A(L(('#2E6145', '#4B3F7E', '#1E264C', '#3A3C70'), ridge(260, [(0, 200), (180, 176), (340, 204), (520, 180), (680, 206), (820, 214), (920, 232), (1060, 234), (1140, 210), (1280, 186)])))

# 호수 + 해 그림자
A(L(('#3E7F7A', '#3C3470', '#10183A', '#4A4A82'), rect(760, 236, 460, 46)))
A(L(('#6FB0A2', '#5A4A8A', '#1E2A50', '#6A6AA0'), rect(760, 236, 460, 4)))
refl = ''
for k, (yy, w) in enumerate([(242, 76), (248, 60), (254, 44), (260, 28)]):
    refl += (f'<rect x="{1000 - w//2}" y="{yy}" width="{w}" height="3"><animate attributeName="x" values="{1000-w//2};{1000-w//2+6};{1000-w//2-4};{1000-w//2}" '
             f'dur="{2.2+k*0.4:.1f}s" repeatCount="indefinite" calcMode="discrete"/></rect>')
A(O((0.45, 1, 0, 0.8), L(('#E6F7E0', '#FFD27A', '#FFD27A', '#FFC98A'), refl)))
mrefl = ''.join(rect(1150 - w//2, yy, w, 3) for yy, w in [(244, 40), (252, 28), (260, 16)])
A(O((0, 0, 0.8, 0), L(('#DDE6FF',) * 4, mrefl)))

# 침엽수 두 겹
for c4, hs, step, base, gap in [(('#1F4E30', '#2B2C5A', '#161E42', '#283058'), (40, 88), 26, 262, (740, 1200)),
                                (('#163D25', '#1A2442', '#101834', '#1A2442'), (48, 104), 34, 272, (796, 1170))]:
    x = random.randrange(0, step); s = ''
    while x < W + 20:
        if not (gap[0] < x < gap[1]): s += pine(x, base, random.randrange(hs[0], hs[1], 8))
        x += step + random.randrange(-6, 10, 2)
    if base == 272: s += rect(0, 264, 780, 12) + rect(1180, 264, 100, 12)
    A(L(c4, s))

# 빛줄기 (낮에만)
rays = ''
for x0, w, d, beg in [(700, 70, 7, 0), (860, 40, 9, -3), (520, 90, 8, -5), (1120, 50, 10, -2), (330, 50, 9, -6)]:
    rays += (f'<polygon points="{x0},0 {x0+w},0 {x0+w-260},340 {x0-260-w},340" fill="url(#ray)" shape-rendering="auto">'
             f'<animate attributeName="opacity" values="0.5;1;0.5" dur="{d}s" begin="{beg}s" repeatCount="indefinite"/></polygon>')
A(O((1, 0, 0, 0.25), rays))

# 수풀
b1 = b2 = ''
x = -10
while x < W + 20:
    bb = blob(x, 276 + (10 if 780 < x < 1180 else 0), random.randrange(16, 28, 4))
    if random.random() < 0.5: b1 += bb
    else: b2 += bb
    x += random.randrange(22, 36, 2)
A(L(('#2E7A35', '#245A2C', '#163626', '#22502E'), b1) + L(('#3E8E3A', '#2E6B2A', '#1A3C2A', '#2B5E2E'), b2))

# 풀밭 + 흙길
G1 = ('#4A9A34', '#3F8A2E', '#1F4630', '#3A7A34'); G2 = ('#7CC84A', '#6DBA3E', '#2E6442', '#5FA048')
G3 = ('#3F8A2E', '#357A28', '#1A3A28', '#326A30'); G4 = ('#66B23E', '#56A236', '#28543A', '#4E8E3E')
A(L(G1, rect(0, 282, W, 58)) + L(G2, rect(0, 282, W, 4)) + L(G3, rect(0, 300, W, 40)))
A(L(G2, ''.join(rect(x, 278 - (4 if (x // 12) % 3 == 0 else 0), 4, 8) for x in range(2, W, 12) if (x // 12) % 2)))
A(L(G4, ''.join(rect(x, 278 - (4 if (x // 12) % 3 == 0 else 0), 4, 8) for x in range(2, W, 12) if not (x // 12) % 2)))
P1 = ('#9A6634', '#8B5A2B', '#4A3628', '#7A5236'); P2 = ('#B88448', '#A8743E', '#4A3628', '#94683F'); P3 = ('#7A4E26', '#6E4520', '#2A1E18', '#5E3E26')
A(L(P1, rect(0, 316, W, 18)) + L(P2, rect(0, 316, W, 4) + ''.join(rect(x, 322, 8, 4) for x in range(18, W, 56))) + L(P3, rect(0, 330, W, 4)))
A(L(G4, ''.join(rect(x, 336, 4, 4) for x in range(6, W, 20))))

# 이끼 낀 바위
ROCK = {'k': ('#565B6B', '#4B4F5E', '#1E2030', '#454A5C'), 'r': ('#8A8FA0', '#7C8191', '#33384C', '#737890'),
        'R': ('#B2B7C4', '#A3A8B5', '#454B62', '#9A9FB2'), 'm': ('#5DAA3A', '#5DAA3A', '#1E4430', '#4E9038'),
        'M': ('#8ED254', '#86C94A', '#2A5636', '#76B048')}
rock = ["....mmMMmm....", "..mmMMMMMmm...", ".mmMMMmRRrmm..", "mmmmRRRRrrrrm.", "rRRRRRRrrrrrrr",
        "rRRRrrrrrrkrrr", "rrrrrrrkrrrrrk", "rrrrkrrrrrrrkk", ".krrrrrrrrrkk.", "..kkkkkkkkkk.."]
A(runsL(rock, 6, 18, 256, ROCK) + runsL(mirror(rock), 6, 1120, 256, ROCK))

# 큰 나무 줄기
TR = ('#7A4A28', '#6B3F22', '#2A1C18', '#5E3A28'); TL = ('#9A6236', '#8B5530', '#3A2620', '#7A4E34'); TD = ('#55331C', '#4A2A16', '#1A110C', '#3E2618')
for x, w in ((-6, 40), (1246, 40)):
    A(L(TR, rect(x, 0, w, 320)) + L(TL, rect(x + 6, 0, 6, 320))
      + L(TD, rect(x + w - 10, 0, 6, 320) + ''.join(rect(x + 12 + (k % 3) * 6, y, 4, 12) for k, y in enumerate(range(40, 300, 46))) + rect(x - 8, 304, w + 16, 12)))

# 수관
CAN = [(('#1E4A22', '#1E4A22', '#0A1A12', '#1A3E26'), (30, 46)), (('#2E7A30', '#2E6B2A', '#10261A', '#28582E'), (22, 36)),
       (('#4FA83A', '#4E9A35', '#173322', '#3E7A3E'), (14, 26)), (('#8CD04A', '#7CC043', '#20442C', '#5E9A4E'), (6, 12))]
for c4, rr in CAN:
    s = ''
    for cx0, cx1, cy in [(-20, 330, -6), (1010, 1300, -6)]:
        x = cx0 + random.randrange(0, 10)
        while x < cx1:
            s += blob(x, cy + random.randrange(-10, 14, 2) - (rr[0] if rr[0] == 6 else 0) // 2, random.randrange(*rr, 2))
            x += random.randrange(20, 34, 2)
    x = 0
    while x < W:
        s += blob(x, -18, random.randrange(*rr, 2) // 2); x += random.randrange(30, 60, 2)
    A(L(c4, s))
for vx, Lh, d in [(300, 70, 4.2), (1030, 90, 5.0), (1262, 150, 4.6), (16, 130, 3.9)]:
    v1 = rect(vx, 0, 4, Lh) ; v2 = ''
    for k, yy in enumerate(range(20, Lh, 14)):
        v2 += rect(vx + (4 if k % 2 else -8), yy, 8, 4)
    A(f'<g>{L(CAN[1][0], v1)}{L(CAN[3][0], v2)}<animateTransform attributeName="transform" type="rotate" values="-2 {vx} 0;2 {vx} 0;-2 {vx} 0" dur="{d}s" repeatCount="indefinite"/></g>')

# 꽃 · 버섯
GP = {'g': '#6DBA3E', 'G': '#3F8A2E', 'd': '#2D6B26', 'F': '#FF9EC4', 'Y': '#FFD86B', 'M': '#E0533D', 'w': '#F6EBD9', 'B': '#9FD3FF'}
mush = [".MMMM.", "MwMMwM", "MMMMMM", "..ww..", "..ww.."]
flower = [".F.", "FYF", ".F.", ".g.", "gg."]
bflower = [".B.", "BYB", ".B.", ".g.", ".gg"]
A(runs(mush, 4, 104, 300, GP) + runs(mush, 3, 1100, 302, GP))
for fx, fl in ((300, flower), (520, bflower), (690, flower), (860, bflower), (1210, flower)): A(runs(fl, 4, fx, 296, GP))

# 밤 어둠막 (작은 소품까지 어둡게)
A(O((0, 0.06, 0.2, 0.1), f'<rect width="{W}" height="{H}" fill="#050A20"/>'))
A(f'<rect width="{W}" height="{H}" fill="url(#grid)"/>')
A(f'<rect width="{W}" height="{H}" fill="url(#glow)" shape-rendering="auto"/>')

# 반딧불 (밤에 밝게)
ff = ''
for _ in range(22):
    x, y = random.randrange(40, W-40, 4), random.randrange(150, 300, 4)
    d = random.uniform(2.4, 4.6); beg = random.uniform(0, 4); dx = random.choice([-16, -8, 8, 16]); dy = random.choice([-12, -8, 8])
    ff += (f'<g opacity="0"><animate attributeName="opacity" values="0;1;0.2;0" dur="{d:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/>'
           f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx} {dy};0 0" dur="{d*2:.1f}s" repeatCount="indefinite"/>'
           f'<rect x="{x-4}" y="{y-4}" width="12" height="12" fill="#E8FF8A" opacity="0.25"/><rect x="{x}" y="{y}" width="4" height="4" fill="#F6FFC0"/></g>')
A(O((0.15, 0.5, 1, 0.3), ff))

# 떨어지는 잎
LEAF = ["...LL", "..LLL", ".LLL.", "LLL..", "S...."]
for x0, dur, beg, col in [(200, 14, -2, '#7CC043'), (1120, 17, -9, '#86C94A'), (1180, 15, -5, '#F0A03C'), (60, 19, -14, '#7CC043'), (240, 16, -11, '#E0B44A')]:
    A(f'<g opacity="0.85"><g><animateTransform attributeName="transform" type="translate" '
      f'values="{x0} -10;{x0+40} 70;{x0-10} 160;{x0+30} 250;{x0} 310" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
      + runs(LEAF, 3, 0, 0, {'L': col, 'S': col}) + '</g></g>')

# 자라는 새싹 + 물방울 알림 핀
stages = [
    ["....", "....", "....", "....", "....", "....", ".gG.", ".dd.", "..d."],
    ["....", "....", "....", "....", "g..G", "gg.G", ".gGG", "..d.", "..d."],
    ["....", "....", "g..G", "gg.G", ".gGG", "g.dG", "gg.d", ".gd.", "..d."],
    [".FF.", "FYYF", ".FF.", "g.dG", "ggdG", ".gGG", "g.dG", "gg.d", "..d."],
]
gx, gb = 1064, 312
A(rect(gx - 4, gb - 4, 24, 4, '#6E4520'))
n = len(stages)
for i, st in enumerate(stages):
    vals = ';'.join('1' if j == i else '0' for j in range(n))
    kt = ';'.join(f'{j/n:.3f}' for j in range(n))
    A(f'<g opacity="{1 if i == 0 else 0}"><animate attributeName="opacity" values="{vals}" keyTimes="{kt}" calcMode="discrete" dur="8s" repeatCount="indefinite"/>'
      + runs(st, 4, gx, gb - 4 - len(st)*4, GP) + '</g>')
DROP = ["...B...", "..BBB..", ".BBBBB.", "BBwBBBB", "BwBBBBB", "BBBBBBB", ".BBBBB.", "..BBB.."]
A(f'<g transform="translate({gx-6} 222)">' + runs(DROP, 4, 0, 0, {'B': '#5DB8F0', 'w': '#FFFFFF'})
  + f'<animateTransform attributeName="transform" type="translate" values="{gx-6} 222;{gx-6} 214;{gx-6} 222" keyTimes="0;0.5;1" dur="1.4s" calcMode="discrete" repeatCount="indefinite"/></g>')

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
A('<g shape-rendering="crispEdges">' + word('Leafy', 334, 62, 8, '#B8F5CF', '#1A1235') + '</g>')

# ---------- 글 ----------
FONT = "'Segoe UI', 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', 'Helvetica Neue', Arial, sans-serif"
def txt(x, y, size, col, t, weight='400', ls='0'):
    common = f'x="{x}" font-size="{size}" font-weight="{weight}" letter-spacing="{ls}"'
    return (f'<text {common} y="{y+2}" dx="2" fill="#140F2A" fill-opacity="0.85">{t}</text>'
            f'<text {common} y="{y}" fill="{col}">{t}</text>')
A(f'<g font-family="{FONT}" shape-rendering="auto">'
  + txt(334, 176, 22, '#FFE3A3', 'SNAP · DIAGNOSE · GROW · CARE', '700', '2')
  + txt(334, 216, 20, '#F6EEF8', '사진 한 장으로 식물을 알아보고, AI로 진단하고, 때맞춰 챙겨 주는 서비스')
  + txt(334, 246, 20, '#F6EEF8', 'AI 식별 · 건강 진단 · 성장 일지 · 물주기 알림 · 맞춤 추천') + '</g>')
A(f'<g font-family="{FONT}" font-size="15" font-weight="600" shape-rendering="auto">'
  '<rect x="1046" y="34" width="196" height="34" rx="17" fill="#140F2A" fill-opacity="0.55" stroke="#FFE3A3" stroke-opacity="0.5"/>'
  '<text x="1144" y="56" text-anchor="middle" fill="#FFE3A3">Plant Care · Since 2025</text></g>')
A('</svg>')
open('banner.svg', 'w').write('\n'.join(out))
print(len('\n'.join(out)))
