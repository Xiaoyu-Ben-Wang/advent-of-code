from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
import ast


def partOne(f: TextIOWrapper):
    ans = 0

    def bfs(goal, switches):
        q = [[0 for _ in goal]]
        depth = 1
        while True:
            new_q = []
            for node in q:
                for sw in switches:
                    new_node = [(node[i] + (1 if i in sw else 0)) % 2 for i in range(len(node))]
                    if tuple(new_node) == tuple(goal):
                        return depth
                    new_q.append((new_node))
            depth += 1
            q = new_q
    data = f.readlines()
    for i, line in enumerate(data):
        print(i, len(data))
        line = line.split()
        goal = [1 if c == "#" else 0 for c in line[0][1:-1]]
        switches = [(n,) if type(n) == int else n for n in [ast.literal_eval(switch) for switch in line[1:-1]]]
        ans += bfs(goal, switches)
    return ans


def partTwo(f: TextIOWrapper):
    pass


if __name__ == '__main__':
    with open('2025_10.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
