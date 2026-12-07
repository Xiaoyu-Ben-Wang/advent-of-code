from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path
import re


def findLocation(commands, target):
    if commands[target][0] == "AT":
        return commands[target][1]
    elif commands[target][0] == "FROM":
        x, y = commands[target][1]
        rel = findLocation(commands, commands[target][2])
        return x+rel[0], y+rel[1]
    elif commands[target][0] == "BTWN":
        x1, y1 = findLocation(commands, commands[target][1])
        x2, y2 = findLocation(commands, commands[target][2])
        return (x1+x2)//2, (y1+y2)//2


def partOne(f: TextIOWrapper):
    goal = "SHOVEL"
    at_re = r'(\w+) is at ([-+]?\d+),([-+]?\d+)'
    from_re = r'(\w+) is ([-+]\d+),([-+]\d+) from (\w+)'
    between_re = r'(\w+) is between (\w+) and (\w+)'
    commands = dict()
    for line in f.read().strip().split('\n'):
        match = re.match(at_re, line)
        if match:
            commands[match[1]] = ("AT",  (int(match[2]), int(match[3])))
        match = re.match(from_re, line)
        if match:
            commands[match[1]] = ("FROM",  (int(match[2]), int(match[3])), match[4])
        match = re.match(between_re, line)
        if match:
            commands[match[1]] = ("BTWN", match[2], match[3])
    return findLocation(commands, goal)


def partTwo(f: TextIOWrapper):
    at_re = r'(\w+) is at ([-+]?\d+),([-+]?\d+)'
    from_re = r'(\w+) is ([-+]\d+),([-+]\d+) from (\w+)'
    between_re = r'(\w+) is between (\w+) and (\w+)'
    commands = []
    locations = dict()
    for line in f.read().strip().split('\n'):
        match = re.match(at_re, line)
        if match:
            locations[match[1]] = (int(match[2]), int(match[3]))
        match = re.match(from_re, line)
        if match:
            c = ("FROM",  (int(match[2]), int(match[3])), match[1], match[4])
            commands.append(c)
        match = re.match(between_re, line)
        if match:
            c = ("BTWN", match[1], match[2], match[3])
            commands.append(c)
    goal = "SHOVEL"

    def findLocations(command):
        if command[0] == "FROM":
            x, y = command[1]
            p1 = command[2]
            p2 = command[3]

            if p2 in locations:
                l = locations[p2][0]+x, locations[p2][1]+y
                locations[p1] = l
                return l
            elif p1 in locations:
                l = locations[p1][0]-x, locations[p1][1]-y
                locations[p2] = l
                return l

        elif command[0] == "BTWN":
            mid = command[1]
            start = command[2]
            end = command[3]

            if start in locations and end in locations:
                x1, y1 = locations[start]
                x2, y2 = locations[end]
                l = (x1+x2)//2, (y1+y2)//2
                locations[mid] = l
                return l
            elif start in locations and mid in locations:
                x1, y1 = locations[start]
                x2, y2 = locations[mid]
                x_delta = x2-x1
                y_delta = y2-y1
                l = x2+x_delta, y2+y_delta
                locations[end] = l
                return l
            elif mid in locations and end in locations:
                x1, y1 = locations[mid]
                x2, y2 = locations[end]
                x_delta = x2-x1
                y_delta = y2-y1
                l = x1-x_delta, y1-y_delta
                locations[start] = l
                return l
    while True:
        next_commands = []
        for c in commands:
            result = findLocations(c)
            if result is None:
                next_commands.append(c)
        if len(next_commands) == len(commands):
            return locations[goal]
        commands = next_commands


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
