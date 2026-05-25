# calculates the occupancy of the flight based on the number of seats booked
def calculate_occupancy(seats):
    occupied_count = 0

    # gets the count of occupied seats
    for seat in seats:
        if seat["occupied"] == True:
            occupied_count += 1

    # gets the total number of seats
    total_seats = len(seats)

    # gets the percentage of occupancy
    return occupied_count / total_seats

# checks if the seat is a window seat based on the letter
def is_window(letter):
    if letter == "A":
        return True
    if letter == "F":
        return True
    return False

# checks if the seat is an aisle seat based on the letter
def is_aisle(letter):
    if letter == "C":
        return True
    if letter == "D":
        return True
    return False