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
