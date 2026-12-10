# Contribuer

Toute aide est la bienvenue, surtout pour ajouter les coefficients d'autres spécialités et d'autres IUT.

## Ajouter un semestre

1. Copie `semestre_exemple_s1.json` sous un nom clair commençant par `semestre_`, par exemple `semestre_sd_paris_s1.json`.
2. Remplis les UE et les coefficients de chaque ressource et SAÉ.
3. Indique dans `source` d'où viennent les coefficients (programme national, document de l'IUT).
4. Lance `pytest` : un test vérifie que ton fichier est valide.
5. Ouvre une pull request.

## Signaler un problème

Ouvre une issue en décrivant tes notes (anonymisées), le résultat obtenu et le résultat attendu.

## Règles de code

- Fonctions courtes et documentées en français.
- Chaque nouvelle règle de calcul arrive avec un test dans `test_calcul.py`.
