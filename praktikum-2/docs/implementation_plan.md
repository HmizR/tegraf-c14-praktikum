# Implementation Plan

## Knight's Tour Visualizer

**Team size:** 2\
**Language:** Python\
**GUI framework:** Tkinter

------------------------------------------------------------------------

## 1. Development Principles

-   Agree on module interfaces before parallel implementation.
-   Keep the solver independent of Tkinter.
-   Implement and test the board rules before integrating the search.
-   Build a working minimum viable product before adding optional
    features.
-   Integrate frequently rather than waiting until every module is
    finished.

## 2. Work Distribution

### Member 1 --- Board Rules and Solver

Owns:

-   `core/board.py`
-   `algorithms/solver.py`
-   `tests/test_solver.py`

Tasks:

1.  Define the board coordinate convention.
2.  Implement board-boundary checks.
3.  Implement legal knight-move generation.
4.  Implement route validation.
5.  Implement recursive backtracking.
6.  Add Warnsdorff-style candidate ordering.
7.  Support Open Tour and Closed Tour.
8.  Return a structured `SolveResult`.
9.  Add tests for movement, route validation, and solver output.

### Member 2 --- GUI and Application Integration

Owns:

-   `visualization/gui.py`
-   `main.py`
-   `README.md`

Tasks:

1.  Create the main Tkinter window.
2.  Draw the 8 × 8 chessboard.
3.  Implement starting-square selection.
4.  Add Open / Closed Tour selection.
5.  Add the Generate button and status display.
6.  Display a numbered route.
7.  Add playback controls.
8.  Display execution time and move progress.
9.  Integrate the GUI with the solver interface.
10. Write run instructions and a short usage guide.

### Shared Tasks

Both members:

-   Agree on the data contracts below.
-   Review each other's code.
-   Integrate modules in small increments.
-   Test both tour types.
-   Verify the final demonstration.

## 3. Interface Agreement Before Coding

Agree on these interfaces before splitting work. This avoids mismatched
assumptions during integration.

### Board module

``` python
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

### Solver module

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

### GUI module

``` python
class KnightTourApp:
    def __init__(self, root, solver):
        ...
```

The GUI passes the starting coordinate and tour type to the solver. The
solver returns a `SolveResult`. The GUI must not depend on the solver's
internal recursion or board representation.

## 4. Implementation Phases

### Phase 1 --- Project Setup and Contract Agreement

**Both members**

-   Create the project folder and package structure.
-   Create `__init__.py` files.
-   Agree that coordinates use zero-based `(row, col)`.
-   Agree on the `SolveResult` structure.
-   Agree on how Open and Closed Tour are represented
    (`closed=False/True`).
-   Create a shared Git repository and agree on branch/commit practices.

**Deliverable:** Project skeleton and agreed interfaces.

### Phase 2 --- Independent Module Development

**Member 1**

-   Implement `core/board.py`.
-   Test legal moves from corners, edges, and center squares.
-   Implement route validation.
-   Implement the initial backtracking solver.
-   Add Warnsdorff-style move ordering.
-   Add Open and Closed Tour completion conditions.

**Member 2**

-   Implement the Tkinter main window.
-   Draw the board and coordinate labels.
-   Implement starting-square selection.
-   Add tour-type selection and Generate control.
-   Use a temporary/mock route while the real solver is being developed.
-   Implement route rendering and playback using `after`.

**Deliverable:** Independently testable solver and GUI prototype.

### Phase 3 --- Integration

**Both members**

1.  Replace the GUI's mock route with the real solver.
2.  Pass the selected starting square and tour type.
3.  Display the returned route.
4.  Validate the route before showing success.
5.  Display result status and execution time.
6.  Handle search failure and exceptions.
7.  Ensure repeated clicks do not start conflicting searches.

If search blocks the interface, run it in a worker thread and return the
result through a queue polled with `root.after`. All Tkinter widget
updates must happen on the main thread.

**Deliverable:** End-to-end application that can generate and display a
tour.

### Phase 4 --- Testing and Refinement

**Both members**

-   Test multiple starting squares.
-   Test Open Tour.
-   Test Closed Tour.
-   Verify all 64 squares are visited exactly once.
-   Verify every consecutive pair is a legal knight move.
-   For Closed Tour, verify the last-to-first move.
-   Test playback controls at the first and last move.
-   Test Reset and Generate after a previous result.
-   Test unsuccessful or interrupted searches.
-   Check that the GUI remains responsive.

**Deliverable:** Stable application and test evidence.

### Phase 5 --- Finalization

**Both members**

-   Remove temporary code and unused imports.
-   Add comments where the algorithm is not self-explanatory.
-   Complete `README.md`.
-   Prepare screenshots or a live demonstration.
-   Explain the search algorithm and the difference between Open and
    Closed Tour.

**Deliverable:** Final source code, documentation, and demonstration.

## 5. Suggested Git Workflow

Use separate branches to reduce conflicts:

``` text
main
├── feature/board-and-solver
└── feature/tkinter-gui
```

Suggested workflow:

1.  Both members pull the latest `main`.
2.  Each member works on their own feature branch.
3.  Commit small, focused changes.
4.  Merge the board and solver module first, or use the agreed interface
    while developing in parallel.
5.  Integrate the GUI.
6.  Run tests before merging into `main`.

Avoid having both members edit `main.py` or the same module at the same
time.

## 6. Test Checklist

### Board Rules

-   [ ] A corner square returns only valid in-board knight moves.
-   [ ] An edge square does not return out-of-board moves.
-   [ ] A center square returns the expected legal moves.
-   [ ] Every generated move follows the `(2, 1)` or `(1, 2)`
    displacement rule.

### Route Validation

-   [ ] Reject a route with fewer than 64 positions.
-   [ ] Reject a route with more than 64 positions.
-   [ ] Reject repeated squares.
-   [ ] Reject an illegal consecutive move.
-   [ ] Accept a valid Open Tour.
-   [ ] Accept a valid Closed Tour.
-   [ ] Reject an Open Tour route as Closed if its final-to-start move
    is illegal.

### GUI

-   [ ] Board renders correctly.
-   [ ] Starting square can be selected.
-   [ ] Tour type can be changed.
-   [ ] Generate displays the result.
-   [ ] Route numbers are in visit order.
-   [ ] Play and Pause work.
-   [ ] Next and Previous work.
-   [ ] Reset returns playback to the beginning.
-   [ ] GUI remains responsive during playback and search.

## 7. Minimum Viable Product (MVP)

Prioritize these features:

1.  8 × 8 board.
2.  Starting-square selection.
3.  Open / Closed Tour selection.
4.  Backtracking solver.
5.  Route validation.
6.  Numbered route display.
7.  Basic Next / Previous / Play / Pause / Reset controls.
8.  Clear success or failure status.

## 8. Optional Enhancements

Only implement these after the MVP works:

-   Playback speed selector.
-   Draw route connections with arrows.
-   Display search-node and backtrack statistics.
-   Warnsdorff heuristic comparison against plain move ordering.
-   Search progress or cancellation.
-   Search-tree visualization.

Do not let optional features delay a correct implementation of both tour
types.

## 9. Definition of Done

The project is complete when:

-   [ ] The application starts using `python main.py`.
-   [ ] The user can select a starting square and tour type.
-   [ ] Both Open and Closed Tour searches are supported.
-   [ ] A successful result passes route validation.
-   [ ] The GUI displays all 64 visit positions in order.
-   [ ] Playback controls work correctly.
-   [ ] Search failure is communicated accurately.
-   [ ] The README explains setup, execution, controls, and algorithm.
-   [ ] Both members can explain the modules and the search algorithm.
