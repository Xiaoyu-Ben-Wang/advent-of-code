from io import TextIOWrapper
import re
from timeit import default_timer as timer
from datetime import timedelta
from math import floor, log10, ceil

def partOne(f: TextIOWrapper):
    ans = 0
    for rg in f.read().split(','):
        left, right = rg.split('-')
        starting = None
        if len(left) % 2 != 0:
            starting = int('1'+(len(left)//2)*'0')
        else:
            if int(left[:len(left)//2]) >= int(left[len(left)//2:]):
                starting = int(left[:len(left)//2])
            else:
                starting = int(left[:len(left)//2])+1

        ending = None
        if len(right) % 2 != 0:
            ending = int((len(right)//2)*'9')
        else:
            if int(right[:len(right)//2]) <= int(right[len(right)//2:]):
                ending = int(right[:len(right)//2])
            else:
                ending = int(right[:len(right)//2])-1

        for i in range(starting, ending+1):
            ans += int(str(i)*2)
        pass
    return ans


def partTwo(f: TextIOWrapper): \

    invalid_ids = set()
    for rg in f.read().split(','):
        left, right = rg.split('-')
        left = int(left)
        right = int(right)

        for n in range(left, right+1):
            if re.fullmatch(r'(\d+)\1+', str(n)):
                invalid_ids.add(n)

    return sum(invalid_ids)


if __name__ == '__main__':
    with open('2025_2.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
