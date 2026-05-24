import random

SEAT_LETTERS = ["A", "B", "C", "D", "E", "F"]

seats = []

for row in range(1, 31):

    for letter in SEAT_LETTERS:

        seat_type = "ECONOMY"

        if row <= 5:
            seat_type = "BUSINESS"

        elif row in [16, 17]:
            seat_type = "EXTRA"

        elif row >= 28:
            seat_type = "MATURE"

        seats.append({
            "id": f"{row}{letter}",
            "row": row,
            "letter": letter,
            "type": seat_type,
            "occupied": False,
            "broken": False,
            "discount": False
        })

# Random broken seats (not business or extra)

valid_seats = [
    seat for seat in seats
    if seat["type"] not in ["BUSINESS", "EXTRA"]
]

broken = random.sample(valid_seats, 4)

for seat in broken:
    seat["broken"] = True


def get_seats():
    return seats