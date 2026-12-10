"""Interface web : streamlit run app.py"""

from pathlib import Path

import pandas as pd
import streamlit as st

from calcul import moyennes_ues, note_minimale, statut_ue
from chargement import charger_semestre

DOSSIER_DONNEES = Path(__file__).parent

st.set_page_config(page_title="Calculateur BUT", page_icon="🎓")
st.title("Calculateur de moyennes BUT")
st.caption("Tes notes restent dans ton navigateur : rien n'est enregistré.")

fichiers = sorted(DOSSIER_DONNEES.glob("semestre_*.json"))
choix = st.selectbox("Semestre", fichiers, format_func=lambda p: p.stem.removeprefix("semestre_"))
semestre = charger_semestre(choix)
st.info(f"{semestre.specialite} — semestre {semestre.semestre}. Source : {semestre.source}")

st.header("Tes notes")
notes = {}
for ev in semestre.evaluations:
    if st.checkbox(f"{ev.nom} est noté", key=f"a_{ev.nom}"):
        notes[ev.nom] = st.number_input(
            ev.nom, min_value=0.0, max_value=20.0, value=10.0, step=0.25, key=f"n_{ev.nom}"
        )

st.header("Résultats par UE")
moyennes = moyennes_ues(semestre.ues, semestre.evaluations, notes)
tableau = pd.DataFrame(
    {
        "UE": list(moyennes),
        "Moyenne": [None if m is None else round(m, 2) for m in moyennes.values()],
        "Statut": [statut_ue(m) for m in moyennes.values()],
    }
)
st.dataframe(tableau, hide_index=True, use_container_width=True)
notees = tableau.dropna(subset=["Moyenne"])
if not notees.empty:
    st.bar_chart(notees.set_index("UE")["Moyenne"])

st.header("Quelle note me faut-il ?")
ue = st.selectbox("UE", semestre.ues)
restantes = [
    ev.nom for ev in semestre.evaluations if ev.coefficients.get(ue, 0) > 0 and ev.nom not in notes
]
if restantes:
    visee = st.selectbox("Évaluation à venir", restantes)
    besoin = note_minimale(ue, visee, semestre.evaluations, notes)
    if besoin is None:
        st.error("Impossible d'atteindre 10 dans cette UE avec cette seule évaluation.")
    elif besoin == 0:
        st.success("La moyenne de 10 est déjà assurée, quelle que soit la note.")
    else:
        st.warning(f"Il te faut au moins {besoin}/20 en « {visee} ».")
else:
    st.write("Toutes les évaluations de cette UE sont déjà notées.")
