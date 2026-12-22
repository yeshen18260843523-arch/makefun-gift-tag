"""A gift tag signed by the household object nobody thanks."""
from pathlib import Path

RUG_HIDDEN_CONFESSION = (
    "To: Mom. From: the extension cord you hid under the rug in 2018, "
    "warm, still blinking, still waiting for an apology."
)
TAG_CEILING = 120
OUTPUT_PATH = Path("/output/entry.txt")


def inspect_tag(tag: str) -> str:
    """Check the tag keeps its label shape and stays one physical line."""
    if not tag.startswith("To: "):
        raise ValueError("gift tag must open with a recipient")
    if " From: " not in tag:
        raise ValueError("gift tag must name its unlikely sender")
    if "\n" in tag or "\r" in tag:
        raise ValueError("gift tag must fit on a single line")
    if len(tag) > TAG_CEILING:
        raise ValueError(f"gift tag is {len(tag)} characters; limit is {TAG_CEILING}")
    if len(tag) < 100:
        raise ValueError("gift tag needs enough detail to land the joke")
    if tag != tag.strip() or not tag.endswith("."):
        raise ValueError("gift tag must be trimmed and end with a full stop")
    return tag

def leave_under_tree() -> None:
    tag = inspect_tag(RUG_HIDDEN_CONFESSION)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(tag, encoding="utf-8")


if __name__ == "__main__":
    leave_under_tree()
