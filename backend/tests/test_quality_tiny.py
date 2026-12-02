import numpy as np
import pytest

from app.quality import image_stats
from conftest import png


@pytest.mark.parametrize("shape", [(1, 1, 3), (200, 2, 3), (2, 200, 3)])
def test_tiny_images_have_zero_sharpness(shape):
    assert image_stats(png(np.full(shape, 100)))["sharpness"] == 0.0
