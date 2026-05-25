SEAT_ORDER = ["A", "B", "C", "D", "E", "F"]

def find_adjacent_seats(row_seats, group_size):
    # sort seats by letter by checking blocks in the correct order
    sorted_seats = []

    for letter in SEAT_ORDER:
        for seat in row_seats:
            if seat["letter"] == letter:
                sorted_seats.append(seat)

    best_block = []
    best_score = -999
    # check each block of seats of the correct size
    # a score is calculated for each block and the best one is returned
    start = 0
    while start <= len(sorted_seats) - group_size:
        block = sorted_seats[
            start:start + group_size
        ]
        letters = []

        for seat in block:
            letters.append(seat["letter"])

        # check if the block is adjacent by comparing against the SEAT_ORDER list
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

        # for adjacent blocks, assign a score based on the letters in that block
        if adjacent:
            score = 0

            # the complete columns on the two sides of the plane rather than having a split caused by a lane in the middle
            # therefore they get a higher score than interrupted blocks
            if letters == ["A", "B", "C"]:
                score += 100
            if letters == ["D", "E", "F"]:
                score += 100

            # blocks interrupted by the lane in the middle get a lower score than the uninterrupted ones
            if letters == ["B", "C", "D"]:
                score -= 50
            if letters == ["C", "D", "E"]:
                score -= 50

            # a bonus score is given to blocks containing window seats
            if "A" in letters:
                score += 20
            if "F" in letters:
                score += 20

            # combine the score based on the above conditions and see if it is the best one
            if score > best_score:
                best_score = score
                best_block = block
        start += 1
    return best_block