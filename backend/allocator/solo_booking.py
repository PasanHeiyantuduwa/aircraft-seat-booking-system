from utils import is_window, is_aisle
from allocator.responses import (
    success_response,
    failure_response
)

def allocate_solo(available):

    # defines window seats for solo travellers
    window_seats = []
    for seat in available:
        if is_window(seat["letter"]):
            window_seats.append(seat)

    # defines how to book a window seat for solo travellers
    if len(window_seats) > 0:
        selected_seat = window_seats[0]
        selected_seat["occupied"] = True
        return success_response(
            "Seat booked successfully",
            [selected_seat]
        )

    # defines how to book an aisle seat for solo travellers
    aisle_seats = []
    for seat in available:
        if is_aisle(seat["letter"]):
            aisle_seats.append(seat)

    # defines how to book an aisle seat for solo travellers
    if len(aisle_seats) > 0:
        selected_seat = aisle_seats[0]
        selected_seat["occupied"] = True
        return success_response(
            "Seat booked successfully",
            [selected_seat]
        )

    # defines how to book any seat for solo travellers if no window or aisle seats are available
    if len(available) > 0:
        selected_seat = available[0]
        selected_seat["occupied"] = True
        return success_response(
            "Seat booked successfully",
            [selected_seat]
        )

    # defines how to handle the case when no seats are available
    return failure_response(
        "No seats available"
    )