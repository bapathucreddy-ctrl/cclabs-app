"""Render vertical Instagram Reels (1080x1920, 30 fps) into marketing/reels/.

Run:  python make_reels.py          (needs Pillow and the imageio-ffmpeg binary)

Each reel is a list of segments. Text sits in the top half so Instagram's
caption and buttons (bottom ~25%) never cover it. Reels without film audio are
silent on purpose: add a trending sound in the Instagram app when posting.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).parent
OUT = ROOT / "marketing" / "reels"
FILM = ROOT / "assets/aivs/film-web.mp4"
FFMPEG = (Path(sys.executable).parent / "Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe")
if not FFMPEG.exists():
    import imageio_ffmpeg
    FFMPEG = Path(imageio_ffmpeg.get_ffmpeg_exe())
W, H, FPS = 1080, 1920, 30
FONTS = Path(r"C:\Windows\Fonts")
SANS, SERIF = str(FONTS / "bahnschrift.ttf"), str(FONTS / "georgiai.ttf")
AMBER, GOLD, CREAM, BG = (243, 162, 62), (255, 193, 106), (242, 233, 221), (10, 9, 8)
VIDEO_TOP = 760          # where film footage sits (it is 1080x608 when fitted)
DISCLAIMER_LINES = ["AI-generated, fictional content. Characters and story are not real people or events.",
                    "© CC Creative Labs. All rights reserved. Do not reuse without permission."]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur] if cur else lines


def logo(size):
    im = Image.open(ROOT / "assets/brand/avatar.png").convert("RGBA").resize((size, size), Image.LANCZOS)
    px = im.load()
    for y in range(size):
        for x in range(size):
            r, g, b, a = px[x, y]
            if max(r, g, b) < 40:
                px[x, y] = (r, g, b, int(a * max(0, max(r, g, b) - 12) / 28))
    return im


def text_layer(kicker="", l1="", l2="", y=330, label="", foot="", top_shade=True):
    """Transparent overlay: brand bar, kicker, white line + gold serif line, optional label pill and footer."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if top_shade:
        sh = Image.new("L", (1, H))
        for yy in range(H):
            sh.putpixel((0, yy), int(215 * max(0.0, 1 - yy / 900) ** 1.3))
        im.paste(Image.new("RGBA", (W, H), BG + (255,)), (0, 0), sh.resize((W, H)))
    d = ImageDraw.Draw(im)
    im.alpha_composite(logo(70), (70, 140))
    d.text((156, 158), "CC Creative Labs", font=font(SANS, 34), fill=CREAM)
    if kicker:
        d.text((76, y), kicker, font=font(SANS, 30), fill=AMBER)
        y += 58
    for txt, fnt, col in ((l1, SANS, (255, 255, 255)), (l2, SERIF, GOLD)):
        if not txt:
            continue
        f = font(fnt, 88)
        for line in wrap(d, txt, f, W - 150):
            d.text((72, y), line, font=f, fill=col)
            y += 100
    if label:
        f = font(SANS, 28)
        tw = d.textlength(label, font=f)
        d.rounded_rectangle((70, VIDEO_TOP - 70, 70 + tw + 44, VIDEO_TOP - 22), 24, fill=AMBER)
        d.text((92, VIDEO_TOP - 62), label, font=f, fill=BG)
    if foot:
        f = font(SANS, 38)
        tw = d.textlength(foot, font=f)
        d.text(((W - tw) / 2, 1440), foot, font=f, fill=CREAM)
    # Disclaimer on every frame: AI-generated, fictional content; copyright notice.
    f = font(SANS, 27)
    for i, line in enumerate(DISCLAIMER_LINES):
        tw = d.textlength(line, font=f)
        d.text(((W - tw) / 2, 1624 + i * 36), line, font=f, fill=(190, 178, 162))
    return im


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    return im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))


def still_frame(path=None, fit=None, dim=.35, **text):
    """Full 1080x1920 frame: blurred cover background, optional fitted image card, text on top."""
    if path:
        src = Image.open(ROOT / path).convert("RGB")
        bg = ImageEnhance.Brightness(cover(src, W, H).filter(ImageFilter.GaussianBlur(28))).enhance(dim)
    else:
        bg = Image.new("RGB", (W, H), BG)
    bg = bg.convert("RGBA")
    if fit:
        card = Image.open(ROOT / fit).convert("RGB")
        if card.width / card.height > 1.9:   # wide spreadsheet: keep the first columns so text stays readable
            card = card.crop((0, 0, int(card.height * 1.7), card.height))
        s = min((W - 120) / card.width, 860 / card.height)
        card = card.resize((round(card.width * s), round(card.height * s)), Image.LANCZOS)
        x, y = (W - card.width) // 2, VIDEO_TOP + (608 - card.height) // 2 if card.height <= 608 else VIDEO_TOP - 40
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle((x + 10, y + 24, x + card.width + 10, y + card.height + 24), 24, fill=(0, 0, 0, 190))
        bg = Image.alpha_composite(bg, shadow.filter(ImageFilter.GaussianBlur(24)))
        mask = Image.new("L", card.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 18, fill=255)
        bg.paste(card, (x, y), mask)
    bg.alpha_composite(text_layer(**text))
    return bg.convert("RGB")


def run(args):
    r = subprocess.run([str(FFMPEG), "-hide_banner", "-loglevel", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr)


ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
       "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2"]


def seg_still(tmp, i, dur, img):
    png, mp4 = tmp / f"s{i}.png", tmp / f"s{i}.mp4"
    img.save(png)
    n = int(dur * FPS)
    run(["-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", str(png),
         "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo",
         "-vf", f"scale=2160:3840,zoompan=z='1+0.05*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}",
         "-shortest"] + ENC + [str(mp4)])
    return mp4


def seg_clip(tmp, i, start, dur, audio, **text):
    png, mp4 = tmp / f"o{i}.png", tmp / f"s{i}.mp4"
    text_layer(**text).save(png)
    fc = (f"[0:v]fps={FPS},split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=28:2,eq=brightness=-0.28[bg];"
          f"[b]scale={W}:-2[fg];[bg][fg]overlay=0:{VIDEO_TOP}[v1];[v1][1:v]overlay=0:0,format=yuv420p[v]")
    a = (["-map", "0:a", "-af", f"afade=t=in:d=0.25,afade=t=out:st={dur - 0.3:.2f}:d=0.3"] if audio
         else ["-map", "2:a"])
    extra = [] if audio else ["-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo"]
    run(["-ss", str(start), "-t", str(dur), "-i", str(FILM), "-loop", "1", "-t", str(dur), "-i", str(png)] + extra
        + ["-filter_complex", fc, "-map", "[v]"] + a + ["-t", str(dur)] + ENC + [str(mp4)])
    return mp4


END = dict(kicker="LINK IN BIO", top_shade=False)

REELS = {
    # 1. Hook with the most striking footage, then explain how it was made.
    "01-ai-film-teaser": dict(audio=True, segs=[
        ("clip", 33, 3.2, dict(kicker="MADE WITH AI", l1="This scene was", l2="generated with AI.", label="AI FOOTAGE")),
        ("clip", 68, 3.0, dict(kicker="NO SET. NO CAMERA.", l1="Same cast,", l2="every single shot.")),
        ("clip", 86, 3.0, dict(kicker="STEP 1 · CC PREVIS", l1="Planned shot by shot", l2="from the screenplay.")),
        ("clip", 118, 3.0, dict(kicker="STEP 2 · CC AIVS", l1="Generated as", l2="realistic footage.")),
        ("clip", 153, 3.0, dict(kicker="STEP 3 · CC AFX", l1="Finished with", l2="AI visual effects.")),
        ("still", 3.0, dict(path="assets/aivs/film-poster.jpg", fit="assets/aivs/film-poster.jpg", l1="Watch the full film", l2="cclabs.space", foot="AI filmmaking · Hyderabad · Bengaluru", **END)),
    ]),
    # 2. Storyboard frame, then the generated footage from the same scene.
    "02-storyboard-to-screen": dict(audio=False, segs=[
        ("still", 2.4, dict(path="assets/previs/still-p09-00.jpg", fit="assets/previs/still-p09-00.jpg", kicker="SCENE 39", l1="It starts as", l2="a storyboard…", label="STORYBOARD")),
        ("clip", 20, 2.6, dict(kicker="SCENE 39", l1="…and becomes", l2="AI footage.", label="FINAL FILM")),
        ("still", 2.2, dict(path="assets/previs/still-p10-03.jpg", fit="assets/previs/still-p10-03.jpg", kicker="VFX SHOT 2J", l1="Planned in", l2="pre-production…", label="STORYBOARD")),
        ("clip", 132, 2.6, dict(kicker="VFX SHOT 2J", l1="…delivered on", l2="screen.", label="FINAL FILM")),
        ("still", 2.2, dict(path="assets/previs/page-17.jpg", fit="assets/previs/page-17.jpg", kicker="ALSO GENERATED", l1="Shot lists, budgets", l2="and call sheets.")),
        ("still", 3.0, dict(path="assets/aivs/hero-poster.jpg", l1="Script to screen", l2="with CC Film OS.", foot="cclabs.space/film-os", **END)),
    ]),
    # 3. Free resource reel: saves and shares drive reach.
    "03-free-film-templates": dict(audio=False, segs=[
        ("still", 2.4, dict(path="assets/aivs/frame-088.jpg", kicker="SAVE THIS FOR YOUR NEXT SHOOT", l1="6 free film", l2="templates.", foot="Excel · PDF · Word")),
        ("still", 1.8, dict(path="assets/aivs/frame-088.jpg", fit="marketing/src/tpl-call-sheet.png", kicker="01", l1="Call sheet")),
        ("still", 1.8, dict(path="assets/aivs/frame-088.jpg", fit="marketing/src/tpl-shot-list.png", kicker="02", l1="Shot list")),
        ("still", 1.8, dict(path="assets/aivs/frame-088.jpg", fit="marketing/src/tpl-storyboard.png", kicker="03", l1="Storyboard")),
        ("still", 1.8, dict(path="assets/aivs/frame-088.jpg", fit="marketing/src/tpl-breakdown.png", kicker="04", l1="Script breakdown")),
        ("still", 1.8, dict(path="assets/aivs/frame-088.jpg", fit="marketing/src/tpl-budget.png", kicker="05", l1="Film budget")),
        ("still", 1.8, dict(path="assets/aivs/frame-088.jpg", fit="marketing/src/tpl-resume.png", kicker="06 · BONUS", l1="ATS resume")),
        ("still", 3.0, dict(path="assets/aivs/frame-088.jpg", l1="Download free,", l2="no sign-up.", foot="cclabs.space/templates", **END)),
    ]),
}


def render(name, spec):
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        parts = []
        for i, s in enumerate(spec["segs"]):
            if s[0] == "clip":
                parts.append(seg_clip(tmp, i, s[1], s[2], spec["audio"], **s[3]))
            else:
                parts.append(seg_still(tmp, i, s[1], still_frame(**s[2])))
        lst = tmp / "list.txt"
        lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")
        out = OUT / f"{name}.mp4"
        run(["-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(out)])
        # cover image for the reel grid (first segment's look)
        still_frame(**(spec["segs"][-1][2] if spec["segs"][0][0] == "clip" else spec["segs"][0][2])).save(OUT / f"{name}-cover.jpg", quality=88)
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1:]
    for k, v in REELS.items():
        if not only or k in only:
            p = render(k, v)
            print(p.name, round(p.stat().st_size / 1e6, 1), "MB")
