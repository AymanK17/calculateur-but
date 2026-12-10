# Calculateur de moyennes BUT

Outil open source pour savoir où tu en es dans ton BUT : moyenne de chaque UE, UE validées ou non, et note minimale à obtenir dans une prochaine évaluation pour valider.

En BUT, chaque ressource et chaque SAÉ comptent dans plusieurs UE avec des coefficients différents. Calculer sa moyenne à la main devient vite pénible. Ce projet automatise ce calcul.

## Fonctionnalités

- Moyenne pondérée de chaque UE à partir des notes déjà obtenues.
- Statut de chaque UE (validée à partir de 10).
- Simulateur : « quelle note me faut-il pour valider cette UE ? ».
- Bilan des RCUE (UE d'une même compétence sur l'année), avec la compensation.
- Coefficients décrits dans de simples fichiers JSON, faciles à ajouter pour toute spécialité.
- Aucune donnée envoyée : les notes ne sont pas enregistrées.

## Installation

```bash
git clone https://github.com/AymanK17/calculateur-but.git
cd calculateur-but
pip install -r requirements.txt
streamlit run app.py
```

## Tests

```bash
pytest
```

## Structure

```
calcul.py                  calculs (moyennes, note minimale, RCUE)
chargement.py              lecture des fichiers de coefficients
semestre_*.json            un fichier de coefficients par semestre
test_calcul.py             tests automatiques
app.py                     interface web (Streamlit)
```

## Limites

- Le fichier `semestre_exemple_s1.json` contient des coefficients **fictifs**. Remplace-les par ceux de ton IUT.
- Les règles de validation suivent le cadre national du BUT ; vérifie toujours le règlement des études de ton établissement.

## Feuille de route

- [x] Calcul des moyennes par UE, note minimale, RCUE
- [x] Interface web
- [ ] Coefficients réels du BUT Science des Données
- [ ] Bilan annuel (RCUE) dans l'interface
- [ ] Export PDF du bilan
- [ ] Autres spécialités, grâce aux contributions

## Licence

MIT. Voir [LICENSE](LICENSE).
