from allocator.adjacency import (
    find_adjacent_seats,
    SEAT_ORDER
)
from allocator.responses import (
    success_response,
    failure_response
)

def allocate_group(
    available,
    allowed_rows,
    group_size
):

    # this checks whether a group can be seated together in adjacent seats (same row)
    if group_size <= 6:
        for row in allowed_rows:

            # returns the seats available in that row
            row_seats = []
            for seat in available:
                if seat["row"] == row:
                    row_seats.append(seat)

            # returns the adjacent seats in that row to fit the group size
            adjacent_seats = find_adjacent_seats(
                row_seats,
                group_size
            )

            # if found, adjacent seats are marked as occupied
            if adjacent_seats:
                for seat in adjacent_seats:
                    seat["occupied"] = True
                return success_response(
                    "Seats booked successfully",
                    adjacent_seats
                )

    # defines a list to store the allocated seats
    allocated_seats = []
    remaining_people = group_size

    # defines a loop to allocate all people in the group
    for row in allowed_rows:
        if remaining_people <= 0:
            break

        # gets the remaining seats in that row
        row_seats = []
        for seat in available:
            if seat["row"] == row:
                row_seats.append(seat)

        # sorts the seats in that row by letter to ensure the correct order is maintained
        sorted_row_seats = []
        for letter in SEAT_ORDER:
            for seat in row_seats:
                if seat["letter"] == letter:
                    sorted_row_seats.append(
                        seat
                    )

        # defines when to skip a row
        if len(sorted_row_seats) == 0:
            continue

        # defines how many seats to take from a row depending on how many people are left
        if remaining_people < len(
            sorted_row_seats
        ):
            take_count = remaining_people
        else:
            take_count = len(
                sorted_row_seats
            )

        # defines how to take the available seats and mark them as occupied
        selected_seats = sorted_row_seats[
            0:take_count
        ]
        for seat in selected_seats:
            seat["occupied"] = True
            allocated_seats.append(seat)

        # after assigning seats, the remaining count of people is updated
        remaining_people = (
            remaining_people - take_count
        )

    # success response
    if len(allocated_seats) == group_size:
        return success_response(
            "Seats allocated across nearby rows",
            allocated_seats
        )

    # failure response
    return failure_response(
        f"Could not allocate {group_size} nearby seats."
    )