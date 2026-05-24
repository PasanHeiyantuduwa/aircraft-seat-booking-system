from fastapi import FastAPI

from fastapi.middleware.cors import (
    CORSMiddleware
)

from allocator.allocator import (
    allocate_seats
)

from seats import seats

from utils import calculate_occupancy


# -----------------------------------
# CREATE APP
# -----------------------------------

app = FastAPI()


# -----------------------------------
# ENABLE CORS
# -----------------------------------

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)


# -----------------------------------
# GET ALL SEATS
# -----------------------------------

@app.get("/seats")
def get_all_seats():

    # -----------------------------------
    # CALCULATE OCCUPANCY
    # -----------------------------------

    occupancy = calculate_occupancy(
        seats
    )

    # -----------------------------------
    # APPLY DISCOUNT
    # -----------------------------------

    if occupancy >= 0.7:

        for seat in seats:

            if seat["row"] == 16:

                seat["discount"] = True

            if seat["row"] == 17:

                seat["discount"] = True

    # -----------------------------------
    # RETURN SEATS
    # -----------------------------------

    return seats


# -----------------------------------
# BOOK SEATS
# -----------------------------------

@app.post("/book")
def book(data: dict):

    # -----------------------------------
    # ALLOCATE SEATS
    # -----------------------------------

    result = allocate_seats(
        seats,
        data
    )

    # -----------------------------------
    # CREATE ALLOCATED LIST
    # -----------------------------------

    allocated_seats = []

    for seat in result["seats"]:

        allocated_seats.append(
            seat["id"]
        )

    # -----------------------------------
    # CREATE RESPONSE
    # -----------------------------------

    response = {}

    response["success"] = result[
        "success"
    ]

    response["message"] = result[
        "message"
    ]

    response["allocatedSeats"] = (
        allocated_seats
    )

    response["updatedSeats"] = seats

    # -----------------------------------
    # RETURN RESPONSE
    # -----------------------------------

    return response


# -----------------------------------
# RUN SERVER
# -----------------------------------

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(

        app,

        host="0.0.0.0",

        port=8000
    )