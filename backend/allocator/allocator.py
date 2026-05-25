from allocator.validations import validate_booking
from allocator.rules import apply_rules
from allocator.group_booking import allocate_group
from allocator.solo_booking import allocate_solo

def allocate_seats(seats, booking):

    # this is to retrieve the booking details from the request form
    age = booking["age"]
    group_size = booking["groupSize"]

    # validate the booking details using a combination of the booking function and the defined rules
    validation_result = validate_booking(
        age,
        group_size
    )

    # what needs to happen if the validation fails
    if validation_result:
        return validation_result

    # apply the roles and get the allowed rows
    rules_result = apply_rules(
        seats,
        booking
    )

    # condition for if the rules return a failure
    if rules_result["success"] == False:
        return rules_result

    # condition for if the rules return a success
    available_seats = rules_result["available"]

    # gets the allowed rows from the rules
    allowed_rows = rules_result[
        "allowed_rows"
    ]

    # returns the result of the group booking function
    if group_size > 1:
        group_result = allocate_group(
            available_seats,
            allowed_rows,
            group_size
        )
        return group_result

    # returns the result of the solo booking function
    solo_result = allocate_solo(
        available_seats
    )
    return solo_result