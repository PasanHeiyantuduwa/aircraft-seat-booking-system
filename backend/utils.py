def calculate_occupancy(seats):

    occupied = len([s for s in seats if s["occupied"]])

    return occupied / len(seats)


def is_window(letter):
    return letter in ["A", "F"]


def is_aisle(letter):
    return letter in ["C", "D"]