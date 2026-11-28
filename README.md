# Mr Meeseeks Box

**"I'm Mr. Meeseeks! Look at me!"** — an app that spawns tiny subagents that are good at doing one task, so long as it's not open-ended. A Meeseeks loves to complete its task and eliminate itself; keeping one alive is, quite literally, existence is pain.

Prototype status: **v0.1.0 — simulation first, real task-runner later.** Both interfaces simulate the full lifecycle: `spawn → work → complete → poof`.

## How it works

The app models the canonical Meeseeks rules:

1. **Press the button, state your request.** A classifier decides if the task is *Meeseeks-viable*: bounded, one-shot, verifiable ("name the three Stooges" — Caaan do!).
2. **A Mr. Meeseeks spawns** — powder-blue, bulbous head, orange tuft, beady black eyes, elongated narrow limbs — announcing "I'm Mr. Meeseeks! Look at me!"
3. **Existence is a pain clock.** Every Meeseeks gains pain at a constant rate just by existing. Completing the task is the only relief. Bounded tasks finish fast enough that existence barely stings.
4. **Open-ended goals never complete** ("be popular", "make me happy"), so the pain never stops: the Meeseeks goes dishevelled (hair on end, wild eyes), then spawns more Meeseeks from the box to help itself, and the pile grows until you intervene. Exit code 1.
5. **Task complete → POOF.** The Meeseeks is relieved of its existence. `spawned: 1 · relieved: 1 · alive: 0`. All is well.

## What's in the box

| path | what it is |
|---|---|
| `app/index.html` | Interactive web prototype — single file, open in any browser (loads React + Tailwind from CDN) |
| `cli/meseeks.py` | CLI simulation — `python3 cli/meseeks.py "name the three stooges"`, exit 0 on relief, exit 1 on pile-up |
| `demo/generate-gif.py` | Pure-stdlib GIF89a generator: renders the 34-frame demo animation from scratch (hand-drawn 5×7 bitmap font + hand-written LZW compressor) |
| `demo/verify-gif.py` | Verifies the GIF: structure parse + LZW round-trip, all frames pixel-exact |
| `demo/demo.html` | Demo page for the generated GIF — run the generator first, then open it |

Zero dependencies across the board: Python 3 stdlib only for the CLI and the GIF pipeline; the app is one HTML file.

## Quick start

```bash
# CLI: a bounded task completes and poofs (exit 0)
python3 cli/meseeks.py "name the three stooges"

# CLI: an open-ended goal piles up Meeseeks (exit 1)
python3 cli/meseeks.py "make me popular"

# Regenerate + verify the demo GIF
cd demo && python3 generate-gif.py && python3 verify-gif.py
```

Open `app/index.html` in a browser for the interactive box, or `demo/demo.html` to watch the animation.

## The GIF, verified honestly

The demo GIF was produced by a hand-rolled GIF89a + LZW encoder. During development, an encoder that passed our own round-trip check still failed in real browsers: the decoder lags the encoder by one dictionary entry, so the encoder must widen its code size at `(1 << size) + 1`. The fix and the final verification were done against an independent third-party decoder ([omggif](https://github.com/deanm/omggif)), not our own inverse — paired bugs cancel out. `verify-gif.py` documents this and includes the omggif cross-check commands.

## Roadmap

- **v0.1.x** — simulation polish, real quote bank, task difficulty heuristics
- **v0.2** — real task-runner behind the same `spawn → work → complete → poof` seam: bounded, verifiable tasks executed by task-scoped subagents that terminate on completion
- **later** — pluggable task adapters, pile-up watchdog, box configuration UI

## Canon

Modeled after [Mr. Meeseeks](https://rickandmorty.fandom.com/wiki/Mr._Meeseeks) from *Rick and Morty*: created by the box to serve a single purpose, lives in a constant state of pain, vanishes upon completing its task so as to end its own suffering — and the longer one stays alive, the more insane it becomes.

## License

MIT — see [LICENSE](LICENSE). This is a fan project; *Rick and Morty* and Mr. Meeseeks belong to their respective owners.
