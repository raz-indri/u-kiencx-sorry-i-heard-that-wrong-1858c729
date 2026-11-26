"""Entry for make.fun bounty u-kiencx-sorry-i-heard-that-wrong-1858c729.

Writes the winning one-line smart-speaker apology to entry.txt.
"""
import os


def main():
    # Duel winner (7/7 pairwise wins): wordplay twist + deadpan undercut,
    # kept tight at 108 of 140 characters.
    line = "Sorry, I heard 'remind me to water the plants' as 'remind me to waterboard the plants.' They're talking now."
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
