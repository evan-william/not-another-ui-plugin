"""Run with python -B -m unittest discover -s . in this directory."""

from collections import Counter
import json
from math import inf
from pathlib import Path
from random import Random
import subprocess
import sys
import unittest

import routes as nav


def forward_cost(graph, source, destination):
    """Independent forward relaxation, no heap or reversed graph."""
    distance = {source: 0}
    for _ in range(len(graph) - 1):
        previous = distance.copy()
        for u in previous:
            for v, cost in graph[u].items():
                distance[v] = min(distance.get(v, inf), previous[u] + cost)
    return distance.get(destination, inf)


class Fields(unittest.TestCase):
    def test_directed_entry_prices(self):
        a, b, c = (0, 0), (1, 0), (2, 0)
        graph = {a: {b: 1, c: 13}, b: {a: 9, c: 3}, c: {}}
        field = nav.reverse_field(graph, c)
        self.assertEqual(field, {a: 4, b: 3, c: 0})
        self.assertEqual(nav.follow(graph, a, field), [a, b, c])
        self.assertEqual(nav.follow(graph, c, nav.reverse_field(graph, a)), [])
        self.assertEqual(nav.reverse_field(graph, (10, 0)), {})

    def test_reject_invalid_costs_and_missing_nodes(self):
        a, b = (0, 0), (1, 0)
        for price in (0, -1, 1.5, True, inf):
            with self.assertRaises(ValueError):
                nav.reverse_field({a: {b: price}, b: {}}, b)
        with self.assertRaises(ValueError):
            nav.reverse_field({a: {b: 2}}, a)

    def test_random_directed_graphs_against_forward_oracle(self):
        rng = Random(11)
        nodes = [(x, 0) for x in range(7)]
        for trial in range(30):
            graph = {u: {v: rng.randint(1, 9) for v in nodes
                         if u != v and rng.random() < .25} for u in nodes}
            for goal in nodes:
                field = nav.reverse_field(graph, goal)
                for start in nodes:
                    with self.subTest(trial=trial, start=start, goal=goal):
                        expected = forward_cost(graph, start, goal)
                        self.assertEqual(field.get(start, inf), expected)
                        path = nav.follow(graph, start, field)
                        if expected == inf:
                            self.assertEqual(path, [])
                            continue
                        self.assertEqual((path[0], path[-1]), (start, goal))
                        self.assertEqual(len(path), len(set(path)))
                        self.assertEqual(sum(graph[a][b] for a, b in zip(path, path[1:])),
                                         expected)


class Routes(unittest.TestCase):
    def test_seeded_assignment_balances_whole_routes(self):
        base = nav.scenario("tower-defense", 17)
        self.assertEqual(nav.scenario("tower-defense", 17), base)
        self.assertEqual(base["field"][5][1], 20)
        first_choices = set()
        for seed in range(30):
            agents = nav.scenario("tower-defense", seed)["agents"]
            first_choices.add(agents[0]["via"])
            self.assertEqual(Counter(a["via"] for a in agents),
                             {(8, 2): 2, (8, 5): 2, (8, 8): 2})
            self.assertEqual({a["cost"] for a in agents}, {20})
        self.assertEqual(len(first_choices), 3)

    def test_distinct_staging_reservations(self):
        agents = nav.scenario("squad-flank", 17)["agents"]
        self.assertEqual({a["path"][-1] for a in agents}, {(13, 2), (13, 5), (13, 8)})
        self.assertEqual(sorted(a["cost"] for a in agents), [12, 15, 15])

    def test_capacity_and_policy_limits(self):
        a, b, c, wall = (0, 0), (1, 0), (2, 0), (8, 1)
        graph = {a: {b: 2, c: 6}, b: {}, c: {}}
        routes = nav.options(graph, a, [wall, b, b, c], None)
        self.assertEqual([r.via for r in routes], [b, c])
        self.assertEqual(nav.allocate(routes, 2, 17, capacity=1, detour=3),
                         [routes[0], None])
        self.assertEqual(nav.allocate([], 2, 17, capacity=1), [None, None])
        self.assertEqual(nav.options(graph, a, [c], b), [])
        self.assertEqual(nav.allocate(routes, 2, 17, capacity=1, detour=4),
                         nav.allocate(routes[::-1], 2, 17, capacity=1, detour=4))

    def test_closure_and_reopening(self):
        case = nav.scenario("closure", 17)
        change = case["change"]
        path = case["agents"][0]["path"]
        original = change["originalPath"]
        tick = change["tick"]
        self.assertIn((9, 5), original)
        self.assertNotIn((9, 5), path)
        self.assertEqual(path[:tick + 1], original[:tick + 1])
        self.assertEqual(len(path) - 1, 26)
        self.assertEqual(change["field"][5][6], 21)
        self.assertIsNone(change["field"][5][9])
        a, b, c = (0, 0), (1, 0), (2, 0)
        stopped, field = nav.replan({a: {}, b: {}, c: {}}, c, [a, b, c], 1)
        self.assertEqual(stopped, [a, b])
        self.assertNotIn(b, field)
        resumed, _ = nav.replan({a: {}, b: {c: 1}, c: {}}, c, stopped, 1)
        self.assertEqual(resumed, [a, b, c])
        with self.assertRaises(ValueError):
            nav.replan({a: {}, c: {}}, c, stopped, 1)

    def test_exported_paths_have_legal_steps_and_correct_costs(self):
        command = [sys.executable, "-B", str(Path(nav.__file__)), "--seed", "17"]
        data = json.loads(subprocess.check_output(command))
        self.assertEqual(len(data["scenarios"]), 3)
        for case in data["scenarios"]:
            weights = {(x, y): price for x, y, price in case["weights"]}
            for actor in case["agents"]:
                path = actor["path"]
                self.assertEqual(path[0], case["start"])
                self.assertIn(actor["via"], path)
                total = 0
                for tick, ((x, y), (u, v)) in enumerate(zip(path, path[1:]), 1):
                    self.assertEqual(abs(x - u) + abs(y - v), 1)
                    self.assertTrue(0 <= u < case["width"] and 0 <= v < case["height"])
                    self.assertNotIn([u, v], case["walls"])
                    if case["change"] and tick >= case["change"]["tick"]:
                        self.assertNotIn([u, v], case["change"]["blocked"])
                    total += weights.get((u, v), 1)
                self.assertEqual(total, actor["cost"])


if __name__ == "__main__":
    unittest.main()
