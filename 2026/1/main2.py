from pathlib import Path
from collections import Counter
input_path = Path(__file__).resolve().parent / "input1.txt"

def main():
    with input_path.open(encoding="utf-8") as f:
        lines = f.read().splitlines()

    numbers = [int(line) for line in lines]

    counter = Counter(numbers)

    top3 = counter.most_common(3)
    bottom3 = counter.most_common()[:-4:-1]


    print(top3[0][0] * top3[1][0] * top3[2][0])
    print(bottom3[0][0] * bottom3[1][0] * bottom3[2][0])


main()
