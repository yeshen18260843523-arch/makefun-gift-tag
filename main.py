"""A gift tag written by the ladder that survived hanging the lights."""

from pathlib import Path

TAG_TEXT = "To: Dad. From: the ladder. Sorry about the lights, the gutter, and pretending I was sturdy."
TAG_LIMIT = 120
REQUIRED_WORDS = ("Dad", "ladder", "lights")


def check_tag(text: str) -> None:
    if len(text) > TAG_LIMIT:
        raise ValueError(f"gift tag is {len(text)} chars, limit is {TAG_LIMIT}")
    missing = [word for word in REQUIRED_WORDS if word not in text]
    if missing:
        raise ValueError(f"gift tag missing required words: {missing}")


def deliver_tag() -> Path:
    check_tag(TAG_TEXT)
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(TAG_TEXT, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path(__file__).with_name("entry.txt")
        fallback.write_text(TAG_TEXT, encoding="utf-8")
        return fallback


if __name__ == "__main__":
    written_to = deliver_tag()
    print(f"gift-tag: {len(TAG_TEXT)} chars -> {written_to}")
