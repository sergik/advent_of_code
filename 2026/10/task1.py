import math
from collections import deque
from pathlib import Path

input_path = Path(__file__).resolve().parent / "input1.txt"


def get_fields() -> list[list[str]]:
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    fields = []

    current_field = []

    for l in lines:
        if l == "":
            fields.append(current_field)
            current_field = []
        else:
            current_field.append(l)

    fields.append(current_field)

    return fields


def main():

    fields = get_fields()

    distances = [get_robots_shelters(f) for f in fields]
    print(math.prod(distances))


def get_robots_shelters(field) -> int:
    robots = {}

    for r in range(len(field)):
        for c in range(len(field[0])):
            if field[r][c] == "@":
                robots[(r, c)] = []

    res = 0
    for r in robots:
        distances = get_dists_to_shetlers(field, r)
        if len(distances) > 1:
            raise ValueError("More than 1 shelter")
        _, _, d = distances[0]
        res += d

    return res


DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def get_dists_to_shetlers(field, start: tuple[int, int]) -> list[tuple[int, int]]:
    q = deque([(start[0], start[1], 0)])
    visited = set()

    result = []
    while q:
        n = q.popleft()
        cr, cc, cd = n
        if (cr, cc) in visited:
            continue

        if field[cr][cc] == "S":
            result.append(n)
        visited.add((cr, cc))
        for dr, dc in DIRECTIONS:
            nr = cr + dr
            nc = cc + dc

            if nc < 0 or nc >= len(field[0]) or nr < 0 or nr >= len(field):
                continue

            if field[nr][nc] == "#":
                continue
            q.append((nr, nc, cd + 1))

    return result


main()
