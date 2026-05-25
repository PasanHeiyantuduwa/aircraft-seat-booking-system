from fastapi import FastAPI
from fastapi.middleware.cors import (
    CORSMiddleware
)
from allocator.allocator import (
    allocate_seats
)
from seats import seats
from utils import calculate_occupancy

# creating the app
app = FastAPI()

# Enabling CORS. Cross-Origin Resource Sharing (CORS) is a fundamental
# security mechanism implemented by web browsers to prevent unauthorized
# access to resources on a web page from different origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# gets all seats booked and whether a discount needs to be applied (if 70% or more is booked)
@app.get("/seats")
def get_all_seats():
    # calculates the occupancy of the flight based on the number of seats booked
    occupancy = calculate_occupancy(
        seats
    )
    # if the occupancy is 70% or more, a discount is applied to seats in rows 16 and 17
    if occupancy >= 0.7:
        for seat in seats:
            if seat["row"] == 16:
                seat["discount"] = True
            if seat["row"] == 17:
                seat["discount"] = True
    return seats


# books seats based on the booking details provided in the request form
@app.post("/book")
def book(data: dict):
    result = allocate_seats(
        seats,
        data
    )

    # create a list containing the allocated seats
    allocated_seats = []
    for seat in result["seats"]:
        allocated_seats.append(
            seat["id"]
        )

    # returns a response object with all the components of the response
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
    return response

# runs the server on localhost
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000
    )