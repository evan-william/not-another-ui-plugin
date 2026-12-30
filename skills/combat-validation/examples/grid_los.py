"""Trace cell-center lines against the terrain of a fictional grid game."""

from dataclasses import dataclass
from typing import Iterable, Literal, Mapping


Cell = tuple[int, int]
Channel = Literal["sight", "projectile"]


@dataclass(frozen=True)
class Position:
    floor: str
    cell: Cell


@dataclass(frozen=True)
class Terrain:
    blocks_movement: bool
    blocks_sight: bool
    blocks_projectile: bool


@dataclass(frozen=True)
class Trace:
    result: Literal["clear", "blocked", "different-floor"]
    blockers: tuple[Cell, ...] = ()


def _contact_groups(start: Cell, end: Cell) -> Iterable[tuple[Cell, ...]]:
    """Yield cells grouped by the instant the line first touches them."""
    x, y = start
    end_x, end_y = end
    width, height = abs(end_x - x), abs(end_y - y)
    step_x = 1 if end_x > x else -1
    step_y = 1 if end_y > y else -1
    yield (start,)

    crossed_x = crossed_y = 0
    while x != end_x or y != end_y:
        # The first grid face is half a cell away. Compare the two next
        # crossing times by cross multiplication, including on pure axes.
        x_time = (2 * crossed_x + 1) * height
        y_time = (2 * crossed_y + 1) * width
        if x_time == y_time:
            side_x = (x + step_x, y)
            side_y = (x, y + step_y)
            x += step_x
            y += step_y
            crossed_x += 1
            crossed_y += 1
            yield (side_x, side_y, (x, y))
        elif x_time < y_time:
            x += step_x
            crossed_x += 1
            yield ((x, y),)
        else:
            y += step_y
            crossed_y += 1
            yield ((x, y),)


def trace_line(
    start: Position,
    end: Position,
    terrain: Mapping[Cell, Terrain],
    *,
    channel: Channel = "sight",
) -> Trace:
    """Return the first blocked contact in the supplied single-floor terrain."""
    if channel not in ("sight", "projectile"):
        raise ValueError(f"Unknown trace channel: {channel}")
    if start.floor != end.floor:
        return Trace("different-floor")

    blocker_flag = "blocks_sight" if channel == "sight" else "blocks_projectile"
    for contact in _contact_groups(start.cell, end.cell):
        blockers = tuple(sorted(
            cell for cell in contact if cell in terrain and getattr(terrain[cell], blocker_flag)
        ))
        if blockers:
            return Trace("blocked", blockers)
    return Trace("clear")


if __name__ == "__main__":
    grate = {(1, 0): Terrain(True, False, True)}
    origin = Position("B1", (0, 0))
    target = Position("B1", (2, 0))
    for channel in ("sight", "projectile"):
        print(f"{channel}: {trace_line(origin, target, grate, channel=channel)}")
