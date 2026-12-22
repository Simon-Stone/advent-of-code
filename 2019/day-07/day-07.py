from ast import arg
from itertools import permutations
import pytest


def read_program(file: str) -> list[int]:
    with open(file) as f:
        program = [int(x) for x in f.read().split(",")]
    return program


def run_program(program: list[int], input: int, pos: int = 0) -> list[int] | int:
    finished = False
    inputs = [input]
    while not finished:
        prefix = f"{program[pos]:05}"
        modes = prefix[:3][::-1]
        opcode = int(prefix[-2:])
        match opcode:
            case 1:
                if modes[0] == "0":
                    a = program[program[pos + 1]]
                else:
                    a = program[pos + 1]

                if modes[1] == "0":
                    b = program[program[pos + 2]]
                else:
                    b = program[pos + 2]
                program[program[pos + 3]] = a + b
                pos += 4
            case 2:
                if modes[0] == "0":
                    a = program[program[pos + 1]]
                else:
                    a = program[pos + 1]

                if modes[1] == "0":
                    b = program[program[pos + 2]]
                else:
                    b = program[pos + 2]
                program[program[pos + 3]] = a * b
                pos += 4
            case 3:
                if inputs:
                    program[program[pos + 1]] = inputs.pop()
                    pos += 2
                else:
                    return (pos,)
            case 4:
                if modes[0] == "0":
                    a = program[program[pos + 1]]
                else:
                    a = program[pos + 1]
                pos += 2
                return a, pos
            case 5:
                if modes[0] == "0":
                    a = program[program[pos + 1]]
                else:
                    a = program[pos + 1]

                if modes[1] == "0":
                    b = program[program[pos + 2]]
                else:
                    b = program[pos + 2]
                if a != 0:
                    pos = b
                else:
                    pos += 3
            case 6:
                if modes[0] == "0":
                    a = program[program[pos + 1]]
                else:
                    a = program[pos + 1]

                if modes[1] == "0":
                    b = program[program[pos + 2]]
                else:
                    b = program[pos + 2]
                if a == 0:
                    pos = b
                else:
                    pos += 3
            case 7:
                if modes[0] == "0":
                    a = program[program[pos + 1]]
                else:
                    a = program[pos + 1]

                if modes[1] == "0":
                    b = program[program[pos + 2]]
                else:
                    b = program[pos + 2]

                if a < b:
                    program[program[pos + 3]] = 1
                else:
                    program[program[pos + 3]] = 0
                pos += 4
            case 8:
                if modes[0] == "0":
                    a = program[program[pos + 1]]
                else:
                    a = program[pos + 1]

                if modes[1] == "0":
                    b = program[program[pos + 2]]
                else:
                    b = program[pos + 2]

                if a == b:
                    program[program[pos + 3]] = 1
                else:
                    program[program[pos + 3]] = 0
                pos += 4
            case 99:
                finished = True

            case _:
                raise ValueError("Unknown opcode!")

    return (-1,)


def run_program_feedback(program, sequence):
    amps = [
        {"phase": s, "program": program.copy(), "pos": 0, "complete": False}
        for s in sequence
    ]
    for amp in amps:
        amp["pos"], *_ = run_program(amp["program"], input=amp["phase"], pos=amp["pos"])

    output_signal = 0
    while not all(amp["complete"] for amp in amps):
        for amp in amps:
            if amp["complete"]:
                continue
            result, *pos = run_program(
                amp["program"], input=output_signal, pos=amp["pos"]
            )
            if result == -1:
                amp["complete"] = True
            if pos:
                amp["pos"] = pos[0]
                output_signal = result
    return output_signal


def part_01(program: list[int]):
    max_output_signal = 0
    for sequence in permutations([*range(5)], r=5):
        output_signal = 0
        for amp in sequence:
            pos, *_ = run_program(program.copy(), input=amp)

            output_signal, *_ = run_program(program, input=output_signal, pos=pos)

        if output_signal > max_output_signal:
            max_output_signal = output_signal
    return max_output_signal


def part_02(program: list[int]):
    max_output_signal = 0
    for sequence in permutations([*range(5, 10)], r=5):
        output_signal = run_program_feedback(program, sequence)
        if output_signal > max_output_signal:
            max_output_signal = output_signal
    return max_output_signal


# ********* Tests ************
@pytest.mark.parametrize(
    argnames=["program", "sequence", "expected"],
    argvalues=[
        (
            [3, 15, 3, 16, 1002, 16, 10, 16, 1, 16, 15, 15, 4, 15, 99, 0, 0],
            [4, 3, 2, 1, 0],
            43210,
        ),
        (
            [
                3,
                23,
                3,
                24,
                1002,
                24,
                10,
                24,
                1002,
                23,
                -1,
                23,
                101,
                5,
                23,
                23,
                1,
                24,
                23,
                23,
                4,
                23,
                99,
                0,
                0,
            ],
            [0, 1, 2, 3, 4],
            54321,
        ),
        (
            [
                3,
                31,
                3,
                32,
                1002,
                32,
                10,
                32,
                1001,
                31,
                -2,
                31,
                1007,
                31,
                0,
                33,
                1002,
                33,
                7,
                33,
                1,
                33,
                31,
                31,
                1,
                32,
                31,
                31,
                4,
                31,
                99,
                0,
                0,
                0,
            ],
            [1, 0, 4, 3, 2],
            65210,
        ),
    ],
)
def test_run_program(program, sequence, expected):
    output_signal = 0
    for amp in sequence:
        pos, *_ = run_program(program.copy(), input=amp)
        output_signal, *_ = run_program(program, input=output_signal, pos=pos)
    assert output_signal == expected


@pytest.mark.parametrize(
    argnames=("program", "sequence", "expected"),
    argvalues=[
        (
            [3, 15, 3, 16, 1002, 16, 10, 16, 1, 16, 15, 15, 4, 15, 99, 0, 0],
            [4, 3, 2, 1, 0],
            43210,
        ),
        (
            [
                3,
                23,
                3,
                24,
                1002,
                24,
                10,
                24,
                1002,
                23,
                -1,
                23,
                101,
                5,
                23,
                23,
                1,
                24,
                23,
                23,
                4,
                23,
                99,
                0,
                0,
            ],
            [0, 1, 2, 3, 4],
            54321,
        ),
        (
            [
                3,
                31,
                3,
                32,
                1002,
                32,
                10,
                32,
                1001,
                31,
                -2,
                31,
                1007,
                31,
                0,
                33,
                1002,
                33,
                7,
                33,
                1,
                33,
                31,
                31,
                1,
                32,
                31,
                31,
                4,
                31,
                99,
                0,
                0,
                0,
            ],
            [1, 0, 4, 3, 2],
            65210,
        ),
    ],
)
def test_run_part_02(program, sequence, expected):
    assert part_02(program) == expected


if __name__ == "__main__":
    program = read_program("2019/day-07/input.txt")
    print(part_01(program))
    print(part_02(program))
