#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes the entry sentence to /output/entry.txt. Deterministic, stdlib only.
The file holds exactly one sentence (176 characters, no trailing newline):
grow AgentQuest by turning each daily check-in into one shard of that
week's badge — seven shards forge the badge, so a missed day leaves it
visibly unfinished.
"""

from pathlib import Path

SENTENCE = (
    "Turn every daily check-in into one shard of that week's badge, "
    "and let seven shards forge the badge itself, so a missed day "
    "leaves the badge visibly unfinished on your profile."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: 1-240 characters, a single sentence, nothing but the sentence.
    # No trailing newline: the gate counts characters, so the file is
    # exactly the 176-character sentence.
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert SENTENCE == SENTENCE.strip() and "\n" not in SENTENCE
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    assert len(SENTENCE) == 176
    # 176 bytes in UTF-8 (ASCII only); the exact count pins the file
    # against silent edits.
    assert len(SENTENCE.encode("utf-8")) == 176
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
