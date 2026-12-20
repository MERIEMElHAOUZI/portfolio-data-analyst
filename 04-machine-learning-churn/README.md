# Prédiction du départ des clients bancaires
Projet de démonstration assisté par IA. Les 1 200 observations sont synthétiques, sans données bancaires réelles.
## Méthode
Régression logistique, séparation stratifiée entraînement/test, standardisation dans un pipeline, comparaison à un modèle naïf, précision, rappel, F1 et ROC AUC.
## Exécution
```bash
python -m pip install -r requirements.txt
python analyse.py
```
Les données et métriques sont dans `outputs`. La performance sur données simulées ne garantit pas une performance réelle.
![Matrice de confusion](outputs/confusion.png)
