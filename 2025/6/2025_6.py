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
    lines = f.read().split('\n')
    longest = max(len(l) for l in lines)
    lines = [l.ljust(longest) for l in lines]

    stack = [0]
    ans = 0
    for col in range(longest-1, -1, -1):
        is_spacer = True
        ran = False
        for row in range(len(lines)):
            if lines[row][col].isdigit():
                is_spacer = False
                stack[0] = stack[0]*10+int(lines[row][col])

            elif lines[row][col] == "*":
                is_spacer = False
                m = 1
                for n in stack:
                    m *= n
                ans += m
                stack = [0]
                ran = True
            elif lines[row][col] == "+":
                is_spacer = False
                m = 0
                for n in stack:
                    m += n
                ans += m
                stack = [0]
                ran = True
        if not ran and not is_spacer:
            stack.insert(0, 0)
    return ans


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
