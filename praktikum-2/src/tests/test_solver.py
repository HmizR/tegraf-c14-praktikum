
"""Tests for board rules and the Knight's Tour solver."""

import unittest

from algorithms.solver import solve_knights_tour
from core.board import (
    get_legal_moves,
    is_inside_board,
    is_valid_tour
)


class BoardRuleTests(unittest.TestCase):

    def test_board_boundaries(self):
        self.assertTrue(is_inside_board(0, 0))
        self.assertTrue(is_inside_board(7, 7))

        self.assertFalse(is_inside_board(-1, 0))
        self.assertFalse(is_inside_board(8, 4))

    def test_corner_moves(self):
        self.assertEqual(
            set(get_legal_moves(0, 0)),
            {(1, 2), (2, 1)}
        )

    def test_edge_moves_are_inside_board(self):
        moves = get_legal_moves(0, 3)

        self.assertEqual(
            set(moves),
            {(1, 1), (1, 5), (2, 2), (2, 4)}
        )

        self.assertTrue(
            all(is_inside_board(*move) for move in moves)
        )

    def test_center_moves(self):
        self.assertEqual(
            len(get_legal_moves(3, 3)),
            8
        )

    def test_invalid_source_raises(self):
        with self.assertRaises(ValueError):
            get_legal_moves(8, 0)


class RouteValidationTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.open_route = solve_knights_tour((0, 0)).route
        cls.closed_route = solve_knights_tour(
            (0, 0),
            closed=True
        ).route

    def test_rejects_short_and_long_routes(self):
        self.assertFalse(
            is_valid_tour(self.open_route[:-1])
        )

        self.assertFalse(
            is_valid_tour(self.open_route + [(0, 0)])
        )

    def test_rejects_repeated_square(self):
        route = self.open_route.copy()
        route[-1] = route[0]

        self.assertFalse(
            is_valid_tour(route)
        )

    def test_rejects_illegal_consecutive_move(self):
        route = self.open_route.copy()
        route[1] = route[0]

        self.assertFalse(
            is_valid_tour(route)
        )

    def test_accepts_open_tour(self):
        self.assertTrue(
            is_valid_tour(self.open_route)
        )

    def test_accepts_closed_tour(self):
        self.assertTrue(
            is_valid_tour(
                self.closed_route,
                closed=True
            )
        )

    def test_open_route_is_not_assumed_closed(self):
        self.assertFalse(
            is_valid_tour(
                self.open_route,
                closed=True
            )
        )


class SolverTests(unittest.TestCase):

    def test_finds_open_tour_from_selected_start(self):
        start = (2, 3)
        result = solve_knights_tour(start)

        self.assertTrue(result.found, result.message)
        self.assertEqual(len(result.route), 64)
        self.assertEqual(result.route[0], start)
        self.assertTrue(is_valid_tour(result.route))
        self.assertGreater(result.nodes_visited, 0)
        self.assertGreaterEqual(result.backtracks, 0)
        self.assertGreaterEqual(result.execution_time_ms, 0)

    def test_finds_closed_tour(self):
        result = solve_knights_tour(
            (0, 0),
            closed=True
        )

        self.assertTrue(result.found, result.message)
        self.assertTrue(
            is_valid_tour(result.route, closed=True)
        )

    def test_open_tour_from_multiple_starting_squares(self):
        starts = [
            (0, 0),
            (0, 7),
            (3, 3),
            (4, 4),
            (7, 0),
            (7, 7),
            (2, 5),
            (5, 2),
        ]

        for start in starts:
            with self.subTest(start=start):
                result = solve_knights_tour(start)

                self.assertTrue(result.found, result.message)
                self.assertEqual(result.route[0], start)
                self.assertTrue(is_valid_tour(result.route))

    def test_closed_tour_from_multiple_starting_squares(self):
        starts = [
            (0, 0),
            (0, 3),
            (3, 3),
            (7, 7),
        ]

        for start in starts:
            with self.subTest(start=start):
                result = solve_knights_tour(
                    start,
                    closed=True
                )

                self.assertTrue(result.found, result.message)
                self.assertEqual(result.route[0], start)
                self.assertTrue(
                    is_valid_tour(result.route, closed=True)
                )

    def test_rejects_invalid_start(self):
        invalid_starts = [
            (-1, 0),
            (8, 4),
            (0, 8),
            (1.5, 2),
            (True, 2),
        ]

        for start in invalid_starts:
            with self.subTest(start=start):
                with self.assertRaises(ValueError):
                    solve_knights_tour(start)


if __name__ == "__main__":
    unittest.main()
