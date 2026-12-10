"""Calculs de moyennes et de validation pour le BUT.

Règles appliquées (à vérifier dans le règlement des études de ton IUT) :
- une UE est validée si sa moyenne est >= 10 ;
- les deux UE d'une même compétence sur une année (semestre impair + pair)
  forment un RCUE ; si la moyenne des deux UE est >= 10, les deux UE sont
  validées, y compris par compensation.
"""

from __future__ import annotations

from dataclasses import dataclass

SEUIL_VALIDATION = 10.0
NOTE_MAX = 20.0


@dataclass(frozen=True)
class Evaluation:
    """Une ressource ou une SAÉ, avec ses coefficients par UE."""

    nom: str
    coefficients: dict[str, float]


def _verifier_note(nom: str, note: float) -> None:
    if not 0 <= note <= NOTE_MAX:
        raise ValueError(f"Note invalide pour « {nom} » : {note} (attendu entre 0 et 20)")


def moyenne_ue(
    ue: str, evaluations: list[Evaluation], notes: dict[str, float]
) -> float | None:
    """Moyenne pondérée d'une UE sur les évaluations déjà notées.

    Renvoie None si aucune évaluation de cette UE n'a encore de note.
    """
    total_points = 0.0
    total_coefs = 0.0
    for ev in evaluations:
        coef = ev.coefficients.get(ue, 0)
        if coef <= 0 or ev.nom not in notes:
            continue
        note = notes[ev.nom]
        _verifier_note(ev.nom, note)
        total_points += note * coef
        total_coefs += coef
    if total_coefs == 0:
        return None
    return total_points / total_coefs


def moyennes_ues(
    ues: list[str], evaluations: list[Evaluation], notes: dict[str, float]
) -> dict[str, float | None]:
    """Moyenne de chaque UE."""
    return {ue: moyenne_ue(ue, evaluations, notes) for ue in ues}


def statut_ue(moyenne: float | None) -> str:
    """Statut d'une UE à partir de sa moyenne."""
    if moyenne is None:
        return "pas encore de note"
    return "validée" if moyenne >= SEUIL_VALIDATION else "non validée"


def note_minimale(
    ue: str,
    evaluation_visee: str,
    evaluations: list[Evaluation],
    notes: dict[str, float],
    objectif: float = SEUIL_VALIDATION,
) -> float | None:
    """Note minimale à obtenir dans `evaluation_visee` pour atteindre `objectif` dans l'UE.

    Seules les évaluations déjà notées et l'évaluation visée sont prises en compte.
    Renvoie 0 si l'objectif est déjà assuré, None s'il est impossible (> 20)
    ou si l'évaluation visée ne compte pas dans cette UE.
    """
    cible = next((ev for ev in evaluations if ev.nom == evaluation_visee), None)
    if cible is None or cible.coefficients.get(ue, 0) <= 0:
        return None
    coef_cible = cible.coefficients[ue]

    points_connus = 0.0
    coefs_connus = 0.0
    for ev in evaluations:
        coef = ev.coefficients.get(ue, 0)
        if coef <= 0 or ev.nom == evaluation_visee or ev.nom not in notes:
            continue
        _verifier_note(ev.nom, notes[ev.nom])
        points_connus += notes[ev.nom] * coef
        coefs_connus += coef

    besoin = (objectif * (coefs_connus + coef_cible) - points_connus) / coef_cible
    if besoin <= 0:
        return 0.0
    if besoin > NOTE_MAX:
        return None
    return round(besoin, 2)


def rcue(moyenne_impair: float | None, moyenne_pair: float | None) -> dict:
    """Bilan d'un regroupement cohérent d'UE (même compétence, même année)."""
    if moyenne_impair is None or moyenne_pair is None:
        return {"moyenne": None, "statut": "incomplet"}
    moyenne = (moyenne_impair + moyenne_pair) / 2
    if moyenne < SEUIL_VALIDATION:
        statut = "non validé"
    elif moyenne_impair >= SEUIL_VALIDATION and moyenne_pair >= SEUIL_VALIDATION:
        statut = "validé"
    else:
        statut = "validé par compensation"
    return {"moyenne": round(moyenne, 2), "statut": statut}
