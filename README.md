# ML Preço de Carros

Aplicação full stack que usa Machine Learning (`RandomForestRegressor`, R² `0.9340`) para prever o preço estimado de carros com base nas características informadas pelo usuário.

## Tecnologias

- **Back-end:** Python, FastAPI, Uvicorn, Pydantic, SQLAlchemy, PostgreSQL, Scikit-Learn, Joblib e Pandas
- **Front-end:** React, Vite, JavaScript e CSS3

## Como rodar

### Back-end

```bash
pip install fastapi uvicorn pydantic sqlalchemy psycopg2-binary scikit-learn joblib pandas
uvicorn api:app --reload
Front-endBashcd frontend
npm install
npm run dev
EndpointPOST /previsaoEntrada (JSON):{
  "marca": "Toyota",
  "ano": 2010,
  "cambio": "Manual",
  "km_rodados": 770000,
  "combustivel": "Gasolina",
  "motor": 1.8
}
Resposta:{
  "preco_estimado": 32220.26
}
Autor Guilherme Alves Zampar — GitHub

