

from fastapi import FastAPI
from typing import List
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException,Form
from fastapi import FastAPI, Body

app = FastAPI()

# Enable CORS for frontend-backend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Bus Model
class Bus(BaseModel):
    name: str
    type: str
    rating: float
    reviews: int
    departureTime: str
    duration: str
    arrivalTime: str
    price: float
    seatsAvailable: int

class UserDetails(BaseModel):
    name: str
    email: str
    phone: str
    age: int

    
# Dummy Bus Data (Instead of Using a Database)
buses = [
   {
        "name": "Abhi Travels",
        "type": "AC Sleeper",
        "rating": 4.7,
        "reviews": 120,
        "departureTime": "22:00",
        "duration": "3h 30m",
        "arrivalTime": "01:30",
        "price": 900,
        "seatsAvailable": 10
    },
    {
        "name": "VRL Travels",
        "type": "Non-AC Sleeper",
        "rating": 4.3,
        "reviews": 85,
        "departureTime": "21:30",
        "duration": "2h 45m",
        "arrivalTime": "00:15",
        "price": 669,
        "seatsAvailable": 5
    },
    {
        "name": "KSRTC Express",
        "type": "AC Seater",
        "rating": 4.6,
        "reviews": 120,
        "departureTime": "22:00",
        "duration": "4h 30m",
        "arrivalTime": "02:30",
        "price": 657,
        "seatsAvailable": 15
    },
    {
        "name": "SRS Travels",
        "type": "AC Sleeper",
        "rating": 4.5,
        "reviews": 90,
        "departureTime": "23:00",
        "duration": "2h 30m",
        "arrivalTime": "01:30",
        "price": 899,
        "seatsAvailable": 8
    },
    {
        "name": "Neeta Travels",
        "type": "Non-AC Seater",
        "rating": 4.2,
        "reviews": 75,
        "departureTime": "20:00",
        "duration": "3h 50m",
        "arrivalTime": "23:50",
        "price": 850,
        "seatsAvailable": 10
    },
    {
        "name": "Orange Travels",
        "type": "Non-AC Seater",
        "rating": 4.6,
        "reviews": 140,
        "departureTime": "20:15",
        "duration": "4h 45m",
        "arrivalTime": "01:00",
        "price": 600,
        "seatsAvailable": 12
    },
    {
        "name": "Konduskar Travels",
        "type": "Non-AC Sleeper",
        "rating": 4.8,
        "reviews": 200,
        "departureTime": "20:30",
        "duration": "3h 30m",
        "arrivalTime": "00:00",
        "price": 550,
        "seatsAvailable": 12
    },
    {
        "name": "Dhanunjaya Travels",
        "type": "Non-AC Sleeper",
        "rating": 4.1,
        "reviews": 50,
        "departureTime": "23:30",
        "duration": "1h 15m",
        "arrivalTime": "00:45",
        "price": 750,
        "seatsAvailable": 3
    },
    {
        "name": "Madhur Travels",
        "type": "AC Seater",
        "rating": 4.7,
        "reviews": 150,
        "departureTime": "22:30",
        "duration": "5h 0m",
        "arrivalTime": "03:30",
        "price": 800,
        "seatsAvailable": 20
    },
    {
        "name": "VRL Deluxe",
        "type": "Non-AC Sleeper",
        "rating": 4.0,
        "reviews": 65,
        "departureTime": "21:00",
        "duration": "2h 30m",
        "arrivalTime": "23:30",
        "price": 400,
        "seatsAvailable": 6
    },

]


  

# Fetch All Buses
@app.get("/buses", response_model=List[Bus])
def get_buses():
    return buses

stored_users = []

@app.post("/user-details")
def get_user_details(user_details: UserDetails):
    stored_users.append(user_details)
    return {"message": "User stored successfully", "data": user_details}

@app.get("/stored-users")
def list_users():
    return stored_users