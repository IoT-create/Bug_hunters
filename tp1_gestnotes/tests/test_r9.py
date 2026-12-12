"""Tests de la regle R9 : rattrapage (demarche TDD)."""

import pytest

from gestnotes.rattrapage import note_apres_rattrapage


@pytest.mark.parametrize("note_s1", [8, 12])
def test_sans_note_de_rattrapage_conserve_la_note_de_session_1(note_s1):
    assert note_apres_rattrapage(note_s1) == note_s1


@pytest.mark.parametrize(
    "note_s1, note_r, attendu",
    [(8, 12, 12), (8, 5, 8), (9.99, 12, 12)],
)
def test_la_meilleure_des_deux_notes_est_retenue(note_s1, note_r, attendu):
    assert note_apres_rattrapage(note_s1, note_r) == attendu


@pytest.mark.parametrize("note_s1", [10, 12, 19.99])
def test_rattrapage_refuse_si_session_1_deja_validee(note_s1):
    with pytest.raises(ValueError):
        note_apres_rattrapage(note_s1, 12)


@pytest.mark.parametrize(
    "note_s1",
    [-1, 21, "10", None, True],
    ids=["negative", "trop_grande", "chaine", "none", "bool"],
)
def test_note_session_1_invalide_leve_valueerror(note_s1):
    with pytest.raises(ValueError):
        note_apres_rattrapage(note_s1)


@pytest.mark.parametrize(
    "note_r",
    [-1, 21, "10", True],
    ids=["negative", "trop_grande", "chaine", "bool"],
)
def test_note_rattrapage_invalide_leve_valueerror(note_r):
    with pytest.raises(ValueError):
        note_apres_rattrapage(8, note_r)
