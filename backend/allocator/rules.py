from allocator.responses import failure_response


def apply_rules(seats, booking):

    # -----------------------------------
    # GET BOOKING VALUES
    # -----------------------------------

    ticket_type = booking["ticketType"]

    group_size = booking["groupSize"]

    age = booking["age"]

    has_children = booking["hasChildren"]

    is_senior = booking["isSenior"]

    extra_legroom = booking["extraLegroom"]

    # -----------------------------------
    # DEFAULT VALUES
    # -----------------------------------

    allowed_rows = []

    is_business_booking = False

    if ticket_type == "BUSINESS":

        is_business_booking = True

    # -----------------------------------
    # BUSINESS RULES
    # -----------------------------------

    if ticket_type == "BUSINESS":

        allowed_rows = [1, 2, 3, 4, 5]

        available = []

        for seat in seats:

            if seat["row"] in allowed_rows:

                if seat["occupied"] == False:

                    if seat["broken"] == False:

                        available.append(seat)

        # CHECK SEAT COUNT

        if len(available) < group_size:

            message = (
                "All business class seats are booked. "
                f"Only {len(available)} seat(s) remaining."
            )

            return failure_response(message)

    # -----------------------------------
    # ECONOMY RULES
    # -----------------------------------

    elif ticket_type == "ECONOMY":

        allowed_rows = []

        # ADD ROWS 6 - 15

        row = 6

        while row <= 15:

            allowed_rows.append(row)

            row += 1

        # ADD ROWS 18 - 27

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

        # NOT ENOUGH SEATS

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

    # -----------------------------------
    # EXTRA LEGROOM
    # -----------------------------------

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

    # -----------------------------------
    # MATURE ZONE RESTRICTION
    # -----------------------------------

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

        # CHECK IF ONLY MATURE SEATS LEFT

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

    # -----------------------------------
    # SENIOR ACCESS
    # -----------------------------------

    if is_senior and not is_business_booking:

        # ADD MATURE ROWS

        allowed_rows = (
            allowed_rows +
            [28, 29, 30]
        )

        # REMOVE DUPLICATES

        unique_rows = []

        for row in allowed_rows:

            if row not in unique_rows:

                unique_rows.append(row)

        allowed_rows = unique_rows

        # EXTRA LEGROOM ACCESS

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

    # -----------------------------------
    # FINAL AVAILABLE SEATS
    # -----------------------------------

    available = []

    for seat in seats:

        if seat["row"] in allowed_rows:

            if seat["occupied"] == False:

                if seat["broken"] == False:

                    available.append(seat)

    # -----------------------------------
    # SUCCESS RESPONSE
    # -----------------------------------

    response = {}

    response["success"] = True

    response["allowed_rows"] = allowed_rows

    response["available"] = available

    return response