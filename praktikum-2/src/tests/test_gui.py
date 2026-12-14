
"""Headless tests for KnightTourApp playback behavior.

These tests do not create a real Tk window, so they can run in CI or
environments without a graphical display.
"""

import unittest
from types import SimpleNamespace

from visualization.gui import KnightTourApp


class FakeRoot:
    def __init__(self):
        self.cancelled = []
        self.scheduled = []

    def after(self, delay, callback):
        timer_id = f"timer-{len(self.scheduled) + 1}"
        self.scheduled.append((timer_id, delay, callback))
        return timer_id

    def after_cancel(self, timer_id):
        self.cancelled.append(timer_id)


class FakeLabel:
    def __init__(self):
        self.values = []

    def config(self, **kwargs):
        self.values.append(kwargs)


class FakeButton(FakeLabel):
    pass


class KnightTourPlaybackTests(unittest.TestCase):

    def make_app(self):
        # Create the application without calling Tkinter __init__.
        app = KnightTourApp.__new__(KnightTourApp)

        app.root = FakeRoot()
        app.route = [
            (row, col)
            for row in range(8)
            for col in range(8)
        ]

        app.current_move = 0
        app.is_playing = False

        app.after_id = None
        app.poll_id = "solver-poll"
        app.search_running = False

        app.progress_label = FakeLabel()
        app.status_label = FakeLabel()
        app.note_label = FakeLabel()

        app.generate_button = FakeButton()

        app.result_queue = __import__("queue").Queue()

        # Replace actual drawing with a harmless function.
        app.draw_board = lambda: None

        return app

    def test_next_and_previous_at_first_move(self):
        app = self.make_app()

        app.previous_move()
        self.assertEqual(app.current_move, 0)

        app.next_move()
        self.assertEqual(app.current_move, 1)

        app.previous_move()
        self.assertEqual(app.current_move, 0)

    def test_next_at_last_move_does_not_exceed_route(self):
        app = self.make_app()
        app.current_move = 64

        app.next_move()

        self.assertEqual(app.current_move, 64)

    def test_play_from_last_move_restarts_at_first_step(self):
        app = self.make_app()
        app.current_move = 64

        app.play()

        # play() restarts playback and immediately advances to move 1.
        self.assertEqual(app.current_move, 1)
        self.assertTrue(app.is_playing)
        self.assertIsNotNone(app.after_id)

    def test_reset_returns_to_beginning(self):
        app = self.make_app()
        app.current_move = 37
        app.is_playing = True
        app.after_id = "playback-timer"

        app.reset_playback()

        self.assertEqual(app.current_move, 0)
        self.assertFalse(app.is_playing)
        self.assertIn("playback-timer", app.root.cancelled)

    def test_pause_does_not_cancel_solver_polling(self):
        app = self.make_app()
        app.is_playing = True
        app.after_id = "playback-timer"

        app.pause()

        self.assertFalse(app.is_playing)
        self.assertIn("playback-timer", app.root.cancelled)
        self.assertEqual(app.poll_id, "solver-poll")

    def test_playback_is_blocked_while_searching(self):
        app = self.make_app()
        app.search_running = True

        app.play()
        app.next_move()
        app.previous_move()
        app.reset_playback()

        self.assertEqual(app.current_move, 0)
        self.assertFalse(app.is_playing)

    def test_solver_exception_is_reported_and_search_unlocks(self):
        app = self.make_app()
        app.search_running = True

        app.result_queue.put(
            (
                None,
                RuntimeError("solver crashed"),
                (0, 0),
                False
            )
        )

        app._poll_solver_result()

        self.assertFalse(app.search_running)

        self.assertEqual(
            app.status_label.values[-1]["text"],
            "Search failed: solver crashed"
        )

        self.assertEqual(
            app.generate_button.values[-1]["state"],
            "normal"
        )

    def test_unsuccessful_search_is_reported(self):
        app = self.make_app()
        app.search_running = True
        app.route = []

        result = SimpleNamespace(
            found=False,
            message="No tour found.",
            execution_time_ms=12.5,
            nodes_visited=100,
            backtracks=20,
            route=[]
        )

        app.result_queue.put(
            (
                result,
                None,
                (0, 0),
                False
            )
        )

        app._poll_solver_result()

        self.assertFalse(app.search_running)

        self.assertEqual(
            app.status_label.values[-1]["text"],
            "No tour found."
        )

        self.assertEqual(app.route, [])


if __name__ == "__main__":
    unittest.main()
