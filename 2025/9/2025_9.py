from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
import math


def partOne(f: TextIOWrapper):
    points = [(int(n[0]), int(n[1])) for n in [_.split(',') for _ in f.readlines()]]
    ans = 0
    for i in range(len(points)-1):
        for j in range(i+1, len(points)):
            a = points[i]
            b = points[j]

            if abs(a[0]-b[0]+1)*abs(a[1]-b[1]+1) > ans:
                ans = abs(a[0]-b[0]+1)*abs(a[1]-b[1]+1)
    return ans


def partTwo(f: TextIOWrapper):
    pass


if __name__ == '__main__':
    with open('2025_9.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
