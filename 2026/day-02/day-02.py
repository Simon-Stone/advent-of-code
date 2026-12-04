from itertools import pairwise
import pytest


def calc_distance(start_pos: str, end_pos: str, waypoints: str) -> int:
    start_idx: int = waypoints.index(start_pos)
    doubled_waypoints: str = 2 * waypoints
    d: int = doubled_waypoints.index(end_pos, start_idx + 1) - start_idx
    return d


def part_01(start_pos: str, waypoints: str, program: str) -> int:
    total = 0
    for start, end in pairwise(start_pos + program):
        total += calc_distance(start, end, waypoints)
    return total


def sort_program(program: str, waypoints: str) -> str:
    return "".join(
        sorted(
            program,
            key=lambda x: (waypoints.index(x) + 5) % 6 + 1,
            reverse=True,
        )
    )


def part_02(start_pos: str, waypoints: str, program: str) -> int:
    sorted_program = sort_program(program, waypoints)
    return part_01(start_pos=start_pos, waypoints=waypoints, program=sorted_program)


# ******* Tests **********
@pytest.fixture
def waypoints() -> str:
    return "roygbv"


@pytest.mark.parametrize(
    argnames="start_pos,end_pos,expected",
    argvalues=[("r", "r", 6), ("o", "r", 5), ("y", "v", 3)],
)
def test_calc_distance(start_pos, end_pos, waypoints, expected):
    assert (
        calc_distance(start_pos=start_pos, end_pos=end_pos, waypoints=waypoints)
        == expected
    )


@pytest.fixture
def start_pos() -> str:
    return "r"


@pytest.mark.parametrize(
    argnames="example_program,expected",
    argvalues=[
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_part_01(start_pos: str, waypoints: str, example_program: str, expected: int):
    assert (
        part_01(start_pos=start_pos, waypoints=waypoints, program=example_program)
        == expected
    )


@pytest.mark.parametrize(
    argnames="program,expected",
    argvalues=[
        ("rybryb", "rrbbyy"),
        ("vrvbvg", "rvvvbg"),
    ],
)
def test_sort_program(program, waypoints, expected):
    assert sort_program(program, waypoints) == expected


@pytest.mark.parametrize(
    argnames="example_program,expected",
    argvalues=[
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_part_02(
    start_pos: str, waypoints: str, example_program: str, expected: int
) -> None:

    assert (
        part_02(start_pos=start_pos, waypoints=waypoints, program=example_program)
        == expected
    )


if __name__ == "__main__":
    with open("2026/day-02/input.txt") as f:
        program = f.read().strip()

    start_pos = "r"
    waypoints = "roygbv"
    print(part_01(start_pos=start_pos, waypoints=waypoints, program=program))

    print(part_02(start_pos=start_pos, waypoints=waypoints, program=program))
