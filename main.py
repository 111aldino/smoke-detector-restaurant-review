"""Smoke Detector Restaurant Review — Make Fun entry.

Writes one line (max 180 characters) to /output/entry.txt: a restaurant
review of a burnt dinner, in the voice of the kitchen smoke detector
that watched it happen and went off screaming.
"""

import os

LINE = (
    "Ambience: chef on a chair, waving a tea towel at my screaming. "
    "Cuisine: charcoal chicken. "
    "Service: battery removed, pan still blasting. One star."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith("One star.")  # the review's verdict, last
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
