import random

# Board dimensions: 5 rows x 8 columns
ROWS = 5
COLS = 8


def create_business_class():
    """Creates a ROWS x COLS seating plan using underscores to show availability."""
    return [["_" for _ in range(COLS)] for _ in range(ROWS)]


# This function used to simulate availability
def booked(board):
    """Randomly places 5 'X's on the board to indicate unavailability.

    Uses 0-based indices matching the board returned by `create_business_class`.
    """
    positions = []
    for r in range(ROWS):
        for c in range(COLS):
            positions.append((r, c))

    diamond_positions = random.sample(positions, 5)

    for r, c in diamond_positions:
        board[r][c] = "X"


def print_board(board):
    """Prints the board to the console."""
    for row in board:
        print(" ".join(row))
