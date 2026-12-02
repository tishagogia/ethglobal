from PIL import Image

from app.quality import dhash, hamming


def test_hamming_counts_differing_bits():
    assert hamming("0", "f") == 4
    assert hamming("abc", "abc") == 0


def test_dhash_is_stable_across_resizing():
    img = Image.radial_gradient("L")
    assert hamming(dhash(img), dhash(img.resize((128, 128)))) <= 3


def test_dhash_separates_opposite_gradients():
    img = Image.linear_gradient("L").rotate(90)
    assert hamming(dhash(img), dhash(img.rotate(180))) > 3
