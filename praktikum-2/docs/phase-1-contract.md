# Phase 1: Project Setup and Interface Contract

This document records the shared decisions needed before parallel implementation.

## Project structure

The application source lives under `src/`, following `architecture.md`:

```text
src/
├── main.py
├── core/
│   ├── __init__.py
│   └── board.py
├── algorithms/
│   ├── __init__.py
│   └── solver.py
├── visualization/
│   ├── __init__.py
│   └── gui.py
└── tests/
    ├── __init__.py
    └── test_solver.py
```

## Agreed data contract

- Board size is 8 by 8.
- A coordinate is `(row, col)` with both indices zero-based and in the range `0..7`.
- Open and Closed Tour are represented by `closed=False` and `closed=True` respectively.
- A route is an ordered list of coordinates, beginning at the chosen starting square.
- A successful route visits all 64 squares exactly once using legal knight moves. A Closed Tour also has a legal move from its last square back to its first.
- The solver returns a `SolveResult` with `found`, `route`, `execution_time_ms`, `nodes_visited`, `backtracks`, and `message` fields, as specified in `implementation_plan.md`.
- Board rules and solver code remain independent of Tkinter. The GUI receives the solver function through dependency injection.

## Planned module interfaces

```python
# core/board.py
def is_inside_board(row: int, col: int) -> bool: ...
def get_legal_moves(row: int, col: int) -> list[tuple[int, int]]: ...
def is_valid_tour(
    route: list[tuple[int, int]],
    closed: bool = False,
) -> bool: ...
```

```python
# algorithms/solver.py
from dataclasses import dataclass

@dataclass
class SolveResult:
    found: bool
    route: list[tuple[int, int]]
    execution_time_ms: float
    nodes_visited: int
    backtracks: int
    message: str

def solve_knights_tour(
    start: tuple[int, int],
    closed: bool = False,
) -> SolveResult: ...
```

```python
# visualization/gui.py
class KnightTourApp:
    def __init__(self, root, solver): ...
```

## Git workflow

- Keep `main` as the shared integration branch.
- Each member develops on their assigned feature branch: `feature/board-and-solver` for Member 1 and `feature/tkinter-gui` for Member 2 (or the corresponding agreed repository branch names).
- Start from the latest `main`, commit small focused changes, and merge reviewed work into `main`.
- Integrate the board and solver contract with the GUI in small increments; avoid simultaneous edits to the same module.

## Phase 1 status

The package skeleton and contract are recorded. The two members should confirm this shared contract and Git workflow together before treating the interfaces as final.
