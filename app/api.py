import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI
from pydantic import BaseModel
from src.predict import route_ticket

api = FastAPI(title="Ticket router")

class Ticket(BaseModel):
    text: str

@api.post("/predict")
def predict(ticket: Ticket):
    return route_ticket(ticket.text)