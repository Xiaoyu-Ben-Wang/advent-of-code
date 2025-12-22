from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta


def partOne(f: TextIOWrapper):
    dirs = [
        (-1, -1),
        (-1, 0),
        (-1, 1),
        (0, -1),
        (0, 1),
        (1, -1),
        (1, 0),
        (1, 1),
    ]

    grid = [[c for c in line] for line in f.read().splitlines()]
    ans = 0
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            surrounding = 0
            if grid[row][col] == '@':
                for d in dirs:
                    if row+d[0] < 0 or col + d[1] < 0:
                        continue
                    try:
                        if grid[row+d[0]][col+d[1]] == '@' or grid[row+d[0]][col+d[1]] == 'X':
                            surrounding += 1
                    except IndexError:
                        continue
                if surrounding < 4:
                    ans += 1
                    grid[row][col] = 'X'
    return ans


def partTwo(f: TextIOWrapper):
    dirs = [
        (-1, -1),
        (-1, 0),
        (-1, 1),
        (0, -1),
        (0, 1),
        (1, -1),
        (1, 0),
        (1, 1),
    ]
    grid = [[c for c in line] for line in f.read().splitlines()]

    def count_rolls():
        ans = 0
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                surrounding = 0
                if grid[row][col] == '@':
                    for d in dirs:
                        if row+d[0] < 0 or col + d[1] < 0:
                            continue
                        try:
                            if grid[row+d[0]][col+d[1]] == '@':
                                surrounding += 1
                        except IndexError:
                            continue
                    if surrounding < 4:
                        ans += 1
                        grid[row][col] = 'X'
        return ans

    all_ans = 0
    while True:
        removed = count_rolls()
        if removed:
            all_ans += removed
        else:
            return all_ans


if __name__ == '__main__':
    with open('2025_4.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
