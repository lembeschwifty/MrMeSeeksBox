# Changelog

All notable changes to this project are documented in this file.
Format based on [Keep a Changelog](https://keepachangelog.com/), adheres to
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- **Press before you ask (canon)**: the button can now be pressed with an
  empty request field. Any number of Meeseeks spawn and wait for Jerry
  to state a request ("I'm Mr. Meeseeks! Look at me! State your
  request!"). Give them a task and they take it; give them nothing for
  3 seconds and the 10-second charge clock starts with the usual
  pile-up: reinforcements, infighting, uniting, and the full-screen
  rush. The green hexagonal panel fills the front face, its six corners
  touching the blue border without passing it.
- **Canon infighting before the charge**: between 6 and 8 seconds of an
  open-ended questioning window, the pile turns on itself: the Meeseeks
  crowd together into a scuffle cluster and bicker face to face ("I'm
  Mr. Meeseeks! Look at me!", "No, I'M Mr. Meeseeks!", "WE'RE GOING TO
  BE HERE FOREVER!", "This is all YOUR fault, Jerry!") before deciding
  that Jerry is the real problem, uniting, and rushing the screen. The box is also now a proper square,
  so the green body, hexagonal panel, and blue button have room to
  breathe instead of looking jumbled together. The box body went back to
  its original blue while the square shape stayed, and the hexagonal
  panel stayed light green and grew larger.
- **Canon build-up timeline**: when a Meeseeks starts questioning an
  open-ended goal, no reinforcements spawn right away. A small batch
  arrives at 2 seconds and keeps growing gradually, at 6 seconds double
  that amount shows up, and at 8 seconds they all group up. At the 10
  second deadline the whole horde (a full 50) rushes the screen, fills
  it completely, and then the world resets. The charge countdown timer
  is no longer shown: the fuse still runs, but Jerry gets no warning.
- **Canon box and summon flash**: the box is now the lore-accurate dark
  green cube with a light-green hexagonal panel on the front face and a
  round, raised blue button centered on top. Every press makes the box
  glow blue at the seams and summons the Meeseeks out of a rising cube of
  blue light (no more smoke cloud).
- **The horde groups up before charging**: when the Meeseeks turn on the
  user, they first huddle into a pile ("GROUPING UP...") for a beat, and
  only then charge the screen ("GET THEM!!").
- **Stick-figure Meeseeks**: thinner limbs and a slimmer body; running
  limbs now bend at the elbows and knees with a forward lean, so the
  charge sprint looks like actual running.
- GitHub Pages site: a workflow now publishes the web app to
  https://lembeschwifty.github.io/MrMeSeeksBox/ on every push to main.

### Changed
- **Human-readable output** (owner's request, Nov 28 2026): the CLI now narrates
  the Meeseeks lifecycle in plain sentences ("You press the button and say...",
  "He is 45% done, still feeling fine.") instead of bracketed log lines
  ("[Meeseeks #1] Completing your task, Jerry... (45%)").
- **Human-readable README** (owner's request, Nov 28 2026): rewritten as plain
  prose, story-first; tables and dense spec formatting replaced with short
  sections in everyday language.

### Removed
- Dropped the demo GIF animation pipeline (`demo/` folder) from the repo; the
  Demo GIF Studio now lives in its own repository.

### Fixed
- **Runs locally offline**: the repo now ships two ways to open the box in a
  browser. `app/index.html` stays the online React build (CDN-hosted
  libraries), and the new `app/offline.html` is a single dependency-free
  HTML/CSS/JS copy with the same visuals and behavior, so a repo downloaded
  from GitHub works locally and offline just by double-clicking it.
  Previously a downloaded copy rendered blank whenever a CDN script failed
  to load.
- **README**: renumbered a duplicated list item in "How it works" (two items
  both numbered 7), moved a stray half-line into its own sentence in
  "What's in the repo", and clarified that `app/index.html` loads its
  libraries from a CDN while the hosted build bundles them (wording only,
  behavior unchanged).

## [0.1.0] - 2026-11-28

### Added
- **Kirkland-brand lore accuracy** (S4 "Edge of Tomorty: Rick Die
  Rickpeat"): the knockoff is now canon red with a wild blond mane, blond
  facial hair and a lit cigarette. It spawns randomly (10% chance) INSTEAD
  of a normal Meeseeks, only one at a time, does nothing but be annoyed at
  you, and despawns after 10 seconds with "later loser". It refuses to
  join the horde when the real Meeseeks charge.
- **The pile grows while you think**: during an open-ended questioning
  window, the original Meeseeks calls 2-4 reinforcements every tick, up to
  50. Whatever triggers the charge (10s timeout, 3s nonsense fuse, or three
  vague replies), the horde pads to 20-50 Meeseeks and they ALL charge.
  Giving a bounded answer still relieves the whole crowd at once.
- **Charge timer for open-ended goals**: a questioning Meeseeks now counts
  down ("charging in 10s") and charges at the user after 10 seconds of
  silence. Nonsensical replies (gibberish, keyboard mashing) shorten the
  fuse to 3 seconds with "LAST CHANCE JERRY!" before the charge. Sensible
  but vague replies still escalate as before.
- **Lore-accurate golf request**: "take two strokes off my golf game" now plays out
  the canon arc: confident start ("square your shoulders, Jerry!"), mounting
  desperation, helper Meeseeks piling up, and a group celebration-poof when the
  swing finally connects.
- **Kirkland-brand Meeseeks easter egg**: ask a question and a grey, bored
  Kirkland Signature knockoff shows up asking "What do you want." It doesn't
  suffer, it just gets annoyed, and if you take too long it announces "I'm
  clocking out" and self-terminates.
- **Answers to attainable questions**: the Meeseeks now displays an answer
  (arithmetic and a small fact bank) on the card before poofing.
- **Questioning loop for open-ended goals**: instead of just suffering, an
  open-ended Meeseeks asks the user for a finish line; a bounded reply
  converts the goal into a completable task. Three failed explanations
  trigger the new hunt mode: all Meeseeks team up, shout "GET THEM!!" and
  run at the screen.
- The hosted site is a fully self-contained React build: the deploy pipeline
  pins the libraries (React, ReactDOM, framer-motion, Tailwind), bundles
  them into the site and precompiles the JSX, so no runtime CDN scripts are
  needed (CDN scripts failing to load rendered the page blank in some
  browsers). The zero-dependency build is served at /offline.html.
- Interactive web prototype (`app/index.html`): single-file React app with the
  box, the request classifier, animated Meeseeks (canon anatomy), universal
  existence pain clock, task bar, dishevelment states and pile-up behavior.
- CLI simulation (`cli/meseeks.py`): full lifecycle in the terminal; bounded
  tasks complete and poof (exit 0), open-ended goals pile up (exit 1).
- Demo animation pipeline (`demo/`): pure-stdlib GIF89a generator with a
  hand-drawn 5×7 bitmap font and a from-scratch LZW compressor, plus a
  pixel-exact verification script and a self-contained demo page.
- Classifier shared conceptually across UI and CLI: bounded, one-shot,
  verifiable tasks are Meeseeks-viable; open-ended goals are not.

### Engineering notes
- The GIF encoder's LZW code-width widening was corrected to the standard
  decoder convention (widen at `(1 << size) + 1` on the encoder side) after an
  independent-decoder cross-check (omggif) caught a bug that our own
  round-trip verification had missed.
