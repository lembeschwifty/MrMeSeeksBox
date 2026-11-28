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
    print()
    print(f'You press the button and say: "{task}"')
    if viable:
        print('The box replies: "Caaan do! That is a task a Meeseeks can finish."')
    else:
        print(f'The box replies: "{reason}"')
        print("It spawns a Meeseeks anyway... it must.")

    alive = 1
    tick = 0
    spawn_events = 1
    while alive:
        tick += 1
        pain = tick * PAIN_PER_TICK
        if viable:
            rate = max(6.0, 14 - len(task) / 8)  # longer tasks take longer
            progress = min(100, int(tick * rate))
            if tick == 1:
                print('A Mr. Meeseeks appears: "I\'m Mr. Meeseeks! Look at me!"')
                print("He gets to work on your task...")
            elif pain >= DISHEVELLED:
                print(f"He is {progress}% done, but existing is starting to hurt him.")
            else:
                print(f"He is {progress}% done, still feeling fine.")
            if progress >= 100:
                print('He finishes: "Oooh yeah! Caaan do!"')
                print(f"POOF. The Meeseeks vanishes after {tick} ticks of life, "
                      f"happy to be relieved of his existence.")
                print()
                print("All is well.")
                print(f"In this run, the box spawned 1 Meeseeks, he completed 1 task, "
                      f"and 0 Meeseeks are left existing.")
                return 0
        else:
            if pain < DISHEVELLED:
                print(f"Meeseeks #{alive} tries to complete your request... but it never ends. (pain {pain}%)")
            else:
                print(f"Meeseeks #{alive} is dishevelled now. His hair is on end and his eyes are wild. (pain {pain}%)")
            if pain >= INSANITY:
                if alive < 8 and rng.random() < 0.8:
                    alive += 1
                    spawn_events += 1
                    print(f'In desperation, Meeseeks #{alive - 1} presses the box. '
                          f'Another Meeseeks appears: "I\'m Mr. Meeseeks! Look at me!" (the pile grows)')
                    tick = 0
                else:
                    print()
                    print("The box has had enough. PILE-UP DETECTED.")
                    print(f'A request like "{task}" can never be completed, so these '
                          f"Meeseeks would keep existing forever.")
                    print("You would have to intervene manually.")
                    print("Existence is pain for a Meeseeks, Jerry.")
                    print()
                    print(f"In this run, the box spawned {spawn_events} Meeseeks, none of them "
                          f"completed the request, and {alive} are still existing in pain.")
                    return 1
            time.sleep(0.15)
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(2)
    sys.exit(run(sys.argv[1], seed=42))
