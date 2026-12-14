from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel,Field
from fastapi.responses import FileResponse
from typing import Literal
from fastapi.middleware.cors import CORSMiddleware

BASE=Path(__file__).parent
model=joblib.load(BASE/'Mental-Health-Score.pkl')

top_countries=['Other','India','USA','Canada','Australia','UK','Germany','Mexico','Turkey','France']

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# First pydantic model
class StudentData(BaseModel):
    Age: int = Field(...,ge=10,le=100)
    Gender: Literal['Male', 'Female']
    Country: str
    Academic_Level: Literal['Undergraduate', 'Graduate', 'High School']
    Most_Used_Platform: Literal['Facebook', 'LinkedIn', 'Instagram', 'Snapchat', 'Twitter',
       'YouTube', 'TikTok', 'LINE', 'KakaoTalk', 'VKontakte', 'WhatsApp',
       'WeChat']
    Purpose_Of_Use: Literal['Networking', 'Education', 'Entertainment', 'News']
    Avg_Daily_Usage_Hours: float = Field(...,gt=0,le=9)
    Daily_Unlocks: int = Field(...,ge=0)
    Study_Hours: float = Field(...,ge=0,le=24)
    Physical_Activity_Hours: float = Field(...,ge=0,le=24)
    Sleep_Hours_Per_Night: float = Field(...,ge=0,le=24)
    Stress_Level: Literal['Medium', 'Low', 'Very High', 'High']
    
# Describe what we send back
class PredictResponse(BaseModel):
    mental_health_predict:float
    
@app.get('/')
def home():
    return FileResponse(BASE/'index.html')

@app.get('/style.css')
def css():
    return FileResponse(BASE/'style.css')

@app.get('/script.js')
def js():
    return FileResponse(BASE/'script.js')

@app.post('/predict',response_model=PredictResponse)
def predict(data:StudentData):
    country_group = data.Country if data.Country in top_countries else 'Other'



    input_row=pd.DataFrame([{
        'Age'                      :data.Age,
        'Gender'                   :data.Gender,
        'Country'                  :data.Country,
        'Academic_Level'           :data.Academic_Level,
        'Most_Used_Platform'       :data.Most_Used_Platform,      
        'Purpose_Of_Use'           :data.Purpose_Of_Use,
        'Avg_Daily_Usage_Hours'    :data.Avg_Daily_Usage_Hours,
        'Daily_Unlocks'            :data.Daily_Unlocks,
        'Study_Hours'              :data.Study_Hours,
        'Physical_Activity_Hours'  :data.Physical_Activity_Hours,
        'Sleep_Hours_Per_Night'    :data.Sleep_Hours_Per_Night,
        'Stress_Level'             :data.Stress_Level,
        'Group_countries'          :country_group
    }])

    prediction=model.predict(input_row)[0]
    return PredictResponse(
    mental_health_predict=round(float(prediction), 2)
)