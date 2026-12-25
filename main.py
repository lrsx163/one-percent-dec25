"""The Flashlight Search — last words from a phone at 1 percent."""

import os

ENTRY = (
    "I'm at 1%, and you're using me as a flashlight "
    "to find my charger. I've seen how this ends."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
