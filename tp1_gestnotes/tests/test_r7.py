"""Tests de la regle R7 : classement."""

from gestnotes.bulletin import classement


def test_classement_vide():
    assert classement([]) == []


def test_classement_trie_par_moyenne_decroissante():
    resultat = classement(
        [("ETU000001", 10), ("ETU000002", 15), ("ETU000003", 12)]
    )
    assert [moyenne for _, _, moyenne in resultat] == [15, 12, 10]
    assert [rang for rang, _, _ in resultat] == [1, 2, 3]


def test_classement_ex_aequo_et_rang_suivant_saute():
    resultat = classement([("A", 15), ("B", 12), ("C", 12), ("D", 10)])
    rangs = {matricule: rang for rang, matricule, _ in resultat}
    assert rangs == {"A": 1, "B": 2, "C": 2, "D": 4}


def test_classement_trois_ex_aequo():
    resultat = classement(
        [("A", 15), ("B", 12), ("C", 12), ("D", 12), ("E", 10)]
    )
    rangs = {matricule: rang for rang, matricule, _ in resultat}
    assert rangs == {"A": 1, "B": 2, "C": 2, "D": 2, "E": 5}


def test_classement_ex_aequo_en_tete():
    resultat = classement([("A", 15), ("B", 15), ("C", 10)])
    rangs = {matricule: rang for rang, matricule, _ in resultat}
    assert rangs == {"A": 1, "B": 1, "C": 3}
