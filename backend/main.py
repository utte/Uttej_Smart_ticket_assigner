from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from backend.ticket_assignment_engine import (
    recommend_assignee
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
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

class TicketRequest(BaseModel):
    description: str
@app.post("/recommend-batch")
def recommend_batch(
    requests: list[TicketRequest]
):

    results = []

    for request in requests:

        result = recommend_assignee(
            request.description
        )

        results.append(result)

    return results

app.mount(
    "/ui",
    StaticFiles(
        directory="frontend/frontend/dist",
        html=True
    ),
    name="frontend"
)
    

# @app.post("/recommend-batch")
# def recommend_batch(
#     requests: list
# ):

#     print(type(requests))
#     print(requests)

#     return {"received": len(requests)}