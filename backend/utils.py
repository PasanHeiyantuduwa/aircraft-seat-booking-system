# -----------------------------------
# CALCULATE OCCUPANCY
# -----------------------------------

def calculate_occupancy(seats):

    occupied_count = 0

    # COUNT OCCUPIED SEATS

    for seat in seats:

        if seat["occupied"] == True:

            occupied_count += 1

    # TOTAL SEATS

    total_seats = len(seats)

    # RETURN PERCENTAGE

    return occupied_count / total_seats


# -----------------------------------
# CHECK WINDOW SEAT
# -----------------------------------

def is_window(letter):

    if letter == "A":

        return True

    if letter == "F":

        return True

    return False


# -----------------------------------
# CHECK AISLE SEAT
# -----------------------------------

def is_aisle(letter):

    if letter == "C":

        return True

    if letter == "D":

        return True

    return False