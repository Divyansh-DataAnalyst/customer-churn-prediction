# Customer Churn Prediction using Machine Learning & FastAPI

This project predicts whether a telecom customer is likely to churn
using a Machine Learning model deployed as a REST API using FastAPI.

## Tech Stack
- Python
- Pandas, NumPy
- Scikit-learn
- FastAPI
- Pydantic
- Uvicorn

## Project Structure

├── churn_model_training.ipynb
├── churn_model.pkl
├── columns.pkl
├── app.py
├── sample_requests.txt
├── requirements.txt
├──WA_Fn-UseC_-Telco-Customer-Churn.csv
└── README.md

## How to Run

pip install -r requirements.txt
uvicorn app:app --reload

Open browser and go to:
http://127.0.0.1:8000/docs

## How to Test the API

1. Open Swagger UI
2. Click POST /predict
3. Click Try it out
4. Paste JSON input
5. Click Execute

Sample test inputs are provided in `sample_requests.txt`
for both churn and non-churn scenarios.


## API Response
- Churn_prediction = 1 → Customer will churn
- Churn_prediction = 0 → Customer will not churn

## Key Features
- End-to-end ML pipeline
- FastAPI-based deployment
- Input validation using Pydantic
- Training–Inference feature consistency
- Ready-to-use test samples

## Author
Divyansh Panwar
