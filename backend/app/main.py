from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # Important for frontend connection

app = FastAPI(title="Aquarium Stocking API")

# Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Your React app's URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"message": "Aquarium Stocking API is running!"}


@app.get("/api/fish")
def get_all_fish():
    # For now, return fake data. Later we'll connect to the database.
    return [
        {
            "common_name": "Neon Tetra",
            "scientific_name": "Paracheirodon innesi",
            "temperature_min": 20,
            "temperature_max": 26,
        }
    ]
