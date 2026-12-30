from fractions import Fraction
from itertools import product
import random
import unittest

from grid_los import Position, Terrain, Trace, trace_line


WALL = Terrain(True, True, True)
GRATE = Terrain(True, False, True)
FOG = Terrain(False, True, False)


def exact_contact_time(start, end, cell):
    """Intersect the segment with a closed tile rectangle using rational slabs."""
    enter, leave = Fraction(0), Fraction(1)
    for origin, target, center in zip(start, end, cell):
        low = Fraction(center) - Fraction(1, 2)
        high = Fraction(center) + Fraction(1, 2)
        delta = target - origin
        if delta == 0:
            if not low <= origin <= high:
                return None
            continue

        crossings = sorted(((low - origin) / delta, (high - origin) / delta))
        enter = max(enter, crossings[0])
        leave = min(leave, crossings[1])
        if enter > leave:
            return None
    return enter


def position(cell, floor="B1"):
    return Position(floor, cell)


class GridLineTests(unittest.TestCase):
    def test_orthogonal_wall_and_clear_path(self):
        start, end = position((0, 1)), position((0, 4))
        self.assertEqual(trace_line(start, end, {}), Trace("clear"))
        self.assertEqual(trace_line(start, end, {(0, 2): WALL}), Trace("blocked", ((0, 2),)))

    def test_either_side_of_an_exact_corner_blocks_in_both_directions(self):
        start, end = position((0, 0)), position((1, 1))
        for side in ((1, 0), (0, 1)):
            with self.subTest(side=side):
                expected = Trace("blocked", (side,))
                self.assertEqual(trace_line(start, end, {side: WALL}), expected)
                self.assertEqual(trace_line(end, start, {side: WALL}), expected)
        self.assertEqual(trace_line(start, end, {}), Trace("clear"))

    def test_reports_all_blockers_touched_at_the_same_instant(self):
        terrain = {(1, 0): WALL, (0, 1): WALL, (1, 1): WALL}
        actual = trace_line(position((0, 0)), position((2, 2)), terrain)
        self.assertEqual(actual, Trace("blocked", ((0, 1), (1, 0), (1, 1))))

    def test_same_tile_and_both_endpoints_are_checked(self):
        start, end = position((0, 0)), position((3, 1))
        self.assertEqual(trace_line(start, start, {}), Trace("clear"))
        self.assertEqual(trace_line(start, start, {start.cell: WALL}), Trace("blocked", (start.cell,)))
        self.assertEqual(trace_line(start, end, {end.cell: WALL}), Trace("blocked", (end.cell,)))
        self.assertEqual(trace_line(end, start, {end.cell: WALL}), Trace("blocked", (end.cell,)))

    def test_floor_check_precedes_cell_geometry(self):
        origin = position((4, 3))
        other_floor = position((4, 3), "B2")
        self.assertEqual(trace_line(origin, other_floor, {origin.cell: WALL}), Trace("different-floor"))

    def test_sight_and_projectile_block_independently(self):
        start, end = position((0, 0)), position((2, 0))
        middle = (1, 0)
        self.assertEqual(trace_line(start, end, {middle: GRATE}), Trace("clear"))
        self.assertEqual(
            trace_line(start, end, {middle: GRATE}, channel="projectile"), Trace("blocked", (middle,))
        )
        self.assertEqual(trace_line(start, end, {middle: FOG}), Trace("blocked", (middle,)))
        self.assertEqual(trace_line(start, end, {middle: FOG}, channel="projectile"), Trace("clear"))

    def test_matches_rational_oracle_for_shallow_rays_in_all_octants(self):
        start = (0, 0)
        for direction in product((-1, 1), repeat=2):
            for run, rise in ((5, 2), (2, 5), (3, 1), (1, 3)):
                end = (run * direction[0], rise * direction[1])
                xs = range(min(start[0], end[0]) - 1, max(start[0], end[0]) + 2)
                ys = range(min(start[1], end[1]) - 1, max(start[1], end[1]) + 2)
                for cell in product(xs, ys):
                    with self.subTest(end=end, cell=cell):
                        touches = exact_contact_time(start, end, cell) is not None
                        expected = Trace("blocked", (cell,)) if touches else Trace("clear")
                        self.assertEqual(trace_line(position(start), position(end), {cell: WALL}), expected)

    def test_fixed_seed_maps_match_oracle_and_reverse_symmetry(self):
        randomizer = random.Random(28173)
        cells = list(product(range(-4, 5), repeat=2))
        for trial in range(180):
            start, end = randomizer.sample(cells, 2)
            walls = set(randomizer.sample(cells, randomizer.randrange(18)))
            terrain = {cell: WALL for cell in walls}
            for origin, target in ((start, end), (end, start)):
                with self.subTest(trial=trial, origin=origin, target=target, walls=sorted(walls)):
                    contacts = [
                        (time, wall)
                        for wall in walls
                        if (time := exact_contact_time(origin, target, wall)) is not None
                    ]
                    if contacts:
                        earliest = min(time for time, _ in contacts)
                        first_blockers = tuple(sorted(wall for time, wall in contacts if time == earliest))
                        expected = Trace("blocked", first_blockers)
                    else:
                        expected = Trace("clear")
                    self.assertEqual(trace_line(position(origin), position(target), terrain), expected)
            forward = trace_line(position(start), position(end), terrain)
            reverse = trace_line(position(end), position(start), terrain)
            self.assertEqual(forward.result, reverse.result)


if __name__ == "__main__":
    unittest.main()
