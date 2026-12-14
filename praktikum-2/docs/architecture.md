# Software Architecture

## Knight's Tour Visualizer

**Architecture style:** Small modular desktop application\
**Language:** Python\
**GUI:** Tkinter

------------------------------------------------------------------------

## 1. Architecture Overview

The application is divided into independent modules with clear
responsibilities:

-   `core`: board representation and Knight's Tour rules.
-   `algorithms`: search implementation.
-   `visualization`: Tkinter interface and rendering.
-   `main.py`: application entry point and dependency wiring.
-   `tests`: automated validation of core behavior.

The GUI should not implement chess rules or search logic. The solver
should not depend on Tkinter.

## 2. Proposed Project Structure

``` text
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
├── tests/
│   ├── __init__.py
│   └── test_solver.py
├── README.md
└── requirements.txt
```

Tkinter is included with many standard Python installations.
`requirements.txt` may therefore remain empty or document the supported
Python version, depending on the course environment.

## 3. Module Responsibilities

### 3.1 `core/board.py`

Owns board constants, coordinate conventions, legal knight movement, and
route validation.

Suggested definitions:

``` python
BOARD_SIZE = 8

KNIGHT_MOVES = (
    (-2, -1), (-2, 1),
    (-1, -2), (-1, 2),
    (1, -2), (1, 2),
    (2, -1), (2, 1),
)

def is_inside_board(row: int, col: int) -> bool:
    ...

def get_legal_moves(row: int, col: int) -> list[tuple[int, int]]:
    ...

def is_valid_tour(
    route: list[tuple[int, int]],
    closed: bool = False,
) -> bool:
    ...
```

Responsibilities:

-   Use one consistent coordinate convention: `(row, col)`, both
    zero-based.
-   Determine whether a coordinate is inside the board.
-   Return legal destination squares for a knight.
-   Validate route length, uniqueness, legal consecutive moves, and the
    Closed Tour condition.

This module should not import Tkinter or the solver.

### 3.2 `algorithms/solver.py`

Owns the search algorithm and returns a route independently of the GUI.

Suggested interface:

``` python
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
) -> SolveResult:
    ...
```

Responsibilities:

-   Search for a route that visits every square once.
-   Support Open Tour and Closed Tour completion conditions.
-   Use backtracking.
-   Optionally order candidate moves using Warnsdorff's heuristic.
-   Collect search statistics where practical.
-   Return a structured result rather than drawing on the board.

Important behavior:

-   A route contains coordinates in visit order.
-   The first route position is the selected starting square.
-   A successful route has 64 positions.
-   For Closed Tour, the last-to-first move must be legal.
-   Search failure, cancellation, or timeout must be distinguishable
    from a mathematically proven absence of a solution.

### 3.3 `visualization/gui.py`

Owns the Tkinter window, widgets, drawing, and playback state.

Suggested class:

``` python
class KnightTourApp:
    def __init__(self, root, solver):
        ...

    def build_layout(self):
        ...

    def draw_board(self):
        ...

    def display_route(self, route):
        ...

    def play(self):
        ...

    def pause(self):
        ...

    def next_move(self):
        ...

    def previous_move(self):
        ...

    def reset_playback(self):
        ...
```

Responsibilities:

-   Display the 8 × 8 board.
-   Let the user select a starting square.
-   Let the user choose Open or Closed Tour.
-   Call the solver through the injected solver function.
-   Display route numbers and route connections.
-   Highlight the current playback position.
-   Show status and basic statistics.

The GUI must not duplicate route-validation rules. It should use
`core.board.is_valid_tour` or trust a validated result from the
application layer.

Playback should use `root.after(...)`, not `time.sleep(...)`, so the
window remains responsive.

### 3.4 `main.py`

Responsibilities:

-   Create the Tkinter root window.
-   Import and connect the solver and GUI.
-   Start the Tkinter event loop.

Example:

``` python
import tkinter as tk

from algorithms.solver import solve_knights_tour
from visualization.gui import KnightTourApp

def main():
    root = tk.Tk()
    app = KnightTourApp(root, solve_knights_tour)
    root.mainloop()

if __name__ == "__main__":
    main()
```

### 3.5 `tests/test_solver.py`

Test the core rules and solver output without launching the GUI.

Test cases should include:

-   Coordinates at board corners and edges.
-   Legal and illegal knight moves.
-   Route with a repeated square.
-   Route with an invalid consecutive move.
-   Valid Open Tour.
-   Valid Closed Tour.
-   Solver result validation for both tour types.

## 4. Data Flow

``` text
User
 |
 v
Tkinter GUI
 |
 | selected start + tour type
 v
Solver
 |
 | requests legal moves
 v
Board Rules
 |
 | legal destinations
 v
Solver
 |
 | SolveResult (route + statistics)
 v
Route Validator
 |
 | valid result
 v
Tkinter GUI
 |
 v
Numbered board + playback
```

The solver may call board-rule functions repeatedly during search. The
GUI receives only the result and does not need to know how the search
works.

## 5. Core Data Contracts

### Coordinate

A square is represented as:

``` python
(row, col)
```

Both values are integers from `0` through `7`.

The GUI is responsible for translating a clicked square into this
coordinate format.

### Route

A route is an ordered list:

``` python
[
    (0, 0),
    (2, 1),
    (4, 2),
    # ... 61 more positions
]
```

The route should not contain repeated coordinates.

### SolveResult

The solver should return a result object with:

  Field                 Type                  Meaning
  --------------------- --------------------- -----------------------------------
  `found`               `bool`                Whether a route was found
  `route`               list of coordinates   Ordered route; empty if not found
  `execution_time_ms`   `float`               Search duration
  `nodes_visited`       `int`                 Search statistic
  `backtracks`          `int`                 Number of backtracking events
  `message`             `str`                 Human-readable result

The group may simplify statistics if they are difficult to measure
consistently. The `found` and `route` fields are the essential contract.

## 6. Search Strategy

Recommended initial strategy:

1.  Start at the selected square.
2.  Mark the square as visited.
3.  Generate legal unvisited knight moves.
4.  Order candidate moves by the number of onward unvisited moves
    (Warnsdorff-style ordering).
5.  Recursively explore candidates.
6.  Backtrack when a candidate cannot lead to a complete route.
7.  When 64 squares have been visited:
    -   Accept an Open Tour.
    -   For a Closed Tour, accept only if the final square is a knight
        move away from the starting square.

Warnsdorff's heuristic changes candidate ordering; it does not remove
the need for backtracking or route validation.

The implementation should be deterministic where practical, so the same
input and tie-breaking rule produce repeatable behavior.

## 7. GUI Responsiveness

A search may take long enough to block the Tkinter event loop if
executed directly in the GUI callback.

Recommended approach:

-   For a simple first version, run the solver in a background thread.
-   Send the completed result back to the GUI through a thread-safe
    queue.
-   Poll the queue using `root.after(...)`.
-   Update Tkinter widgets only from the main GUI thread.

If the group chooses to keep the solver synchronous initially, test its
runtime and document the limitation. Do not use `time.sleep()` for
playback.

## 8. Error Handling

-   Validate the selected starting coordinate before starting the
    solver.
-   Disable or guard the Generate control while a search is active.
-   Handle exceptions and show a readable error message.
-   Validate every successful route before displaying it.
-   Distinguish "no route found within the search limit" from "no
    solution exists."

## 9. Dependency Rules

-   `core.board` must not import `algorithms` or `visualization`.
-   `algorithms.solver` may import `core.board`.
-   `visualization.gui` may import core validation utilities and receive
    the solver as a dependency.
-   `main.py` may import all application modules.
-   Tests may import core and algorithm modules, but should not require
    a GUI display for solver tests.

These rules keep the algorithm independently testable and allow both
group members to work in parallel.
