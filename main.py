"""The fridge texts at 3am: dry, needy, and reporting that the
leftover noodles have started charging rent for their shelf.
"""

import os

LINE = (
    "It's 3am and you're staring again — the leftover noodles "
    "have started charging rent, and I'm not the landlord."
)


def fridge_texts() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 112 characters, the fridge at 3am


if __name__ == "__main__":
    fridge_texts()
