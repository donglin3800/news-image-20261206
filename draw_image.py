"""Draw the 6 December 2026 world-news broadsheet (1024x1024 PNG).

Original flat-illustration front page rendered with Pillow. Run once:
    python3 draw_image.py
writes entry.png beside this file. The shipped program (main.py) only
copies that PNG to the output directory; it never runs this script.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 239, 221)
INK = (20, 33, 61)
RED = (193, 39, 45)
NAVY = (22, 50, 79)
SEA = (16, 42, 66)
SKY = (214, 226, 232)
OCHRE = (217, 164, 65)
BROWN = (122, 84, 52)
GREY = (90, 96, 104)
LIGHT = (245, 240, 224)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centre(draw, y, text, fnt, fill):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


def left(draw, x, y, text, fnt, fill):
    draw.text((x, y), text, font=fnt, fill=fill, anchor="la")


def block(draw, x, y, w, h, fill, outline=INK, width=3, radius=6):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=radius,
                           fill=fill, outline=outline, width=width)


def flame(draw, cx, base, s):
    """A stylised flame: layered triangles in yellow, orange, red."""
    draw.polygon([(cx - s, base), (cx, base - 2.1 * s), (cx + s, base)],
                 fill=(230, 90, 20))
    draw.polygon([(cx - 0.62 * s, base), (cx, base - 1.5 * s),
                  (cx + 0.62 * s, base)], fill=(245, 170, 30))
    draw.polygon([(cx - 0.32 * s, base), (cx, base - 0.9 * s),
                  (cx + 0.32 * s, base)], fill=(250, 225, 90))


def smoke(draw, cx, top, s):
    for i, r in enumerate((0.9, 1.15, 1.4)):
        draw.ellipse([cx - s * r, top + i * s * 0.7,
                      cx + s * r, top + i * s * 0.7 + s * 1.1],
                     fill=(120, 122, 126))
    draw.ellipse([cx - s * 1.5, top - s * 0.5, cx + s * 1.5, top + s * 0.6],
                 fill=(150, 150, 148))


def tanker(draw, x, y, w, h):
    """A small oil tanker silhouette with a burning deck."""
    draw.rectangle([x, y, x + w, y + h], fill=(13, 27, 42))
    draw.rectangle([x, y + h - 8, x + w, y + h], fill=(150, 40, 32))
    draw.rectangle([x + w * 0.68, y - 26, x + w * 0.86, y], fill=(13, 27, 42))
    draw.rectangle([x + w * 0.72, y - 38, x + w * 0.82, y - 26],
                   fill=(193, 39, 45))
    draw.rectangle([x + w * 0.10, y - 16, x + w * 0.30, y], fill=(13, 27, 42))


def draw_hormuz(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SEA)
    draw.ellipse([x + w - 78, y + 10, x + w - 18, y + 70], fill=(245, 200, 90))
    for i in range(5):
        yy = y + h - 34 - i * 7
        draw.line([x + 14, yy, x + w - 14, yy], fill=(38, 84, 120), width=3)
    tanker(draw, x + 36, y + h - 78, 120, 34)
    tanker(draw, x + 210, y + h - 66, 96, 28)
    tanker(draw, x + 350, y + h - 84, 132, 36)
    flame(draw, x + 96, y + h - 78, 22)
    flame(draw, x + 258, y + h - 66, 17)
    flame(draw, x + 416, y + h - 84, 24)
    smoke(draw, x + 96, y + 18, 16)
    smoke(draw, x + 416, y + 8, 14)


def draw_mine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(238, 214, 160))
    draw.polygon([(x, y + h), (x + 150, y + 12), (x + 300, y + h)],
                 fill=(176, 128, 74))
    draw.polygon([(x + 210, y + h), (x + 360, y + 26), (x + w, y + h)],
                 fill=(146, 102, 58))
    draw.ellipse([x + w - 64, y + 12, x + w - 20, y + 56], fill=(245, 200, 90))
    bx, by = x + w - 150, y + h - 88
    draw.line([bx, by + 76, bx + 18, by], fill=INK, width=6)
    draw.line([bx + 52, by + 76, bx + 34, by], fill=INK, width=6)
    draw.line([bx, by + 20, bx + 52, by + 20], fill=INK, width=5)
    draw.line([bx + 8, by + 52, bx + 44, by + 52], fill=INK, width=4)
    draw.ellipse([bx + 16, by - 12, bx + 36, by + 8], outline=INK, width=4)
    draw.rectangle([x + 22, y + h - 30, x + 96, y + h - 6], fill=(90, 70, 50))
    draw.rectangle([x + 108, y + h - 22, x + 168, y + h - 6], fill=(70, 58, 44))


def draw_tunnel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(148, 158, 140))
    draw.polygon([(x, y + h), (x + 90, y + 8), (x + 210, y + h)],
                 fill=(110, 122, 104))
    draw.polygon([(x + 260, y + h), (x + 380, y + 20), (x + w, y + h)],
                 fill=(126, 138, 120))
    cx, cy = x + w // 2, y + h - 6
    draw.pieslice([cx - 95, cy - 70, cx + 95, cy + 70], 180, 360,
                  fill=(12, 14, 18))
    draw.ellipse([cx - 58, cy - 52, cx + 58, cy + 8], fill=(245, 140, 30))
    draw.ellipse([cx - 36, cy - 34, cx + 36, cy + 8], fill=(250, 210, 80))
    draw.rectangle([cx - 48, cy - 22, cx + 48, cy - 4], fill=(20, 33, 61))
    for i in range(3):
        draw.rectangle([cx - 36 + i * 25, cy - 18, cx - 24 + i * 25, cy - 8],
                       fill=(245, 240, 224))
    draw.polygon([(cx - 150, y + h), (cx - 84, cy - 2), (cx - 52, cy - 2),
                  (cx - 110, y + h)], fill=(60, 62, 66))
    draw.polygon([(cx + 150, y + h), (cx + 84, cy - 2), (cx + 52, cy - 2),
                  (cx + 110, y + h)], fill=(60, 62, 66))
    for i in range(4):
        yy = y + h - 8 - i * 4
        draw.line([cx - 6, yy, cx + 6, yy], fill=(245, 240, 224), width=3)


def draw_doha(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + 24, y + 10, x + 62, y + 48], fill=(245, 200, 90))
    base = y + h
    for bx, bw, bh, col in ((0, 62, 56, (38, 84, 120)),
                            (70, 44, 70, (22, 50, 79)),
                            (122, 70, 46, (70, 110, 130)),
                            (200, 40, 76, (22, 50, 79)),
                            (248, 58, 50, (38, 84, 120)),
                            (314, 46, 62, (70, 110, 130)),
                            (368, 62, 44, (22, 50, 79))):
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=col)
    draw.polygon([(x + 200, base - 76), (x + 220, base - 82),
                  (x + 240, base - 76)], fill=(193, 39, 45))
    draw.rectangle([x + 330, base - 30, x + 352, base - 8], fill=(193, 39, 45))
    for i, col in enumerate(((193, 39, 45), (22, 50, 79), (217, 164, 65),
                             (38, 84, 120))):
        fx = x + 24 + i * 26
        draw.line([fx, base - 52, fx, base - 26], fill=INK, width=3)
        draw.polygon([(fx, base - 52), (fx + 18, base - 47), (fx, base - 42)],
                     fill=col)


def draw_gambia(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(222, 232, 200))
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=(96, 148, 74))
    draw.ellipse([x + 22, y + 12, x + 62, y + 52], fill=(245, 200, 90))
    cx = x + w // 2
    draw.ellipse([cx - 62, y + 34, cx + 62, y + 62], fill=(150, 152, 154))
    draw.rectangle([cx - 62, y + 48, cx + 62, y + h - 34], fill=(120, 124, 128))
    draw.ellipse([cx - 62, y + h - 48, cx + 62, y + h - 20],
                 fill=(150, 152, 154))
    draw.line([cx - 62, y + 48, cx - 62, y + h - 34], fill=INK, width=3)
    draw.line([cx + 62, y + 48, cx + 62, y + h - 34], fill=INK, width=3)
    for mx, my, col in ((cx - 96, y + 6, (193, 39, 45)),
                        (cx + 88, y + 12, (38, 84, 120)),
                        (cx - 40, y + 2, (217, 164, 65)),
                        (cx + 34, y + 18, (96, 148, 74))):
        draw.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=col,
                     outline=INK, width=2)
    for mx, col in ((x + 36, (193, 39, 45)), (x + 66, (38, 84, 120)),
                    (x + w - 66, (217, 164, 65)), (x + w - 36, (96, 148, 74))):
        draw.ellipse([mx - 8, y + h - 26, mx + 8, y + h - 10], fill=col,
                     outline=INK, width=2)


def panel(draw, x, y, w, h, scene, headline, sub, head_size=30, sub_size=20):
    block(draw, x, y, w, h, LIGHT)
    scene(draw, x + 4, y + 4, w - 8, 104 if h > 230 else 84)
    hy = y + 116 if h > 230 else y + 96
    size = head_size
    f_head = font(SANS_B, size)
    lines = wrap(draw, headline, f_head, w - 28)
    while len(lines) > 1 and size > 20:
        size -= 1
        f_head = font(SANS_B, size)
        lines = wrap(draw, headline, f_head, w - 28)
    for ln in lines:
        left(draw, x + 14, hy, ln, f_head, INK)
        hy += size + 6
    f_sub = font(SANS, sub_size)
    for ln in wrap(draw, sub, f_sub, w - 28):
        left(draw, x + 14, hy + 2, ln, f_sub, (52, 58, 70))
        hy += sub_size + 5


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    centre(d, 34, "THE WORLD IN ONE DAY", font(SERIF_B, 56), INK)
    d.line([28, 112, W - 28, 112], fill=INK, width=3)
    centre(d, 122, "SUNDAY  •  6 DECEMBER 2026", font(SANS_B, 34), RED)
    centre(d, 162, "Sources: Press TV · AP · CCTV / Xinhua · QNA · Reuters",
           font(SANS, 15), (110, 100, 80))

    # Lead story: Hormuz tankers.
    lx, ly, lw, lh = 28, 192, 968, 286
    block(d, lx, ly, lw, lh, LIGHT)
    draw_hormuz(d, lx + 4, ly + 4, lw - 8, 158)
    left(d, lx + 16, ly + 172, "FIVE TANKERS ABLAZE IN HORMUZ",
         font(SANS_B, 42), INK)
    f = font(SANS, 22)
    sy = ly + 224
    for ln in wrap(d, "Iran's Revolutionary Guard says five tankers exploded "
                   "and burned east of the strait — claim unverified; UK "
                   "agency reports three vessels struck.", f, lw - 32):
        left(d, lx + 16, sy, ln, f, (52, 58, 70))
        sy += 27

    # Second row: Pakistan mine, Fujian tunnel fire.
    panel(d, 28, 492, 472, 246, draw_mine,
          "REKO DIQ SIEGE ENDS: 8 DEAD",
          "Militants stormed Barrick's Reko Diq copper-gold camp in "
          "Balochistan; seven gunmen and a soldier also killed.",
          head_size=29, sub_size=19)
    panel(d, 524, 492, 472, 246, draw_tunnel,
          "26 DEAD IN FUJIAN TUNNEL FIRE",
          "A truck blaze trapped vehicles in the Jikeng tunnel on the "
          "Shenyang–Haikou expressway; the toll kept rising.",
          head_size=28, sub_size=19)

    # Third row: Doha Forum, Gambia votes.
    panel(d, 28, 750, 472, 212, draw_doha,
          "DOHA FORUM CLOSES",
          "126 nations end two days on 'Redefining Global Trust'; final "
          "sessions take up Yemen and Libya.",
          head_size=29, sub_size=19)
    panel(d, 524, 750, 472, 212, draw_gambia,
          "GAMBIA VOTES, RESULTS DUE TONIGHT",
          "Barrow seeks a third term; 1.15m voters cast marbles into drums.",
          head_size=27, sub_size=19)

    # Footer ticker.
    d.rectangle([28, 970, 996, 1002], fill=INK)
    centre(d, 974, "ALSO: Trump names Waltz press secretary from Jan 1  •  "
                   "Sixers win third WBBL title",
           font(SANS_B, 17), (245, 240, 224))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
