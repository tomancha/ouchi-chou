# アイコンを作る：うすい緑の背景に、ロコの顔（ビーバーのドット絵）と、右下に家の印
from pathlib import Path
from PIL import Image, ImageDraw

P = {'k': '#3a2418', 'b': '#b57a48', 'n': '#8a5a3a', 'm': '#f1d3b2', 't': '#fffaf0',
     'p': '#ef8f8f', 'e': '#2a1c14', 'w': '#ffffff'}
FACE = [
    '..kk.......kk..',
    '.kbbkkkkkkkbbk.',
    '.kbnbbbbbbbnbk.',
    '..kbbbbbbbbbk..',
    '.kbbbbbbbbbbbk.',
    '.kbbbbbbbbbbbk.',
    '.kbbewbbbewbbk.',
    '.kbbeebbbeebbk.',
    '.kbbbbkkkbbbbk.',
    'kbpmmmkkkmmmpbk',
    'kbmmmmmkmmmmmbk',
    'kbmmkkkkkkkmmbk',
    '.kmmkttnttkmmk.',
    '.kkmkttnttkmkk.',
    '...kkttnttkk...',
    '....kkkkkkk....']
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
    big = draw(GRID * 40).resize((size, size), Image.BOX)
    big.save(out / name)
print('ok')
