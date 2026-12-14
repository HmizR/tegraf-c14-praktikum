"""Backtracking solver for the Knight's Tour problem."""

from dataclasses import dataclass
from random import Random
from time import perf_counter

from core.board import BOARD_SIZE, Coordinate, get_legal_moves, is_inside_board


@dataclass
class SolveResult:
    """Outcome and basic statistics for one solver run."""

    found: bool
    route: list[Coordinate]
    execution_time_ms: float
    nodes_visited: int
    backtracks: int
    message: str


def solve_knights_tour(start: Coordinate, closed: bool = False) -> SolveResult:
    """Find an Open or Closed Tour beginning at ``start``.

    Candidate moves are explored in Warnsdorff order (fewest onward
    unvisited moves first); recursive backtracking still checks every
    candidate when the preferred path does not complete a tour.

    Raises:
        ValueError: If ``start`` is not a valid board coordinate.
    """
    if (
        not isinstance(start, tuple)
        or len(start) != 2
        or not all(isinstance(index, int) and not isinstance(index, bool) for index in start)
        or not is_inside_board(*start)
    ):
        raise ValueError("start must be a (row, col) coordinate inside the 8x8 board")

    started_at = perf_counter()
    tie_breaker = Random((start[0] * BOARD_SIZE + start[1]) ^ (1 if closed else 0))
    route: list[Coordinate] = [start]
    visited = {start}
    nodes_visited = 1
    backtracks = 0

    def onward_degree(square: Coordinate) -> int:
        return sum(move not in visited for move in get_legal_moves(*square))

    def candidate_score(square: Coordinate) -> tuple[int, int, float]:
        onward = onward_degree(square)
        # For a closed tour, prefer leaves that can close to the start when
        # Warnsdorff degrees tie. Other candidates remain eligible.
        closes_to_start = int(start in get_legal_moves(*square)) if closed else 0
        return onward, -closes_to_start, tie_breaker.random()

    def search(current: Coordinate, budget: list[int]) -> bool:
        nonlocal nodes_visited, backtracks

        budget[0] -= 1
        if budget[0] < 0:
            return False

        if len(route) == BOARD_SIZE * BOARD_SIZE:
            if not closed or start in get_legal_moves(*current):
                return True
            return False

        candidates = [move for move in get_legal_moves(*current) if move not in visited]
        candidates.sort(key=candidate_score)

        for candidate in candidates:
            route.append(candidate)
            visited.add(candidate)
            nodes_visited += 1

            if search(candidate, budget):
                return True

            visited.remove(candidate)
            route.pop()
            backtracks += 1

        return False

    if closed:
        # Closed tours need a different final connection, so retry a bounded
        # number of Warnsdorff-ordered searches with deterministic tie orders.
        found = False
        for attempt in range(64):
            route[:] = [start]
            visited.clear()
            visited.add(start)
            tie_breaker.seed((start[0] * BOARD_SIZE + start[1]) * 64 + attempt)
            if search(start, [20_000]):
                found = True
                break
    else:
        found = search(start, [BOARD_SIZE * BOARD_SIZE * 8])
    elapsed_ms = (perf_counter() - started_at) * 1000

    return SolveResult(
        found=found,
        route=route.copy() if found else [],
        execution_time_ms=elapsed_ms,
        nodes_visited=nodes_visited,
        backtracks=backtracks,
        message=(
            f"{'Closed' if closed else 'Open'} Tour found."
            if found
            else f"No {'closed' if closed else 'open'} tour found within the search budget."
        ),
    )
