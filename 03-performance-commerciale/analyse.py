from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

base = Path.cwd()
if not (base / 'data/donnees.csv').exists():
    base = Path(__file__).resolve().parent
out = base / 'outputs'
out.mkdir(exist_ok=True)
df = pd.read_csv(base / 'data/donnees.csv')
print('Valeurs manquantes :', df.isna().sum().to_dict())
df = df.drop_duplicates(subset='id').dropna()
df['chiffre_affaires'] = df['quantite'] * df['prix']
df['marge'] = df['quantite'] * (df['prix'] - df['cout_unitaire'])
print('Marge brute totale :', df['marge'].sum())
resultat = df.groupby('categorie')['chiffre_affaires'].sum().sort_values(ascending=False)
print(resultat)
resultat.to_csv(out / 'indicateurs.csv')
ax = resultat.plot.bar(color='#245780', title='Chiffre d’affaires (MAD)')
ax.set_ylabel('Chiffre d’affaires (MAD)')
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(out / 'graphique.png', dpi=150)
plt.close()
with sqlite3.connect(out / 'analyse.sqlite') as con:
    df.to_sql('donnees', con, if_exists='replace', index=False)
    synthese = pd.read_sql_query((base / 'requetes.sql').read_text(), con)
    synthese.to_csv(out / 'synthese_sql.csv', index=False)
    print(synthese)
