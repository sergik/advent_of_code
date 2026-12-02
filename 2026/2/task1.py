from pathlib import Path
from itertools import cycle
input_path = Path(__file__).resolve().parent / "input1.txt"



def path_iterator():
    return cycle("roygbv")

def main():
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    program = lines[0]

    dist = 0

    iterator = path_iterator()

    start = next(iterator)
    for c in program:
        dist +=1
        while c != next(iterator):
            dist+=1


    print(dist)







main()
