from os import environ as env
from pathlib import Path as P

QUIP = "He said 'just one more video' at 2% battery — so now I'm a hostage negotiator, and the hostage is me."

def main():
    out_dir = P(env.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(QUIP, encoding="utf-8")

if __name__ == "__main__":
    main()
