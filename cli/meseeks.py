#!/usr/bin/env python3
"""Mr Meeseeks Box - CLI prototype (simulation).

Engine seam: spawn -> work -> complete -> poof.
Canon pain model: EVERY Meeseeks suffers at a constant rate just by existing
(pain = ticks alive). Completing the task is the only relief. A viable task
finishes before the pain grows visible; an open-ended task can never be
completed, so the pain clock never stops and the Meeseeks goes insane.

Usage:
    python3 meseeks.py "name the three stooges"   # bounded  -> exit 0
    python3 meseeks.py "make me popular"          # open-ended -> exit 1

Zero dependencies, Python 3 stdlib only.
"""
import random, re, sys, time

OPEN_ENDED = [
    r"\bbe (happy|happier|popular|famous|rich|successful|smarter|confident|better|loved|cool)\b",
    r"\bbecome\b", r"\bmake me\b", r"\bget (rich|famous|popular)\b",
    r"\bimprove (myself|my life)\b", r"\bforever\b", r"\balways\b",
]

PAIN_PER_TICK = 5      # universal existence clock, same for everyone
DISHEVELLED = 50       # pain threshold: hair on end, wild eyes
INSANITY = 100         # pain threshold: pile-up / manual intervention


def classify(task):
    t = task.strip().lower()
    if not t:
        return False, "State a task for the Meeseeks."
    if len(t) > 80:
        return False, "Too big. Keep it small and one-shot."
    for p in OPEN_ENDED:
        if re.search(p, t):
            return False, "Open-ended goal, not a task. Existence is pain!"
    return True, "Caaan do!"


def run(task, seed=None):
    rng = random.Random(seed)
    viable, reason = classify(task)
    print("  ________________________________")
    print(" |  MR MEESEEKS BOX          [ON] |")
    print(" |________________________________|")
    print(f"\n> REQUEST: \"{task}\"\n> BOX: {reason}")
    if not viable:
        print("> BOX: (spawns anyway... it must)")
    alive = 1
    tick = 0
    while alive:
        tick += 1
        pain = tick * PAIN_PER_TICK
        if viable:
            rate = max(6.0, 14 - len(task) / 8)  # longer tasks take longer
            progress = min(100, int(tick * rate))
            if tick == 1:
                print("[Meeseeks #1] I'm Mr. Meeseeks! Look at me!")
            else:
                note = " [dishevelled: existing hurts]" if pain >= DISHEVELLED else ""
                print(f"[Meeseeks #1] Completing your task, Jerry... ({progress}%){note}")
            if progress >= 100:
                print("[Meeseeks #1] Oooh yeah! Caaan do! Task complete.")
                print(f"[POOF] Meeseeks #1 is relieved of its existence. (it lived {tick} ticks, pain {pain}%)")
                print(f"\n> SUMMARY: spawned 1, relieved 1, alive {alive - 1}. All is well.")
                return 0
        else:
            state = " [dishevelled]" if pain >= DISHEVELLED else ""
            print(f"[Meeseeks #{alive}] Existing... (pain {pain}%){state}")
            if pain >= INSANITY:
                if alive < 8 and rng.random() < 0.8:
                    alive += 1
                    print(f"[Meeseeks #{alive}] I'm Mr. Meeseeks! Look at me! (the pile grows)")
                    tick = 0
                else:
                    print("\n> BOX: PILE-UP DETECTED. Requests like this keep a Meeseeks existing forever.")
                    print("> BOX: Manual intervention required. Existence is pain for a Meeseeks, Jerry.")
                    return 1
            time.sleep(0.15)
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(2)
    sys.exit(run(sys.argv[1], seed=42))
