from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta


def partOne(f: TextIOWrapper):
    lines = f.readlines()
    tachyons = [1 if c == 'S' else 0 for c in lines[0]]
    ans = 0
    for line in lines[1:]:
        for i in range(len(line)):
            if line[i] == '^' and tachyons[i] == 1:
                ans += 1
                tachyons[i] = 0
                if i > 0:
                    tachyons[i-1] = 1
                if i < len(tachyons)-1:
                    tachyons[i+1] = 1
    return ans


def partTwo(f: TextIOWrapper):
    lines = f.readlines()
    tachyons = [1 if c == 'S' else 0 for c in lines[0]]
    ans = 1
    for line in lines[1:]:
        for i in range(len(line)):
            if line[i] == '^' and tachyons[i] > 0:
                if i > 0:
                    tachyons[i-1] += tachyons[i]
                if i < len(tachyons)-1:
                    tachyons[i+1] += tachyons[i]
                tachyons[i] = 0
    return sum(tachyons)


if __name__ == '__main__':
    with open('2025_7.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
