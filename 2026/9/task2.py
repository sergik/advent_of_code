from pathlib import Path

input_path = Path(__file__).resolve().parent / "input1.txt"


def has_left_connector(r, c, field):
    return c > 0 and field[r][c - 1] in ["F", "-", "L"]


def has_top_connector(r, c, field):
    return r > 0 and field[r - 1][c] in ["|", "F", "7"]


def has_right_connector(r, c, field):
    return c < len(field[0]) - 1 and field[r][c + 1] in ["7", "-", "J"]


def has_bottom_connector(r, c, field):
    return r < len(field) - 1 and field[r + 1][c] in ["L", "|", "J"]


DIRECTIONS = {"r": (0, 1), "b": (1, 0), "t": (-1, 0), "l": (0, -1)}
DIR_PREDICATES = {
    "r": has_right_connector,
    "l": has_left_connector,
    "b": has_bottom_connector,
    "t": has_top_connector,
}
MAPPING = {
    "L": set([(-1, 0), (0, 1)]),
    "F": set([(1, 0), (0, 1)]),
    "7": set([(0, -1), (1, 0)]),
    "J": set([(0, -1), (-1, 0)]),
    "-": set([(0, -1), (0, 1)]),
    "|": set([(1, 0), (-1, 0)]),
}

POINTS_MAPPING = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def get_empty_spots(r, c, field) -> list[tuple[int, int]]:
    result = set()
    for k, d in DIRECTIONS.items():
        dr, dc = d
        nr = dr + r
        nc = dc + c
        pred = DIR_PREDICATES[k]

        if (
            nr < len(field)
            and nr >= 0
            and nc >= 0
            and nc < len(field[0])
            and field[nr][nc] != "#"
            and (field[nr][nc] == "." or pred(r, c, field))
        ):
            result.add((dr, dc))

    return result


def main():
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    field = [list(l) for l in lines]

    was_improve = True

    while was_improve:
        was_improve = False

        for r in range(len(field)):
            for c in range(len(field[0])):
                if field[r][c] == ".":
                    spots = get_empty_spots(r, c, field)
                    for k, v in MAPPING.items():
                        if spots == v:
                            field[r][c] = k
                            was_improve = True
                if field[r][c] == ".":
                    if has_left_connector(r, c, field) and has_right_connector(
                        r, c, field
                    ):
                        field[r][c] = "-"
                        was_improve = True

                    if has_top_connector(r, c, field) and has_bottom_connector(
                        r, c, field
                    ):
                        field[r][c] = "|"
                        was_improve = True

                    if has_left_connector(r, c, field) and has_top_connector(
                        r, c, field
                    ):
                        field[r][c] = "J"
                        was_improve = True

                    if has_right_connector(r, c, field) and has_top_connector(
                        r, c, field
                    ):
                        field[r][c] = "L"
                        was_improve = True

                    if has_right_connector(r, c, field) and has_bottom_connector(
                        r, c, field
                    ):
                        field[r][c] = "F"
                        was_improve = True

                    if has_left_connector(r, c, field) and has_bottom_connector(
                        r, c, field
                    ):
                        field[r][c] = "7"
                        was_improve = True

    row_cnt = len(field)
    col_cnt = len(field[0])
    scores = [[1] * col_cnt for _ in range(row_cnt)]

    for r in range(len(field)):
        sc = 0
        for c in range(len(field[0])):
            scores[r][c] += sc
            sc += 1000

    for c in range(len(field[0])):
        sc = 0
        for r in range(len(field)):
            scores[r][c] += sc
            sc += 1

    res = 0
    for r in range(len(field)):
        for c in range(len(field[0])):
            if field[r][c] in ["-", "|", "F", "J", "L", "7"]:
                res += scores[r][c] * POINTS_MAPPING[field[r][c]]

    print(res)


main()
