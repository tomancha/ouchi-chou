# アイコンを作る：うすい緑の背景に、ロコの顔（ドット絵）と、右下に家の印
from pathlib import Path
from PIL import Image, ImageDraw

P = {'o': '#3a2418', 'b': '#c98f5a', 'r': '#D97757', 'p': '#ef8f8f', 'e': '#2a1c14',
     'w': '#ffffff', 'm': '#f1d3b2', 'n': '#8a5a3a'}
FACE = [
    '...oo......oo...',
    '..obbo.rr.obbo..',
    '..obpbo.r.obpbo.',
    '...obbbbbbbbbo..',
    '..obbbbbbbbbbbo.',
    '..obbbbbbbbbbbo.',
    '..obewbbbbewbbo.',
    '..obeebbbbeebbo.',
    '..opbbbbbbbbbpo.',
    '...obbbbbbbbbo..',
    '...ommmmmmmmo...',
    '..ommnmmmmnmo...',
    '..ommmmmmmmmo...',
    '..ommmoooommo...',
    '...ommmmmmmo....',
    '....oooooooo....']
# 家の印（g=緑の屋根と壁、w=白の窓、d=戸）
HOUSE = [
    '...g...',
    '..ggg..',
    '.ggggg.',
    'ggggggg',
    '.gwgdg.',
    '.gwgdg.',
    '.ggggg.']
HP = {'g': '#197a4b', 'w': '#ffffff', 'd': '#e6f5ec'}

GRID = 26  # 全体のマスの数
def draw(size):
    s = size / GRID
    img = Image.new('RGB', (size, size), '#e6f5ec')
    d = ImageDraw.Draw(img)
    def px(x, y, c):
        d.rectangle([round(x * s), round(y * s), round((x + 1) * s) - 1, round((y + 1) * s) - 1], fill=c)
    ox, oy = 4, 3
    for y, row in enumerate(FACE):
        for x, c in enumerate(row):
            if c in P:
                px(ox + x, oy + y, P[c])
    hx, hy = 16, 16
    # 家のまわりに白いふち
    for y, row in enumerate(HOUSE):
        for x, c in enumerate(row):
            if c != '.':
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        px(hx + x + dx, hy + y + dy, '#ffffff')
    for y, row in enumerate(HOUSE):
        for x, c in enumerate(row):
            if c in HP:
                px(hx + x, hy + y, HP[c])
    return img

out = Path(__file__).parent / 'icons'
out.mkdir(exist_ok=True)
for name, size in [('apple-touch-icon.png', 180), ('icon-192.png', 192), ('icon-512.png', 512)]:
    big = draw(GRID * 40).resize((size, size), Image.NEAREST)
    big.save(out / name)
print('ok')
