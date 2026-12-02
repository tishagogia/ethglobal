import numpy as np
import pytest

from app import quality
from conftest import png

pytestmark = pytest.mark.usefixtures("no_faces")


def run(data, existing=()):
    return quality.assess(data, "wet road at night", ["night"], "road", list(existing), use_model=False)


def test_good_image_is_approved(noisy_png):
    result = run(noisy_png)
    assert result["approved"], result["rejection_reasons"]


def test_corrupt_file_is_rejected():
    assert "corrupted" in run(b"not an image")["rejection_reasons"][0]


def test_small_image_is_rejected():
    assert "resolution below 96px" in run(png(np.zeros((50, 50, 3))))["rejection_reasons"]


@pytest.mark.parametrize("level", [0, 255])
def test_bad_exposure_is_rejected(level):
    assert "image is over- or under-exposed" in run(png(np.full((128, 128, 3), level)))["rejection_reasons"]


def test_flat_image_is_rejected_as_blurry():
    assert "image is too blurry" in run(png(np.full((128, 128, 3), 120)))["rejection_reasons"]


def test_duplicate_is_rejected(noisy_png):
    phash = run(noisy_png)["phash"]
    assert "near-duplicate of an existing sample" in run(noisy_png, [phash])["rejection_reasons"]


def test_detected_face_is_rejected(noisy_png, monkeypatch):
    monkeypatch.setattr(quality, "detect_faces", lambda rgb: 1)
    result = run(noisy_png)
    assert not result["approved"] and result["privacy"]["risk"] == "high"
