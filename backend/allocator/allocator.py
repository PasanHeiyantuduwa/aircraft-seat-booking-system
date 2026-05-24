from allocator.validations import validate_booking

from allocator.rules import apply_rules

from allocator.group_booking import allocate_group

from allocator.solo_booking import allocate_solo


def allocate_seats(seats, booking):

    # -----------------------------------
    # GET BOOKING VALUES
    # -----------------------------------

    age = booking["age"]

    group_size = booking["groupSize"]

    # -----------------------------------
    # VALIDATE BOOKING
    # -----------------------------------

    validation_result = validate_booking(
        age,
        group_size
    )

    # IF INVALID
    # RETURN ERROR

    if validation_result:

        return validation_result

    # -----------------------------------
    # APPLY RULES
    # -----------------------------------

    rules_result = apply_rules(
        seats,
        booking
    )

    # -----------------------------------
    # CHECK RULE FAILURE
    # -----------------------------------

    if rules_result["success"] == False:

        return rules_result

    # -----------------------------------
    # GET AVAILABLE SEATS
    # -----------------------------------

    available_seats = rules_result["available"]

    # -----------------------------------
    # GET ALLOWED ROWS
    # -----------------------------------

    allowed_rows = rules_result[
        "allowed_rows"
    ]

    # -----------------------------------
    # GROUP BOOKING
    # -----------------------------------

    if group_size > 1:

        group_result = allocate_group(
            available_seats,
            allowed_rows,
            group_size
        )

        return group_result

    # -----------------------------------
    # SOLO BOOKING
    # -----------------------------------

    solo_result = allocate_solo(
        available_seats
    )

    return solo_result