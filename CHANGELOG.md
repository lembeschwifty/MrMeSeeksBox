# Changelog

All notable changes to this project are documented in this file.
Format based on [Keep a Changelog](https://keepachangelog.com/), adheres to
[Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-11-28

### Added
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

## [Unreleased]

### Changed
- **Human-readable output** (owner's request, Nov 28 2026): the CLI now narrates
  the Meeseeks lifecycle in plain sentences ("You press the button and say...",
  "He is 45% done, still feeling fine.") instead of bracketed log lines
  ("[Meeseeks #1] Completing your task, Jerry... (45%)").
- **Human-readable README** (owner's request, Nov 28 2026): rewritten as plain
  prose, story-first; tables and dense spec formatting replaced with short
  sections in everyday language.

### Fixed
- **Runs locally offline**: the web app no longer depends on CDN-hosted React,
  Tailwind, Babel or framer-motion. `app/index.html` is now a single,
  dependency-free HTML/CSS/JS file, so a copy downloaded from GitHub runs
  locally just by double-clicking it. Previously the page rendered blank
  whenever any CDN script failed to load.
