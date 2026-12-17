"""Entry for make.fun bounty u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9."""
import os

ENTRY = "Grandma, I'm a data analyst: I count how many people bought socks, then tell the shop which socks to hide near the till."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
