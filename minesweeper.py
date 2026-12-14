"""A compact terminal version of Minesweeper."""

import random


ROWS = 5
COLS = 5
MINE_COUNT = 5


def create_mines(rows, cols, mine_count, safe_cell=None, rng=None):
    """Place mines, excluding the first selected cell when provided."""
    rng = rng or random
    cells = [
        (row, col)
        for row in range(rows)
        for col in range(cols)
        if (row, col) != safe_cell
    ]
    return set(rng.sample(cells, mine_count))


def count_adjacent_mines(row, col, mines):
    """Count mines surrounding a cell."""
    return sum(
        (neighbor_row, neighbor_col) in mines
        for neighbor_row in range(row - 1, row + 2)
        for neighbor_col in range(col - 1, col + 2)
        if (neighbor_row, neighbor_col) != (row, col)
    )


def reveal_area(row, col, mines, rows, cols, revealed):
    """Reveal a cell and expand through connected empty cells."""
    if (row, col) in revealed or (row, col) in mines:
        return

    revealed.add((row, col))
    if count_adjacent_mines(row, col, mines) != 0:
        return

    for neighbor_row in range(row - 1, row + 2):
        for neighbor_col in range(col - 1, col + 2):
            if (
                0 <= neighbor_row < rows
                and 0 <= neighbor_col < cols
                and (neighbor_row, neighbor_col) != (row, col)
            ):
                reveal_area(
                    neighbor_row,
                    neighbor_col,
                    mines,
                    rows,
                    cols,
                    revealed,
                )


def display_board(mines, revealed, rows=ROWS, cols=COLS, show_mines=False):
    """Print the board with hidden cells shown as '#'."""
    print("   " + " ".join(str(col + 1) for col in range(cols)))
    for row in range(rows):
        cells = []
        for col in range(cols):
            cell = (row, col)
            if show_mines and cell in mines:
                cells.append("X")
            elif cell in revealed:
                adjacent = count_adjacent_mines(row, col, mines)
                cells.append(str(adjacent) if adjacent else ".")
            else:
                cells.append("#")
        print(f"{row + 1}: " + " ".join(cells))


def get_move(rows, cols, input_func=input, output_func=print):
    """Read and validate a row and column."""
    while True:
        raw_move = input_func(
            f"Enter a cell (row column, 1-{rows} 1-{cols}): "
        ).strip()
        parts = raw_move.split()
        if len(parts) != 2 or not all(part.isdigit() for part in parts):
            output_func("Please enter two numbers separated by a space.")
            continue

        row, col = (int(part) - 1 for part in parts)
        if not (0 <= row < rows and 0 <= col < cols):
            output_func("That cell is outside the board.")
            continue

        return row, col


def run_game(seed=None, input_func=input, output_func=print):
    """Play one Minesweeper game and return whether the player won."""
    rng = random.Random(seed)
    revealed = set()
    mines = set()
    first_move = True

    output_func("\n=== Minesweeper ===")
    output_func(
        f"Reveal every safe cell on a {ROWS}x{COLS} board "
        f"without hitting {MINE_COUNT} mines."
    )

    while True:
        display_board(mines, revealed)
        row, col = get_move(ROWS, COLS, input_func, output_func)

        if first_move:
            mines = create_mines(ROWS, COLS, MINE_COUNT, (row, col), rng)
            first_move = False

        if (row, col) in mines:
            revealed.add((row, col))
            display_board(mines, revealed, show_mines=True)
            output_func("\nBoom! You hit a mine.")
            return False

        reveal_area(row, col, mines, ROWS, COLS, revealed)
        safe_cells = ROWS * COLS - MINE_COUNT
        if len(revealed) == safe_cells:
            display_board(mines, revealed, show_mines=True)
            output_func("\nYou cleared the board! You win!")
            return True


def main():
    """Display the menu and play repeatedly."""
    while True:
        print("\n=== Minesweeper Menu ===")
        print("1. Play Minesweeper")
        print("2. Exit")
        choice = input("\nEnter choice (1/2): ").strip()

        if choice == "1":
            run_game()
            again = input("\nPlay again? (y/n): ").strip().lower()
            if again != "y":
                print("Thanks for playing!")
                break
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1 or 2.")


if __name__ == "__main__":
    main()
