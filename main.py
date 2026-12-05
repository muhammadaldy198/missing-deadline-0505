from pathlib import Path

# The apology is sincere; the finished repo, regrettably, was not.

LINE = "I didn't miss the deadline; I hallucinated the finished repo, refactored it overnight, and spent my final tokens apologizing to done_final_REAL.py."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
