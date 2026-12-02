"""Use throwaway secrets so importing app.config never creates real key files."""
import io
import os

os.environ["MASTER_KEY_HEX"] = "00" * 32
os.environ["SESSION_SECRET"] = "test-only"

import numpy as np
import pytest
from PIL import Image

from app import quality


def png(pixels: np.ndarray) -> bytes:
    buf = io.BytesIO()
    Image.fromarray(pixels.astype("uint8")).save(buf, "PNG")
    return buf.getvalue()


@pytest.fixture
def noisy_png() -> bytes:
    return png(np.random.default_rng(0).integers(0, 255, (128, 128, 3)))


@pytest.fixture
def no_faces(monkeypatch):
    monkeypatch.setattr(quality, "detect_faces", lambda rgb: 0)
