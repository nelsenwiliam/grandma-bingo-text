"""Write Grandma's one-line text to /output/entry.txt.

The joke was chosen from ten candidates judged against the brief:
a real grandma text, funny in one read, gentle mischief, fresh.
Bingo matchmaking wins: Margaret's granddaughter, Ruth's casserole,
then Dot's wink escalates from helpful to flirty in one breath,
and "Pray for me x" is exactly how she would sign off a text.
"""

from pathlib import Path

LINE = (
    "Honey, I told bingo you're single. Margaret offered her "
    "granddaughter, Ruth a casserole, Dot just winked. Pray for me x"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
