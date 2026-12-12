"""Your Dog's One-Line Yelp Review of Living With You.

A Yelp review needs the rating, the complaint, and the thing the
reviewer keeps coming back for, all from the dog's side of the
household. The complaint is the closed bathroom door, the ultimate
betrayal of a dog who follows his person everywhere; the dog calls
himself the host's best employee, which is how a dog would reason
about loyalty. The reason for returning is pinned to one household:
the blue sock he now legally owns.
"""

import os

LINE = (
    "★★★★☆ Cozy floors, stingy toast portions, and the host keeps "
    "closing the bathroom door on his best employee; I return daily "
    "for the blue sock I legally own now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "gate: entry must be 1-199 characters"
    assert "\n" not in LINE, "brief: one line"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: one complete sentence, full stop included"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE}  ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
