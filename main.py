"""SpoonCoin - One-Line Memecoin Pitch.

Writes a single invented memecoin pitch to /output/entry.txt.
Deterministic: the same line on every run, no randomness, no network.
"""

import os

PITCH = "SpoonCoin: our roadmap has no fork \u2014 we own one spoon, and it's bent."


def main() -> None:
    # Gate mirror: the sealed scorer accepts 1-160 UTF-8 chars, not blank only.
    if not 1 <= len(PITCH) <= 160 or not PITCH.strip():
        raise SystemExit("pitch fails the 1-160 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
