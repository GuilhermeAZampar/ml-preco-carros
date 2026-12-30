from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np


app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

modelo=joblib.load("modelo_carro.joblib")

class Carro(BaseModel):
    marca: str
    ano: int
    cambio: str
    km_rodados: int
    combustivel: str
    motor:float




@app.post("/previsao")
def previsao_carro(carro:Carro):
    dados=pd.DataFrame([carro.model_dump()])
    previsao=modelo.predict(dados)[0]
    return {"preco_estimado":round(float(previsao),2)}

