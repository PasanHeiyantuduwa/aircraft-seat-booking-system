import random

SEAT_LETTERS = [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F"
]

# variable to store the order of seat letters for the adjacency rules
seats = []


# create the seats based on the defined rules
row = 1
while row <= 30:
    for letter in SEAT_LETTERS:

        # sets the default seat type to economy
        seat_type = "ECONOMY"

        # defines the conditions for seat type to be considered as business class
        if row <= 5:
            seat_type = "BUSINESS"

        # defines the conditions for seat type to be considered as extra legroom
        elif row == 16 or row == 17:
            seat_type = "EXTRA"

        # defines the conditions for seat type to be considered as mature zone
        elif row >= 28:
            seat_type = "MATURE"

        # creates a seat object with all the relevant details for each seat
        seat = {}
        seat["id"] = str(row) + letter
        seat["row"] = row
        seat["letter"] = letter
        seat["type"] = seat_type
        seat["occupied"] = False
        seat["broken"] = False
        seat["discount"] = False

        # appends the seat object to the list of seats
        seats.append(seat)

    row += 1

# returns the valid seats that can be randomly marked as broken
valid_seats = []
for seat in seats:
    if seat["type"] != "BUSINESS":
        if seat["type"] != "EXTRA":
            valid_seats.append(seat)

# defines 4 random seats to be marked as broken from the list of valid seats
broken_seats = random.sample(
    valid_seats,
    4
)

# marks the selected random seats as broken
for seat in broken_seats:
    seat["broken"] = True

# returns the list of all seats
def get_seats():
    return seats