import json
from pathlib import Path

import pytest

from calcul import Evaluation, moyenne_ue, note_minimale, rcue, statut_ue
from chargement import charger_semestre

EVALS = [
    Evaluation("R1", {"UE 1": 2, "UE 2": 1}),
    Evaluation("R2", {"UE 1": 1}),
    Evaluation("SAE", {"UE 1": 1, "UE 2": 3}),
]


def test_moyenne_ponderee():
    notes = {"R1": 12, "R2": 6, "SAE": 14}
    assert moyenne_ue("UE 1", EVALS, notes) == pytest.approx((24 + 6 + 14) / 4)


def test_moyenne_ignore_les_evaluations_non_notees():
    assert moyenne_ue("UE 1", EVALS, {"R2": 8}) == 8


def test_moyenne_sans_note():
    assert moyenne_ue("UE 2", EVALS, {"R2": 8}) is None
    assert statut_ue(None) == "pas encore de note"


def test_note_invalide():
    with pytest.raises(ValueError):
        moyenne_ue("UE 1", EVALS, {"R1": 21})


def test_statut():
    assert statut_ue(10) == "validée"
    assert statut_ue(9.99) == "non validée"


def test_note_minimale():
    # UE 1 : R1 = 8 (coef 2), R2 = 9 (coef 1), il reste la SAE (coef 1)
    # (16 + 9 + x) / 4 = 10  ->  x = 15
    assert note_minimale("UE 1", "SAE", EVALS, {"R1": 8, "R2": 9}) == 15


def test_note_minimale_deja_assuree_et_impossible():
    assert note_minimale("UE 1", "SAE", EVALS, {"R1": 18, "R2": 18}) == 0
    assert note_minimale("UE 1", "SAE", EVALS, {"R1": 0, "R2": 0}) is None


def test_note_minimale_evaluation_hors_ue():
    assert note_minimale("UE 2", "R2", EVALS, {}) is None


def test_rcue():
    assert rcue(12, 11)["statut"] == "validé"
    assert rcue(8, 13) == {"moyenne": 10.5, "statut": "validé par compensation"}
    assert rcue(8, 11)["statut"] == "non validé"
    assert rcue(None, 11)["statut"] == "incomplet"


def test_fichier_exemple_valide():
    fichiers = list(Path(__file__).parent.glob("semestre_*.json"))
    assert fichiers
    for fichier in fichiers:
        semestre = charger_semestre(fichier)
        assert semestre.ues and semestre.evaluations


def test_ue_inconnue(tmp_path):
    chemin = tmp_path / "faux.json"
    chemin.write_text(
        json.dumps(
            {
                "specialite": "Test",
                "semestre": 1,
                "ues": [{"code": "UE 1", "nom": "A"}],
                "evaluations": [{"nom": "R1", "coefficients": {"UE 9": 1}}],
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        charger_semestre(chemin)
