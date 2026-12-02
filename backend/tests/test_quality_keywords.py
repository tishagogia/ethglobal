import pytest

from app.quality import heuristic_match


def test_word_fragments_do_not_match():
    assert heuristic_match("first stage of carton trust", [])[1] == []


@pytest.mark.parametrize("text, category", [
    ("rainy street", "weather"),
    ("foggy street", "weather"),
    ("two cars", "vehicle-damage"),
    ("scratched door", "vehicle-damage"),
    ("insurance form", "insurance"),
    ("mango leaves", "agriculture"),
    ("spotted leaf", "crop-disease"),
    ("IR reading", "ir-sensing"),
])
def test_real_words_still_match(text, category):
    assert category in heuristic_match(text, [])[1]
