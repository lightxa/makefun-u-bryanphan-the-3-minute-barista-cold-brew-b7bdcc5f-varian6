"""Paper-then-rest cold brew concentrate recipe entry.

Two stages set this apart: paper filtering first, then a sealed
12-hour fridge rest so bitter fines settle before serving. The
program writes one recipe, at most 180 characters, to
/output/entry.txt.
"""

from pathlib import Path

RECIPE = (
    "Paper-then-rest: 90g coarse coffee (sea-salt) + 675g cold water "
    "(1:7.5), steep 13h. Paper-filter, rest sealed 12h fridge; bitter "
    "fines settle. Serve 120g + 90g water + 60g ice."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(RECIPE, encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(
            RECIPE, encoding="utf-8"
        )


if __name__ == "__main__":
    main()
