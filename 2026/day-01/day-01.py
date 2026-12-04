import pytest
from functools import reduce
from collections import defaultdict


def read_id_list(filename: str) -> list[int]:
    with open(filename) as f:
        ids: list[int] = [int(id) for id in f.readlines()]
    return ids


def sort_ids_by_count(ids: list[int]) -> list[int]:
    count: defaultdict[int, int] = defaultdict(int)
    for id in ids:
        count[id] += 1
    return [id for id, _ in sorted(count.items(), key=lambda item: item[1])]


def reduce_ids(ids: list[int]) -> int:
    return reduce(lambda x, y: x * y, ids)


def part_01(ids: list[int]) -> int:
    return reduce_ids(sort_ids_by_count(ids)[-3:])


def part_02(ids: list[int]) -> int:
    return reduce_ids(sort_ids_by_count(ids)[:3])


@pytest.fixture
def example_ids() -> list[int]:
    return read_id_list("2026/day-01/test.txt")


def test_part_01(example_ids: list[int]) -> None:
    assert part_01(example_ids) == 186276


def test_part_02(example_ids: list[int]) -> None:
    assert part_02(example_ids) == 193050


if __name__ == "__main__":
    print(part_01(ids=read_id_list(filename="2026/day-01/input.txt")))
    print(part_02(ids=read_id_list(filename="2026/day-01/input.txt")))
