SEAT_ORDER = ["A", "B", "C", "D", "E", "F"]

def find_adjacent_seats(row_seats, group_size):

    # -----------------------------------
    # SORT SEATS
    # -----------------------------------

    sorted_seats = []

    for letter in SEAT_ORDER:
        for seat in row_seats:
            if seat["letter"] == letter:
                sorted_seats.append(seat)

    best_block = []

    best_score = -999

    # -----------------------------------
    # CHECK ALL POSSIBLE GROUPS
    # -----------------------------------

    start = 0

    while start <= len(sorted_seats) - group_size:

        block = sorted_seats[
            start:start + group_size
        ]

        letters = []

        for seat in block:
            letters.append(seat["letter"])

        # -----------------------------------
        # CHECK IF ADJACENT
        # -----------------------------------

        adjacent = True

        index = 0

        while index < len(letters) - 1:

            current_letter = letters[index]
            next_letter = letters[index + 1]

            current_pos = SEAT_ORDER.index(
                current_letter
            )

            next_pos = SEAT_ORDER.index(
                next_letter
            )

            if next_pos - current_pos != 1:

                adjacent = False
                break

            index += 1

        # -----------------------------------
        # CALCULATE SCORE
        # -----------------------------------

        if adjacent:

            score = 0

            # BEST SIDE GROUPS

            if letters == ["A", "B", "C"]:
                score += 100

            if letters == ["D", "E", "F"]:
                score += 100

            # BAD MIDDLE GROUPS

            if letters == ["B", "C", "D"]:
                score -= 50

            if letters == ["C", "D", "E"]:
                score -= 50

            # WINDOW BONUS

            if "A" in letters:
                score += 20

            if "F" in letters:
                score += 20

            # SAVE BEST BLOCK

            if score > best_score:

                best_score = score
                best_block = block

        start += 1

    return best_block