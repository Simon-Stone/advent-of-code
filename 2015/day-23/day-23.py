import pytest


def exec_instruction(instruction: str, state: dict[str, int]) -> dict[str, int]:

    if instruction.startswith("hlf"):
        _, r = instruction.split()
        state[r] //= 2
        state["offset"] += 1
    elif instruction.startswith("tpl"):
        _, r = instruction.split()
        state[r] *= 3
        state["offset"] += 1
    elif instruction.startswith("inc"):
        _, r = instruction.split()
        state[r] += 1
        state["offset"] += 1
    elif instruction.startswith("jmp"):
        _, offset = instruction.split()
        state["offset"] += int(offset)
    elif instruction.startswith("jie"):
        _, r, offset = instruction.split()
        if state[r.strip(", ")] % 2 == 0:
            state["offset"] += int(offset)
        else:
            state["offset"] += 1
    elif instruction.startswith("jio"):
        _, r, offset = instruction.split()
        if state[r.strip(", ")] == 1:
            state["offset"] += int(offset)
        else:
            state["offset"] += 1
    else:
        raise ValueError("Unknown instruction!")
    return state


def part_01(instructions: list[str]) -> int:
    state = {"a": 0, "b": 0, "offset": 0}
    while state["offset"] < len(instructions):
        state = exec_instruction(instructions[state["offset"]], state)

    return state["b"]


def part_02(instructions):
    state = {"a": 1, "b": 0, "offset": 0}
    while state["offset"] < len(instructions):
        state = exec_instruction(instructions[state["offset"]], state)

    return state["b"]


# ********** Tests **************
@pytest.mark.parametrize(
    argnames="instruction,state,expected",
    argvalues=[
        ("inc a", {"a": 0, "b": 0, "offset": 0}, {"a": 1, "b": 0, "offset": 1}),
        ("jio a, +2", {"a": 1, "b": 0, "offset": 1}, {"a": 0, "b": 0, "offset": 3}),
        ("inc a", {"a": 1, "b": 0, "offset": 3}, {"a": 2, "b": 0, "offset": 4}),
    ],
)
def test_exec_instruction(
    instruction: str, state: dict[str, int], expected: dict[str, int]
):
    assert exec_instruction(instruction, state)


def test_part_01():
    with open("2015/day-23/test.txt") as f:
        instructions = f.readlines()
    assert part_01(instructions) == 0


if __name__ == "__main__":
    with open("2015/day-23/input.txt") as f:
        instructions = f.readlines()
    print(part_01(instructions))
    print(part_02(instructions))
