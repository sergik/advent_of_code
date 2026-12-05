from pathlib import Path

input_path = Path(__file__).resolve().parent / "input1.txt"


def min_instructions(s: str) -> int:
    n = len(s)

    for p in range(1, n + 1):
        slots = [None] * p
        ok = True

        for i, c in enumerate(s):
            if c == "?":
                continue

            j = i % p
            if slots[j] == None:
                slots[j] = c
            elif slots[j] != c:
                ok = False
                break

        if ok:
            return p
    return max(n, 1)


def main():
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    combined_string = ""
    for l in lines:
        combined_string += l
    print(min_instructions(combined_string))


main()
