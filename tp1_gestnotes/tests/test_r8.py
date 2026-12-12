"""Tests de la regle R8 : bulletin."""

from unittest.mock import Mock

from gestnotes.bulletin import Bulletin
from gestnotes.etudiant import Etudiant
from gestnotes.ue import EC, UE, Semestre


class EtudiantFactice:
    def __init__(self, matricule, nom, email=None):
        self.matricule = matricule
        self.nom = nom
        self.email = email


class SemestreFactice:
    def __init__(self, moyenne, valide):
        self._moyenne = moyenne
        self._valide = valide

    def moyenne(self):
        return self._moyenne

    def est_valide(self):
        return self._valide


def test_contenu_semestre_valide():
    bulletin = Bulletin(
        EtudiantFactice("ETU123456", "Alice", "alice@example.com"),
        SemestreFactice(14.5, True),
    )
    assert bulletin.contenu() == {
        "matricule": "ETU123456",
        "nom": "Alice",
        "moyenne": 14.5,
        "mention": "Bien",
        "decision": "Validé",
    }


def test_contenu_semestre_non_valide():
    bulletin = Bulletin(
        EtudiantFactice("ETU123456", "Alice"),
        SemestreFactice(9.75, False),
    )
    assert bulletin.contenu() == {
        "matricule": "ETU123456",
        "nom": "Alice",
        "moyenne": 9.75,
        "mention": "Ajourné",
        "decision": "Non validé",
    }


def test_contenu_avec_objets_reels():
    etudiant = Etudiant("ETU123456", "  Alice  ", "alice@example.com")
    semestre = Semestre([UE("UE1", 6, [EC("Maths", 1, 14)])])
    contenu = Bulletin(etudiant, semestre).contenu()
    assert contenu["matricule"] == "ETU123456"
    assert contenu["nom"] == "Alice"
    assert contenu["moyenne"] == 14.0
    assert contenu["mention"] == "Bien"
    assert contenu["decision"] == "Validé"


def test_publier_sans_email_nenvoie_rien_et_renvoie_false():
    service_mail = Mock()
    bulletin = Bulletin(
        EtudiantFactice("ETU123456", "Alice", None),
        SemestreFactice(14.5, True),
    )
    assert bulletin.publier(service_mail) is False
    service_mail.envoyer.assert_not_called()


def test_publier_avec_email_envoie_une_seule_fois_et_renvoie_true():
    service_mail = Mock()
    bulletin = Bulletin(
        EtudiantFactice("ETU123456", "Alice", "alice@example.com"),
        SemestreFactice(14.5, True),
    )
    assert bulletin.publier(service_mail) is True
    service_mail.envoyer.assert_called_once()
    assert service_mail.envoyer.call_args.args[0] == "alice@example.com"
