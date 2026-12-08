from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path


def partOne(f: TextIOWrapper):
    recent_spoken = dict()
    nums = [int(n) for n in f.read().split(',')]
    spoken_count = dict()
    for i in range(len(nums)):
        recent_spoken[nums[i]] = i+1
        spoken_count[nums[i]] = 1
    # game
    turn = len(nums)+1
    next_num = None
    while turn <= 2020:
        n = nums[-1]
        if spoken_count[n] == 1:
            next_num = 0
        else:
            next_num = (turn - 1) - recent_spoken[n]
        recent_spoken[n] = turn-1
        spoken_count[next_num] = spoken_count.get(next_num, 0) + 1

        # speak
        nums.append(next_num)
        # print(next_num, nums)
        turn += 1
    return next_num


def partTwo(f: TextIOWrapper):
    recent_spoken = dict()
    nums = [int(n) for n in f.read().split(',')]
    spoken_count = dict()
    for i in range(len(nums)):
        recent_spoken[nums[i]] = i+1
        spoken_count[nums[i]] = 1
    # game
    last = nums[-1]
    turn = len(nums)+1
    next_num = None
    while turn <= 30000000:
        if spoken_count[last] == 1:
            next_num = 0
        else:
            next_num = (turn - 1) - recent_spoken[last]
        recent_spoken[last] = turn-1
        spoken_count[next_num] = spoken_count.get(next_num, 0) + 1

        last = next_num
        turn += 1
        if turn % 10000 == 0:
            print(turn, end='\r')
    return next_num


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
