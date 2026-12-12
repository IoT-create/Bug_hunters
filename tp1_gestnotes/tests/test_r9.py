"""Tests de la regle R9 : rattrapage (demarche TDD)."""

import pytest

from gestnotes.rattrapage import note_apres_rattrapage


@pytest.mark.parametrize("note_s1", [8, 12])
def test_sans_note_de_rattrapage_conserve_la_note_de_session_1(note_s1):
    assert note_apres_rattrapage(note_s1) == note_s1
