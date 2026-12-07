from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path


def partOne(f: TextIOWrapper):
    pattern = "roygbv"
    indices = dict()
    for i, letter in enumerate(pattern):
        indices[letter] = i

    program = f.read().strip()
    traveled = 0
    position = "r"
    for L in program:
        traveled += indices[L]-indices[position] if indices[L] - \
            indices[position] > 0 else (len(pattern)+(indices[L]-indices[position]))
        position = L
    return traveled


def partTwo(f: TextIOWrapper):
    pattern = "oygbvr"
    indices = dict()
    for i, letter in enumerate(pattern):
        indices[letter] = i

    program = f.read().strip()
    rearranged_program = list(sorted(program, key=lambda x: indices[x], reverse=True))

    traveled = 0
    position = "r"
    for L in rearranged_program:
        traveled += indices[L]-indices[position] if indices[L] - \
            indices[position] > 0 else (len(pattern)+(indices[L]-indices[position]))
        position = L
    return traveled


if __name__ == '__main__':
    current_dir = Path(__file__).resolve().parent
    input_file_path = current_dir / 'input.txt'
    with open(input_file_path) as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
