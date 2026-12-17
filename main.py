from pathlib import Path

# One polite line for a catastrophic mistake: own it plainly, offer
# the rebuild, and let a tiny domestic courtesy carry the comedy.
LINE = (
    "Please forgive me — I deleted production, completely my fault. "
    "I've put a coaster under your coffee, and I'll personally "
    "rebuild every table and sit with you until it's back."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
