def parse_grid(raw_grid: str) -> set[tuple[int, int]]:
    """
    Parse the grid as a sparse representation storing coordinates
    of each tree (#)
    """
    grid: set[tuple[int, int]] = set()
    for row_idx, row in enumerate(raw_grid.split()):
        for col_idx, square in enumerate(row.strip()):
            if square == "#":
                grid.add((row_idx, col_idx))
    return grid


def is_square(
    tree_nw: tuple[int, int], tree_ne: tuple[int, int], grid: set[tuple[int, int]]
) -> bool:
    """
    Determines whether a square can be formed by using tree_nw and and tree_ne for the
    top-left- and top-right-most corners.
    """
    edge_vector = (tree_ne[0] - tree_nw[0], tree_ne[1] - tree_nw[1])
    tree_se = (tree_ne[0] + edge_vector[1], tree_ne[1] - edge_vector[0])
    tree_sw = (tree_nw[0] + edge_vector[1], tree_nw[1] - edge_vector[0])
    return tree_se in grid and tree_sw in grid


def part_01(grid: set[tuple[int, int]]) -> int:
    n_squares = 0
    for tree_nw in grid:
        # Any tree to the right in the same row is a candidate for a possible top-right
        # tree in the square
        candidate_trees: set[tuple[int, int]] = {
            tree for tree in grid if tree[0] == tree_nw[0] and tree[1] > tree_nw[1]
        }
        for tree_ne in candidate_trees:
            if is_square(tree_nw, tree_ne, grid):
                n_squares += 1
    return n_squares


def part_02(grid: set[tuple[int, int]]) -> int:
    n_squares = 0
    for tree_nw in grid:
        # Any tree to the right in the same row OR below is a candidate for a possible
        # top-right tree in the square
        candidate_trees: set[tuple[int, int]] = {
            tree for tree in grid if tree[0] >= tree_nw[0] and tree[1] > tree_nw[1]
        }
        for tree_ne in candidate_trees:
            if is_square(tree_nw, tree_ne, grid):
                n_squares += 1
    return n_squares


# ************ Tests ****************


def _read_example_grids(filename: str) -> list[tuple[set[tuple[int, int]], int]]:
    from itertools import batched

    with open(filename) as f:
        examples: list[str] = f.read().split("\n\n")

    test_cases: list[tuple[set[tuple[int, int]], int]] = list()
    for example_grid, n_squares in batched(examples, 2):
        grid: set[tuple[int, int]] = parse_grid(example_grid)
        test_cases.append((grid, int(n_squares)))
    return test_cases


def test_part_01():
    test_cases: list[tuple[set[tuple[int, int]], int]] = _read_example_grids(
        "2026/day-03/test.txt"
    )
    for grid, expected in test_cases:
        assert part_01(grid) == expected


def test_part_02():
    test_cases: list[tuple[set[tuple[int, int]], int]] = _read_example_grids(
        "2026/day-03/test_02.txt"
    )
    for grid, expected in test_cases:
        assert part_02(grid) == expected


if __name__ == "__main__":
    with open("2026/day-03/input.txt") as f:
        raw_grid: str = f.read()
    grid: set[tuple[int, int]] = parse_grid(raw_grid)
    print(part_01(grid))
    print(part_02(grid))
