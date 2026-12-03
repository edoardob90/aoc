#!/usr/bin/env python3
"""AoC day 1, 2026: Dusty Shed"""

import pathlib
import sys
from collections import Counter
from math import prod
from operator import itemgetter


def parse_data(puzzle_input: str):
    """Parse input"""
    return Counter(int(n) for n in puzzle_input.splitlines())


def part1(data: Counter[int]):
    """Solve part 1"""
    return prod(c[0] for c in data.most_common(3))


def part2(data: Counter[int]):
    """Solve part 2"""
    return prod(map(itemgetter(0), sorted(data.items(), key=itemgetter(1))[:3]))


def solve(puzzle_input: str):
    """Solve the puzzle for the given input"""
    data = parse_data(puzzle_input)
    return part1(data), part2(data)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"\n{path}:")
        solutions = solve(pathlib.Path(path).read_text().strip())
        print("\n".join(str(s) for s in solutions))
