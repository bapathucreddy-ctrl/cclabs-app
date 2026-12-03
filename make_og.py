"""Make 1200x630 social share images (Open Graph / X cards) into assets/og/.

Run:  python make_og.py     (needs Pillow)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = Path(__file__).parent
OUT = ROOT / "assets" / "og"
W, H = 1200, 630
FONTS = Path(r"C:\Windows\Fonts")
SANS, SERIF = str(FONTS / "bahnschrift.ttf"), str(FONTS / "georgiai.ttf")
AMBER, GOLD, CREAM = (243, 162, 62), (255, 193, 106), (242, 233, 221)

CARDS = {
    "home": ("aivs/film-poster.jpg", "AI FILMMAKING OS  ·  APPS  ·  CAREERS", "Ideas visualized.", "Stories realized."),
    "film-os": ("aivs/frame-088.jpg", "CC FILM OS  ·  PREVIS  ·  AIVS  ·  AFX", "Script to screen,", "in one AI system."),
    "previs": ("previs/still-p09-00.jpg", "PREVIS  ·  13 AI PRE-PRODUCTION SERVICES", "AI pre-production,", "frame by frame."),
    "aivs": ("aivs/hero-poster.jpg", "AIVS  ·  AI VIRTUAL STUDIO", "Realistic AI video,", "directed shot by shot."),
    "afx": ("previs/still-p10-03.jpg", "AFX  ·  AI VISUAL EFFECTS", "The impossible shot,", "on schedule."),
    "saas": ("aivs/frame-035.jpg", "CC LABS  ·  APP AND WEB DEVELOPMENT", "We build it.", "We keep it running."),
    "projects": ("aivs/frame-120.jpg", "LIVE PROJECTS", "The Vivaha Stories", "and Artist Now."),
    "consultancy": ("aivs/frame-070.jpg", "CC CONSULTANCY  ·  JOB SEARCH SUPPORT", "Resumes, 100 applications", "a day, interview prep."),
    "templates": ("previs/still-p09-02.jpg", "FREE TEMPLATES  ·  EXCEL  ·  PDF  ·  WORD", "Call sheet, shot list,", "storyboard and more."),
    "ai-filmmaking": ("previs/still-p10-03.jpg", "GUIDE  ·  AI FILMMAKING", "Pre-production, AI video", "and VFX, explained."),
}


def trim_letterbox(im, thresh=14):
    """Drop near-black rows at the top and bottom (letterbox bars)."""
    g = im.convert("L").resize((64, im.height))
    rows = [sum(g.getpixel((x, y)) for x in range(64)) / 64 for y in range(im.height)]
    top = next((y for y, v in enumerate(rows) if v > thresh), 0)
    bot = next((y for y, v in enumerate(reversed(rows)) if v > thresh), 0)
    return im.crop((0, top, im.width, im.height - bot)) if im.height - top - bot > im.height * .5 else im


def cover(im):
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


def logo(size):
    """Brand avatar with its black background keyed out."""
    im = Image.open(ROOT / "assets/brand/avatar.png").convert("RGBA").resize((size, size), Image.LANCZOS)
    px = im.load()
    for y in range(size):
        for x in range(size):
            r, g, b, a = px[x, y]
            m = max(r, g, b)
            if m < 40:
                px[x, y] = (r, g, b, int(a * max(0, m - 12) / 28))
    return im


def make(key, src, kicker, l1, l2):
    bg = cover(trim_letterbox(Image.open(ROOT / "assets" / src).convert("RGB")))
    bg = ImageEnhance.Brightness(bg).enhance(.72)
    # left-to-right dark gradient for legibility, plus a soft bottom fade
    shade = Image.new("L", (W, H))
    sd = shade.load()
    for x in range(W):
        lx = max(0.0, 1 - x / 980) ** 1.4
        for y in range(H):
            by = max(0.0, (y - 380) / 250) ** 2
            sd[x, y] = int(255 * min(.9, .25 + .6 * lx + .35 * by))
    bg = Image.composite(Image.new("RGB", (W, H), (8, 7, 6)), bg, shade).convert("RGBA")
    bg.alpha_composite(logo(76), (64, 52))

    d = ImageDraw.Draw(bg)
    f = lambda p, s: ImageFont.truetype(p, s)
    d.text((158, 70), "CC Creative Labs", font=f(SANS, 31), fill=CREAM)
    d.text((66, 262), kicker, font=f(SANS, 22), fill=AMBER)
    size = 70
    while d.textlength(max(l1, l2, key=len), font=f(SANS, size)) > 1060 and size > 48:
        size -= 2
    d.text((62, 300), l1, font=f(SANS, size), fill=(255, 255, 255))
    d.text((64, 300 + size + 14), l2, font=f(SERIF, size), fill=GOLD)
    d.rectangle((64, 552, 136, 554), fill=AMBER)
    d.text((156, 538), "cclabs.space", font=f(SANS, 24), fill=(217, 205, 189))

    out = OUT / f"{key}.jpg"
    bg.convert("RGB").save(out, "JPEG", quality=86, optimize=True, progressive=True)
    return out


def resume_card():
    """16:9 card image for the resume template: a paper resume on a warm dark desk."""
    cw, ch = 1280, 720
    im = Image.new("RGB", (cw, ch), (16, 14, 12))
    d = ImageDraw.Draw(im)
    for r in range(520, 0, -8):  # soft amber glow behind the page
        a = int(34 * (1 - r / 520))
        d.ellipse((cw / 2 - r * 1.6, ch / 2 - r, cw / 2 + r * 1.6, ch / 2 + r), fill=(16 + a, 14 + a // 2, 12))
    px, py, pw = 330, 70, 620
    page = Image.new("RGB", (pw, 900), (252, 250, 246))
    p = ImageDraw.Draw(page)
    f = lambda path, s: ImageFont.truetype(path, s)
    ink, grey, line, amb = (20, 17, 14), (110, 100, 88), (225, 217, 206), (168, 101, 37)
    p.text((48, 44), "Your Name", font=f(SANS, 40), fill=ink)
    p.text((48, 96), "Target role  ·  Hyderabad  ·  +91 00000 00000  ·  you@email.com", font=f(SANS, 15), fill=grey)
    y = 140
    for head, rows in (("SUMMARY", [470, 520, 300]), ("SKILLS", [500]), ("EXPERIENCE", [360, 480, 440, 0, 340, 470, 410]), ("EDUCATION", [380])):
        p.line((48, y, pw - 48, y), fill=line, width=2)
        p.text((48, y + 14), head, font=f(SANS, 15), fill=amb)
        y += 46
        for w in rows:
            if w:
                p.rounded_rectangle((48, y, 48 + w, y + 9), 4, fill=(205, 197, 186))
            y += 22
        y += 14
    shadow = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).polygon([(px + 40, py + 30), (px + pw + 50, py + 62), (px + pw, ch + 60), (px - 10, ch + 60)], fill=(0, 0, 0, 170))
    from PIL import ImageFilter
    im = Image.alpha_composite(im.convert("RGBA"), shadow.filter(ImageFilter.GaussianBlur(26))).convert("RGB")
    rot = page.convert("RGBA").rotate(-3, expand=True, resample=Image.BICUBIC)
    im.paste(rot, (px - 20, py - 10), rot)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((px + pw - 150, 90, px + pw + 40, 136), 23, fill=AMBER)
    d.text((px + pw - 128, 101), "ATS-READY", font=f(SANS, 21), fill=(20, 17, 14))
    out = ROOT / "assets/templates/ats-resume-preview.jpg"
    im.save(out, "JPEG", quality=86, optimize=True, progressive=True)
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    print(resume_card().name)
    for k, v in CARDS.items():
        p = make(k, *v)
        print(p.name, p.stat().st_size // 1024, "KB")
