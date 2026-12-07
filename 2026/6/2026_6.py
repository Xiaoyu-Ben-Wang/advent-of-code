from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path


def partOne(f: TextIOWrapper):
    graph = dict()
    for line in f.read().split():
        key = int(line.split('-')[0])
        values = [int(n) for n in line.split('-')[1].split(',')]

        if key not in graph:
            graph[key] = set(values)
        else:
            graph[key].update(values)
        for value in values:
            if value not in graph:
                graph[value] = {key}
            else:
                graph[value].add(key)

    layer = set()
    visited = set()
    all_nodes = set(graph.keys())

    for key, val in graph.items():
        if len(val) <= 3:
            layer.add(key)
            visited.add(key)

    while True:
        next_layer = set()
        for node in layer:
            for connector in graph[node]:
                if connector not in visited:
                    next_layer.add(connector)
                    visited.add(connector)
        layer = next_layer

        if len(all_nodes.difference(visited)) == 1:
            return all_nodes.difference(visited).pop()


def partTwo(f: TextIOWrapper):
    """The light with ID 1 goes at coordinates 47,30.
    The light with ID 2 goes at coordinates 29,59.
    The light with ID 3 goes at coordinates 56,35.
    """

    graph = dict()
    for line in f.read().split():
        key = int(line.split('-')[0])
        values = [int(n) for n in line.split('-')[1].split(',')]

        if key not in graph:
            graph[key] = set(values)
        else:
            graph[key].update(values)
        for value in values:
            if value not in graph:
                graph[value] = {key}
            else:
                graph[value].add(key)
    coords = dict()
    coords[1] = (47, 30)
    coords[2] = (29, 59)
    coords[3] = (56, 35)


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
