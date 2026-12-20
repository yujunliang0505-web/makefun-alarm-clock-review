"""A one-line alarm clock review.

The gag: five stars for a product whose whole job is betrayal,
and snooze reframed as a paid subscription to regret.
Written to /output/entry.txt, with a local fallback folder.
"""

from pathlib import Path

REVIEW = (
    "Five stars: it has never once let me sleep in, which is "
    "exactly the betrayal I paid for; snooze is just a "
    "subscription to regret."
)
GATE = 140  # the bounty's stated cap, tighter than the 500 gate


def main():
    length = len(REVIEW)
    if not 1 <= length <= GATE:
        raise SystemExit(f"review is {length} chars, gate is 1..{GATE}")
    spots = [Path("/output"), Path(__file__).resolve().parent / "output"]
    for spot in spots:
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(REVIEW + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({length} chars): {REVIEW}")
        return
    raise SystemExit("no folder would accept the review")


if __name__ == "__main__":
    main()
