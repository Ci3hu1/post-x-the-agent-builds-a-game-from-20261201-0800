#!/usr/bin/env python3
"""Film Becak Rush actually running in headless Chromium.

Loads becak-rush.html?auto=1&seed=7 with Playwright, records 20 seconds of
real gameplay to video, and screenshots the canvas at fixed times for the
poster frames. Asserts the game is really playable: mode stays 'play' and
angkot get dodged. Usage:
  python3 capture.py --html becak-rush.html --outdir .work
"""
import argparse
import os
import sys

from playwright.sync_api import sync_playwright

SEED = 7          # verified: autopilot survives 45 s+ on this seed
RUN_SECONDS = 20


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--shots", default="2,4,6,8,10,12,14,16")
    args = ap.parse_args()

    times = [float(s) for s in args.shots.split(",")]
    os.makedirs(args.outdir, exist_ok=True)
    frames_dir = os.path.join(args.outdir, "frames")
    os.makedirs(frames_dir, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": 960, "height": 540},
            record_video_dir=args.outdir,
            record_video_size={"width": 960, "height": 540},
        )
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.goto("file://" + os.path.abspath(args.html) + f"?auto=1&seed={SEED}")
        page.wait_for_timeout(500)
        assert page.evaluate("state.mode") == "play", "game did not start"
        prev = 0.0
        for t in times:
            page.wait_for_timeout(int((t - prev) * 1000))
            prev = t
            page.locator("#game").screenshot(path=f"{frames_dir}/frame-{t:04.1f}.png")
        page.wait_for_timeout(int((RUN_SECONDS - prev) * 1000))
        snap = page.evaluate("({mode: state.mode, dodged: state.dodged, coins: state.coins})")
        print("snapshot after %ss: %s" % (RUN_SECONDS, snap))
        assert snap["mode"] == "play", f"game ended early: {snap}"
        assert snap["dodged"] >= 5, f"autopilot dodged too few angkot: {snap}"
        assert not errors, f"page errors: {errors}"
        video_path = page.video.path()
        page.close()
        browser.close()
    os.rename(video_path, os.path.join(args.outdir, "gameplay-raw.webm"))
    print("gameplay video:", os.path.join(args.outdir, "gameplay-raw.webm"))
    print("frames written to", frames_dir)


if __name__ == "__main__":
    main()
