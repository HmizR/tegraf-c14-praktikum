
import tkinter as tk
from tkinter import ttk


class KnightTourApp:
    BOARD_SIZE = 8
    CELL_SIZE = 65

    LIGHT_COLOR = "#F0D9B5"
    DARK_COLOR = "#B58863"
    SELECTED_COLOR = "#90CAF9"
    CURRENT_COLOR = "#81C784"

    # Temporary route for GUI development.
    # This is not the actual solver implementation.
    MOCK_ROUTE = [
        (0, 0), (1, 2), (0, 4), (1, 6),
        (3, 7), (5, 6), (7, 7), (6, 5),
        (5, 7), (7, 6), (6, 4), (7, 2),
        (6, 0), (4, 1), (2, 0), (0, 1),
        (1, 3), (0, 5), (1, 7), (2, 5),
        (0, 6), (2, 7), (4, 6), (6, 7),
        (7, 5), (6, 3), (7, 1), (5, 0),
        (3, 1), (1, 0), (0, 2), (2, 1),
        (4, 0), (5, 2), (7, 3), (6, 1),
        (4, 2), (3, 0), (1, 1), (0, 3),
        (2, 2), (1, 4), (3, 3), (5, 4),
        (3, 5), (2, 3), (4, 4), (3, 2),
        (5, 1), (7, 0), (6, 2), (4, 3),
        (2, 4), (3, 6), (1, 5), (0, 7),
        (2, 6), (3, 4), (5, 3), (4, 5),
        (6, 6), (4, 7), (5, 5), (7, 4)
    ]

    def __init__(self, root, solver=None):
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
        self.after_id = None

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
        if self.is_playing:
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
        self.pause()

        # Temporary route for GUI testing.
        # The real solver will replace this in Phase 3.
        route = self.MOCK_ROUTE.copy()

        # Rotate route so that the selected square is first.
        start_index = route.index(self.start_position)
        route = route[start_index:] + route[:start_index]

        self.route = route
        self.current_move = 0

        self.draw_board()

        self.status_label.config(
            text=(
                f"Mock {self.selected_tour.get()} generated. "
                "Not connected to the solver yet."
            )
        )

        self.progress_label.config(
            text="Move: 0 / 64"
        )

        self.note_label.config(
            text="Temporary route for GUI prototype only."
        )

    # ---------------------------------------
    # Playback
    # ---------------------------------------

    def play(self):
        if not self.route or self.is_playing:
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

        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def next_move(self):
        self.pause()

        if self.route and self.current_move < len(self.route):
            self.current_move += 1
            self.update_playback()

    def previous_move(self):
        self.pause()

        if self.current_move > 0:
            self.current_move -= 1
            self.update_playback()

    def reset_playback(self):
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
