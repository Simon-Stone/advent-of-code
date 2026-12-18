import pytest


def next_pos(pos: tuple[int, int]) -> tuple[int, int]:
    new_pos = (pos[0] - 1, pos[1] + 1)
    if new_pos[0] < 0:
        new_pos = (pos[1] + 1, 0)
    return new_pos


def next_code(prev_code: int) -> int:
    return (prev_code * 252533) % 33554393


def part_01(target_pos: tuple[int, int], start_code: int):
    pos = (0, 0)
    code = start_code
    while pos != target_pos:
        pos = next_pos(pos)
        code = next_code(code)
    return code


def part_02(x):
    pass


# *********** Tests ******************
@pytest.mark.parametrize(
    argnames=("pos,expected"),
    argvalues=[
        ((0, 0), (1, 0)),
        ((1, 0), (0, 1)),
        ((0, 1), (2, 0)),
        ((2, 0), (1, 1)),
    ],
)
def test_next_pos(pos: tuple[int, int], expected: tuple[int, int]):
    assert next_pos(pos) == expected


if __name__ == "__main__":
    target_pos = (2980, 3074)  # 0-based
    start_code = 20151125
    print(part_01(target_pos, start_code))
    # print(part_02())
