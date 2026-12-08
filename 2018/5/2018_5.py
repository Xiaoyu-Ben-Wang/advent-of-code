from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path


def partOne(f: TextIOWrapper):
    protein = list(f.read().strip())

    i = 0
    # print(protein)
    while True:
        print(len(protein), end="\r")
        if i == len(protein)-1:
            break
        l1 = protein[i]
        l2 = protein[i+1]
        # print(l1, l2)
        if l1.upper() == l2.upper() and l1 != l2:
            protein.pop(i)
            protein.pop(i)
            i -= 1
        else:
            i += 1
    return len(protein)


def partTwo(f: TextIOWrapper):
    protein = list(f.read().strip())

    def findShortest(p):
        i = 0
        while True:
            print(len(p), end="\r")
            if i == len(p)-1:
                break
            l1 = p[i]
            l2 = p[i+1]
            # print(l1, l2)
            if l1.upper() == l2.upper() and l1 != l2:
                p.pop(i)
                p.pop(i)
                i -= 1
            else:
                i += 1
        return len(p)
    best = len(protein)
    for i in range(ord('a'), ord('z')):
        letter = chr(i)
        new_protein = list(filter(lambda x: x.lower() != letter, protein))
        length = findShortest(new_protein)
        if length < best:
            best = length
    return best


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
