from itertools import combinations, groupby, pairwise
from operator import itemgetter
from typing import Iterable, Literal


Point = tuple[int, int]


class Rectangle:

    def __init__(self, corners: tuple[Point, Point]):
        self.corners = sorted(corners, key=lambda x: x[0])

    @property
    def left_corner(self) -> Point:
        return self.corners[0]

    @property
    def right_corner(self) -> Point:
        return self.corners[1]

    @property
    def top_corner(self) -> Point:
        return sorted(self.corners, key=lambda x: x[1])[0]

    @property
    def bottom_corner(self) -> Point:
        return sorted(self.corners, key=lambda x: x[1])[-1]

    def __repr__(self) -> str:
        return str(self.corners)

    def __contains__(self, x: Point) -> bool:
        return (
            self.left_corner[0] <= x[0] <= self.right_corner[0]
            and self.top_corner[1] <= x[1] <= self.bottom_corner[1]
        )

    def size(self) -> int:
        a, b = self.corners
        return (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1)

    def tiles(self) -> list[Point]:
        _tiles: list[Point] = []
        for i in range(self.left_corner[0], self.right_corner[0] + 1):
            for j in range(self.top_corner[1], self.bottom_corner[1] + 1):
                _tiles.append(Point([i, j]))
        return _tiles


def print_floor(max_row: int, max_col: int, tiles: list[Point]):
    floor = [["."] * (max_col + 1) for _ in range(max_row + 1)]
    for tile in tiles:
        floor[tile[1]][tile[0]] = "X"
    print("\n".join("".join(row) for row in floor))


def get_sorted_rectangles(red_tiles: list[Point]) -> list[Rectangle]:
    rectangles = [Rectangle(corners) for corners in combinations(red_tiles, r=2)]

    return sorted(rectangles, key=lambda x: x.size(), reverse=True)


def get_contour_tiles(red_tiles: list[Point]) -> set[Point]:
    contour_tiles: set[Point] = set()
    for a, b in pairwise(red_tiles + [red_tiles[0]]):
        contour_tiles.update([a, b])
        for i in range(min(a[0], b[0]), max(a[0], b[0]) + 1):
            for j in range(min(a[1], b[1]), max(a[1], b[1]) + 1):
                contour_tiles.add((i, j))
    return contour_tiles


def get_all_tiles(red_tiles: list[Point]) -> list[Point]:
    max_col = max(tile[0] for tile in red_tiles)
    max_row = max(tile[1] for tile in red_tiles)
    return [(c, r) for c in range(max_col + 1) for r in range(max_row + 1)]


def cast_ray(
    x: Point,
    contour_tiles: Iterable[Point],
    direction: Literal["up", "left", "down", "right"],
) -> list[int]:
    intersections = []
    for t in contour_tiles:
        if direction == "up":
            if t[0] == x[0] and t[1] < x[1]:
                intersections.append(t[1])
                continue
        if direction == "left":
            if t[1] == x[1] and t[0] < x[0]:
                intersections.append(t[0])
                continue
        if direction == "down":
            if t[0] == x[0] and t[1] > x[1]:
                intersections.append(t[1])
                continue
        if direction == "right":
            if t[1] == x[1] and t[0] > x[0]:
                intersections.append(t[0])
                continue
    return sorted(intersections)


def is_inside(tile: Point, contour_tiles: Iterable[Point]) -> bool:
    n_intersections = 0
    for direction in ["up", "left", "down", "right"]:
        contour_intersections = cast_ray(tile, contour_tiles, direction)

        offset = 0
        for k, g in groupby(enumerate(contour_intersections), lambda x: x[0] - x[1]):
            consecutive_tiles = list(map(itemgetter(1), g))
            # Consecutive "intersections" count once (ray going along the contour)
            n_intersections += 1

        if n_intersections > 0:
            break

    if n_intersections > 0 and n_intersections % 2:
        return True
    return False


def get_green_tiles(red_tiles: list[Point]) -> list[Point]:
    all_tiles = get_all_tiles(red_tiles)
    contour_tiles = get_contour_tiles(red_tiles)
    max_col = max(tile[0] for tile in red_tiles)
    max_row = max(tile[1] for tile in red_tiles)
    print_floor(max_row=max_row, max_col=max_col, tiles=contour_tiles)
    inside_tiles = set()
    for tile in all_tiles:
        if tile in contour_tiles:
            continue
        if is_inside(tile, contour_tiles):
            inside_tiles.add(tile)
    inside_tiles.update(contour_tiles)
    print("-" * 20)
    print_floor(max_row=max_row, max_col=max_col, tiles=inside_tiles)
    return list(inside_tiles)


def part_1(red_tiles: list[Point]) -> int:
    sorted_rectangles = get_sorted_rectangles(red_tiles)
    return sorted_rectangles[0].size()


def part_2(red_tiles: list[Point]) -> int | None:
    green_tiles = get_green_tiles(red_tiles)
    sorted_rectangles = get_sorted_rectangles(red_tiles)
    for rectangle in sorted_rectangles:
        for tile in rectangle.tiles():
            if tile not in green_tiles + red_tiles:
                break
        else:
            return rectangle.size()
    return None


if __name__ == "__main__":
    with open("2025/day-09/test.txt") as f:
        red_tiles = [Point(map(int, line.strip().split(","))) for line in f.readlines()]

    print("Part 1:", part_1(red_tiles))
    print("Part 2:", part_2(red_tiles))
