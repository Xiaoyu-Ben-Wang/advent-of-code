from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta


def partOne(f: TextIOWrapper):
    parts = f.read().split('\n\n')
    ranges = sorted([(int(r.split('-')[0]), int(r.split('-')[1])) for r in parts[0].split('\n')])
    # print(ranges)

    index = 0
    while True:
        if index >= len(ranges)-1:
            break
        if ranges[index][1] >= ranges[index+1][0]-1:
            new_range = (ranges[index][0], max(ranges[index][1], ranges[index+1][1]))
            ranges.pop(index)
            ranges.pop(index)
            ranges.insert(index, new_range)
        else:
            index += 1
    # print(ranges)

    ans = 0
    for food in parts[1].split():
        fid = int(food)
        for rg in ranges:
            if fid >= rg[0] and fid <= rg[1]:
                ans += 1
                break
            elif fid < rg[0]:
                break
    return ans


def partTwo(f: TextIOWrapper):
    parts = f.read().split('\n\n')
    ranges = sorted([(int(r.split('-')[0]), int(r.split('-')[1])) for r in parts[0].split('\n')])
    # print(ranges)

    index = 0
    while True:
        if index >= len(ranges)-1:
            break
        if ranges[index][1] >= ranges[index+1][0]-1:
            new_range = (ranges[index][0], max(ranges[index][1], ranges[index+1][1]))
            ranges.pop(index)
            ranges.pop(index)
            ranges.insert(index, new_range)
        else:
            index += 1

    return sum(rg[1]-rg[0]+1 for rg in ranges)


if __name__ == '__main__':
    with open('2025_5.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
