# Mr Meeseeks Box

> "I'm Mr. Meeseeks! Look at me!"

**Try it live:** https://lembeschwifty.github.io/MrMeSeeksBox/ (offline-friendly build: https://lembeschwifty.github.io/MrMeSeeksBox/offline.html)

Press the button. Say what you want done. If it's a real task, something with a beginning and an end, a Mr. Meeseeks appears, gets it done, and vanishes on the spot, happy to be relieved of his existence.

That's the whole idea. This is the app version of the Meeseeks Box from *Rick and Morty*: tiny helpers who are good at exactly one bounded task and who love completing it, because completing it is the only way they get to stop existing. Ask for something open-ended, like "make me popular", and things go badly: the task can never be finished, the pain never stops, and the Meeseeks start piling up.

This first release (v0.1.0) is a **simulation**: both the app and the command-line tool play out the full life of a Meeseeks, from "Look at me!" to POOF. A real task-runner that actually does your bounded tasks is planned next, behind the same simple idea: spawn, work, complete, poof.

## How it works, in plain words

1. **You make a request.** The box decides whether a Meeseeks can do it. A good request is bounded (it has a clear finish line), one-shot, and checkable. "Name the three Stooges" is a good request. "Be happy" is not.
2. **A Mr. Meeseeks spawns** and announces himself. He looks like the canon: powder-blue, big round head, a patch of orange hair, tiny beady eyes, long thin arms and legs.
3. **The clock of existence starts ticking.** Every Meeseeks hurts a little just by being alive. That's not a bug, it's the lore. Finishing the task is the only relief.
4. **A good task gets finished fast.** The Meeseeks works, gets to 100%, shouts "Oooh yeah! Caaan do!", and poofs away in a puff of smoke. All is well.
5. **A bad task never finishes.** The pain climbs. His hair stands on end, his eyes go wild, and in desperation he presses the box to spawn more Meeseeks to help. The pile grows until you step in. The command-line tool reports this as exit code 1, in case a Meeseeks' suffering needs to be machine-readable too.
6. **Ask an attainable question and he answers it.** "What is 2+2?" gets a real "4! Caaan do!" held up on the card before he poofs away, proud of himself. Math and a small case of known facts (the Stooges, the meaning of life) are attainable to a Meeseeks.
7. **Jerry's golf request is lore-accurate.** Ask "take two strokes off my golf game" and the Meeseeks squares your shoulders, loses patience as the pile of helper Meeseeks grows, and when the swing finally connects they ALL celebrate and poof together. ("Two strokes? Caaan do!")
8. **Open-ended goals get questioned.** The Meeseeks won't just suffer silently anymore: he asks you what "done" looks like, and keeps pressing until you give him a finish line. Give him one ("get 100 dollars") and he happily finishes it and poofs. Fail to explain three times, and the Meeseeks team up, decide that YOU are why existence is pain, shout "GET THEM!!", and charge at the screen. Reload and be more specific next time.

## Try it

You don't need to install anything. The only requirement is Python 3 (for the command-line tool), and any modern browser for the app.

**The web app, online:** visit the hosted site at https://lembeschwifty.github.io/MrMeSeeksBox/ (published by GitHub Pages). It's the React build, fully self-contained: the deploy pipeline pins and bundles the libraries and precompiles the app, so the page loads everything from the site itself, with no runtime CDN. The zero-dependency build is also on the site at /offline.html.

**The web app, offline:** open `app/offline.html` instead. It's the same box, same behavior, rebuilt as a single dependency-free file (no CDNs, no build step), so it runs offline straight from the folder you downloaded. A double-click is all it takes.

**The command line:**

```bash
# a good request: a Meeseeks spawns, finishes, and poofs (exit 0)
python3 cli/meseeks.py "name the three stooges"

# a bad request: the pile grows and the box gives up (exit 1)
python3 cli/meseeks.py "make me popular"
```

The tool tells you the story as it happens, in plain sentences rather than cryptic log codes.


## What's in the repo

- `app/index.html` — the online interactive box (React version; this source file loads its libraries from a CDN, while the hosted build bundles them into the site)
- `app/offline.html` — the same box as a single dependency-free file, for offline/local use
- `cli/meseeks.py` — the command-line simulation

No dependencies, no build step, nothing to install.

## What's next

- **v0.1.x** — polish: more quotes, smarter difficulty, nicer pacing
- **v0.2** — the real thing: actual bounded tasks executed by task-scoped subagents that terminate when the task is done, behind the same spawn-work-complete-poof seam
- **later** — pluggable task adapters, a pile-up watchdog, and a settings screen for the box

## Canon and credit

Modeled after [Mr. Meeseeks](https://rickandmorty.fandom.com/wiki/Mr._Meeseeks) from *Rick and Morty*: created by the box to serve a single purpose, living in a constant state of pain, vanishing the moment the task is done so the suffering ends. The longer one stays alive, the more insane it becomes. This is a fan project; *Rick and Morty* and Mr. Meeseeks belong to their creators.

## License

MIT — see [LICENSE](LICENSE).
