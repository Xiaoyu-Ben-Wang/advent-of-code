from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta


def partOne(f: TextIOWrapper):
    ans = 0
    for line in f.read().split():
        a = 0
        b = 0
        for index, n in enumerate(line):
            if int(n) >= b:
                b = int(n)
            if index != len(line)-1:
                if b > a:
                    a = b
                    b = 0
        ans += int(str(a)+str(b))
    return ans


def partTwo(f: TextIOWrapper):
    ans = 0
    for line in f.read().split():
        best = list(int(c) for c in line[:12])
        for c in line[12:]:
            n = int(c)
            swapped = False
            for i in range(len(best)-1):
                if best[i] < best[i+1]:
                    best.pop(i)
                    best.append(n)
                    swapped = True
                    break
            if not swapped:
                if n > best[-1]:
                    best[-1] = n

        ans += int(''.join(str(n) for n in best))
        pass
    return ans


if __name__ == '__main__':
    with open('2025_3.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
