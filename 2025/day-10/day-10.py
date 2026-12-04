from itertools import combinations, combinations_with_replacement
import math
import re
from typing import Self

import numpy as np
from numpy._typing._array_like import NDArray


def bin_to_str(b: int) -> str:
    return bin(b)[2:][::-1]


def str_to_bin(s: str) -> int:
    return int(s.replace(".", "0").replace("#", "1")[::-1], 2)


def button_to_bin(s: str) -> int:
    high_bits = [int(x) for x in s.split(",")]
    s = ""
    for i in range(max(high_bits) + 1):
        if i in high_bits:
            s += "1"
        else:
            s += "0"
    return int(s[::-1], 2)


class Button:
    def __init__(self, schematic: str):
        self._value = button_to_bin(schematic)

    def __repr__(self) -> str:
        return bin_to_str(self._value)


class Indicator:
    def __init__(self, width: int, initial: int = 0):
        self.width = width
        self._value = initial

    def __repr__(self) -> str:
        s = bin_to_str(self._value)
        return s + (self.width - len(s)) * "0"

    def __eq__(self, other) -> bool:
        return self._value == other._value

    def push(self, button: Button) -> Self:
        self._value ^= button._value
        return self


def parse_description(s: str):
    indicator_string: str = re.findall(pattern=r"\[([\.#]+)\]", string=s)[0]
    target_indicator = Indicator(
        width=len(indicator_string), initial=str_to_bin(indicator_string)
    )

    buttons = [
        Button(schematic=match)
        for match in re.findall(pattern=r"\(([0-9,]+)\)", string=s)
    ]

    joltage_string: str = re.findall(pattern=r"\{([0-9,]+)\}", string=s)[0]
    joltage = [int(x) for x in joltage_string.split(",")]

    return target_indicator, buttons, joltage


def find_combo_indicator(target: Indicator, buttons: list[Button]) -> int:
    for n in range(1, len(buttons)):
        for combo in combinations_with_replacement(buttons, r=n):
            indicator = Indicator(width=target.width)
            for button in combo:
                indicator.push(button)
            if indicator == target:
                return n

    raise RuntimeError("Could not find combo!")


def buttons_to_matrix(buttons: list[Button]) -> np.ndarray:
    n_rows = max(len(str(button)) for button in buttons)
    n_cols = len(buttons)
    A = np.zeros(shape=(n_rows, n_cols))
    for col, button in enumerate(buttons):
        for row, digit in enumerate(str(button)):
            A[row, col] = int(digit)

    return A


def part_1(machines: list[tuple[Indicator, list[Button], list[int]]]) -> int:
    return sum(
        find_combo_indicator(target_indicator, buttons)
        for target_indicator, buttons, _ in machines
    )


def part_2(machines: list[tuple[Indicator, list[Button], list[int]]]) -> int:
    result = []
    for _, buttons, joltage in machines:
        b = joltage
        A = buttons_to_matrix(buttons)

        min_presses = None
        all_residuals = []
        all_presses = []
        for n in range(1, A.shape[1] + 1):
            for combo in combinations(A.T, r=n):
                n_presses, residuals, rank, s = np.linalg.lstsq(np.array(combo).T, b)
                if residuals.size == 0 or all(residuals < 1):
                    if all(
                        math.isclose(x, round(x), abs_tol=0.1) for x in n_presses
                    ) and not any(x < 0 for x in n_presses.round()):
                        total_presses = sum(n_presses.round())
                        if min_presses is None or total_presses < min_presses:
                            min_presses = total_presses
                    else:
                        all_presses.append(n_presses)
                # all_residuals.append(residuals)
        if min_presses is None:
            print(all_presses)
            print(A, b)
        result.append(min_presses)
    return sum(result)


if __name__ == "__main__":

    with open("2025/day-10/input.txt") as f:
        lines = f.readlines()

    machines = [parse_description(line) for line in lines]

    print("Part 1:", part_1(machines))
    print("Part 2:", part_2(machines))
