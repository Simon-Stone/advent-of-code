from itertools import combinations
import math


def calc_target_weight(packages: list[int], n_bags=3) -> float:
    return sum(packages) / n_bags


def part_01(packages: list[int]):
    target_weight = calc_target_weight(packages)

    for n_packages in range(1, len(packages) + 1):
        # Find n_packages that add up to the target_weight
        options = [
            combo
            for combo in combinations(packages, n_packages)
            if sum(combo) == target_weight
        ]
        if options:
            for option in options:
                # Check if remaining packages can be split up
                remaining_packages = [p for p in packages if p not in option]
                for n in range(1, len(remaining_packages)):
                    more_options = [
                        x
                        for x in combinations(remaining_packages, n)
                        if sum(x) == target_weight
                    ]
                    if more_options:
                        for bag in more_options:
                            final_remaining_packages = [
                                p for p in remaining_packages if p not in bag
                            ]
                            if sum(final_remaining_packages) == target_weight:
                                return math.prod(option)


def part_02(packages: list[int]):
    target_weight = calc_target_weight(packages, n_bags=4)

    for n_packages in range(1, len(packages) + 1):
        # Find n_packages that add up to the target_weight
        options = [
            combo
            for combo in combinations(packages, n_packages)
            if sum(combo) == target_weight
        ]
        if options:
            for option in options:
                # Check if remaining packages can be split up
                remaining_packages = [p for p in packages if p not in option]
                for n in range(1, len(remaining_packages)):
                    more_options = [
                        x
                        for x in combinations(remaining_packages, n)
                        if sum(x) == target_weight
                    ]
                    if more_options:
                        for bag in more_options:
                            more_remaining_packages = [
                                p for p in remaining_packages if p not in bag
                            ]
                            for n in range(1, len(more_remaining_packages)):
                                even_more_options = [
                                    x
                                    for x in combinations(more_remaining_packages, n)
                                    if sum(x) == target_weight
                                ]
                                if even_more_options:
                                    for b in even_more_options:
                                        final_remaining_packages = [
                                            p
                                            for p in more_remaining_packages
                                            if p not in b
                                        ]
                                        if (
                                            sum(final_remaining_packages)
                                            == target_weight
                                        ):
                                            return math.prod(option)


if __name__ == "__main__":
    with open("2015/day-24/input.txt") as f:
        packages = [int(x) for x in f.readlines()]
    print(part_01(packages))
    print(part_02(packages))
