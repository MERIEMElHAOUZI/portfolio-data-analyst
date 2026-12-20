# Gestion des enquêtes universitaires — Merise et SQL
Démonstration assistée par IA, 100 étudiants fictifs. Aucun compte réel ni donnée personnelle.
## MCD
```mermaid
erDiagram
 ADMINISTRATEUR ||--o{ CAMPAGNE : gere
 CAMPAGNE ||--o{ QUESTION : contient
 ETUDIANT ||--o{ PARTICIPATION : effectue
 CAMPAGNE ||--o{ PARTICIPATION : recoit
 PARTICIPATION ||--o{ REPONSE : fournit
 QUESTION ||--o{ REPONSE : concerne
```
Chaque campagne dépend d'un administrateur ; chaque question appartient à une campagne. Une participation associe un étudiant à une campagne. Une réponse appartient à une participation et à une question de la même campagne.
## MLD
- ETUDIANT(id PK, code unique)
- ADMINISTRATEUR(id PK, nom)
- CAMPAGNE(id PK, titre, admin_id FK)
- QUESTION(id PK, campagne_id FK, libelle)
- PARTICIPATION(etudiant_id PK/FK, campagne_id PK/FK)
- REPONSE(etudiant_id PK/FK, campagne_id PK/FK, question_id PK/FK, note)
Les clés étrangères composites empêchent les réponses hors campagne. La note est comprise entre 1 et 5.
## Exécution
```bash
python analyse.py
```
Python standard suffit. Le script produit une base SQLite et un CSV d'indicateurs. Ce projet est une base de données, pas une application web avec authentification.
