from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path


def partOne(f: TextIOWrapper):
    top3 = []
    counter = dict()
    for line in f.read().split():
        n=int(line)
        cnt = counter.get(n, 0) + 1
        counter[n] = cnt
        if n not in top3:
            top3.append(n)
            top3 = list(sorted(top3, key=lambda x: counter[x], reverse=True))[:3]
    return top3[0]*top3[1]*top3[2]


def partTwo(f: TextIOWrapper):
    nums = []
    counter = dict()
    for line in f.read().split():
        n=int(line)
        cnt = counter.get(n, 0) + 1
        counter[n] = cnt
        if n not in nums:
            nums.append(n)
    
    top3 = list(sorted(nums, key=lambda x: counter[x]))[:3]
    return top3[0]*top3[1]*top3[2]



if __name__ == '__main__':
    current_dir = Path(__file__).resolve().parent
    input_file_path = current_dir / "input.txt"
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