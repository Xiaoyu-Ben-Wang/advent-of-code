import heapq
from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
import math


def partOne(f: TextIOWrapper):
    def get_distance(p1, p2):
        return math.sqrt((p1[0]-p2[0])**2+(p1[1]-p2[1])**2+(p1[2]-p2[2])**2)
    junctions = [(int(n[0]), int(n[1]), int(n[2])) for n in [_.split(',') for _ in f.readlines()]]

    distances = dict()
    for i in range(len(junctions)-1):
        for j in range(i+1, len(junctions)):
            p1 = junctions[i]
            p2 = junctions[j]
            key = tuple(sorted([p1, p2]))
            distances[key] = get_distance(p1, p2)
    sorted_distances = list(distances.items())
    sorted_distances.sort(key=lambda x: x[1])
    TOP = 1000
    edges = [arr[0] for arr in sorted_distances[:TOP]]

    circuit_map = dict()
    unique_points = set()
    for e in edges:
        a, b = e
        unique_points.add(a)
        unique_points.add(b)
        circuit_map[a] = circuit_map.get(a, set()).union({b})
        circuit_map[b] = circuit_map.get(b, set()).union({a})

    circuit_lengths = []
    while len(unique_points) > 0:
        point = unique_points.pop()
        stack = [point]
        circ = set()
        while len(stack) > 0:
            p = stack.pop()
            if p in unique_points:
                unique_points.remove(p)
            for new_p in circuit_map[p]:
                if new_p not in circ:
                    stack.append(new_p)
                circ.add(new_p)
        circuit_lengths.append(len(circ))
    circuit_lengths.sort(reverse=True)
    return circuit_lengths[0]*circuit_lengths[1]*circuit_lengths[2]


def partTwo(f: TextIOWrapper):
    def get_distance(p1, p2):
        return math.sqrt((p1[0]-p2[0])**2+(p1[1]-p2[1])**2+(p1[2]-p2[2])**2)
    junctions = [(int(n[0]), int(n[1]), int(n[2])) for n in [_.split(',') for _ in f.readlines()]]

    distances = dict()
    all_distances = dict()
    for i in range(len(junctions)):
        p1 = junctions[i]
        distances[p1] = []
        for j in range(len(junctions)):
            if (i == j):
                continue
            p2 = junctions[j]
            key = tuple(sorted([p1, p2]))
            heapq.heappush(distances[p1], (get_distance(p1, p2), key))
            all_distances[key] = get_distance(p1, p2)
    sorted_distances = list(all_distances.items())
    sorted_distances.sort(key=lambda x: x[1])

    graph = dict()

    # valid_edges = []
    # connected_points = set()
    # j1, j2 = sorted_distances[0][0]
    # connected_points.add(j1)
    # connected_points.add(j2)

    # valid_edges = list(set(distances[j1] + distances[j2]))

    # heapq.heapify(valid_edges)

    # while True:
    #     next_edge = heapq.heappop(valid_edges)
    #     next_j1, next_j2 = next_edge[1]

    #     if next_j1 in connected_points and next_j2 in connected_points:
    #         continue

    #     if next_j1 not in connected_points and next_j2 not in connected_points:
    #         return "yo we fucked up"

    #     if next_j1 not in connected_points:
    #         valid_edges.extend(filter(lambda x: x[1][0] not in connected_points and x[1]
    #                            [1] not in connected_points, distances[next_j1]))
    #         valid_edges = list(set(valid_edges))
    #     if next_j2 not in connected_points:
    #         valid_edges.extend(filter(lambda x: x[1][0] not in connected_points and x[1]
    #                            [1] not in connected_points, distances[next_j2]))
    #         valid_edges = list(set(valid_edges))
    #     connected_points.add(next_j1)
    #     connected_points.add(next_j2)
    #     heapq.heapify(valid_edges)
    #     if len(connected_points) == len(junctions):
    #         return next_j1[0]*next_j2[0]







if __name__ == '__main__':
    with open('2025_8.txt') as f:
        start = timer()
        ans = partOne(f)
        end = timer()
        print(f'Part 1 [{timedelta(seconds=end-start)}]: {ans}')

        f.seek(0)
        start = timer()
        ans = partTwo_2(f)
        end = timer()
        print(f'Part 2 [{timedelta(seconds=end-start)}]: {ans}')
