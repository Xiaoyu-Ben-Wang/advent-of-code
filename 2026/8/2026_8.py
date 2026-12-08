from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path


def partOne(f: TextIOWrapper):
    content = f.read().split('\n')
    seed = content[0].split()[-1]
    start = int(content[1].split()[-1])
    length = int(content[2].split()[-1])
    current_password = list(seed)

    read_pointer = 0
    read_size = 1

    # for i in range(5):
    #     cut = current_password[read_pointer: read_pointer+read_size]
    #     current_password.extend(cut[::-1])
    #     read_size += 1
    #     read_pointer += 1

    while len(current_password) < start+length:
        cut = current_password[read_pointer: read_pointer+read_size]
        current_password.extend(cut[::-1])
        read_size += 1
        read_pointer += 1
    return ''.join(current_password[start-1: start+length-1])


def partTwo(f: TextIOWrapper):
    content = f.read().split('\n')
    seed = content[0].split()[-1]
    start = int(content[1].split()[-1])
    length = int(content[2].split()[-1])
    current_password = list(seed)

    read_pointer = 0
    read_size = 1

    current_password = list("12345")
    for i in range(11):
        cut = current_password[read_pointer: read_pointer+read_size]
        current_password.extend(cut[::-1])
        read_size += 1
        read_pointer += 1
        print(''.join(current_password))

    # while len(current_password) < start+length:
    #     cut = current_password[read_pointer: read_pointer+read_size]
    #     current_password.extend(cut[::-1])
    #     read_size += 1
    #     read_pointer += 1
    # return ''.join(current_password[start-1: start+length-1])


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
