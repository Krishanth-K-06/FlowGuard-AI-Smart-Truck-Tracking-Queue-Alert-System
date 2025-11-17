from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from car_idle_detector import car_data
from app import truck_data  

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/trucks")
def get_trucks():
    return list(truck_data.values())

@app.get("/cars")
def get_cars():
    return list(car_data.values())
