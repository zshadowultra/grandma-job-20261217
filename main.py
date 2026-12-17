"""Grandma job explanation: one sentence, at most 25 words."""
import pathlib

LINE = (
    "Grandma, I'm a data analyst: I count who bought which socks, "
    "then tell the shop which ones to park beside the till."
)


def main() -> None:
    words = LINE.split()
    # One sentence only: grandma should not need a second read.
    assert LINE.count(".") == 1
    assert len(words) <= 25, len(words)
    assert 1 <= len(LINE) <= 200
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
