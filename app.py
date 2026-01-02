print("APP.PY LOADED")

from fastapi import FastAPI
from pydantic  import BaseModel
import pickle
import pandas as pd

app = FastAPI()

#Load model and columns
model = pickle.load(open("churn_model.pkl","rb"))
columns = pickle.load(open("columns.pkl","rb"))

#Request schema
class Churninput(BaseModel):
    gender:int
    SeniorCitizen:int
    Partner:int
    Dependents:int
    tenure:int
    PhoneService:int
    MultipleLines:int
    InternetService:int
    OnlineSecurity:int
    OnlineBackup:int
    DeviceProtection:int
    TechSupport:int
    StreamingTV:int
    StreamingMovies:int
    Contract:int
    PaperlessBilling:int
    PaymentMethod:int
    MonthlyCharges:float
    TotalCharges:float


@app.post("/predict")
def predict(data:Churninput):
    try:
        #Dict===DataFrame
        input_df=pd.DataFrame([data.dict()])

        #Enforce column order
        input_df=input_df[columns]

        prediction = model.predict(input_df)[0]

        return {
            "Churn_prediction":int(prediction),
            "message":"Customer will Churn" if prediction == 1 else "customer will not churn"
        }
    
    except Exception as e:
        return{"error":str(e)}