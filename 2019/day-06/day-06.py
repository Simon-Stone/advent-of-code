import networkx as nx


def read_orbits(filename: str) -> list[tuple[str, str]]:
    with open(filename) as f:
        orbits = [tuple(line.strip().split(")", maxsplit=1)) for line in f]
    return orbits


def part_01(orbits: list[tuple[str, str]]):
    G = nx.DiGraph()
    G.add_edges_from(orbits)
    total_connections = 0

    for node in G.nodes:
        total_connections += len(nx.ancestors(G, node))
    return total_connections


def part_02(orbits: list[tuple[str, str]]) -> float:
    G = nx.Graph()
    G.add_edges_from(orbits)
    return nx.shortest_path_length(G, source="YOU", target="SAN") - 2


if __name__ == "__main__":
    orbits = read_orbits("2019/day-06/input.txt")
    print(part_01(orbits))
    print(part_02(orbits))
