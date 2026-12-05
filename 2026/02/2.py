#!/usr/bin/env python3
"""AoC day 2, 2026: Fulminating Farmland"""

import pathlib
import sys
from itertools import cycle

PATTERN = "roygbv"
LEN_PATTERN = len(PATTERN)


def parse_data(puzzle_input: str):
    """Parse input"""
    return puzzle_input.strip()


def _part1(data: str) -> int:
    """Solve part 1 (brute force)"""

    loop = cycle(PATTERN)
    next(loop)

    distance = 0
    n = None

    for p in data:
        while True:
            n = next(loop)
            distance += 1
            if n == p:
                break

    return distance


def part1(data: str) -> int:
    """Solve part 1"""
    distance = pos = 0

    for char in data:
        new_pos = PATTERN.find(char)
        distance += (new_pos - pos) % LEN_PATTERN or LEN_PATTERN
        pos = new_pos

    return distance


def part2(data: str) -> int:
    """Solve part 2"""
    others = set(data) - {PATTERN[0]}
    allowed_jumps = LEN_PATTERN * len(data)

    if not others:
        return allowed_jumps

    last_index = min(PATTERN.index(c) for c in others)

    return allowed_jumps - LEN_PATTERN + last_index


def solve(puzzle_input: str):
    """Solve the puzzle for the given input"""
    data = parse_data(puzzle_input)
    return part1(data), part2(data)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"\n{path}:")
        solutions = solve(pathlib.Path(path).read_text().strip())
        print("\n".join(str(s) for s in solutions))
