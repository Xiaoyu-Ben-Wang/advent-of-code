from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path


def partOne(f: TextIOWrapper):
    grid = [list(line) for line in f.read().split()]
    squares = 0
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] != '#':
                continue

            for next_col in range(col+1, len(grid[row])):
                if grid[row][next_col] != '#':
                    continue
                if row == len(grid)-1:
                    continue
                length = next_col-col

                if row+length >= len(grid):
                    continue
                if grid[row+length][col] == '#' and grid[row+length][next_col] == '#':
                    squares += 1
    return squares


def in_bound(point, grid):
    row, col = point
    return row >= 0 and row < len(grid) and col >= 0 and col < len(grid[0])


def partTwo(f: TextIOWrapper):
    grid = [list(line) for line in f.read().split()]
    squares = 0
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] != '#':
                continue

            first = (row, col)

            for next_row in range(row, len(grid)):
                for next_col in range(col+1, len(grid[row])):
                    if next_row == row and next_col == col:
                        continue
                    if grid[next_row][next_col] != '#':
                        continue
                    second = (next_row, next_col)
                    third = (next_row+(next_col-col), next_col-(next_row-row))
                    fourth = (row+(next_col-col), col-(next_row-row))
                    if in_bound(third, grid) and in_bound(fourth, grid) and grid[third[0]][third[1]] == '#' and grid[fourth[0]][fourth[1]] == '#':
                        squares += 1

    return squares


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
