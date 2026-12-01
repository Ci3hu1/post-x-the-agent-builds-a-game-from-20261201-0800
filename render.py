#!/usr/bin/env python3
"""Render the "Becak Rush" video for the make.fun bounty
post-x-the-agent-builds-a-game-from-20261201-0800.

Creative (decided in the build session): a 30-second 16:9 clip in three
beats. (1) 0-12 s, the prompt and the agent working: the ONE prompt types
itself onto the screen, then a terminal shows the real commands this
session ran to build the game (kit download, repo create, gameplay capture)
with their real output. (2) 12-26 s, the finished game running for real:
14 seconds of the actual Playwright recording of becak-rush.html playing
itself (seed 7, autopilot), with caption bars. (3) 26-30 s, the call to
play it and build on make.fun. The press-pack referral end card closes the
video over its last 2.5 s with referral code cc7tcnw6 typed in.

Everything here is rendered by commands run in this session: PIL frames
for beats 1 and 3, the real gameplay recording for beat 2, ffmpeg to
assemble. AI video generation is unavailable (403), so no generated video
is used anywhere.

Usage:
  python3 render.py --out becak-rush-v1.mp4 \
      --gameplay .work/gameplay-raw.webm \
      --card .work/card-16x9.webm --badge .work/badge-16x9.png \
      --font-mono .work/JetBrainsMono-Bold.ttf --code cc7tcnw6
"""

import argparse
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
FPS = 30

INK = (22, 17, 26)
PANEL = (40, 30, 46)
PANEL_EDGE = (96, 64, 94)
MAGENTA = (196, 28, 131)
WHITE = (255, 255, 255)
MUTED = (186, 169, 182)
AMBER = (255, 176, 0)
GREEN = (61, 220, 132)

PROMPT = ("Build a tiny browser game where a becak driver weaves through "
          "Jakarta rush-hour traffic on Jalan Sudirman at 17:40, dodging "
          "41 angkot to collect rupiah coins.")
INTRO_LEN = 12.0
GAME_LEN = 14.0
OUTRO_LEN = 4.0
TOTAL = INTRO_LEN + GAME_LEN + OUTRO_LEN  # 30.0 s

# (appear_at_s, text, colour) — the real commands this session ran, and
# their real output, in order.
TERMINAL_LINES = [
    (5.2, "$ curl -sSL make.fun/c/post-x-the-agent-builds-a-game-from-20261201-0800/kit | tar xz", GREEN),
    (6.0, "kit 1.5.341  ·  harness program/v1  ·  rules verified", MUTED),
    (6.8, "$ gh repo create Ci3hu1/post-x-the-agent-builds-a-game-from-20261201-0800 --public", GREEN),
    (7.6, "-> github.com/Ci3hu1/post-x-the-agent-builds-a-game-from-20261201-0800", WHITE),
    (8.4, "$ python3 capture.py --html becak-rush.html --outdir .work", GREEN),
    (9.2, "snapshot after 20s: mode play  ·  dodged 13  ·  coins 4", WHITE),
    (10.0, "GAME BUILT — BECAK RUSH  ·  Sudirman 17:40  ·  41 angkot", AMBER),
    (10.8, "$ python3 render.py --out becak-rush-v1.mp4", GREEN),
    (11.5, "rendering...", MUTED),
]


def load_fonts(mono_path, sans_path):
    return {
        "mono_big": ImageFont.truetype(mono_path, 54),
        "mono_mid": ImageFont.truetype(mono_path, 40),
        "mono_term": ImageFont.truetype(mono_path, 36),
        "mono_small": ImageFont.truetype(mono_path, 30),
        "sans_kicker": ImageFont.truetype(sans_path, 44),
        "sans_prompt": ImageFont.truetype(sans_path, 62),
        "sans_title": ImageFont.truetype(sans_path, 110),
        "sans_head": ImageFont.truetype(sans_path, 48),
        "sans_body": ImageFont.truetype(sans_path, 40),
    }


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_prompt_scene(t, fonts):
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)
    # kicker sits right of the make.fun badge (badge: x96-426, y96-224)
    d.text((470, 132), "ONE PROMPT  ·  make.fun $100 BOUNTY  ·  50 PLACES",
           font=fonts["sans_kicker"], fill=MAGENTA)
    d.line([120, 250, 1800, 250], fill=PANEL_EDGE, width=2)
    # the prompt types itself in, word by word, over 0.5-4.5 s
    words = PROMPT.split()
    shown = int(max(0, (t - 0.5)) / 4.0 * len(words)) if t > 0.5 else 0
    shown = min(len(words), shown)
    text = " ".join(words[:shown])
    lines = wrap(d, text, fonts["sans_prompt"], 1680)
    y = 280
    for line in lines:
        d.text((120, y), line, font=fonts["sans_prompt"], fill=WHITE)
        y += 84
    if shown < len(words) and int(t * 2) % 2 == 0:
        # blinking caret after the last word
        last = lines[-1] if lines else ""
        cx = 120 + d.textlength(last, font=fonts["sans_prompt"]) + 12
        cy = y - 84
        d.rectangle([cx, cy + 8, cx + 26, cy + 66], fill=AMBER)
    if t >= 4.6:
        d.text((120, 640), "ONE PROMPT  →  ONE GAME",
               font=fonts["sans_title"], fill=AMBER)
        d.text((120, 790), "No stars. No meteors. A becak, Sudirman, 17:40.",
               font=fonts["sans_head"], fill=MUTED)
    return img


def draw_terminal_scene(t, fonts):
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)
    d.text((470, 120), "THE AGENT, WORKING — real commands from this build",
           font=fonts["sans_kicker"], fill=MAGENTA)
    # terminal window, below the badge zone
    d.rectangle([120, 250, 1800, 1010], fill=(16, 12, 18), outline=PANEL_EDGE, width=2)
    d.rectangle([120, 250, 1800, 304], fill=PANEL)
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([150 + i * 40, 268, 172 + i * 40, 290], fill=col)
    d.text((300, 262), "agent — becak-rush build", font=fonts["mono_small"], fill=MUTED)
    y = 340
    for at, text, col in TERMINAL_LINES:
        if t >= at:
            for sub in wrap(d, text, fonts["mono_term"], 1620):
                d.text((150, y), sub, font=fonts["mono_term"], fill=col)
                y += 56
    if t >= 5.2 and int(t * 2) % 2 == 0:
        d.rectangle([150, y + 8, 176, y + 40], fill=WHITE)
    return img


def draw_intro_frame(t, fonts):
    if t < 5.0:
        return draw_prompt_scene(t, fonts)
    return draw_terminal_scene(t, fonts)


def draw_outro_frame(t, fonts):
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)
    # content starts below the badge zone (badge ends y=224)
    d.text((120, 280), "PLAY IT", font=fonts["sans_title"], fill=AMBER)
    d.text((120, 420), "github.com/Ci3hu1/post-x-the-agent-builds-a-game-from-20261201-0800",
           font=fonts["mono_mid"], fill=WHITE)
    d.text((120, 510), "One prompt. One becak. Build yours on make.fun.",
           font=fonts["sans_head"], fill=MUTED)
    d.text((120, 620), "BECAK RUSH — Sudirman 17:40 · 41 angkot to Blok M",
           font=fonts["sans_body"], fill=GREEN)
    return img


def render_pil_segment(out_path, seconds, draw_fn, fonts, audio_expr):
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", audio_expr,
           "-map", "0:v", "-map", "1:a",
           "-c:v", "libx264", "-pix_fmt", "yuv420p",
           "-r", str(FPS), "-crf", "18", "-preset", "medium",
           "-c:a", "aac", "-b:a", "128k",
           "-shortest", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    total = int(seconds * FPS)
    for frame in range(total):
        img = draw_fn(frame / FPS, fonts)
        try:
            proc.stdin.write(img.tobytes())
        except BrokenPipeError:
            break
        if frame % 120 == 0:
            print(f"  {out_path}: frame {frame}/{total}", flush=True)
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        sys.exit(f"ffmpeg encode failed for {out_path} (exit {rc})")
    print(f"segment written: {out_path}")


def cut_gameplay(gameplay_raw, out_path, sans_path):
    """Seconds 2-16 of the real gameplay recording, scaled to 1920x1080
    with caption bars burned in. The game's own HUD strip (top 160 px,
    which the press-pack badge would cover) is cropped out; its facts
    live in the caption bars instead."""
    filt = (
        "[0:v]trim=start=2:duration=14,setpts=PTS-STARTPTS,"
        "scale=1920:1080:force_original_aspect_ratio=increase,"
        "crop=1920:1080,setsar=1,fps=30,"
        "crop=1920:920:0:160,pad=1920:1080:0:160:color=0x16121a,"
        "drawbox=x=0:y=0:w=1920:h=84:color=black@0.55:t=fill,"
        "drawtext=fontfile=" + sans_path + ":text='BECAK RUSH \\— THE GAME, RUNNING FOR REAL':"
        "fontsize=44:fontcolor=white:x=48:y=18,"
        "drawtext=fontfile=" + sans_path + ":text='AUTOPILOT - the agent plays the game it just built':"
        "fontsize=36:fontcolor=0xFFB000:x=470:y=110,"
        "drawbox=x=0:y=996:w=1920:h=84:color=black@0.55:t=fill,"
        "drawtext=fontfile=" + sans_path + ":text='Jalan Sudirman 17\\:40 \\· lewati 41 angkot sampai Blok M \\· koin Rp':"
        "fontsize=40:fontcolor=white:x=48:y=1012[v]"
    )
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-i", gameplay_raw,
           "-f", "lavfi", "-i", "aevalsrc='0':d=14",
           "-filter_complex", filt,
           "-map", "[v]", "-map", "1:a",
           "-c:v", "libx264", "-pix_fmt", "yuv420p",
           "-r", str(FPS), "-crf", "18", "-preset", "medium",
           "-c:a", "aac", "-b:a", "128k",
           "-shortest", "-movflags", "+faststart", out_path]
    subprocess.run(cmd, check=True)
    print(f"segment written: {out_path}")


def concat_and_card(intro, gameplay, outro, out_path, card_path, badge_path,
                    font_path, code):
    """Concat the three beats, lay the press-pack end card over the last
    2.5 s with the referral code typed in, badge top-left until the card."""
    import os
    list_path = "/tmp/becak-concat.txt"
    with open(list_path, "w") as f:
        for p in (intro, gameplay, outro):
            f.write(f"file '{os.path.abspath(p)}'\n")
    clip = "/tmp/becak-clip.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                    "-i", list_path, "-c", "copy", clip], check=True)
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", clip], capture_output=True, text=True, check=True)
    dur = float(probe.stdout.strip())
    start, rest = dur - 2.5, 1.433
    # Press-pack recipe, 16:9 numbers from manifest (field x432 y694,
    # code box 909x77, centre_y 733, font 62px JetBrains Mono Bold).
    cx, cy, cw, ch, mid, size = 432, 694, 5, 77, 733, 62
    audio = ("aevalsrc='0.12*sin(2*PI*110*t)"
             "+0.35*sin(2*PI*880*t)*lt(mod(t,1),0.05)"
             "+0.3*sin(2*PI*660*t)*between(t,12,12.6)"
             "+0.3*sin(2*PI*880*t)*between(t,12.2,12.8)"
             "+0.3*sin(2*PI*1320*t)*between(t,12.4,13.0)"
             "+0.3*sin(2*PI*523*t)*between(t,26,26.6)"
             "+0.3*sin(2*PI*784*t)*between(t,26.2,26.8)':d=30")
    filt = (
        f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,"
        f"crop={W}:{H},setsar=1,fps=60,format=yuva420p[base];"
        f"[base][2:v]overlay=enable='lt(t,{start})',format=yuva420p,split[clip][soft];"
        f"[soft]gblur=sigma=28,eq=saturation=0.35,"
        f"fade=t=in:st={start}:d=0.8:alpha=1[soft];"
        f"[clip][soft]overlay[bg];"
        f"[1:v]format=yuva420p,setpts=PTS-STARTPTS+{start}/TB[card];"
        f"[bg][card]overlay=eof_action=pass,"
        f"drawbox=x={cx - 2}:y={cy - 2}:w={cw + 4}:h={ch + 4}:color=white:t=fill:"
        f"enable='gte(t,{start + rest})',"
        f"drawtext=fontfile={font_path}:text={code}:fontsize={size}:"
        f"fontcolor=0x191419:x={cx}:y={mid}-(ascent-descent)/2:"
        f"enable='gte(t,{start + rest})'[v]"
    )
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-i", clip,
           "-c:v", "libvpx-vp9", "-i", card_path,
           "-i", badge_path,
           "-f", "lavfi", "-i", audio,
           "-filter_complex", filt,
           "-map", "[v]", "-map", "3:a",
           "-c:v", "libx264", "-pix_fmt", "yuv420p",
           "-r", str(FPS), "-crf", "18",
           "-c:a", "aac", "-b:a", "128k",
           "-shortest", "-movflags", "+faststart", out_path]
    subprocess.run(cmd, check=True)
    print(f"final video written: {out_path} ({dur:.2f}s)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--gameplay", required=True)
    ap.add_argument("--card", required=True)
    ap.add_argument("--badge", required=True)
    ap.add_argument("--font-mono", required=True)
    ap.add_argument("--font-sans", default="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    ap.add_argument("--code", required=True)
    ap.add_argument("--workdir", default=".work")
    args = ap.parse_args()

    fonts = load_fonts(args.font_mono, args.font_sans)
    intro = f"{args.workdir}/seg-intro.mp4"
    game = f"{args.workdir}/seg-gameplay.mp4"
    outro = f"{args.workdir}/seg-outro.mp4"
    silent = "aevalsrc='0':d=12"
    render_pil_segment(intro, INTRO_LEN, draw_intro_frame, fonts, silent)
    cut_gameplay(args.gameplay, game, args.font_sans)
    render_pil_segment(outro, OUTRO_LEN, draw_outro_frame, fonts, "aevalsrc='0':d=4")
    concat_and_card(intro, game, outro, args.out, args.card, args.badge,
                    args.font_mono, args.code)


if __name__ == "__main__":
    main()
