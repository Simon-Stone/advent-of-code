import re
from itertools import pairwise

import pytest


def valid_length(password: str) -> bool:
    return len(password) == 6


def has_double_digits(password: str, strict: bool = False) -> bool:
    if strict:
        return any(len(m.group(0)) == 2 for m in re.finditer(r"(\d)\1*", password))

    else:
        pattern = r"(\d)\1+"
    m = re.search(pattern=pattern, string=password)
    return m is not None


def is_not_decreasing(password: str) -> bool:
    for a, b in pairwise(password):
        if b < a:
            return False
    return True


def validate_password(password: str, strict: bool = False) -> bool:
    return (
        valid_length(password)
        and has_double_digits(password, strict)
        and is_not_decreasing(password)
    )


def part_01(min: int, max: int):
    return len([pw for pw in range(min, max + 1) if validate_password(str(pw))])


def part_02(min: int, max: int):
    return len(
        [pw for pw in range(min, max + 1) if validate_password(str(pw), strict=True)]
    )


# ****** Tests *******
@pytest.mark.parametrize(
    argnames=("password", "expected"),
    argvalues=[
        ("111111", True),
        ("223450", False),
        ("123789", False),
    ],
)
def test_validate_password(password: str, expected: bool):
    assert validate_password(password) == expected


@pytest.mark.parametrize(
    argnames=("password", "expected"),
    argvalues=[
        ("112233", True),
        ("123444", False),
        ("111122", True),
    ],
)
def test_strict_validate_password(password: str, expected: bool):
    assert validate_password(password, strict=True) == expected


if __name__ == "__main__":
    print(part_01(245182, 790572))
    print(part_02(245182, 790572))
