from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from seats import seats
from allocator import allocate_seats
from utils import calculate_occupancy

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/seats")
def get_all_seats():

    occupancy = calculate_occupancy(seats)

    if occupancy >= 0.7:

        for seat in seats:
            if seat["row"] in [16, 17]:
                seat["discount"] = True

    return seats


@app.post("/book")
def book(data: dict):

    allocated = allocate_seats(seats, data)

    return {
        "allocatedSeats": [s["id"] for s in allocated],
        "updatedSeats": seats
    }


# RUN SERVER

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000
    )