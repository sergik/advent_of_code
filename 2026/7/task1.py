from pathlib import Path

input_path = Path(__file__).resolve().parent / "input1.txt"


def main():
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    names = {l.partition(" ")[0]: l.partition(" ")[2] for l in lines}

    cords = {}

    for i in range(len(names) * 6):
        for n in names:
            if n in cords:
                continue

            content = names[n]
            if content.startswith("is at "):
                x, _, y = content.replace("is at ", "").partition(",")
                cords[n] = (int(x), int(y))
            elif "from" in content:
                content = content.replace("is ", "")
                d_cords, _, point = content.partition(" from ")
                if point not in cords:
                    continue

                p_x, p_y = cords[point]
                dx_s, _, dy_s = d_cords.partition(",")
                cords[n] = (p_x + int(dx_s), p_y + int(dy_s))
            elif "is between" in content:
                n1, _, n2 = content.replace("is between ", "").partition(" and ")
                if n1 not in cords or n2 not in cords:
                    continue

                n1_x, n1_y = cords[n1]
                n2_x, n2_y = cords[n2]

                minx = min(n1_x, n2_x)
                maxx = max(n1_x, n2_x)
                miny = min(n1_y, n2_y)
                maxy = max(n1_y, n2_y)

                x = (maxx - minx) // 2 + minx
                y = (maxy - miny) // 2 + miny

                cords[n] = (x, y)

    print(len(names))
    print(len(cords))
    print(cords["SHOVEL"])
    print(cords["X"])


main()
