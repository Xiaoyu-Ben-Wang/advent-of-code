from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta


def partOne(f: TextIOWrapper):
    grid = [line.split() for line in f.readlines()]
    grid.reverse()

    answers = [0 if op == '+' else 1 for op in grid[0]]
    ops = [op for op in grid[0]]
    for row in range(1, len(grid)):
        for col in range(len(grid[row])):
            if ops[col] == '+':
                answers[col] += int(grid[row][col])
            elif ops[col] == '*':
                answers[col] *= int(grid[row][col])
    return sum(answers)


def partTwo(f: TextIOWrapper):
    def transpose(grid):
        print(grid)
        new_grid = [[] for _ in range(len(grid[0]))]
        print(new_grid)
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                print(new_grid[col])
                new_grid[col].append(grid[row][col])
        return new_grid

    inp = [[c for c in line] for line in f.read().split('\n')]
    new_inp = transpose(inp)
    print(new_inp)

    grid = [line.split() for line in f.read().split('\n')]
    grid.reverse()

    answers = [0 if op == '+' else 1 for op in grid[0]]
    ops = [op for op in grid[0]]

    for row in range(1, len(grid)):
        for col in range(len(grid[row])):
            if ops[col] == '+':
                answers[col] += int(grid[row][col])
            elif ops[col] == '*':
                answers[col] *= int(grid[row][col])
    return sum(answers)


if __name__ == '__main__':
    with open('2025_6.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
