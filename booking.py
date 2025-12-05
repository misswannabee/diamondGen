from board_utils import create_business_class, booked, print_board

if __name__ == "__main__":
    board = create_business_class()
    booked(board)
    print_board(board)
