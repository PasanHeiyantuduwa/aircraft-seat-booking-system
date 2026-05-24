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

    # -----------------------------------
    # TRY SINGLE ROW BOOKING
    # -----------------------------------

    if group_size <= 6:

        for row in allowed_rows:

            # -----------------------------------
            # GET SEATS FOR CURRENT ROW
            # -----------------------------------

            row_seats = []

            for seat in available:

                if seat["row"] == row:

                    row_seats.append(seat)

            # -----------------------------------
            # FIND ADJACENT SEATS
            # -----------------------------------

            adjacent_seats = find_adjacent_seats(
                row_seats,
                group_size
            )

            # -----------------------------------
            # IF FOUND
            # BOOK THEM
            # -----------------------------------

            if adjacent_seats:

                for seat in adjacent_seats:

                    seat["occupied"] = True

                return success_response(
                    "Seats booked successfully",
                    adjacent_seats
                )

    # -----------------------------------
    # MULTI ROW BOOKING
    # -----------------------------------

    allocated_seats = []

    remaining_people = group_size

    # -----------------------------------
    # LOOP THROUGH ROWS
    # -----------------------------------

    for row in allowed_rows:

        # STOP IF ALL PEOPLE ALLOCATED

        if remaining_people <= 0:

            break

        # -----------------------------------
        # GET AVAILABLE SEATS IN ROW
        # -----------------------------------

        row_seats = []

        for seat in available:

            if seat["row"] == row:

                row_seats.append(seat)

        # -----------------------------------
        # SORT ROW SEATS
        # -----------------------------------

        sorted_row_seats = []

        for letter in SEAT_ORDER:

            for seat in row_seats:

                if seat["letter"] == letter:

                    sorted_row_seats.append(
                        seat
                    )

        # -----------------------------------
        # SKIP EMPTY ROW
        # -----------------------------------

        if len(sorted_row_seats) == 0:

            continue

        # -----------------------------------
        # CALCULATE HOW MANY TO TAKE
        # -----------------------------------

        if remaining_people < len(
            sorted_row_seats
        ):

            take_count = remaining_people

        else:

            take_count = len(
                sorted_row_seats
            )

        # -----------------------------------
        # TAKE SEATS
        # -----------------------------------

        selected_seats = sorted_row_seats[
            0:take_count
        ]

        # -----------------------------------
        # MARK AS OCCUPIED
        # -----------------------------------

        for seat in selected_seats:

            seat["occupied"] = True

            allocated_seats.append(seat)

        # -----------------------------------
        # REDUCE REMAINING COUNT
        # -----------------------------------

        remaining_people = (
            remaining_people - take_count
        )

    # -----------------------------------
    # SUCCESS
    # -----------------------------------

    if len(allocated_seats) == group_size:

        return success_response(
            "Seats allocated across nearby rows",
            allocated_seats
        )

    # -----------------------------------
    # FAILURE
    # -----------------------------------

    return failure_response(
        f"Could not allocate {group_size} nearby seats."
    )