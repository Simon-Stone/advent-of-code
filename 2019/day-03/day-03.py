import pytest


def trace_wire(steps: list[str]) -> list[tuple[int, int]]:
    trace = []
    pos = (0, 0)
    for step in steps:
        match step[0]:
            case "U":
                for x in range(1, int(step[1:]) + 1):
                    pos = (pos[0] + 1, pos[1])
                    trace.append(pos)
            case "L":
                for x in range(1, int(step[1:]) + 1):
                    pos = (pos[0], pos[1] - 1)
                    trace.append(pos)
            case "D":
                for x in range(1, int(step[1:]) + 1):
                    pos = (pos[0] - 1, pos[1])
                    trace.append(pos)
            case "R":
                for x in range(1, int(step[1:]) + 1):
                    pos = (pos[0], pos[1] + 1)
                    trace.append(pos)

    return trace


def calc_distance(pos: tuple[int, int]) -> int:
    return abs(pos[0]) + abs(pos[1])


def calc_steps(trace: list[tuple[int, int]], pos: tuple[int, int]) -> int:
    return trace.index(pos) + 1


def part_01(wires: list[list[str]]) -> int:
    traces = [trace_wire(wire) for wire in wires]
    crossings = set(traces[0]).intersection(set(traces[1]))
    return min(calc_distance(crossing) for crossing in crossings)


def part_02(wires: list[list[str]]) -> int:
    traces = [trace_wire(wire) for wire in wires]
    crossings = set(traces[0]).intersection(set(traces[1]))
    return min(
        calc_steps(traces[0], crossing) + calc_steps(traces[1], crossing)
        for crossing in crossings
    )


# ******* Tests *********


@pytest.mark.parametrize(
    argnames=("steps", "expected"),
    argvalues=[
        (
            ["R8", "U5", "L5", "D3"],
            [
                (0, 1),
                (0, 2),
                (0, 3),
                (0, 4),
                (0, 5),
                (0, 6),
                (0, 7),
                (0, 8),
                (1, 8),
                (2, 8),
                (3, 8),
                (4, 8),
                (5, 8),
                (5, 7),
                (5, 6),
                (5, 5),
                (5, 4),
                (5, 3),
                (4, 3),
                (3, 3),
                (2, 3),
            ],
        )
    ],
)
def test_trace_wire(steps: list[str], expected: list[tuple[int, int]]):
    assert trace_wire(steps) == expected


if __name__ == "__main__":
    with open("2019/day-03/input.txt") as f:
        wires = [x.split(",") for x in f]
    print(part_01(wires))
    print(part_02(wires))
