import pandas as pd
import numpy as np
import joblib
from database import engine
from sklearn.compose import ColumnTransformer
#organizaodr de colunas no casso nosso aplicar o oneHotEnconder nas colunas de texto
from sklearn.ensemble import RandomForestRegressor
#nosso cerebro ele que vai aprender a prever o preco
from sklearn.model_selection import cross_val_score
#vai dividir em 5 grupos de carro e descobrir o r2
from sklearn.pipeline import Pipeline
#empacotador de processos
from sklearn.preprocessing import OneHotEncoder
#transforma colunas de texto em 0 e 1


df=pd.read_sql("SELECT marca, ano , cambio ,km_rodados , combustivel , motor , preco  FROM" " carros_treino",engine)

X=df[['marca','ano','cambio','km_rodados','combustivel','motor']]
y=df['preco']

colunas_texto=['marca','combustivel','cambio']
colunas_numericas=['ano','km_rodados','motor']

preprocessador=ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), colunas_texto),
        ("num","passthrough", colunas_numericas),
    ]
)

pipeline=Pipeline(steps=[
    ("preprocessamento",preprocessador),
    ("modelo",RandomForestRegressor(n_estimators=100, random_state=42)),
])

scores=cross_val_score(pipeline,X,y,cv=5,scoring="r2")
print(f"O quadrado médio da avaliação é {scores.mean():.4f}")

pipeline.fit(X,y)
joblib.dump(pipeline,"modelo_carro.joblib")