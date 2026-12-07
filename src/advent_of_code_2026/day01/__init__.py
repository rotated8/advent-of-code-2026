from collections import defaultdict
from math import prod
from pathlib import Path


def parse_input(prod: bool = False) -> list:
    infile = Path(__file__).parent
    if prod:
        infile = infile / 'input.txt'
    else:
        infile = infile / 'example.txt'

    counter = defaultdict(int)
    with open(infile) as numbers:
        for line in numbers:
            number = int(line.strip())
            counter[number] += 1

    return counter


def pt1(counter: defaultdict) -> int:
    top3 = sorted(counter.items(), key=lambda item: item[-1], reverse=True)[:3]
    return prod(dict(top3).keys())


def pt2(counter: defaultdict) -> int:
    bottom3 = sorted(counter.items(), key=lambda item: item[-1], reverse=True)[-3:]
    return prod(dict(bottom3).keys())


def run(part: str, prod: bool = False) -> None:
    print('-------------------------')
    print('Day 01:')
    counter = parse_input(prod)
    if part != 'pt2':
        print(pt1(counter))
    if part != 'pt1':
        print(pt2(counter))


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(
        prog='Advent of Code 2026 Day 01',
        description='Solves Day 01 for Advent of Code 2026',
    )
    parser.add_argument(
        'part',
        help='Pick a specific part for the given day to run',
        nargs='?',
        default='both',
        choices=['both', 'pt1', 'pt2'],
    )
    args = parser.parse_args()

    run(args.part)
