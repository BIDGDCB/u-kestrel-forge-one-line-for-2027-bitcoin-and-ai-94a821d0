"""One checkable 2027 call on Bitcoin and AI agents."""

from pathlib import Path

LINE = (
    "By the end of 2027, I expect at least one in twenty Bitcoin "
    "payments to be an AI agent settling a bill for data or compute, "
    "no human approving each one."
)
LIMIT = 200


def render() -> str:
    text = " ".join(LINE.split())
    assert 0 < len(text) <= LIMIT, len(text)
    assert "\n" not in text
    return text + "\n"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
