#!/usr/bin/env python3

import secrets
import string
import sys
from typing import Any, Sequence, Iterable, Generator, MutableSequence

ALPHAMERICS = [string.digits, string.ascii_uppercase, string.ascii_lowercase]

def main():
    print('パスワードの長さは? [20]: ', end='')
    size = int(input() or 20)

    print('追加の文字は?: ', end='')
    letters = input()

    print()
    try:
        for password in generate_passwords(size, additional_letters=letters):
            print(password)
    except Exception as e:
        print(e, file=sys.stderr)

    print()
    print('\n続行するには、Enter キーを押してください...:', end='')
    input()


def generate_passwords(length: int = 20, n: int = 10, additional_letters: str | None = None) -> list[str]:
    populations = (ALPHAMERICS + [additional_letters]) if additional_letters else ALPHAMERICS

    if length < len(populations):
        raise ValueError('Too short password length')

    letters = ''.join(populations)
    return [passwd(length, populations, letters) for _ in range(n)]


def passwd(length: int, populations: list[str], using_letters: str) -> str:
    pickups = [secrets.choice(p) for p in populations]
    pickups.extend(choices(using_letters, length - len(pickups)))
    return ''.join(shuffled(pickups))


def shuffled(iterable: Iterable[Any]) -> Generator[Any, None, None]:
    buf = list(iterable)
    while buf:
        yield buf.pop(secrets.randbelow(len(buf)))


def choices(population: Sequence[Any], k: int) -> Iterable[Any]:
    return (secrets.choice(population) for _ in range(k))


def shuffle(sequence: MutableSequence[Any]) -> None:
    for index in range(len(sequence) - 1, 0, -1):
        other_index = secrets.randbelow(index + 1)
        sequence[index], sequence[other_index] = sequence[other_index], sequence[index]


if __name__ == '__main__':
    main()
