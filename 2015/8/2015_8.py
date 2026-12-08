from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path
import re


def partOne(f: TextIOWrapper):
    ops = []
    assign_re = re.compile(r'(\d+) -> ([a-zA-Z]+)')
    and_re = re.compile(r'([a-zA-Z]+) AND ([a-zA-Z]+) -> ([a-zA-Z]+)')
    or_re = re.compile(r'(\d+) -> ([a-zA-Z]+)')
    shift_re = re.compile(r'(\d+) -> ([a-zA-Z]+)')
    not_re = re.compile(r'(\d+) -> ([a-zA-Z]+)')
    for line in f.readlines():
        if m := re.match(r'')

        print(line.strip())


def partTwo(f: TextIOWrapper):
    pass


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
