from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

movies = [
    {"id": 1, "name": "Leo", "language": "Tamil"},
    {"id": 2, "name": "Jailer", "language": "Tamil"}
]

shows = [
    {"movie_id": 1, "time": "10:00 AM"},
    {"movie_id": 1, "time": "6:00 PM"},
    {"movie_id": 2, "time": "8:00 PM"}
]

class Booking(BaseModel):
    customer_name: str
    movie_id: int
    seats: int

bookings = []

@app.get("/")
def home():
    return {"message": "BookMyShow API"}

@app.get("/movies")
def get_movies():
    return movies

@app.get("/shows")
def get_shows():
    return shows

@app.post("/book")
def book_ticket(booking: Booking):
    bookings.append(booking)
    return {
        "message": "Ticket Booked Successfully",
        "booking": booking
    }

@app.get("/bookings")
def get_bookings():
    return bookings

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "BookMyShow API Running"}