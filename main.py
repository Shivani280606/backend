from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

movies = [
    {"id": 1, "name": "Leo", "language": "Tamil"},
    {"id": 2, "name": "Jailer", "language": "Tamil"}
]

shows = [
    {"movie": "Leo", "time": "10:00 AM"},
    {"movie": "Leo", "time": "6:00 PM"},
    {"movie": "Jailer", "time": "8:00 PM"}
]

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>BookMyShow</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f5f5f5;
                margin: 0;
                padding: 0;
            }

            .header {
                background: #d9232e;
                color: white;
                text-align: center;
                padding: 20px;
                font-size: 32px;
                font-weight: bold;
            }

            .container {
                width: 80%;
                margin: auto;
                padding: 20px;
            }

            .card {
                background: white;
                padding: 15px;
                margin-bottom: 15px;
                border-radius: 10px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.2);
            }

            input, select {
                width: 100%;
                padding: 10px;
                margin-top: 8px;
                margin-bottom: 15px;
            }

            button {
                background: #d9232e;
                color: white;
                border: none;
                padding: 12px 20px;
                cursor: pointer;
                border-radius: 5px;
            }

            button:hover {
                background: #b51d26;
            }
        </style>
    </head>
    <body>

        <div class="header">
            BookMyShow
        </div>

        <div class="container">

            <div class="card">
                <h2>Available Movies</h2>
                <ul>
                    <li>Leo (Tamil)</li>
                    <li>Jailer (Tamil)</li>
                </ul>
            </div>

            <div class="card">
                <h2>Show Timings</h2>
                <ul>
                    <li>Leo - 10:00 AM</li>
                    <li>Leo - 6:00 PM</li>
                    <li>Jailer - 8:00 PM</li>
                </ul>
            </div>

            <div class="card">
                <h2>Book Ticket</h2>

                <form>
                    <label>Name</label>
                    <input type="text" placeholder="Enter your name">

                    <label>Movie</label>
                    <select>
                        <option>Leo</option>
                        <option>Jailer</option>
                    </select>

                    <label>Seats</label>
                    <input type="number" placeholder="Enter seats">

                    <button type="submit">
                        Book Ticket
                    </button>
                </form>
            </div>

        </div>

    </body>
    </html>
    """