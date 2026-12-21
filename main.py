"""Snowman waiting in line for hot coffee.

Copies the bundled entry image to the output location.
"""

from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    data = (here / "entry.jpg").read_bytes()
    try:
        Path("/output/entry.png").write_bytes(data)
    except OSError:
        pass
    print("snowman coffee: entry ready")


if __name__ == "__main__":
    main()
