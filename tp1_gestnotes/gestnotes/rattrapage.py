"""Regle R9 : le rattrapage.

Implementation realisee en TDD : rouge, vert, refactorisation.
"""

SEUIL_RATTRAPAGE = 10


def note_apres_rattrapage(note_s1, note_r=None):
    """Renvoie la note retenue apres l'eventuel rattrapage (R9)."""
    if note_r is None:
        return note_s1
    return max(note_s1, note_r)
