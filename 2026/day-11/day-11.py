def parse_line(line: str) -> str:
    if "if" in line:
        line += " else acc"
    return line


def run_program(acc: int, program: list[str]) -> int:
    for line in program:
        locals = {"acc": acc}
        valid_python = parse_line(line.strip())
        exec(valid_python, globals(), locals)
        acc = locals["acc"]
    return acc


def part_01(program: list[str]) -> int:
    acc = 2026
    return run_program(acc, program)


def part_02(program: list[str]):
    target_id = 2026
    acc = [0, 1]
    ids = [run_program(x, program) for x in acc]
    slope = (ids[1] - ids[0]) / (acc[1] - acc[0])
    intercept = ids[0] - slope * acc[0]
    max_acc = (target_id - intercept) / slope

    acc = [10000000 * max_acc, 10000000 * max_acc + 1]
    ids = [run_program(x, program) for x in acc]
    slope = (ids[1] - ids[0]) / (acc[1] - acc[0])
    intercept = ids[0] - slope * acc[0]

    min_acc = (target_id - intercept) / slope
    return abs(min_acc - max_acc) + 2


# ********* Tests ****************


def test_part_01():
    with open("2015/day-11/test.txt") as f:
        program = f.readlines()
    assert part_01(program) == 3545


def test_part_02():
    with open("2026/day-11/test.txt") as f:
        program = f.readlines()
    print(part_02(program))


if __name__ == "__main__":
    with open("2026/day-11/input.txt") as f:
        program = f.readlines()
    print(part_01(program))
    print(part_02(program))
