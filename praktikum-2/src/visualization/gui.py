
import queue
import threading
import tkinter as tk
from tkinter import ttk

from core.board import is_valid_tour


class KnightTourApp:
    BOARD_SIZE = 8
    CELL_SIZE = 65

    LIGHT_COLOR = "#F0D9B5"
    DARK_COLOR = "#B58863"
    SELECTED_COLOR = "#90CAF9"
    CURRENT_COLOR = "#81C784"

    def __init__(self, root, solver):
        self.root = root
        self.solver = solver

        self.root.title("Knight's Tour Visualizer")
        self.root.geometry("850x760")
        self.root.resizable(False, False)
        self.root.configure(bg="#F4F6F8")

        self.start_position = (0, 0)
        self.selected_tour = tk.StringVar(value="Open Tour")

        self.route = []
        self.current_move = 0

        self.is_playing = False
        self.after_id = None       # Playback timer
        self.poll_id = None        # Solver-result polling timer
        self.search_running = False
        self.result_queue = queue.Queue()

        self.build_layout()
        self.draw_board()

    # ---------------------------------------
    # Main Layout
    # ---------------------------------------

    def build_layout(self):
        title = tk.Label(
            self.root,
            text="KNIGHT'S TOUR VISUALIZER",
            font=("Arial", 20, "bold"),
            bg="#F4F6F8",
            fg="#263238"
        )
        title.pack(pady=(20, 5))

        subtitle = tk.Label(
            self.root,
            text="Explore the Knight's Tour Problem",
            font=("Arial", 10),
            bg="#F4F6F8",
            fg="#607D8B"
        )
        subtitle.pack(pady=(0, 15))

        # Configuration section
        config_frame = tk.Frame(
            self.root,
            bg="white",
            padx=15,
            pady=12
        )
        config_frame.pack(pady=5)

        tk.Label(
            config_frame,
            text="Tour Type:",
            font=("Arial", 10, "bold"),
            bg="white"
        ).grid(row=0, column=0, padx=10)

        ttk.Radiobutton(
            config_frame,
            text="Open Tour",
            variable=self.selected_tour,
            value="Open Tour"
        ).grid(row=0, column=1, padx=10)

        ttk.Radiobutton(
            config_frame,
            text="Closed Tour",
            variable=self.selected_tour,
            value="Closed Tour"
        ).grid(row=0, column=2, padx=10)

        self.generate_button = tk.Button(
            config_frame,
            text="Generate Tour",
            command=self.generate_tour,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=15,
            pady=7
        )
        self.generate_button.grid(row=0, column=3, padx=15)

        # Chessboard section
        board_frame = tk.Frame(
            self.root,
            bg="#F4F6F8"
        )
        board_frame.pack(pady=15)

        self.canvas = tk.Canvas(
            board_frame,
            width=self.CELL_SIZE * 8,
            height=self.CELL_SIZE * 8,
            highlightthickness=0
        )
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.select_square)

        # Playback controls
        control_frame = tk.Frame(
            self.root,
            bg="white",
            padx=15,
            pady=12
        )
        control_frame.pack(pady=5)

        tk.Button(
            control_frame,
            text="Previous",
            command=self.previous_move
        ).grid(row=0, column=0, padx=5)

        self.play_button = tk.Button(
            control_frame,
            text="Play",
            command=self.play
        )
        self.play_button.grid(row=0, column=1, padx=5)

        tk.Button(
            control_frame,
            text="Pause",
            command=self.pause
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            control_frame,
            text="Next",
            command=self.next_move
        ).grid(row=0, column=3, padx=5)

        tk.Button(
            control_frame,
            text="Reset",
            command=self.reset_playback
        ).grid(row=0, column=4, padx=5)

        # Status section
        self.status_label = tk.Label(
            self.root,
            text="Select a starting square and generate a tour.",
            font=("Arial", 10),
            bg="#F4F6F8",
            fg="#37474F"
        )
        self.status_label.pack(pady=10)

        self.progress_label = tk.Label(
            self.root,
            text="Move: 0 / 64",
            font=("Arial", 10, "bold"),
            bg="#F4F6F8",
            fg="#263238"
        )
        self.progress_label.pack(pady=3)

        self.note_label = tk.Label(
            self.root,
            text="Click any square to select the starting position.",
            font=("Arial", 9),
            bg="#F4F6F8",
            fg="#78909C"
        )
        self.note_label.pack(pady=3)

    # ---------------------------------------
    # Draw Chessboard
    # ---------------------------------------

    def draw_board(self):
        self.canvas.delete("all")

        for row in range(8):
            for col in range(8):

                x1 = col * self.CELL_SIZE
                y1 = row * self.CELL_SIZE

                x2 = x1 + self.CELL_SIZE
                y2 = y1 + self.CELL_SIZE

                color = (
                    self.LIGHT_COLOR
                    if (row + col) % 2 == 0
                    else self.DARK_COLOR
                )

                if (row, col) == self.start_position:
                    color = self.SELECTED_COLOR

                if self.route and self.current_move > 0:
                    visited = self.route[:self.current_move]

                    if (row, col) in visited:
                        color = self.CURRENT_COLOR

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=color,
                    outline="white",
                    width=1
                )

                # Display route numbers
                if self.route:
                    if (row, col) in self.route:
                        number = self.route.index((row, col)) + 1

                        self.canvas.create_text(
                            x1 + self.CELL_SIZE / 2,
                            y1 + self.CELL_SIZE / 2,
                            text=str(number),
                            font=("Arial", 12, "bold"),
                            fill="#263238"
                        )

        # Highlight current move
        if self.route and self.current_move > 0:
            row, col = self.route[self.current_move - 1]

            x = col * self.CELL_SIZE + self.CELL_SIZE / 2
            y = row * self.CELL_SIZE + self.CELL_SIZE / 2

            self.canvas.create_oval(
                x - 10, y - 10,
                x + 10, y + 10,
                fill="#1565C0",
                outline="white",
                width=2
            )

    # ---------------------------------------
    # Starting Square Selection
    # ---------------------------------------

    def select_square(self, event):
        if self.is_playing or self.search_running:
            return

        col = event.x // self.CELL_SIZE
        row = event.y // self.CELL_SIZE

        if 0 <= row < 8 and 0 <= col < 8:
            self.start_position = (row, col)

            self.route = []
            self.current_move = 0

            self.draw_board()

            square_name = (
                f"{chr(65 + col)}{8 - row}"
            )

            self.status_label.config(
                text=f"Starting square selected: {square_name}"
            )

            self.progress_label.config(
                text="Move: 0 / 64"
            )

    # ---------------------------------------
    # Generate Tour
    # ---------------------------------------

    def generate_tour(self):
        if self.search_running:
            return

        self.pause()
        self.route = []
        self.current_move = 0
        self.draw_board()
        self.status_label.config(text="Searching for a tour...")
        self.progress_label.config(text="Move: 0 / 64")
        self.note_label.config(
            text="The search is running in the background."
        )
        self.generate_button.config(state=tk.DISABLED)
        self.search_running = True

        start = self.start_position
        closed = self.selected_tour.get() == "Closed Tour"

        def run_solver():
            try:
                result = self.solver(start, closed=closed)
                self.result_queue.put(
                    (result, None, start, closed)
                )
            except Exception as error:
                self.result_queue.put(
                    (None, error, start, closed)
                )

        threading.Thread(
            target=run_solver,
            daemon=True
        ).start()

        self.poll_id = self.root.after(
            100,
            self._poll_solver_result
        )

    def _poll_solver_result(self):
        try:
            result, error, start, closed = (
                self.result_queue.get_nowait()
            )
        except queue.Empty:
            self.poll_id = self.root.after(
                100,
                self._poll_solver_result
            )
            return

        self.poll_id = None
        self.search_running = False
        self.generate_button.config(state=tk.NORMAL)

        # Handle solver exceptions
        if error is not None:
            self.status_label.config(
                text=f"Search failed: {error}"
            )
            self.note_label.config(
                text="Correct the problem and try again."
            )
            return

        # Handle unsuccessful search
        if not result.found:
            self.status_label.config(text=result.message)
            self.note_label.config(
                text=(
                    f"Search time: {result.execution_time_ms:.2f} ms; "
                    f"nodes: {result.nodes_visited}; "
                    f"backtracks: {result.backtracks}."
                )
            )
            return

        # Validate the route before displaying it
        if (
            not result.route
            or not is_valid_tour(result.route, closed=closed)
            or result.route[0] != start
        ):
            self.route = []
            self.current_move = 0
            self.draw_board()

            self.status_label.config(
                text=(
                    "Solver returned an invalid route; "
                    "it was rejected."
                )
            )
            self.note_label.config(
                text="No route was displayed as a successful tour."
            )
            return

        # Display valid route
        self.route = result.route.copy()
        self.current_move = 0

        self.draw_board()

        self.status_label.config(text=result.message)
        self.note_label.config(
            text=(
                f"Start: {chr(65 + start[1])}{8 - start[0]} | "
                f"Search: {result.execution_time_ms:.2f} ms | "
                f"Nodes: {result.nodes_visited} | "
                f"Backtracks: {result.backtracks}"
            )
        )

    # ---------------------------------------
    # Playback
    # ---------------------------------------

    def play(self):
        if self.search_running or not self.route or self.is_playing:
            return

        if self.current_move >= len(self.route):
            self.current_move = 0

        self.is_playing = True
        self.play_animation()

    def play_animation(self):
        if not self.is_playing:
            return

        if self.current_move < len(self.route):
            self.current_move += 1

            self.update_playback()

            self.after_id = self.root.after(
                500,
                self.play_animation
            )
        else:
            self.pause()

    def pause(self):
        self.is_playing = False

        # Cancel only the playback timer.
        # Do not cancel the solver-result polling timer.
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def next_move(self):
        if self.search_running:
            return

        self.pause()

        if self.route and self.current_move < len(self.route):
            self.current_move += 1
            self.update_playback()

    def previous_move(self):
        if self.search_running:
            return

        self.pause()

        if self.current_move > 0:
            self.current_move -= 1
            self.update_playback()

    def reset_playback(self):
        if self.search_running:
            return

        self.pause()

        self.current_move = 0
        self.draw_board()

        self.progress_label.config(
            text="Move: 0 / 64"
        )

    # ---------------------------------------
    # Update Playback Information
    # ---------------------------------------

    def update_playback(self):
        self.draw_board()

        self.progress_label.config(
            text=f"Move: {self.current_move} / 64"
        )

        if self.current_move == 64:
            self.status_label.config(
                text="Playback completed."
            )
        else:
            self.status_label.config(
                text=f"Playing move {self.current_move}..."
            )
