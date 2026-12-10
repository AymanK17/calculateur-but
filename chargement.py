"""Chargement des fichiers de coefficients (un fichier JSON par semestre)."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from calcul import Evaluation


@dataclass(frozen=True)
class Semestre:
    specialite: str
    semestre: int
    ues: list[str]
    evaluations: list[Evaluation]
    source: str


def charger_semestre(chemin: str | Path) -> Semestre:
    """Lit un fichier de coefficients et vérifie sa cohérence."""
    donnees = json.loads(Path(chemin).read_text(encoding="utf-8"))
    ues = [ue["code"] for ue in donnees["ues"]]
    evaluations = []
    for ev in donnees["evaluations"]:
        inconnues = set(ev["coefficients"]) - set(ues)
        if inconnues:
            raise ValueError(f"UE inconnue(s) dans « {ev['nom']} » : {sorted(inconnues)}")
        evaluations.append(Evaluation(nom=ev["nom"], coefficients=ev["coefficients"]))
    return Semestre(
        specialite=donnees["specialite"],
        semestre=int(donnees["semestre"]),
        ues=ues,
        evaluations=evaluations,
        source=donnees.get("source", "non précisée"),
    )
