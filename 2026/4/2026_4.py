from io import TextIOWrapper
from timeit import default_timer as timer
from datetime import timedelta
from pathlib import Path


def p1FindMin(barcode):
    for window in range(1, len(barcode)+1):
        matcher = list("?"*window)
        matcher_valid = True

        for i in range(0, len(barcode), window):
            matcher_valid = True
            cut = barcode[i:i+window]
            for index, letter in enumerate(cut):
                if matcher[index] == "?":
                    matcher[index] = letter
                elif letter == "?":
                    pass
                elif matcher[index] != letter:
                    matcher_valid = False
                    break
            if not matcher_valid:
                break
        if matcher_valid:
            return window, matcher
    return 0, ''


def partOne(f: TextIOWrapper):
    barcodes = f.read().split()
    total = 0
    for barcode in barcodes:
        instruction_count, m = p1FindMin(barcode)
        total += instruction_count
    return total


def partTwo(f: TextIOWrapper):
    barcode = ''.join(f.read().split())
    instruction_count, m = p1FindMin(barcode)
    return instruction_count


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
