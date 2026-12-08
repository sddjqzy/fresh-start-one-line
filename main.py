"""One Line, Anyone: Advice for a Fresh Start.

Writes a single original line of advice for someone starting over
to /output/entry.txt (falling back to ./output/entry.txt when the
sandbox output directory is not available).
"""

from pathlib import Path

LINE = "Do one small thing today that your future self will thank you for, then do it again tomorrow."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    assert text.count(".") == 1, "entry must be a single sentence"
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            print(f"wrote {len(text)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output location")


if __name__ == "__main__":
    main()
