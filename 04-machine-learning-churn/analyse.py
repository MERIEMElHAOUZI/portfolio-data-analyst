import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import classification_report, roc_auc_score, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
root = Path(__file__).resolve().parent
out = root / 'outputs'; out.mkdir(exist_ok=True)
rng = np.random.default_rng(42)
n = 1200
X = pd.DataFrame({'anciennete':rng.integers(1,120,n),'reclamations':rng.poisson(2,n),'solde':rng.uniform(0,50000,n),'inactivite':rng.integers(0,12,n)})
z = -2 + .5*X.reclamations + .2*X.inactivite - .015*X.anciennete
p = 1/(1+np.exp(-z))
y = pd.Series(rng.binomial(1,p),name='depart')
pd.concat([X,y],axis=1).to_csv(out/'clients_synthetiques.csv',index=False)
Xtr,Xte,ytr,yte = train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
model = make_pipeline(StandardScaler(),LogisticRegression(random_state=42))
model.fit(Xtr,ytr)
base = DummyClassifier(strategy='prior').fit(Xtr,ytr)
report = classification_report(yte,model.predict(Xte),zero_division=0)
report += f"\nROC AUC modele: {roc_auc_score(yte,model.predict_proba(Xte)[:,1]):.3f}\nROC AUC baseline: {roc_auc_score(yte,base.predict_proba(Xte)[:,1]):.3f}"
(out/'rapport.txt').write_text(report); print(report)
ConfusionMatrixDisplay.from_estimator(model,Xte,yte); plt.tight_layout(); plt.savefig(out/'confusion.png'); plt.close()
