from itertools import product
import pytest


def read_program(file: str) -> list[int]:
    with open(file) as f:
        program = [int(x) for x in f.read().split(",")]
    return program


def run_program(program: list[int]) -> list[int]:
    finished = False
    pos = 0
    while not finished:
        match program[pos]:
            case 1:
                program[program[pos + 3]] = (
                    program[program[pos + 1]] + program[program[pos + 2]]
                )
                pos += 4
            case 2:
                program[program[pos + 3]] = (
                    program[program[pos + 1]] * program[program[pos + 2]]
                )
                pos += 4
            case 99:
                finished = True

            case _:
                raise ValueError("Unknown opcode!")

    return program


def init_program(program: list[int], noun: int = 12, verb: int = 2) -> list[int]:
    program[1] = noun
    program[2] = verb
    return program


def part_01(program: list[int]) -> int:
    program = init_program(program)
    program = run_program(program)
    return program[0]


def part_02(program: list[int]) -> int:
    initial_program = program.copy()
    target_output = 19690720

    for noun, verb in product(range(100), repeat=2):
        program = init_program(initial_program.copy(), noun, verb)
        if run_program(program)[0] == target_output:
            return 100 * noun + verb

    raise ValueError("Did not converge")


# ***** Tests **********
@pytest.mark.parametrize(
    argnames=("input", "output"),
    argvalues=[
        ([1, 0, 0, 0, 99], [2, 0, 0, 0, 99]),
        ([2, 3, 0, 3, 99], [2, 3, 0, 6, 99]),
        ([2, 4, 4, 5, 99, 0], [2, 4, 4, 5, 99, 9801]),
        ([1, 1, 1, 4, 99, 5, 6, 0, 99], [30, 1, 1, 4, 2, 5, 6, 0, 99]),
    ],
)
def test_run_program(input, output):
    assert run_program(input) == output


if __name__ == "__main__":
    program = read_program("2019/day-02/input.txt")
    print(part_01(program.copy()))
    print(part_02(program.copy()))
