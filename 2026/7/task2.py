from math import gcd
from pathlib import Path

input_path = Path(__file__).resolve().parent / "input1.txt"


def collinear(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    return (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1) == 0


def line_key(p1, p2):
    (x1, y1), (x2, y2) = p1, p2
    A = y2 - y1
    B = x1 - x2
    C = x2 * y1 - x1 * y2
    g = gcd(gcd(A, B), C)  # A, B can't both be 0 if p1 != p2
    A, B, C = A // g, B // g, C // g
    # canonical sign: first non-zero of (A, B) is positive
    if A < 0 or (A == 0 and B < 0):
        A, B, C = -A, -B, -C
    return (A, B, C)


def get_mid(points):
    return sorted(list(points))[1]


def solve_str(cords, content, n):
    if content.startswith("is at "):
        if n not in cords:
            x, _, y = content.replace("is at ", "").partition(",")
            cords[n] = (int(x), int(y))
    elif "from" in content:
        content = content.replace("is ", "")
        d_cords, _, point = content.partition(" from ")
        if n not in cords:
            if point not in cords:
                return
            p_x, p_y = cords[point]
            dx_s, _, dy_s = d_cords.partition(",")
            cords[n] = (p_x + int(dx_s), p_y + int(dy_s))

        elif n in cords and point not in cords:
            n_x, n_y = cords[n]
            dx_s, _, dy_s = d_cords.partition(",")
            cords[point] = (n_x - int(dx_s), n_y - int(dy_s))

    elif "is between" in content:

        n1, _, n2 = content.replace("is between ", "").partition(" and ")

        if not n in cords and n1 in cords and n2 in cords:
            n1_x, n1_y = cords[n1]
            n2_x, n2_y = cords[n2]

            minx = min(n1_x, n2_x)
            maxx = max(n1_x, n2_x)
            miny = min(n1_y, n2_y)
            maxy = max(n1_y, n2_y)

            x = (maxx - minx) // 2 + minx
            y = (maxy - miny) // 2 + miny

            cords[n] = (x, y)

        resolved = [p for p in [n1, n2] if p in cords]
        if len(resolved) == 1 and n in cords:
            resolved_p = resolved[0]
            not_resolved_p = n2 if resolved_p == n1 else n1
            res_c = cords[resolved_p]
            r_x, r_y = cords[resolved_p]
            n_x, n_y = cords[n]
            d_x = r_x - n_x
            d_y = r_y - n_y
            cords[not_resolved_p] = (n_x - d_x, n_y - d_y)


def get_deps(content):
    if "from" in content:
        content = content.replace("is ", "")
        d_cords, _, point = content.partition(" from ")
        return set([point])
    else:
        n1, _, n2 = content.replace("is between ", "").partition(" and ")
        return set([n1, n2])


def main():
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    names1 = {}
    for l in lines:
        n, _, extraction = l.partition(" ")
        if n not in names1:
            names1[n] = []
        names1[n].append(extraction)

    print(len(names1))

    names = {l.partition(" ")[0]: l.partition(" ")[2] for l in lines}

    cords = {}

    for i in range(len(lines)):
        for n in names:
            contents = names1[n]
            for content in contents:
                solve_str(cords, content, n)

    names = list(cords.keys())

    print(len(cords))
    print(cords["X"])

    current = set(["X"])
    visited = set()
    for i in range(5):
        next_s = set()
        for item in current:
            for c in names1[item]:
                deps = get_deps(c)
                for d in deps:
                    if d not in visited:
                        visited.add(d)
                        next_s.add(d)
        print(next_s)
        current = next_s

    print(cords["X"])


main()
