from allocator.responses import (
    failure_response
)


def validate_booking(age, group_size):

    #defines the validations for the age criteria
    if age <= 0:
        return failure_response(
            "Invalid booking request"
        )

    # defines the validations for the group size criteria
    if group_size <= 0:
        return failure_response(
            "Invalid booking request"
        )

    return None