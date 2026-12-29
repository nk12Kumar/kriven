"""Site hero: three windows, tuned for a 1120px column.

Run: python tools/hero.py
Different from the profile README's hero on purpose — that one has to work at
830px inside GitHub's column, this one at full page width.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(r"C:\Users\Neeraj Kumar N\Downloads\gitprofile\assets\projects")
W, H = 1600, 520
BORDER = "#1b2740"


def cover(img, size):
    tw, th = size
    s = max(tw / img.width, th / img.height)
    r = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    l = (r.width - tw) // 2
    t = (r.height - th) // 2
    return r.crop((l, t, l + tw, t + th))


def rounded(img, radius):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=radius, fill=255)
    out = img.convert("RGBA")
    out.putalpha(m)
    return out


def card(canvas, src, box, radius=18):
    x, y, w, h = box
    shot = rounded(cover(Image.open(src).convert("RGB"), (w, h)), radius)
    sh = Image.new("RGBA", (w + 90, h + 90), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([45, 45, w + 45, h + 45], radius=radius, fill=(0, 0, 0, 225))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)), (x - 45, y - 28))
    canvas.alpha_composite(shot, (x, y))
    ImageDraw.Draw(canvas).rounded_rectangle([x, y, x + w - 1, y + h - 1], radius=radius, outline=BORDER, width=2)


def main():
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    grad = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(grad)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=(round(11 - 6 * t), round(20 - 13 * t), round(35 - 22 * t), 255))
    canvas.alpha_composite(grad)

    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, W, 40):
        gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 8))
    for y in range(0, H, 40):
        gd.line([(0, y), (W, y)], fill=(255, 255, 255, 8))
    canvas.alpha_composite(grid)

    card(canvas, SRC / "factooooo.webp", (10, 168, 520, 312))
    card(canvas, SRC / "yazh.webp", (1070, 168, 520, 312))
    card(canvas, SRC / "cachyos.webp", (400, 40, 800, 440), radius=22)

    out = ROOT / "assets" / "hero.png"
    canvas.save(out, "PNG", optimize=True)
    print("  assets/hero.png", out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
