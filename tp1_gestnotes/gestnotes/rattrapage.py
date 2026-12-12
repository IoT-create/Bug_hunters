"""Regle R9 : le rattrapage.

Implementation realisee en TDD : rouge, vert, refactorisation.
"""

from gestnotes.notes import valider_note

SEUIL_RATTRAPAGE = 10


def note_apres_rattrapage(note_s1, note_r=None):
    """Renvoie la note retenue apres l'eventuel rattrapage (R9)."""
    valider_note(note_s1)
    if note_r is None:
        return note_s1
    valider_note(note_r)
    if note_s1 >= SEUIL_RATTRAPAGE:
        raise ValueError("Seul un etudiant sous 10 en session 1 peut passer le rattrapage")
    return max(note_s1, note_r)
