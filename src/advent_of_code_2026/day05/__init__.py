from itertools import product

from .button import Button


def pt1(buttons: str) -> int:
    attainable_numbers = set()
    buttons = [Button(button_str) for button_str in buttons.split()]

    for rep in range(1, 4):
        for permutation in product(range(len(buttons)), repeat=rep):
            state = 0
            for idx in permutation:
                state = buttons[idx].press(state)
            attainable_numbers.add(state)

    return sum(attainable_numbers)


def pt2(buttons: str) -> int:
    # TODO
    return 0


def run(part: str = 'both', prod: bool = False) -> None:
    from pathlib import Path

    data_dir = Path(__file__).parent
    if prod:
        files = [data_dir / 'input.txt']
    else:
        files = data_dir.glob('example[0-9].txt')

    print('-------------------------')
    print('Day 05:')

    button_sets = []
    for file in files:
        with open(file) as infile:
            for line in infile:
                button_sets.append(line.strip())

    if part != 'pt2':
        for buttons in button_sets:
            print(pt1(buttons))
    if part != 'pt1':
        for buttons in button_sets:
            print(pt2(buttons))
