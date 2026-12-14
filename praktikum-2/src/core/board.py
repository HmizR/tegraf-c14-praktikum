"""Board rules and route validation for an 8 by 8 Knight's Tour."""

from collections.abc import Sequence

BOARD_SIZE = 8

KNIGHT_MOVES: tuple[tuple[int, int], ...] = (
    (-2, -1),
    (-2, 1),
    (-1, -2),
    (-1, 2),
    (1, -2),
    (1, 2),
    (2, -1),
    (2, 1),
)

Coordinate = tuple[int, int]


def is_inside_board(row: int, col: int) -> bool:
    """Return whether ``(row, col)`` is a square on the board."""
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def get_legal_moves(row: int, col: int) -> list[Coordinate]:
    """Return all on-board knight destinations from a square.

    Raises:
        ValueError: If the source coordinate is outside the board.
    """
    if not is_inside_board(row, col):
        raise ValueError(f"Square ({row}, {col}) is outside the board")

    return [
        (row + row_delta, col + col_delta)
        for row_delta, col_delta in KNIGHT_MOVES
        if is_inside_board(row + row_delta, col + col_delta)
    ]


def is_valid_tour(route: Sequence[Coordinate], closed: bool = False) -> bool:
    """Return whether route is a complete Open or Closed Tour."""
    if len(route) != BOARD_SIZE * BOARD_SIZE:
        return False

    if any(
        not isinstance(square, tuple)
        or len(square) != 2
        or not all(isinstance(index, int) and not isinstance(index, bool) for index in square)
        or not is_inside_board(*square)
        for square in route
    ):
        return False

    if len(set(route)) != BOARD_SIZE * BOARD_SIZE:
        return False

    def is_knight_move(source: Coordinate, destination: Coordinate) -> bool:
        row_delta = abs(source[0] - destination[0])
        col_delta = abs(source[1] - destination[1])
        return (row_delta, col_delta) in ((1, 2), (2, 1))

    if not all(is_knight_move(a, b) for a, b in zip(route, route[1:])):
        return False

    return not closed or is_knight_move(route[-1], route[0])
