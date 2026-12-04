from dataclasses import dataclass
from typing import Self
import networkx as nx


@dataclass
class Device:
    name: str
    out_to: list[Self] | None = None

    @classmethod
    def from_string(cls, s: str) -> Self:
        name, others = s.split(":")
        out_to = others.split()
        return cls(
            name=name,
            out_to=[Device(name=device) for device in out_to],
        )


def part_01(devices: list[Device]):
    G = nx.DiGraph()
    for device in devices:
        G.add_node(device.name)
        if device.out_to is None:
            continue
        for other in device.out_to:
            G.add_edge(device.name, other.name)

    return len(list(nx.all_simple_paths(G=G, source="you", target="out")))


def part_02(devices: list[Device]):
    G = nx.DiGraph()
    for device in devices:
        G.add_node(device.name)
        if device.out_to is None:
            continue
        for other in device.out_to:
            G.add_edge(device.name, other.name)

    # paths = [
    #     path
    #     for path in nx.all_simple_paths(G=G, source="svr", target="dac")
    #     # if "fft" in path
    # ]

    return len(list(nx.all_simple_paths(G=G, source="fft", target="dac")))


if __name__ == "__main__":
    with open("2025/day-11/input.txt") as f:
        devices = [Device.from_string(s) for s in f.readlines()]

    # print(part_01(devices))
    print(part_02(devices))
