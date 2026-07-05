from fastapi import FastAPI, Header
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

API_KEY = "ak_li1mlzjk0kekpl0j9x3bv5i2"

app = FastAPI()

# Allow browser requests from anywhere (acceptable per assignment)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Event(BaseModel):
    user: str
    amount: float
    ts: int


class AnalyticsRequest(BaseModel):
    events: List[Event]


@app.post("/analytics")
async def analytics(
    request: AnalyticsRequest,
    x_api_key: str = Header(default=None)
):
    # Authentication
    if x_api_key != API_KEY:
        return JSONResponse(
            status_code=401,
            content={"detail": "Unauthorized"}
        )

    events = request.events

    total_events = len(events)

    unique_users = len(set(event.user for event in events))

    revenue = sum(
        event.amount
        for event in events
        if event.amount > 0
    )

    totals = {}

    for event in events:
        if event.amount > 0:
            totals[event.user] = totals.get(event.user, 0) + event.amount

    top_user = max(totals, key=totals.get) if totals else ""

    return {
        "email": "24f1002465@ds.study.iitm.ac.in",
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": round(revenue, 2),
        "top_user": top_user,
    }
