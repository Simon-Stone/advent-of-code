from itertools import product

import pytest

import re
from typing import Protocol
from dataclasses import dataclass


class Command(Protocol):
    def apply(self, value: str) -> str: ...


@dataclass(frozen=True)
class Append:
    operand: str

    def apply(self, value: str) -> str:
        if value == "0":
            return self.operand

        return value + self.operand if len(value) < 4 else value


@dataclass(frozen=True)
class Multiply:
    operand: str

    def apply(self, value: str) -> str:

        new_value = str(int(value) * int(self.operand))
        return new_value if len(new_value) < 5 else value


@dataclass(frozen=True)
class Divide:
    operand: str

    def apply(self, value: str) -> str:
        return str(int(value) // int(self.operand))


@dataclass(frozen=True)
class Replace:
    from_value: str
    to_value: str

    def apply(self, value: str) -> str:
        return value.replace(self.from_value, self.to_value)


@dataclass(frozen=True)
class Octal:
    def apply(self, value: str) -> str:
        octal = f"{int(value):o}"
        return octal if len(octal) < 5 else value


@dataclass(frozen=True)
class Remove:
    def apply(self, value: str) -> str:
        if len(value) == 1:
            return "0"
        return value[:-1]


def parse_command(command_string: str) -> Command:
    if match := re.match(r"\[([0-9]+)\]", command_string):
        return Append(operand=match.group(1))

    if match := re.match(r"\[\*([0-9]+)\]", command_string):
        return Multiply(operand=match.group(1))

    if match := re.match(r"\[/([0-9]+)\]", command_string):
        return Divide(operand=match.group(1))

    if match := re.match(r"\[([0-9]+)->([0-9]+)\]", command_string):
        return Replace(from_value=match.group(1), to_value=match.group(2))

    if command_string.strip() == "[oct]":
        return Octal()

    if command_string.strip() == "[bksp]":
        return Remove()

    raise ValueError(f"Could not parse command string: '{command_string}'")


@dataclass(frozen=True)
class State:
    display_value: str
    remaining_valid_commands: frozenset[Command]


def part_01(command_strings: list[str]) -> int:
    N_COMMANDS = 3
    commands = [parse_command(s) for s in command_strings]

    possible_numbers = set()
    for r in range(1, N_COMMANDS + 1):
        for combo in product(commands, repeat=r):
            display_value = "0"
            for command in combo:
                display_value = command.apply(display_value)
            possible_numbers.add(int(display_value))
    return sum(possible_numbers)


def part_02(command_strings: list[str]) -> int:
    seen_states: set[State] = set()

    commands = [parse_command(s) for s in command_strings]
    state = State(display_value="0", remaining_valid_commands=frozenset(commands))
    seen_states.add(state)
    to_explore: list[State] = [state]

    while to_explore:
        state = to_explore.pop()
        remaining_valid_commands: list[Command] = list(state.remaining_valid_commands)
        while remaining_valid_commands:
            command = remaining_valid_commands[0]
            to_explore.append(
                State(
                    state.display_value,
                    remaining_valid_commands=frozenset(
                        c for c in remaining_valid_commands if c != command
                    ),
                )
            )
            new_value = command.apply(state.display_value)
            if new_value == state.display_value:
                remaining_valid_commands = list(
                    c for c in state.remaining_valid_commands if c != command
                )
            else:
                remaining_valid_commands = commands
            new_state = State(
                display_value=new_value,
                remaining_valid_commands=frozenset(remaining_valid_commands),
            )
            if new_state in seen_states:
                break
            seen_states.add(new_state)
            to_explore.append(new_state)
            state = new_state

    return sum({int(state.display_value) for state in seen_states})


# ******* Tests ******************


@pytest.mark.parametrize(
    argnames="value,operand,expected",
    argvalues=[
        ("0", "3", "3"),
        ("3", "3", "33"),
    ],
)
def test_append(value: str, operand: str, expected: str):
    command = Append(operand=operand)
    assert command.apply(value) == expected


@pytest.mark.parametrize(
    argnames="value,operand,expected",
    argvalues=[
        ("0", "11", "0"),
        ("123", "11", "1353"),
    ],
)
def test_multiply(value: str, operand: str, expected: str):
    command = Multiply(operand=operand)
    assert command.apply(value) == expected


@pytest.mark.parametrize(
    argnames="value,operand,expected",
    argvalues=[
        ("118", "7", "16"),
        ("16", "7", "2"),
    ],
)
def test_divide(value: str, operand: str, expected: str):
    command = Divide(operand=operand)
    assert command.apply(value) == expected


@pytest.mark.parametrize(
    argnames="value,from_value,to_value,expected",
    argvalues=[
        ("101", "1", "8", "808"),
        ("0", "0", "8", "8"),
    ],
)
def test_replace(value: str, from_value: str, to_value: str, expected: str):
    command = Replace(from_value=from_value, to_value=to_value)
    assert command.apply(value) == expected


@pytest.mark.parametrize(
    argnames="value,expected",
    argvalues=[
        ("123", "173"),
        ("173", "255"),
    ],
)
def test_octal(value: str, expected: str):
    command = Octal()
    assert command.apply(value) == expected


@pytest.mark.parametrize(
    argnames="value,expected",
    argvalues=[
        ("26", "2"),
        ("2", "0"),
    ],
)
def test_remove(value: str, expected: str):
    command = Remove()
    assert command.apply(value) == expected


@pytest.mark.parametrize(
    argnames="raw_command,expected",
    argvalues=[
        ("[0]", Append(operand="0")),
        ("[11]", Append(operand="11")),
        ("[*11]", Multiply(operand="11")),
        ("[/18]", Divide(operand="18")),
        ("[1->8]", Replace(from_value="1", to_value="8")),
        ("[oct]", Octal()),
        ("[bksp]", Remove()),
    ],
)
def test_parse_command(raw_command: str, expected: Command):
    assert parse_command(raw_command) == expected


@pytest.fixture
def example_command_strings():
    return "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")


def test_part_01(example_command_strings):
    assert part_01(example_command_strings) == 4268


def test_part_02(example_command_strings):
    assert part_02(example_command_strings) == 35332647


if __name__ == "__main__":
    with open("2026/day-05/input.txt") as f:
        command_strings = f.read()

    print(part_01(command_strings.split(" ")))

    print(part_02(command_strings.split(" ")))
