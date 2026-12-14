# Product Requirements Document (PRD)

## Knight's Tour Visualizer

**Status:** Draft\
**Application type:** Desktop application\
**Language:** Python\
**GUI framework:** Tkinter\
**Board size:** 8 × 8

------------------------------------------------------------------------

## 1. Overview

Knight's Tour Visualizer is a small desktop application for solving and
visualizing the Knight's Tour problem on a standard 8 × 8 chessboard.

A knight starts on a selected square and must visit every square exactly
once. The application supports two tour types:

-   **Open Tour:** The knight visits all 64 squares exactly once. The
    final square does not need to be reachable from the starting square
    in one knight move.
-   **Closed Tour:** The knight visits all 64 squares exactly once, and
    the final square must be reachable from the starting square in one
    knight move, forming a cycle.

The application should make the resulting route easy to understand
through a numbered chessboard and step-by-step playback.

## 2. Problem Statement

A text-only result is difficult to inspect because users cannot easily
see the complete route or verify the order of moves. The application
provides a visual representation of the route and basic playback
controls so users can inspect how the knight travels across the board.

## 3. Goals

1.  Find a valid Open Tour from a selected starting square, when a
    solution is found by the selected search configuration.
2.  Find a valid Closed Tour from a selected starting square, when a
    solution exists and is found by the selected search configuration.
3.  Display the resulting route on an 8 × 8 chessboard.
4.  Let users inspect the route one move at a time or through automatic
    playback.
5.  Validate that a returned route follows the rules of Knight's Tour.
6.  Keep the application and codebase small enough for a two-person
    practical assignment.

## 4. Out of Scope

The first version does not need:

-   Online multiplayer or chess gameplay.
-   A web server or browser-based interface.
-   User accounts or saved profiles.
-   Multiple board sizes.
-   A general-purpose pathfinding framework.
-   Advanced search-tree visualization showing every explored branch.
-   Complex themes, sound effects, or 3D graphics.
-   Guaranteed optimal execution time for every possible search
    configuration.

## 5. Target Users

Students and instructors who want to run, inspect, and demonstrate
solutions to the Knight's Tour problem.

## 6. Functional Requirements

### FR-01 --- Display Chessboard

-   Display an 8 × 8 chessboard.
-   Distinguish the two square colors.
-   Label files and ranks (A--H and 1--8), or provide an equally clear
    coordinate reference.
-   Clearly indicate the selected starting square.

### FR-02 --- Select Starting Square

-   Allow the user to select a starting square.
-   Use a sensible default starting square when the application opens.
-   The selected square must be passed to the solver as a board
    coordinate.

### FR-03 --- Select Tour Type

-   Provide an option to select **Open Tour** or **Closed Tour**.
-   The selected type must determine the solver's completion condition.

### FR-04 --- Generate Tour

-   Provide a control to start the search.
-   Prevent conflicting repeated requests while a search is running.
-   Show a clear result when a route is found or when no route is found
    within the configured search process.
-   Record the search execution time.

### FR-05 --- Display Route

-   Display the visit order on the board, using numbers 1 through 64.
-   Make the starting square visually distinct.
-   Draw connecting lines or another clear visual indication of the
    route when practical.
-   Clearly distinguish visited squares from unvisited squares.

### FR-06 --- Playback

After a route has been generated, provide:

-   Play / Pause.
-   Next move.
-   Previous move.
-   Reset to the first move.
-   A playback speed control, if implementation time permits.

The playback must follow the route in order. It must not change the
generated route.

### FR-07 --- Show Result Information

Display at least:

-   Selected tour type.
-   Starting square.
-   Current move number and total moves.
-   Whether a solution was found.
-   Execution time.

Optional statistics include visited search nodes and backtracking count,
if the solver exposes these values reliably.

### FR-08 --- Validate Route

A route is valid only if:

1.  It contains exactly 64 positions.
2.  Every board position occurs exactly once.
3.  Every consecutive pair is a legal knight move.
4.  For a Closed Tour, the last position is also a legal knight move
    from the starting position.

The application should validate the solver's output before presenting it
as a successful solution.

### FR-09 --- Handle Errors and Search Failure

-   Reject or prevent invalid starting coordinates.
-   Show a readable message if the search does not find a route.
-   Keep the interface responsive during search where practical.
-   Do not label a search timeout or interrupted search as a proof that
    no solution exists.

## 7. Non-Functional Requirements

-   **Usability:** Controls and status messages should be understandable
    without reading the source code.
-   **Maintainability:** Separate board rules, search algorithm, GUI,
    and application entry point.
-   **Portability:** Use Python and Tkinter without requiring a web
    browser.
-   **Readability:** Use descriptive function and variable names, type
    hints where useful, and short functions.
-   **Reliability:** Validate every completed route before displaying
    success.
-   **Responsiveness:** GUI playback should use Tkinter's event loop
    (`after`) rather than blocking sleeps.
-   **Simplicity:** Avoid unnecessary frameworks and abstractions.

## 8. User Interface Requirements

The main window should contain four areas:

1.  **Configuration**
    -   Tour type selector: Open / Closed.
    -   Starting-square selector or board-click selection.
    -   Generate button.
2.  **Chessboard**
    -   8 × 8 squares.
    -   Starting-square marker.
    -   Numbered route.
    -   Route lines or arrows where practical.
    -   Current-move highlight during playback.
3.  **Playback Controls**
    -   Play / Pause.
    -   Previous.
    -   Next.
    -   Reset.
    -   Optional speed selector.
4.  **Status and Statistics**
    -   Search status.
    -   Result status.
    -   Move progress (for example, 12 / 64).
    -   Execution time.

## 9. Acceptance Criteria

The first version is acceptable when:

-   [ ] The application launches into a visible 8 × 8 board.
-   [ ] The user can select a starting square.
-   [ ] The user can choose Open Tour or Closed Tour.
-   [ ] The application can run the solver and report success or failure
    clearly.
-   [ ] A successful route contains all 64 squares exactly once.
-   [ ] Every consecutive move is a legal knight move.
-   [ ] A Closed Tour also has a legal final-to-start move.
-   [ ] The route is displayed in the correct visit order.
-   [ ] Playback controls work without freezing the GUI.
-   [ ] Invalid or unsuccessful results are not displayed as valid
    tours.

## 10. Assumptions and Decisions to Confirm

-   The board is fixed at 8 × 8.
-   The user may choose any starting square.
-   The recommended initial solver is backtracking with Warnsdorff-style
    move ordering. This is a search-ordering heuristic, not a different
    definition of the problem.
-   The exact search strategy and any time limit should be agreed by the
    group before implementation.
-   Advanced visualization of the search process is optional and
    excluded from the minimum viable product.
