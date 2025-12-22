from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta


def partOne(f: TextIOWrapper):
    edges = dict()
    for line in f.readlines():
        data = line.split()
        key = data[0][:3]
        values = data[1:]
        edges[key] = values

    stack = ["you"]
    ans = 0
    while True:
        node = stack.pop()
        for leaf in edges.get(node, []):
            if leaf == "out":
                ans += 1
            stack.append(leaf)
        if len(stack) == 0:
            return ans


def partTwo(f: TextIOWrapper):
    edges = dict()
    for line in f.readlines():
        data = line.split()
        key = data[0][:3]
        values = data[1:]
        edges[key] = values

    def findPaths(start, end, memo):
        if start in memo:
            return memo[start]

        for leaf in edges.get(start, []):
            if leaf == end:
                memo[start] = memo.get(start, 0) + 1
            else:
                memo[start] = memo.get(start, 0) + findPaths(leaf, end, memo)

        return memo.get(start, 0)

    return findPaths("svr", "dac", {}) * findPaths("dac", "fft", {}) * findPaths("fft", "out", {}) + \
        findPaths("svr", "fft", {}) * findPaths("fft", "dac", {}) * findPaths("dac", "out", {})


if __name__ == '__main__':
    with open('2025_11.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
