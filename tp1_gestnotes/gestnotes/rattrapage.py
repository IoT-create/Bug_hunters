"""Règle R9 : le rattrapage.

Un étudiant qui a moins de 10 en session 1 peut passer le rattrapage.
La note retenue est alors la meilleure des deux notes.
"""

from gestnotes.notes import valider_note

SEUIL_RATTRAPAGE = 10


def note_apres_rattrapage(note_s1, note_r=None):
    """Renvoie la note retenue après l'éventuel rattrapage (R9).

    Les deux notes doivent être valides (R1). Sans note de rattrapage,
    la note de session 1 est conservée. Avec une note de rattrapage,
    l'étudiant doit avoir moins de 10 en session 1, sinon une ValueError
    est levée ; la meilleure des deux notes est alors retenue.
    """
    valider_note(note_s1)
    if note_r is None:
        return note_s1

    valider_note(note_r)
    if note_s1 >= SEUIL_RATTRAPAGE:
        raise ValueError(
            "Seul un étudiant sous 10 en session 1 peut passer le rattrapage"
        )
    return max(note_s1, note_r)
