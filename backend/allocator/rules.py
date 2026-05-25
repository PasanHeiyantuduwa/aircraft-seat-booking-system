from allocator.responses import failure_response

def apply_rules(seats, booking):

    # this is to extract the booking details from the request form
    ticket_type = booking["ticketType"]
    group_size = booking["groupSize"]
    age = booking["age"]
    has_children = booking["hasChildren"]
    is_senior = booking["isSenior"]
    extra_legroom = booking["extraLegroom"]

    # this is to store the allowed rows and available seats based on the rules
    allowed_rows = []
    is_business_booking = False
    if ticket_type == "BUSINESS":
        is_business_booking = True

    # defining the rules for business class bookings
    if ticket_type == "BUSINESS":
        allowed_rows = [1, 2, 3, 4, 5]
        available = []
        for seat in seats:
            if seat["row"] in allowed_rows:
                if seat["occupied"] == False:
                    if seat["broken"] == False:
                        available.append(seat)

        # check if there are sufficient seats to accommodate the request the group size
        if len(available) < group_size:
            message = (
                "All business class seats are booked. "
                f"Only {len(available)} seat(s) remaining."
            )
            return failure_response(message)

    # defining the rules for economy class bookings
    elif ticket_type == "ECONOMY":
        allowed_rows = []
        # including rows 6 - 15 to the allowed rows
        row = 6
        while row <= 15:
            allowed_rows.append(row)
            row += 1
        # including rows 18 - 27 to the allowed rows
        row = 18
        while row <= 27:
            allowed_rows.append(row)
            row += 1
        available = []
        for seat in seats:
            if seat["row"] in allowed_rows:
                if seat["occupied"] == False:
                    if seat["broken"] == False:
                        available.append(seat)
        remaining = len(available)

        # if the group size is more than the remaining seats, display a pop-up indicating insufficient seats
        if remaining < group_size:
            if remaining == 0:
                return failure_response(
                    "All economy class seats are fully booked."
                )
            message = (
                "Not enough economy class seats available. "
                f"Only {remaining} seat(s) remaining."
            )
            return failure_response(message)

    # defining the rules for extra legroom access for economy class bookings
    if extra_legroom and not is_business_booking:
        allowed_rows = [16, 17]
        available = []
        for seat in seats:
            if seat["row"] in [16, 17]:
                if seat["occupied"] == False:
                    if seat["broken"] == False:
                        available.append(seat)
        remaining = len(available)
        if remaining < group_size:
            message = (
                "All extra legroom seats are booked. "
                f"Only {remaining} seat(s) remaining."
            )
            return failure_response(message)

    # defining the rules for children and passengers with children within economy class
    if (
        age < 18 or has_children
    ) and not is_business_booking:
        filtered_rows = []
        for row in allowed_rows:
            if row < 28:
                filtered_rows.append(row)
        allowed_rows = filtered_rows
        non_mature = []
        for seat in seats:
            if seat["row"] < 28:
                if seat["row"] in allowed_rows:
                    if seat["occupied"] == False:
                        if seat["broken"] == False:
                            non_mature.append(seat)

        # this is to check if "non mature" seats are available to accommodate the same type of group
        if len(non_mature) < group_size:
            mature = []
            for seat in seats:
                if seat["row"] >= 28:
                    if seat["occupied"] == False:
                        if seat["broken"] == False:
                            mature.append(seat)
            if len(mature) > 0:
                return failure_response(
                    "Only mature zone seats are remaining. "
                    "Booking cannot proceed for minors "
                    "or passengers with children."
                )

    # this is to check the rules for senior passengers including mature rows
    if is_senior and not is_business_booking:
        allowed_rows = (
            allowed_rows +
            [28, 29, 30]
        )

        # this section removes any duplicates that occur from the multiple condtions of allowined rows
        unique_rows = []
        for row in allowed_rows:
            if row not in unique_rows:
                unique_rows.append(row)
        allowed_rows = unique_rows

        # this sets the conditions for the rows with extra leg room
        if extra_legroom:
            allowed_rows = (
                allowed_rows +
                [16, 17]
            )
            unique_rows = []
            for row in allowed_rows:
                if row not in unique_rows:
                    unique_rows.append(row)
            allowed_rows = unique_rows

    # finalise the available seats based on the allowed rows
    available = []
    for seat in seats:
        if seat["row"] in allowed_rows:
            if seat["occupied"] == False:
                if seat["broken"] == False:
                    available.append(seat)

    # success response
    response = {}
    response["success"] = True
    response["allowed_rows"] = allowed_rows
    response["available"] = available
    return response