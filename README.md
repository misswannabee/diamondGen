# X-Cellent Project

This project contains three Python scripts: `play.py`, `booking.py`, and `find_seats.py`.

## Diamond Game (`play.py`)

This program randomly places 15 diamonds on a 5x5 grid and prints the board to the console.

### Example Output

```
|x| |x| |x|
| |x| | |x|
| |x|x|x| |
|x| |x| | |
|x|x|x|x|x|
```

### How to Run

```bash
python3 play.py
```

## Seat Booking (`booking.py`)

This script creates a 5x8 seating chart for a business class section and randomly marks 5 seats as booked.

### Example Output

```
_ X _ _ _ X _ X
_ _ _ _ _ _ _ _
_ _ _ _ _ _ _ _
_ _ _ _ X _ X _
_ _ _ _ _ _ _ _
```

### How to Run

```bash
python3 booking.py
```

## Find and Book Seats (`find_seats.py`)

This script allows you to find and book a specified number of contiguous seats in the business class section. It will first display the current seating chart and then prompt you to enter the number of seats you'd like to book.

### Example Usage

```bash
python3 find_seats.py
```

The script will then prompt you for the number of seats to book:

```
Enter number of seats to book: 3
```

### Example Output

```
Initial board:
_ X _ _ _ X _ X
_ _ _ _ _ _ _ _
_ _ _ _ _ _ _ _
_ _ _ _ X _ X _
_ _ _ _ _ _ _ _

Successfully booked 3 seats.
Updated board:
X X X _ _ _ _ _
_ _ _ _ _ _ _ _
_ X _ _ _ X _ X
_ _ _ _ _ _ _ _
_ _ _ _ X _ X _
```
