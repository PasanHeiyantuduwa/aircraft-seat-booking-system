from utils import is_window, is_aisle

from allocator.responses import (
    success_response,
    failure_response
)


def allocate_solo(available):

    # -----------------------------------
    # FIND WINDOW SEATS
    # -----------------------------------

    window_seats = []

    for seat in available:

        if is_window(seat["letter"]):

            window_seats.append(seat)

    # -----------------------------------
    # BOOK WINDOW SEAT
    # -----------------------------------

    if len(window_seats) > 0:

        selected_seat = window_seats[0]

        selected_seat["occupied"] = True

        return success_response(
            "Seat booked successfully",
            [selected_seat]
        )

    # -----------------------------------
    # FIND AISLE SEATS
    # -----------------------------------

    aisle_seats = []

    for seat in available:

        if is_aisle(seat["letter"]):

            aisle_seats.append(seat)

    # -----------------------------------
    # BOOK AISLE SEAT
    # -----------------------------------

    if len(aisle_seats) > 0:

        selected_seat = aisle_seats[0]

        selected_seat["occupied"] = True

        return success_response(
            "Seat booked successfully",
            [selected_seat]
        )

    # -----------------------------------
    # BOOK ANY AVAILABLE SEAT
    # -----------------------------------

    if len(available) > 0:

        selected_seat = available[0]

        selected_seat["occupied"] = True

        return success_response(
            "Seat booked successfully",
            [selected_seat]
        )

    # -----------------------------------
    # NO SEATS AVAILABLE
    # -----------------------------------

    return failure_response(
        "No seats available"
    )