from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from backend.ticket_assignment_engine import (
    recommend_assignee
)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TicketRequest(BaseModel):
    description: str


@app.get("/")
def home():

    return {
        "status": "running"
    }


@app.post("/recommend")
def recommend(
    request: TicketRequest
):

    result = (
        recommend_assignee(
            request.description
        )
    )

    return result