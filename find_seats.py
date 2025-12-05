from board_utils import create_business_class, booked, print_board, ROWS, COLS


def find_and_book_seats(board, num_seats):
    """
    Finds and books a specified number of contiguous seats in any row.
    Returns True if successful, False otherwise.
    """
    for r in range(ROWS):
        # Iterate through possible start columns for a block of num_seats
        for c in range(COLS - num_seats + 1):
            # Check if the block of seats is available
            if all(board[r][c + i] == "_" for i in range(num_seats)):
                # If available, book them by changing '_' to 'X'
                for i in range(num_seats):
                    board[r][c + i] = "X"
                return True  # Indicate success
    return False  # Indicate failure


if __name__ == "__main__":
    board = create_business_class()
    booked(board)  # Pre-book some random seats
    print("Initial board:")
    print_board(board)

    try:
        num_to_book = int(input("Enter number of seats to book: "))
        if 1 <= num_to_book <= COLS:
            if find_and_book_seats(board, num_to_book):
                print(f"\nSuccessfully booked {num_to_book} seats.")
                print("Updated board:")
                print_board(board)
            else:
                print(f"\nSorry, could not find {num_to_book} contiguous seats.")
        else:
            print(f"Invalid number of seats. Please enter a number between 1 and {COLS}.")

    except ValueError:
        print("Invalid input. Please enter a number.")
