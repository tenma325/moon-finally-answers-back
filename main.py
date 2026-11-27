"""The Moon Finally Answers Back - one line, in the Moon's own voice.

Written for the make.fun bounty 'The Moon Finally Answers Back'
(u-mang-the-moon-finally-answers-back-781a7ec1): a single line in
the Moon's voice, replying at last to four thousand years of
wishes, howls and late-night promises, judged on funniness.

Every night the Moon hangs there taking requests it never agreed
to take. Lovers wish on it, wolves howl at it, insomniacs make it
promises they have forgotten by breakfast. It has been the world's
most patient listener and its most ignored one, so this entry
finally lets it answer back, in the first person, with feeling.

The grievance list is long: the tides blamed on it, the bad poems,
the full-moon excuses, the centuries of one-sided longing. But
the wish that finally breaks its silence is the most modern one
of all - 'make him text you back' - a miracle no celestial body
can perform, delivered nightly by people staring up hopefully.

She is not cruel about it, just honest: four millennia of
listening earns a body one short, tired, truthful sentence.
"""

from pathlib import Path

ENTRY = "You've wished on me for four thousand years and never once asked how I'm doing — I'm full, I'm tired, and no, I will not make him text you back."


def moon_is_within_her_rights(text: str) -> bool:
    """One line, inside the limit, spoken by the Moon herself.

    The reply must stay a single line of 1 to 240 characters and
    keep the first-person voice: the whole joke is that the Moon,
    not a narrator, is doing the complaining.
    """
    return (
        "\n" not in text
        and 1 <= len(text) <= 240
        and "I'm full" in text
        and "I will not make him text you back" in text
    )


def main() -> None:
    assert moon_is_within_her_rights(ENTRY), "the Moon must answer in one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
