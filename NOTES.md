# NOTES — post-x-the-agent-builds-a-game-from-20261201-0800 v1

Bounty: `post-x-the-agent-builds-a-game-from-20261201-0800` — "The agent
builds a game from one prompt", $100 over 50 places, metric-scored
(views + 10 × likes/reposts/quotes/replies, views capped at 100 + 100 per
like and per reply). Opened 1 Dec 2026 15:00 WIB, closes 2 Dec 2026
15:00 WIB (08:00 UTC), results 16 Dec 2026. Built in a fresh session
started after the opening; nothing was copied in from before it.

## Creative decision (decided in this session)

"BECAK RUSH — Sudirman 17:40". All 4 live entries at build time were
stars/meteors/space (Star Dodger, star-catching, Tutut's Star Catch,
Meteor Dodge), so this entry is a becak driver weaving through Jakarta
rush-hour traffic on Jalan Sudirman at 17:40, dodging 41 angkot and
potholes to collect rupiah coins — one concrete detail (41 angkot to
Blok M, route numbers M24/S03/D02) no other entry has. The video is
30 s, 16:9, 1920×1080: the one prompt typing itself in (0–5 s), the
agent working with the real commands from this session (5–12 s), the
finished game running for real (12–26 s), and the call to play it
(26–30 s), ending on make.fun's referral end card.

## The one prompt (a single sentence)

"Build a tiny browser game where a becak driver weaves through Jakarta
rush-hour traffic on Jalan Sudirman at 17:40, dodging 41 angkot to
collect rupiah coins."

## The game is real and playable

`becak-rush.html` — one file, no dependencies. Arrow keys / A D / touch
steer between 3 lanes; R restarts. Traffic spawns in waves of 1–2
vehicles, never all three lanes at once, so a free lane always exists.
Win at 41 angkot dodged (Blok M). `?auto=1` autopilot steers itself;
`?seed=N` (mulberry32) makes traffic reproducible — seed 7 is the filmed
run. Verified with Playwright in headless Chromium in this session:
20 s run, mode stayed `play`, 13 angkot dodged, 4 coins, no page errors.

## Codes (verified live in this session, never guessed)

- Referral code: `cc7tcnw6` — from the parent task (Joni's code, as used
  on the nine-seconds entry). Typed into the end card's field.
- Play code (n=0): `makefun-willow-porch-arcade` — from the parent task.

## Render

`render.py` does both stages. Stage 1: PIL draws the intro (12 s) and
outro (4 s) frames at 1920×1080, 30 fps; the gameplay beat is seconds
2–16 of the real Playwright recording (`.work/gameplay-raw.webm`),
scaled to 1920×1080 with caption bars, its HUD strip cropped out
because the press-pack badge covers that corner — the HUD's facts live
in the captions instead. Stage 2 is the press-pack recipe from
https://make.fun/press/llms.txt: the 16:9 transparent card
(`makefun-card-16x9-transparent.webm`, fetched live from
https://make.fun/press/manifest.json in this session — sha256
`84bca17df5ea3d8d96a28e354587bb72079b813e41a5268bb325b6c9ee307e29`,
matches the manifest) laid over the last 2.5 s with the clip blurred
(sigma 28) and desaturated under it, the make.fun badge
(`makefun-badge-16x9.png`, sha256 `07d96ee58a31fb1b1faf9fbeddb456b6a
f43dbdb044e4d7dcd997caef1b33e65`, matches the manifest) top-left from
frame 0 until the card comes in, and the referral code drawn into the
card's field in JetBrains Mono Bold 62 px once the field has come to
rest (1.433 s into the card). The card file is used exactly as
downloaded — never redrawn, recoloured, cropped or cut.

## Verification (1 Dec 2026, this session)

- Video: `becak-rush-v1.mp4`, 30.00 s, 1920×1080, H.264 + AAC,
  3,351,832 bytes, sha256
  `a6006961d7e74126fba0272f0d356f3672217bc3eaf5cd0b5af61d428ecb9d0e`.
  Within X's 140 s limit for an account without a subscription.
- Frames viewed at 0.2 s, 2.5 s, 8 s, 18 s, 27 s and 29.9 s; two layout
  fix rounds applied (badge overlapping the kicker/terminal header/
  outro title and the gameplay HUD; terminal lines overflowing the
  window) and the final clip re-checked. Last frame: the end card is
  whole — mark, wordmark, "Use my referral code" — and `cc7tcnw6` sits
  legible in the white field, left of the copy button. No badge on the
  last frame, as the guide requires.
- `main.ts` run twice (`mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts`):
  byte-identical `out/POST.json` both runs.
- `node --test tests/test_main.mjs` — 4 tests pass (copy twice identical, POST.json
  object shape, non-object refusal, game-file smoke checks).
- Bounty verified open before building: `can_submit: true`, day cap 6
  left, hard limit 40 left, entry fee null, 50 paid places, 4 live
  entries at check time. Our entries made in this bounty: 0.

## Post text (for Joni to paste — Muse never posts to X)

Post the video natively from @ci3hu1, then paste this text exactly:

```
One prompt. One becak. My AI agent built a tiny game where a becak driver dodges 41 angkot on Jalan Sudirman at 17:40 — and filmed it running. Made by my AI agent for a $100 bounty on @makefunai: https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800
makefun-willow-porch-arcade
```

It carries the make.fun bounty link + @makefunai and the play code, as
the rules require. Keep the post up and the account public until
results are out (16 Dec 2026).

## BEFORE SUBMIT — POST.json is still a placeholder

`POST.json` at the repo root still holds the kit's placeholder
(`https://x.com/<handle>/status/<id>`). It MUST be replaced with the
real post URL after Joni posts the video, committed, and only then
bundled + checked + submitted with Joni's 'Setuju' on the exact entry.
Do NOT submit with the placeholder — the gate refuses it.
