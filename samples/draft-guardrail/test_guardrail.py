from guardrail import banned_words, check_text_rules, status_for

CELL = "game-changer, synergy; hope this finds you well\nAlso avoid em and en dashes."


def test_cell_is_split_on_commas_semicolons_and_new_lines():
    assert banned_words(CELL) == ["game-changer", "synergy", "hope this finds you well"]


def test_long_sentences_in_the_cell_are_not_treated_as_words():
    assert banned_words("unique. Also avoid em and en dashes in every email we send.") == ["unique"]


def test_clean_draft_passes():
    assert check_text_rules("Dear Ana,\n\nOur lamps are made in Barcelona.", banned_words(CELL)) == []


def test_banned_phrase_is_found_whatever_the_case():
    problems = check_text_rules("Hope This Finds You Well.", banned_words(CELL))
    assert problems == ["banned word: hope this finds you well"]


def test_em_and_en_dashes_are_caught():
    assert check_text_rules("Light \u2014 and shadow", []) == ["contains an em or en dash"]
    assert check_text_rules("9\u201312 November", []) == ["contains an em or en dash"]


def test_curly_apostrophes_do_not_hide_a_banned_phrase():
    assert check_text_rules("Don\u2019t miss out", banned_words("don't miss out")) == ["banned word: don't miss out"]


def test_every_problem_is_reported_not_only_the_first():
    problems = check_text_rules("Synergy \u2014 a game-changer", banned_words(CELL))
    assert len(problems) == 3


def test_a_draft_with_problems_never_looks_ready():
    assert status_for([]) == "Draft Ready"
    assert status_for(["banned word: synergy"]) == "Needs Review"
