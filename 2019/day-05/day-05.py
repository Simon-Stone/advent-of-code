def read_program(file: str) -> list[int]:
    with open(file) as f:
        program = [int(x) for x in f.read().split(",")]
    return program


def run_program(program: list[int], input: int) -> list[int]:
    finished = False
    pos = 0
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
                program[program[pos + 1]] = input
                pos += 2
            case 4:
                if modes[0] == "0":
                    a = program[program[pos + 1]]
                else:
                    a = program[pos + 1]
                print(a)
                pos += 2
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

    return program


def part_01(program: list[int]):
    return run_program(program, 1)


def part_02(program: list[int]):
    return run_program(program, 5)


if __name__ == "__main__":
    program = read_program("2019/day-05/input.txt")
    part_01(program.copy())
    part_02(program.copy())
