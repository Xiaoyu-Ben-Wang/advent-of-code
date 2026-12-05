from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path
import re


def runCommand(command, num):
    # append
    match = re.match(r'^\[(\d+)\]', command)
    if match:
        x = int(match.group(1))
        return num*10+x

    # mult
    match = re.match(r'^\[\*(\d+)\]', command)
    if match:
        x = int(match.group(1))
        return num*x

    # replace
    match = re.match(r'^\[(\d+)\-\>(\d+)\]', command)
    if match:
        target = match.group(1)
        value = match.group(2)
        return int(str(num).replace(target, value))

    # div
    match = re.match(r'^\[\/(\d+)\]', command)
    if match:
        x = int(match.group(1))
        return num//x

    if command == "[oct]":
        return int(format(num, 'o'))
    if command == "[bksp]":
        return num // 10


def partOne(f: TextIOWrapper):
    commands = f.read().split()
    depth = 3
    uniques = set()
    current = [0]
    for _ in range(depth):
        for n in current:
            for c in commands:
                uniques.add(runCommand(c, n))
        current = list(uniques)
        uniques.clear()
    return sum(current)


def partTwo(f: TextIOWrapper):
    commands = f.read().split()
    uniques = set()
    current = [0]
    next_current = []
    while len(current) > 0:
        for n in current:
            for c in commands:
                new_val = runCommand(c, n)
                if new_val > 9999:
                    continue
                if new_val in uniques:
                    continue
                next_current.append(new_val)
                uniques.add(new_val)
        current = next_current
        next_current = []

    return sum(uniques)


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
