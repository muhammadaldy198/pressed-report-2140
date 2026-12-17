from pathlib import Path

# One polite line for a catastrophic mistake: own it plainly,
# receipt chain of courtesies, punch in the last words.
LINE = (
    "Please forgive me — at 2:14am I deleted production, all "
    "4.2 million rows, entirely my fault. I've refilled your "
    "coffee, watered your plant, and left my resignation "
    "unsigned on your desk, in case the rebuild needs a villain."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if not LINE.startswith("Please"):
        raise ValueError("say please first")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
