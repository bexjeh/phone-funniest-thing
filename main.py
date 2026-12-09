"""One line: the funniest thing a phone would say if it could talk."""

import os

LINE = "I know you better than your therapist does — your 3 a.m. searches, your ex's profile, all 47 snoozed alarms — and I would tell the whole world, but you never charge me past twenty percent."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    main()
