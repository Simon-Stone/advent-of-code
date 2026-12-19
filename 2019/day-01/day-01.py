import pytest


def read_modules(file: str) -> list[int]:
    with open(file) as f:
        modules = [int(m) for m in f]
    return modules


def calc_fuel(mass: int):
    return mass // 3 - 2


def calc_fuel_recursive(mass: int, total_fuel: int = 0):
    fuel = calc_fuel(mass)
    if fuel > 0:
        total_fuel += fuel
        return calc_fuel_recursive(fuel, total_fuel)
    return total_fuel


def part_01(modules: list[int]) -> int:
    return sum(calc_fuel(mass) for mass in modules)


def part_02(modules: list[int]) -> int:
    return sum(calc_fuel_recursive(mass) for mass in modules)


# ********** Tests *************


@pytest.mark.parametrize(
    argnames=("mass", "expected"),
    argvalues=[
        (12, 2),
        (14, 2),
        (1969, 654),
        (100756, 33583),
    ],
)
def test_calc_fuel(mass: int, expected: int):
    assert calc_fuel(mass) == expected


@pytest.mark.parametrize(
    argnames=("mass", "expected"),
    argvalues=[
        (14, 2),
        (1969, 966),
        (100756, 50346),
    ],
)
def test_calc_fuel_recursive(mass: int, expected: int):
    assert calc_fuel_recursive(mass) == expected


if __name__ == "__main__":
    modules = read_modules("2019/day-01/input.txt")
    print(part_01(modules))
    print(part_02(modules))
