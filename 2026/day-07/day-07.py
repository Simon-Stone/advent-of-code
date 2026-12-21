import re
from dataclasses import dataclass
from typing import Self


@dataclass
class Instruction:
    defines_point: str
    location: tuple[int, int] | None = None
    offset: tuple[int, int] | None = None
    from_point: str | None = None
    between_points: tuple[str, str] | None = None

    @classmethod
    def from_string(cls, s: str) -> Self:
        m = re.search(r"([A-Z]+) is at ([0-9]+),([0-9]+)", s)
        if m:
            return cls(
                defines_point=m.group(1), location=(int(m.group(2)), int(m.group(3)))
            )
        m = re.search(r"([A-Z]+) is ([+\-0-9]+),([+\-0-9]+) from ([A-Z]+)", s)
        if m:
            return cls(
                defines_point=m.group(1),
                offset=(int(m.group(2)), int(m.group(3))),
                from_point=m.group(4),
            )
        m = re.search(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", s)
        if m:
            return cls(
                defines_point=m.group(1), between_points=(m.group(2), m.group(3))
            )
        raise ValueError("Could not parse instruction string")


def read_instructions(filename: str) -> list[Instruction]:
    with open(filename) as f:
        instructions = [Instruction.from_string(s) for s in f]
    return instructions


def resolve_instruction(instruction: Instruction, locations: dict) -> bool:
    if instruction.location is not None:
        locations[instruction.defines_point] = instruction.location
        return True
    elif instruction.between_points is not None:
        a = locations.get(instruction.between_points[0])
        b = locations.get(instruction.between_points[1])
        if a is not None and b is not None:
            x = b[0] + (a[0] - b[0]) / 2
            y = b[1] + (a[1] - b[1]) / 2
            locations[instruction.defines_point] = (x, y)
            return True
    elif instruction.offset is not None:
        a = locations.get(instruction.from_point)
        if a is not None:
            x = a[0] + instruction.offset[0]
            y = a[1] + instruction.offset[1]
            locations[instruction.defines_point] = (x, y)
            return True
    return False


def find_location(instructions: list[Instruction], goal: str):
    locations: dict[str, tuple[int, int]] = {}
    while locations.get(goal) is None:
        unresolved: list[Instruction] = []
        for instruction in instructions:
            if not resolve_instruction(instruction, locations):
                unresolved.append(instruction)

        instructions = unresolved
    return f"{int(locations[goal][0])},{int(locations[goal][1])}"


def part_01(instructions: list[Instruction]):
    return find_location(instructions, "SHOVEL")


def part_02(instructions: list[Instruction]):
    pass


if __name__ == "__main__":
    instructions = read_instructions("2026/day-07/input.txt")
    print(part_01(instructions))
    print(part_02(instructions))
