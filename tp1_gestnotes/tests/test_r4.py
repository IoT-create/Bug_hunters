"""Tests de la regle R4 : etudiant."""

import pytest

from gestnotes.etudiant import Etudiant


@pytest.mark.parametrize("matricule", ["ETU123456", "ETU000000", "ETU999999"])
def test_matricule_valide(matricule):
    etudiant = Etudiant(matricule, "Alice")
    assert etudiant.matricule == matricule


def test_email_est_facultatif():
    assert Etudiant("ETU123456", "Alice").email is None
    assert (
        Etudiant("ETU123456", "Alice", "alice@example.com").email
        == "alice@example.com"
    )


@pytest.mark.parametrize(
    "nom, attendu",
    [("  Alice  ", "Alice"), ("\tAlice\n", "Alice")],
    ids=["espaces", "tabulations_et_saut_de_ligne"],
)
def test_nom_est_enregistre_sans_espaces_de_debut_et_de_fin(nom, attendu):
    etudiant = Etudiant("ETU123456", nom)
    assert etudiant.nom == attendu


@pytest.mark.parametrize(
    "matricule",
    [
        "ETU12345",
        "ETU1234567",
        "ETU123456X",
        "ETU123456 ",
        " ETU123456",
        "ETU123456\n",
        "etu123456",
        "ETU12345A",
        "ABC123456",
        "",
        None,
        123456,
    ],
    ids=[
        "cinq_chiffres",
        "sept_chiffres",
        "lettre_apres",
        "espace_apres",
        "espace_avant",
        "saut_de_ligne_apres",
        "minuscules",
        "lettre_dans_les_chiffres",
        "mauvais_prefixe",
        "vide",
        "none",
        "entier",
    ],
)
def test_matricule_invalide_leve_valueerror(matricule):
    with pytest.raises(ValueError):
        Etudiant(matricule, "Alice")


@pytest.mark.parametrize(
    "nom",
    ["", "   ", "\t", "\n", " \t\n ", None, 123],
    ids=[
        "vide",
        "espaces",
        "tabulation",
        "saut_de_ligne",
        "espaces_mixtes",
        "none",
        "entier",
    ],
)
def test_nom_invalide_leve_valueerror(nom):
    with pytest.raises(ValueError):
        Etudiant("ETU123456", nom)
