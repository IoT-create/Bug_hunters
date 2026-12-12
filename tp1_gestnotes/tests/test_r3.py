"""Tests de la regle R3 : mention."""

import pytest

from gestnotes.notes import mention


@pytest.mark.parametrize(
    "moyenne, attendu",
    [
        (0, "Ajourné"),
        (9.99, "Ajourné"),
        (10, "Passable"),
        (11.99, "Passable"),
        (12, "Assez bien"),
        (13.99, "Assez bien"),
        (14, "Bien"),
        (15.99, "Bien"),
        (16, "Très bien"),
        (20, "Très bien"),
    ],
    ids=[
        "zero",
        "juste_sous_10",
        "10",
        "juste_sous_12",
        "12",
        "juste_sous_14",
        "14",
        "juste_sous_16",
        "16",
        "20",
    ],
)
def test_mention(moyenne, attendu):
    assert mention(moyenne) == attendu
