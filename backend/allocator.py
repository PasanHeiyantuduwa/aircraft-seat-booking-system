from utils import calculate_occupancy, is_window, is_aisle


def allocate_seats(seats, booking):

    ticket_type = booking["ticketType"]
    group_size = booking["groupSize"]
    age = booking["age"]
    has_children = booking["hasChildren"]
    is_senior = booking["isSenior"]
    extra_legroom = booking["extraLegroom"]

    allowed_rows = []

    # BUSINESS

    if ticket_type == "BUSINESS":
        allowed_rows = list(range(1, 6))

    # ECONOMY

    elif ticket_type == "ECONOMY":
        allowed_rows = list(range(6, 16)) + list(range(18, 28))

    # EXTRA LEGROOM

    if extra_legroom:
        allowed_rows = [16, 17]

    # MATURE ZONE RESTRICTION

    if age < 18 or has_children:
        allowed_rows = [r for r in allowed_rows if r < 28]

    # SENIOR OVERRIDE

    if is_senior and extra_legroom:
        allowed_rows = [16, 17]

    # AVAILABLE SEATS

    available = [
        s for s in seats
        if (
            s["row"] in allowed_rows
            and not s["occupied"]
            and not s["broken"]
        )
    ]

    # GROUP BOOKING

    if group_size > 1:

        for row in allowed_rows:

            row_seats = [
                s for s in available
                if s["row"] == row
            ]

            row_seats = sorted(row_seats, key=lambda x: x["letter"])

            for i in range(len(row_seats) - group_size + 1):

                block = row_seats[i:i + group_size]

                contiguous = True

                letters = [s["letter"] for s in block]

                indexes = [
                    ["A", "B", "C", "D", "E", "F"].index(l)
                    for l in letters
                ]

                for j in range(len(indexes) - 1):
                    if indexes[j + 1] - indexes[j] != 1:
                        contiguous = False

                if contiguous:

                    for seat in block:
                        seat["occupied"] = True

                    return block

    # SOLO BOOKING

    else:

        # Window preference

        windows = [
            s for s in available
            if is_window(s["letter"])
        ]

        if windows:
            windows[0]["occupied"] = True
            return [windows[0]]

        # Aisle preference

        aisles = [
            s for s in available
            if is_aisle(s["letter"])
        ]

        if aisles:
            aisles[0]["occupied"] = True
            return [aisles[0]]

        # Any seat

        if available:
            available[0]["occupied"] = True
            return [available[0]]

    return []