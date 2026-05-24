import random


# -----------------------------------
# SEAT LETTERS
# -----------------------------------

SEAT_LETTERS = [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F"
]


# -----------------------------------
# STORE ALL SEATS
# -----------------------------------

seats = []


# -----------------------------------
# CREATE SEATS
# -----------------------------------

row = 1

while row <= 30:

    for letter in SEAT_LETTERS:

        # -----------------------------------
        # DEFAULT TYPE
        # -----------------------------------

        seat_type = "ECONOMY"

        # -----------------------------------
        # BUSINESS CLASS
        # -----------------------------------

        if row <= 5:

            seat_type = "BUSINESS"

        # -----------------------------------
        # EXTRA LEGROOM
        # -----------------------------------

        elif row == 16 or row == 17:

            seat_type = "EXTRA"

        # -----------------------------------
        # MATURE ZONE
        # -----------------------------------

        elif row >= 28:

            seat_type = "MATURE"

        # -----------------------------------
        # CREATE SEAT
        # -----------------------------------

        seat = {}

        seat["id"] = str(row) + letter

        seat["row"] = row

        seat["letter"] = letter

        seat["type"] = seat_type

        seat["occupied"] = False

        seat["broken"] = False

        seat["discount"] = False

        # -----------------------------------
        # ADD TO LIST
        # -----------------------------------

        seats.append(seat)

    row += 1


# -----------------------------------
# GET VALID SEATS
# -----------------------------------

valid_seats = []

for seat in seats:

    if seat["type"] != "BUSINESS":

        if seat["type"] != "EXTRA":

            valid_seats.append(seat)


# -----------------------------------
# RANDOM BROKEN SEATS
# -----------------------------------

broken_seats = random.sample(
    valid_seats,
    4
)


# -----------------------------------
# MARK AS BROKEN
# -----------------------------------

for seat in broken_seats:

    seat["broken"] = True


# -----------------------------------
# GET ALL SEATS
# -----------------------------------

def get_seats():

    return seats