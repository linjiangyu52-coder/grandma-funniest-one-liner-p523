"""Grandma's Funniest One-Liner entry.

Prints exactly one line: a text message in a grandma's voice,
kept within the competition's 120-character limit.

The joke: Grandma guards the Wi-Fi with Grandpa's birthday and
turns forgetting it into a test of love, with the public library
as the punishment for failing. Sweet on the surface, ruthless
underneath, and it lands in a single read.
"""

MAX_LENGTH = 120

LINE = (
    "Honey, the Wi-Fi password is Grandpa's birthday. "
    "Remember it if you loved him; the library if you didn't."
)


def check(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be a single line")
    if not line.strip():
        raise ValueError("the entry must not be empty")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"the entry is {len(line)} characters, over the "
            f"{MAX_LENGTH}-character limit"
        )
    return line


def main() -> None:
    print(check(LINE))


if __name__ == "__main__":
    main()
