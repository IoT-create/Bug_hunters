"""Tests de la regle R5 : elements constitutifs et unites d'enseignement."""

import pytest

from gestnotes.ue import EC, UE


def test_moyenne_ue_est_ponderee_par_les_coefficients():
    ue = UE("UE1", 6, [EC("Maths", 1, 8), EC("Info", 3, 12)])
    assert ue.moyenne() == 11.0


def test_ue_validee_si_moyenne_egale_10_sans_note_eliminatoire():
    ue = UE("UE1", 6, [EC("Maths", 1, 10), EC("Info", 1, 10)])
    assert ue.est_validee() is True


def test_ue_non_validee_si_moyenne_sous_10():
    ue = UE("UE1", 6, [EC("Maths", 1, 9), EC("Info", 1, 10)])
    assert ue.est_validee() is False


def test_note_de_5_nest_pas_eliminatoire():
    ue = UE("UE1", 6, [EC("Maths", 1, 5), EC("Info", 1, 15)])
    assert ue.moyenne() == 10.0
    assert ue.a_note_eliminatoire() is False
    assert ue.est_validee() is True


def test_note_strictement_sous_5_est_eliminatoire():
    ue = UE("UE1", 6, [EC("Maths", 1, 4), EC("Info", 1, 16)])
    assert ue.moyenne() == 10.0
    assert ue.a_note_eliminatoire() is True
    assert ue.est_validee() is False


@pytest.mark.parametrize(
    "credits",
    [0, -1, -0.5],
    ids=["zero", "negatif", "negatif_decimal"],
)
def test_credits_non_positifs_refuses(credits):
    with pytest.raises(ValueError):
        UE("UE1", credits, [EC("Maths", 1, 10)])


@pytest.mark.parametrize(
    "coefficient",
    [0, -1, -0.5],
    ids=["zero", "negatif", "negatif_decimal"],
)
def test_coefficient_non_positif_refuse(coefficient):
    with pytest.raises(ValueError):
        EC("Maths", coefficient, 10)


def test_ue_sans_ec_refusee():
    with pytest.raises(ValueError):
        UE("UE1", 6, [])


@pytest.mark.parametrize(
    "note",
    [-1, 21, "10", None, True],
    ids=["negative", "trop_grande", "chaine", "none", "bool"],
)
def test_note_ec_invalide_refusee(note):
    with pytest.raises(ValueError):
        EC("Maths", 1, note)
