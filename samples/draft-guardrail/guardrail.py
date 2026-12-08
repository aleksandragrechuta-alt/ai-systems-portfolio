"""Plain-code checks that every AI-written email must pass before a person sees it.

Taken from my B2B outreach pipeline and made standalone. In the live system the
banned list comes from a spreadsheet tab that a non-technical person edits, the
checks run on every first email, follow-up, reply and translation, and a draft
with problems is marked "Needs Review" with the reasons written next to it.
The model is never asked to judge its own text: these rules are code.
"""
import re


def _normalise(text: str) -> str:
    """Lower-case and straighten curly apostrophes, so "don't" matches either way."""
    return text.lower().replace("\u2019", "'").replace("\u2018", "'")


def banned_words(cell: str) -> list[str]:
    """Turn the free-text "Banned words" cell into a list a machine can check.

    People write this cell by hand: commas, semicolons or new lines between items,
    and sometimes a full sentence such as "Also avoid dashes." Sentences are
    skipped here; rules like that one get their own check below.
    """
    words = []
    for item in re.split(r"[,;\n]|\.\s", _normalise(cell)):
        item = item.strip().strip(".").strip()
        if item and len(item.split()) <= 5 and not item.startswith("also "):
            words.append(item)
    return words


def check_text_rules(text: str, words: list[str]) -> list[str]:
    """Return a list of problems in plain language. An empty list means the draft passes."""
    problems = []
    if re.search(r"[\u2014\u2013]", text):
        problems.append("contains an em or en dash")
    lower = _normalise(text)
    for w in words:
        if w in lower:
            problems.append(f"banned word: {w}")
    return problems


def status_for(problems: list[str]) -> str:
    """A draft with problems can still be read, but it cannot look ready."""
    return "Needs Review" if problems else "Draft Ready"


if __name__ == "__main__":
    cell = "game-changer, synergy; hope this finds you well\nAlso avoid em and en dashes."
    draft = "Dear Ana,\n\nI hope this finds you well \u2014 our lamps are a game-changer."
    found = check_text_rules(draft, banned_words(cell))
    print(status_for(found))
    for p in found:
        print(" -", p)
