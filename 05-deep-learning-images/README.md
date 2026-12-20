# Classification de chiffres manuscrits par CNN
Démonstration assistée par IA utilisant MNIST, dataset public téléchargé via Keras au premier lancement. Source : https://keras.io/api/datasets/mnist/
## Méthode
Normalisation, convolutions, pooling, classification en dix classes, validation et évaluation sur un test indépendant.
```bash
python -m pip install -r requirements.txt
python analyse.py
```
Les courbes, la matrice de confusion et le modèle seront générés dans `outputs`. Aucun score n'est annoncé avant exécution. TensorFlow et une connexion Internet sont nécessaires au premier lancement.
