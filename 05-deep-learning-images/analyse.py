from pathlib import Path
import numpy as np
import tensorflow as tf
from tensorflow import keras
from sklearn.metrics import classification_report, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
out=root/'outputs'; out.mkdir(exist_ok=True)
keras.utils.set_random_seed(42)
# MNIST : images publiques de chiffres manuscrits, téléchargement au premier lancement.
(x,y),(xt,yt)=keras.datasets.mnist.load_data()
x=x.astype('float32')[...,None]/255
xt=xt.astype('float32')[...,None]/255
model=keras.Sequential([keras.Input(shape=(28,28,1)),keras.layers.Conv2D(16,3,activation='relu'),keras.layers.MaxPooling2D(),keras.layers.Conv2D(32,3,activation='relu'),keras.layers.MaxPooling2D(),keras.layers.Flatten(),keras.layers.Dense(64,activation='relu'),keras.layers.Dense(10,activation='softmax')])
model.compile(optimizer='adam',loss='sparse_categorical_crossentropy',metrics=['accuracy'])
h=model.fit(x,y,epochs=3,batch_size=128,validation_split=.1)
loss,acc=model.evaluate(xt,yt,verbose=0)
pred=model.predict(xt,verbose=0).argmax(axis=1)
report=f'Accuracy test: {acc:.4f}\n'+classification_report(yt,pred,zero_division=0)
(out/'rapport.txt').write_text(report); print(report)
ConfusionMatrixDisplay.from_predictions(yt,pred); plt.tight_layout(); plt.savefig(out/'confusion.png'); plt.close()
plt.plot(h.history['accuracy'],label='train'); plt.plot(h.history['val_accuracy'],label='validation'); plt.legend(); plt.xlabel('Epoch'); plt.ylabel('Accuracy'); plt.savefig(out/'apprentissage.png'); plt.close()
model.save(out/'modele.keras')
