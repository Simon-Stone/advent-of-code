from itertools import batched

import pytest


def match_instructions(
    instructions: list[str], partial_barcode: tuple[str, ...]
) -> tuple[bool, list[str]]:
    """
    Checks whether the instructions match the partial barcode.
    Returns the instructions with wildcards ("?") replaced
    by whatever is needed to make the instructions match the
    partial barcode, or the original instructions
    (if no replacement was needed or helpful).
    """

    for idx, (a, b) in enumerate(zip(instructions, partial_barcode)):
        original_instructions = instructions
        if a == b or b == "?":
            continue
        if a == "?":
            # The wildcard needs to stand for the letter from the barcode to match
            instructions[idx] = b
            continue
        return False, original_instructions
    return True, instructions


def find_min_period(barcode: str) -> int:
    """
    Finds the shortest sequence that can replicate the barcode,
    always starting with the first instruction.
    """

    # Unless we find a shorter one, the period is the full length of the barcode
    min_period = len(barcode)
    # Start with the shortest period and increase if no complete match occurred
    for period in range(1, len(barcode)):
        instructions: list[str] = list(barcode[:period])
        # For a valid period, all partial barcodes must match
        for partial_barcode in batched(barcode, period):
            is_match, updated_instructions = match_instructions(
                instructions, partial_barcode
            )
            if is_match:
                # If this matched, we need to carry forward all replaced wildcards
                instructions = updated_instructions
                continue
            # If no match occurred, this can't be a valid period, so get out
            break
        else:
            # We only get here if no break occurred during the loop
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
        ("ab", "acc", (False, "ab")),
        ("?rv", "vrvrv", (True, "vrv")),
    ],
)
def test_match_instructions(instructions, partial_barcode, expected):
    instructions = list(instructions)
    partial_barcode = tuple(partial_barcode)
    expected = (expected[0], list(expected[1]))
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
