from allocator.responses import (
    failure_response
)


def validate_booking(age, group_size):

    # -----------------------------------
    # CHECK INVALID AGE
    # -----------------------------------

    if age <= 0:

        return failure_response(
            "Invalid booking request"
        )

    # -----------------------------------
    # CHECK INVALID GROUP SIZE
    # -----------------------------------

    if group_size <= 0:

        return failure_response(
            "Invalid booking request"
        )

    # -----------------------------------
    # VALID BOOKING
    # -----------------------------------

    return None