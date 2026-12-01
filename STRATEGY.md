# STRATEGY — Becak Rush (post-x-the-agent-builds-a-game-from-20261201-0800)

## What is scored

This bounty is metric-scored, not judged: `score = views + 10 × (likes +
reposts + quotes + replies)` on the X post, read via FxTwitter, with views
counting only up to 100 + 100 per like and per reply. 50 paid places share
$100 (1st $20 … 15th–50th $1). The post itself is the entry; the repo and
`main.ts` only carry its address through the gate. So the strategy is:
make a video people actually watch and interact with, on a subject the
bounty names, and get it posted early in the 24-hour window.

## The edge

- **Different theme.** All 4 live entries at build time were stars /
  meteors / space (Star Dodger, star-catching, Tutut's Star Catch, Meteor
  Dodge). This entry is a becak on Jalan Sudirman at 17:40 — an
  Indonesian rush-hour scene no other entry has, with one concrete
  number (41 angkot to Blok M) and real route numbers (M24, S03, D02).
- **Real, not rendered.** The middle 14 seconds are a genuine screen
  recording of the game running in headless Chromium (Playwright), not
  an animation of a game. The game is genuinely playable: open
  `becak-rush.html` and it plays.
- **The build is the story.** The first 12 seconds show the one prompt
  and the agent's real terminal commands — the bounty is literally "the
  agent builds a game from one prompt while you watch", so the video
  shows exactly that, with nothing invented: every command and output
  line on screen was really run in this session.
- **Early.** Built and ready to post ~7 hours after opening, ~17 hours
  before entries close (2 Dec 15:00 WIB), leaving the post a full day
  to gather views and replies before the deadline reading.

## What was tried and dropped

- **Autopilot as a pure greedy threat heuristic.** The first autopilot
  (nearest obstacle per lane) died within seconds: it switched lanes
  into vehicles already alongside the becak, and jumped two lanes
  through a blocked middle lane. Fixed in three rounds: threat measured
  in frames-to-collision-band, adjacent-lane switches only, two-lane
  jumps only when the middle lane is clear of the band. The autopilot
  still loses long seeded runs (a greedy planner, not a full planner),
  but seed 7 survives 45 s+, which is all the filmed 14 s need — and
  the game itself is fair for a human: waves never block all three
  lanes, so a free lane always exists.
- **PIL-only gameplay frames.** Rejected: stills of a game are not a
  game running. Replaced with the real Playwright recording.
- **1280×720 render.** Rejected: the press-pack end card is natively
  1920×1080 and its referral-field coordinates are published for that
  size; rendering at 1080p keeps the code landing exactly in the field
  instead of re-derived. The video is still 16:9 as briefed.

## Expected outcomes

- Gate: `main.ts` copies `POST.json` deterministically (verified: two
  runs, byte-identical). The only gate risk is the post itself — it must
  be posted from @ci3hu1 after opening, carry the video natively, carry
  make.fun/@makefunai and play code `makefun-willow-porch-arcade`, and
  stay public until results (16 Dec 2026). `POST.json` currently holds
  the kit's placeholder and MUST be replaced with the real post URL
  before submit.
- Score: the field is small (4 live entries at build time) and the
  score is engagement, so a post that earns even a handful of likes and
  replies lands in the paid places; the ceiling depends on how far the
  post travels, which no local step can control.

## Tried and kept

- Seeded traffic (`?seed=N`, mulberry32): the filmed run is
  reproducible, and the seed that survives (7) is recorded in
  `capture.py` and `NOTES.md`.
- Wave spawning (1–2 vehicles per wave, never all 3 lanes): the fairness
  guarantee that makes the game playable at all.
- Press-pack recipe verbatim: card and badge downloaded fresh from the
  manifest in this session, sha256-verified, used as-is, referral code
  `cc7tcnw6` typed into the field once it rests (1.433 s).
