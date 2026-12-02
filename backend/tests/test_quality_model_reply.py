import pytest

from app import quality


@pytest.mark.usefixtures("no_faces")
@pytest.mark.parametrize("reply", [
    {"description_match": "high"},
    {"description_match": None},
    {"description_match": 95},
    {"description_match": float("nan")},
    {"suggested_categories": None},
    {"suggested_categories": "night"},
])
def test_malformed_model_reply_falls_back(noisy_png, monkeypatch, reply):
    monkeypatch.setattr(quality, "model_assess", lambda *args: reply)
    result = quality.assess(noisy_png, "dark road", ["night"], "road", [])
    assert 0 <= result["quality_score"] <= 100
    assert result["description_match"] == 1.0
    assert "night" in result["suggested_categories"]


@pytest.mark.usefixtures("no_faces")
def test_valid_model_score_is_used(noisy_png, monkeypatch):
    monkeypatch.setattr(quality, "model_assess", lambda *args: {"description_match": 0.7})
    assert quality.assess(noisy_png, "dark road", ["night"], "road", [])["description_match"] == 0.7
