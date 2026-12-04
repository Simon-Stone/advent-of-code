from typing import Literal

import pytest


def match_instructions(
    instructions: str, partial_barcode: str
) -> tuple[Literal[False], None] | tuple[Literal[True], str]:
    """
    Checks whether the instructions match the partial barcode.
    Returns the instructions with wildcards ("?") replaced
    by whatever is needed to make the instructions match the
    partial barcode.
    """
    instructions: list[str] = list(instructions)
    for idx, (a, b) in enumerate(zip(instructions, partial_barcode)):
        if a == b or b == "?":
            continue
        if a == "?":
            instructions[idx] = b
            continue
        return False, None
    return True, "".join(instructions)


def find_min_period(barcode: str) -> int:
    min_period = len(barcode)
    for period in range(1, len(barcode) + 1):
        instructions: str = barcode[:period]
        n_shifts = len(barcode) // period
        for k in range(n_shifts):
            start = k * period
            stop = (k + 1) * period
            is_match, settled_instructions = match_instructions(
                instructions, barcode[start:stop]
            )
            if is_match:
                instructions = settled_instructions
                continue
            break
        else:
            # Check that remaining barcode still matches the period partially
            tail = barcode[stop:]
            if all(a == b or a == "?" or b == "?" for a, b in zip(tail, instructions)):
                min_period = period
                break
    return min_period


def part_01(barcodes: list[str]) -> int:
    return sum(find_min_period(barcode) for barcode in barcodes)


def part_02(long_barcode: str):
    return find_min_period(long_barcode)


# ********** Tests *********************


@pytest.mark.parametrize(
    argnames="instructions,partial_barcode,expected",
    argvalues=[
        ("ab", "aba", (True, "ab")),
        ("ab", "acc", (False, None)),
        ("?rv", "vrvrv", (True, "vrv")),
    ],
)
def test_match_instructions(instructions, partial_barcode, expected):
    assert (
        match_instructions(instructions=instructions, partial_barcode=partial_barcode)
        == expected
    )


@pytest.mark.parametrize(
    argnames="barcode,expected",
    argvalues=[
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
        ("go", 2),
        ("?a", 1),
        ("?ab", 2),
        ("??r????v", 2),
    ],
)
def test_find_min_period(barcode, expected):
    assert find_min_period(barcode) == expected


if __name__ == "__main__":
    with open("2026/day-04/input.txt") as f:
        barcodes = f.read().split()
    print(part_01(barcodes))

    long_barcode = "".join(barcodes)
    print(part_02(long_barcode))
