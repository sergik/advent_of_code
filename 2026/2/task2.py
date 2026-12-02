from pathlib import Path
from itertools import cycle
from collections import Counter
input_path = Path(__file__).resolve().parent / "input1.txt"



DISTANCES = 'roygbv'
def path_iterator():
    return cycle(DISTANCES)


def print_program(counter):
    iterator = path_iterator()

    current = 'r'
    used = set()
    res = []

    while current:
        used.add(current)
        res.extend([current] * counter[current])
        for item in iterator:
            if item == current:
                break

        next_iterated = next(iterator)
        next_item = None
        while next_iterated != current:
            if next_iterated not in used:
                next_item = next_iterated
            next_iterated = next(iterator)

        current = next_item

    return "".join(res)


def get_dist_for_program(program):
    dist = 0
    iterator = path_iterator()

    start = next(iterator)
    for c in program:
        dist +=1
        while c != next(iterator):
            dist+=1

    return dist


def main():
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    program = lines[0]
    counter = Counter(program)
    program = print_program(counter)
    print(program)
    dist = get_dist_for_program(program)
    print(dist)

main()
