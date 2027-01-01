"""Reverse distance fields, route commitments and replanning. Python 3.10+."""

import argparse
from collections import Counter
from dataclasses import dataclass
from heapq import heappop, heappush
import json
from math import inf
from pathlib import Path
from random import Random

Tile = tuple[int, int]
Graph = dict[Tile, dict[Tile, int]]  # outgoing edges with positive integer costs


def reverse_field(graph: Graph, goal: Tile) -> dict[Tile, int]:
    """Dijkstra from goal over reversed edges, retaining each forward price."""
    incoming = {v: [] for v in graph}
    for u, neighbors in graph.items():
        for v, cost in neighbors.items():
            if v not in graph or type(cost) is not int or cost <= 0:
                raise ValueError(f"Invalid edge {u} -> {v} at cost {cost}")
            incoming[v].append((u, cost))
    if goal not in graph:
        return {}
    distance = {goal: 0}
    queue = [(0, goal)]
    while queue:
        value, v = heappop(queue)
        if distance[v] != value:
            continue
        for u, cost in incoming[v]:
            candidate = value + cost
            if candidate < distance.get(u, inf):
                distance[u] = candidate
                heappush(queue, (candidate, u))
    return distance


def follow(graph: Graph, start: Tile, field: dict[Tile, int]) -> list[Tile]:
    """Use only the field built for this exact graph snapshot."""
    if start not in field:
        return []
    path = [start]
    u = start
    while field[u]:
        # A low remaining cost alone can hide an expensive first step.
        u = min(v for v, cost in graph[u].items()
                if cost + field.get(v, inf) == field[u])
        path.append(u)
    return path


def replan(graph: Graph, goal: Tile, path: list[Tile], tick: int):
    """Replace the untraveled suffix after a topology or price change."""
    current = path[tick]
    if current not in graph:
        raise ValueError("Resolve a blocked occupied tile before replanning")
    fresh = reverse_field(graph, goal)
    suffix = follow(graph, current, fresh)
    if not suffix:
        return path[:tick + 1], fresh
    return path[:tick] + suffix, fresh


@dataclass(frozen=True)
class Route:
    via: Tile
    path: tuple[Tile, ...]
    cost: int


def options(graph: Graph, start: Tile, gates: list[Tile], goal: Tile | None):
    """A shared destination uses route gates. A squad stops at its assigned gate."""
    tail = reverse_field(graph, goal) if goal is not None else None
    routes = []
    for gate in sorted(set(gates)):
        head = reverse_field(graph, gate)
        if start not in head or (tail is not None and gate not in tail):
            continue
        path = follow(graph, start, head)
        cost = head[start]
        if tail is not None:
            path.extend(follow(graph, gate, tail)[1:])
            cost += tail[gate]
        if len(set(path)) == len(path):
            routes.append(Route(gate, tuple(path), cost))
    return routes


def allocate(routes: list[Route], count: int, seed: int, *,
             capacity: int, detour: int = 0) -> list[Route | None]:
    """One wave, stable actor order. Unassigned actors wait for the next batch."""
    if capacity < 1 or count < 0 or detour < 0:
        raise ValueError("Expected positive capacity and nonnegative count and detour")
    cutoff = min((r.cost for r in routes), default=inf) + detour
    candidates = sorted((r for r in routes if r.cost <= cutoff), key=lambda r: r.via)
    reserved = Counter()
    rng = Random(seed)
    assignments = []
    for _ in range(count):
        free = [r for r in candidates if reserved[r.via] < capacity]
        if not free:
            assignments.append(None)
            continue
        load = min(reserved[r.via] for r in free)
        chosen = rng.choice([r for r in free if reserved[r.via] == load])
        reserved[chosen.via] += 1
        assignments.append(chosen)
    return assignments


WIDTH, HEIGHT = 17, 11
START, GOAL = (1, 5), (15, 5)
LANES = (2, 5, 8)


def grid(tiles, weights):
    graph = {}
    for x, y in tiles:
        neighbors = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]
        graph[x, y] = {v: weights.get(v, 1) for v in neighbors if v in tiles}
    return graph


def matrix(field):
    return [[field.get((x, y)) for x in range(WIDTH)] for y in range(HEIGHT)]


def scenario(name, seed):
    board = {(x, y) for x in range(WIDTH) for y in range(HEIGHT)}
    tiles = {(x, y) for x in range(3, 14) for y in LANES}
    tiles.update((x, y) for x in (3, 13) for y in range(2, 9))
    tiles.update((x, 5) for x in (1, 2, 14, 15))
    weights = {}
    if name == "tower-defense":
        weights = {(x, 5): 2 for x in range(5, 11)}
    graph = grid(tiles, weights)
    field = reverse_field(graph, GOAL)
    change = None
    agents = []
    if name == "closure":
        original = follow(graph, START, field)
        tick = 5
        blocked = {(9, 5)}
        updated = grid(tiles - blocked, weights)
        path, fresh = replan(updated, GOAL, original, tick)
        current = original[tick]
        if current not in fresh:
            raise RuntimeError("The closure example requires a reachable detour")
        cost = field[START] - field[current] + fresh[current]
        change = dict(tick=tick, blocked=sorted(blocked), field=matrix(fresh),
                      originalPath=original)
        agents.append(dict(id=0, path=path, cost=cost, via=current, delay=0))
    else:
        if name == "tower-defense":
            candidates = options(graph, START, [(8, y) for y in LANES], GOAL)
            assigned = allocate(candidates, 6, seed, capacity=2)
            spacing = 4
        elif name == "squad-flank":
            candidates = options(graph, START, [(13, y) for y in LANES], None)
            assigned = allocate(candidates, 3, seed, capacity=1, detour=3)
            spacing = 1
        else:
            raise ValueError(name)
        for i, route in enumerate(assigned):
            if route is None:
                raise RuntimeError("Insufficient reachable gates for this wave")
            agents.append(dict(id=i, path=route.path, cost=route.cost,
                               via=route.via, delay=i * spacing))
    return dict(id=name, width=WIDTH, height=HEIGHT, start=START, goal=GOAL,
                walls=sorted(board - tiles), field=matrix(field),
                weights=[(*v, c) for v, c in sorted(weights.items())],
                agents=agents, change=change)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    names = ("tower-defense", "squad-flank", "closure")
    data = dict(seed=args.seed, scenarios=[scenario(name, args.seed) for name in names])
    text = json.dumps(data)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8", newline="\n")
    else:
        print(text)


if __name__ == "__main__":
    main()
