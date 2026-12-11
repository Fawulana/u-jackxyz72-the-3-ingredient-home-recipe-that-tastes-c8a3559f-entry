"""Write the one-line recipe entry to /output/entry.txt.

Three ingredients only; the elevating trick is toasting the pepper and
emulsifying off the heat with starchy pasta water (not a fourth ingredient).
"""

import os

LINE = (
    "Spaghetti, Pecorino Romano, cracked black pepper: toast pepper, "
    "toss off heat with starchy water till sauce clings like silk to "
    "each strand—Rome in 12 minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
