"""Tests de la regle R6 : semestre."""

from gestnotes.ue import EC, UE, Semestre


def _ue(code, credits, notes, coefficients=None):
    if coefficients is None:
        coefficients = [1] * len(notes)
    ecs = [
        EC(f"{code}-EC{i}", coefficient, note)
        for i, (note, coefficient) in enumerate(zip(notes, coefficients))
    ]
    return UE(code, credits, ecs)


def test_moyenne_semestre_ponderee_par_les_credits():
    semestre = Semestre([_ue("UE1", 6, [10]), _ue("UE2", 3, [16])])
    assert semestre.moyenne() == 12.0


def test_semestre_valide_si_moyenne_egale_10_et_aucune_ue_sous_8():
    semestre = Semestre([_ue("UE1", 6, [10]), _ue("UE2", 4, [10])])
    assert semestre.moyenne() == 10.0
    assert semestre.est_valide() is True


def test_semestre_invalide_si_moyenne_sous_10():
    semestre = Semestre([_ue("UE1", 1, [10]), _ue("UE2", 1, [8])])
    assert semestre.moyenne() == 9.0
    assert semestre.est_valide() is False


def test_semestre_invalide_si_une_ue_est_sous_8_meme_si_moyenne_suffisante():
    semestre = Semestre([_ue("UE1", 6, [15]), _ue("UE2", 4, [7])])
    assert semestre.moyenne() == 11.8
    assert semestre.est_valide() is False


def test_ue_de_moyenne_8_ne_bloque_pas():
    semestre = Semestre([_ue("UE1", 1, [12]), _ue("UE2", 1, [8])])
    assert semestre.moyenne() == 10.0
    assert semestre.est_valide() is True


def test_credits_obtenus_tous_les_credits_si_semestre_valide():
    semestre = Semestre([_ue("UE1", 6, [12]), _ue("UE2", 3, [8])])
    assert semestre.est_valide() is True
    assert semestre.credits_obtenus() == 9


def test_credits_obtenus_seulement_pour_les_ue_validees_si_semestre_invalide():
    semestre = Semestre([_ue("UE1", 6, [15]), _ue("UE2", 4, [7])])
    assert semestre.est_valide() is False
    assert semestre.credits_obtenus() == 6


def test_credits_obtenus_avec_une_ue_validee_et_une_ue_non_validee():
    semestre = Semestre([_ue("UE1", 1, [10]), _ue("UE2", 1, [8])])
    assert semestre.est_valide() is False
    assert semestre.credits_obtenus() == 1
