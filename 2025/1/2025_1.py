from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta


def partOne(f: TextIOWrapper):
    v = 50
    ans = 0
    for turn in f.read().split():
        direction = turn[0]
        amount = int(turn[1:])
        v = (v + (amount if direction == "R" else -amount)) % 100
        if v == 0:
            ans += 1
    return ans


def partTwo(f: TextIOWrapper):
    v = 50
    ans = 0
    for turn in f.read().split():
        direction = turn[0]
        amount = int(turn[1:])
        if direction == "R":
            ans += (amount + v) // 100
        else:
            ans += abs((100-v) % 100+amount) // 100
        v = (v + (amount if direction == "R" else -amount)) % 100

    return ans


if __name__ == '__main__':
    with open('2025_1.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
