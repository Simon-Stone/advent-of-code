from math import sqrt
import pytest
import networkx as nx


def read_instruction_manual(instructions: list[str]) -> set[tuple[str, str]]:
    connections: set[tuple[str, str]] = set()
    for instruction in instructions:
        first, rest = instruction.split("-")
        other: list[str] = rest.split(",")
        for light in other:
            connections.add((first, light))
    return connections


def build_graph(connections: set[tuple[str, str]]) -> nx.Graph:
    G = nx.Graph()
    G.add_edges_from(connections)
    return G


def part_01(instructions: list[str]):
    connections = read_instruction_manual(instructions)
    grid = build_graph(connections)
    corners: list[str] = [node for node, degree in grid.degree() if degree == 2]
    side_length = sqrt(len(grid.nodes()))

    # Only the center node has a Manhattan distance from all corners that is
    # equal to the side length - 1:
    for node in grid.nodes():
        if all(
            nx.shortest_path_length(grid, source=node, target=corner) == side_length - 1
            for corner in corners
        ):
            return node


def part_02(instructions: list[str]) -> tuple[int, int]:
    connections = read_instruction_manual(instructions)
    grid = build_graph(connections)

    r1 = nx.shortest_path_length(grid, source="1", target="2026")
    r2 = nx.shortest_path_length(grid, source="2", target="2026")
    r3 = nx.shortest_path_length(grid, source="3", target="2026")

    candidates = set(nx.descendants_at_distance(grid, source="1", distance=r1))

    candidates = candidates.intersection(
        set(nx.descendants_at_distance(grid, source="2", distance=r2))
    )
    candidates = candidates.intersection(
        set(nx.descendants_at_distance(grid, source="3", distance=r3))
    )

    print(candidates)


# ******** Tests ***********


@pytest.fixture
def example_manual() -> list[str]:
    with open("2026/day-06/test.txt") as f:
        instructions: list[str] = [s.strip() for s in f.readlines()]
    return instructions


@pytest.fixture
def example_connections(example_manual: list[str]) -> set[tuple[str, str]]:
    return read_instruction_manual(example_manual)


def test_read_instructions_manual(example_manual: list[str]):
    connections: set[tuple[str, str]] = read_instruction_manual(example_manual)
    assert ("7", "8") in connections
    assert ("6", "9") in connections
    assert ("6", "8") in connections
    assert ("1", "4") in connections


def test_build_graph(example_connections):
    graph = build_graph(example_connections)
    assert isinstance(graph, nx.Graph)
    assert graph.number_of_nodes() == 9
    assert graph.number_of_edges() == 12


if __name__ == "__main__":
    with open("2026/day-06/input.txt") as f:
        instructions: list[str] = [s.strip() for s in f.readlines()]
    print(part_01(instructions=instructions))
    print(part_02(instructions=instructions))
