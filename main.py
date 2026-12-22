"""Empty Mug, 3 PM: one text, at most 160 characters.

The mug frames its refill as a parcel delivery and names its owner
as the courier who has not moved yet.
"""

import os

TEXT = (
    "Delivery update: your 3 PM refill is out for delivery to me, "
    "your empty mug. Courier: you. Status: still sitting down. Please move."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
