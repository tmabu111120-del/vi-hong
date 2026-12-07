"""Vẽ biểu tượng Ví Hồng: nền hồng pastel, chiếc nhẫn tròn trơn vàng, vài đốm lấp lánh.
Chạy: python3 tools/make_icons.py  (từ thư mục app)"""
from PIL import Image, ImageDraw, ImageFilter
import os

S = 1024
OUT = os.path.join(os.path.dirname(__file__), '..', 'icons')
os.makedirs(OUT, exist_ok=True)


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def base():
    # Nền chuyển màu chéo hồng nhạt -> hồng đậm
    bg = Image.new('RGB', (S, S))
    top, bot = (252, 206, 220), (232, 134, 159)
    px = bg.load()
    for y in range(S):
        for x in range(S):
            px[x, y] = lerp(top, bot, (x + y) / (2 * S))
    img = bg.convert('RGBA')

    # Bóng mờ dưới nhẫn
    sh = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((300, 700, 724, 790), fill=(150, 60, 90, 90))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(28)))

    # Nhẫn vàng: vòng elip dày, tô chuyển màu vàng
    ring_mask = Image.new('L', (S, S), 0)
    d = ImageDraw.Draw(ring_mask)
    d.ellipse((262, 330, 762, 760), fill=255)
    d.ellipse((350, 412, 674, 690), fill=0)
    gold = Image.new('RGBA', (S, S))
    gp = gold.load()
    for y in range(S):
        t = (y - 330) / 430
        c = lerp((255, 236, 160), (214, 158, 40), max(0, min(1, t)))
        for x in range(S):
            gp[x, y] = c + (255,)
    img.paste(gold, (0, 0), ring_mask)

    # Ánh sáng trên mặt nhẫn
    hl = Image.new('RGBA', (S, S), (255, 255, 255, 0))
    ImageDraw.Draw(hl).arc((292, 352, 732, 738), start=200, end=300, fill=(255, 255, 255, 200), width=22)
    img.alpha_composite(hl.filter(ImageFilter.GaussianBlur(6)))

    dm = ImageDraw.Draw(img)

    # Đốm lấp lánh
    def sparkle(cx, cy, r):
        dm.polygon([(cx, cy - r), (cx + r * .22, cy - r * .22), (cx + r, cy), (cx + r * .22, cy + r * .22),
                    (cx, cy + r), (cx - r * .22, cy + r * .22), (cx - r, cy), (cx - r * .22, cy - r * .22)],
                   fill=(255, 255, 255, 235))
    sparkle(745, 270, 58)
    sparkle(285, 250, 34)
    sparkle(790, 560, 26)
    return img


big = base()
for size, name in [(180, 'icon-180.png'), (192, 'icon-192.png'), (512, 'icon-512.png'), (1024, 'icon-1024.png')]:
    big.convert('RGB').resize((size, size), Image.LANCZOS).save(os.path.join(OUT, name), optimize=True)

# Bản "maskable" cho Android: thu nhỏ hình vào vùng an toàn giữa
m = Image.new('RGB', (S, S), (240, 168, 188))
m.paste(big.convert('RGB').resize((820, 820), Image.LANCZOS), (102, 102))
m.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, 'icon-maskable-512.png'), optimize=True)
print('ok')
