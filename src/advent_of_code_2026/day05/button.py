import re
from functools import Placeholder, partial
from operator import floordiv, mul

__all__ = ['Button']


def button_input(state: int, number: str) -> int:
    return int(str(state) + number)


def replace(state: int, target: str, replacement: str) -> int:
    return int(str(state).replace(target, replacement))


def button_oct(state: int) -> int:
    return int(f'{state:o}')


def bksp(state: int) -> int:
    if state >= 10:
        return state // 10
    return 0


class Button:
    def __init__(self, rep: str):
        self.label = rep

        if match := re.fullmatch(r'\[(?P<A>[0-9])]', rep):  # [A]
            self.press = partial(button_input, number=match.group('A'))
        elif match := re.fullmatch(r'\[\*(?P<A>[0-9])]', rep):  # [*A]
            self.press = partial(mul, int(match.group('A')))
        elif match := re.fullmatch(r'\[/(?P<A>[0-9])]', rep):  # [/A]
            self.press = partial(floordiv, Placeholder, int(match.group('A')))
        elif match := re.fullmatch(r'\[(?P<A>[0-9])->(?P<B>[0-9])]', rep):  # [A->B]
            self.press = partial(replace, target=match.group('A'), replacement=match.group('B'))
        elif rep == '[oct]':
            self.press = button_oct
        elif rep == '[bksp]':
            self.press = bksp

    def __repr__(self) -> str:
        return f'Button({self.label})'

    def __str__(self) -> str:
        return self.label
