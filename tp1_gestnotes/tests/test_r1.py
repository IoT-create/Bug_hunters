import pytest

from gestnotes.notes import valider_note


@pytest.mark.parametrize(
    "note",
    [0, 20, 12, 7, 0.0, 20.0, 7.5, 19.99],
    ids=[
        "zero",
        "vingt",
        "entier",
        "entier_milieu",
        "zero_decimal",
        "vingt_decimal",
        "decimal",
        "presque_vingt",
    ],
)
def test_note_valide_est_renvoyee_telle_quelle(note):
    assert valider_note(note) == note


@pytest.mark.parametrize(
    "note",
    [-0.01, -1, -20, 20.01, 21, 100],
    ids=[
        "juste_sous_zero",
        "negatif",
        "negatif_borne",
        "juste_au_dessus_de_vingt",
        "au_dessus",
        "tres_au_dessus",
    ],
)
def test_note_hors_limites_leve_valueerror(note):
    with pytest.raises(ValueError):
        valider_note(note)


@pytest.mark.parametrize(
    "note",
    [None, "", "12", "0", [12], (12,), {"note": 12}, True, False, 12 + 0j],
    ids=[
        "none",
        "chaine_vide",
        "chaine",
        "chaine_zero",
        "liste",
        "tuple",
        "dictionnaire",
        "bool_true",
        "bool_false",
        "complexe",
    ],
)
def test_note_non_numerique_leve_valueerror(note):
    with pytest.raises(ValueError):
        valider_note(note)
