"""The worst advice I ever actually followed, in one line."""

import os

CONFESSION = (
    "'Just wing the presentation' \u2014 I did, and now my slides "
    "now have a fan club of exactly one: the exit sign."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")
    print(CONFESSION)


if __name__ == "__main__":
    main()
