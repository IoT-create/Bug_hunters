"""Tests de la regle R2 : moyenne ponderee.

R2 : moyenne = somme(note x coefficient) / somme(coefficients), arrondie
a 2 decimales. Chaque note doit etre valide (R1), chaque coefficient doit
etre strictement positif, et les deux listes doivent etre non vides et de
meme longueur. Dans tous les autres cas, une ValueError est levee.
"""
import pytest

from gestnotes.notes import moyenne_ponderee


def test_moyenne_ponderee_simple():
    assert moyenne_ponderee([10, 14], [1, 1]) == 12.0


def test_moyenne_ponderee_avec_coefficients_differents():
    assert moyenne_ponderee([0, 18], [3, 1]) == 4.5


def test_moyenne_ponderee_est_arrondie_a_deux_decimales():
    assert moyenne_ponderee([10, 18], [1, 2]) == 15.33


def test_moyenne_ponderee_accepte_les_coefficients_decimaux():
    assert moyenne_ponderee([12, 8], [1.5, 0.5]) == 11.0


def test_moyenne_ponderee_accepte_une_note_de_20():
    assert moyenne_ponderee([20, 10], [1, 1]) == 15.0


@pytest.mark.parametrize(
    "notes, coefficients",
    [([], []), ([10], []), ([], [1])],
    ids=["deux_listes_vides", "coefficients_vides", "notes_vides"],
)
def test_listes_vides_levent_valueerror(notes, coefficients):
    with pytest.raises(ValueError):
        moyenne_ponderee(notes, coefficients)


@pytest.mark.parametrize(
    "notes, coefficients",
    [([10, 12], [1]), ([10], [1, 2]), ([10, 12, 14], [1, 1])],
    ids=["plus_de_notes", "plus_de_coefficients", "notes_en_plus"],
)
def test_listes_de_longueurs_differentes_levent_valueerror(notes, coefficients):
    with pytest.raises(ValueError):
        moyenne_ponderee(notes, coefficients)


@pytest.mark.parametrize(
    "coefficient",
    [0, -1, -0.5, "1", None, float("nan")],
    ids=["zero", "negatif", "negatif_decimal", "chaine", "none", "nan"],
)
def test_coefficient_invalide_leve_valueerror(coefficient):
    with pytest.raises(ValueError):
        moyenne_ponderee([10], [coefficient])


@pytest.mark.parametrize(
    "note",
    [-1, 21, "10", None, True],
    ids=["negative", "trop_grande", "chaine", "none", "bool"],
)
def test_note_invalide_leve_valueerror(note):
    with pytest.raises(ValueError):
        moyenne_ponderee([note], [1])


@pytest.mark.parametrize(
    "notes, coefficients",
    [(None, [1]), ([10], None)],
    ids=["notes_none", "coefficients_none"],
)
def test_entrees_non_iterables_levent_valueerror(notes, coefficients):
    with pytest.raises(ValueError):
        moyenne_ponderee(notes, coefficients)
