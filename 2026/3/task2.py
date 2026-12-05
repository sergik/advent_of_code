from pathlib import Path
input_path = Path(__file__).resolve().parent / "input1.txt"


DIRECTIONS = [(0, 1), (1, 0), (1, 1)]

def get_other_points(left_top: tuple[int, int], side_len: int) -> list[tuple[int, int]]:
    r, l = left_top
    return [(x * side_len + r, y * side_len + l) for x, y in DIRECTIONS]

def valid_corner(corner, forest):
    x, y = corner
    forest_len = len(forest)



    if x < forest_len and y < forest_len and forest[x][y] == '#':
        return True

def main():
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    rows_count = len(lines)
    cols_count = len(lines[0])

    cnt = 0
    for i in range(rows_count):
        for j in range(cols_count):
            if lines[i][j] == '#':
                for k in range(1, rows_count):
                    other = get_other_points((i, j), k)
                    if all(valid_corner((x, y), lines) for x, y in other ):
                        cnt += 1


    print(cnt)

main()
