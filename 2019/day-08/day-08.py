import textwrap
from itertools import batched

import pytest


def read_encoded_image(filename: str) -> str:
    with open(filename) as f:
        return f.read().strip()


def split_layers(encoded_image: str, width: int, height: int) -> list[str]:
    return ["".join(layer) for layer in batched(encoded_image, width * height)]


def find_fewest_zeros_layer(layers: list[str]) -> int:
    min_zeros = None
    layer_idx = -1
    for idx, layer in enumerate(layers):
        n_zeros = layer.count("0")
        if min_zeros is None or n_zeros < min_zeros:
            min_zeros = n_zeros
            layer_idx = idx
    return layer_idx


def calc_result(layer: str):
    return layer.count("1") * layer.count("2")


def decode_image(layers: list[str]) -> str:
    decoded_image: list[str] = []
    for pixels in zip(*layers):
        for pixel in pixels:
            if pixel in "01":
                decoded_image.append(pixel)
                break
    return "".join(decoded_image)


def part_01(encoded_image: str):
    layers = split_layers(encoded_image, 25, 6)
    n_layer = find_fewest_zeros_layer(layers)
    return calc_result(layers[n_layer])


def part_02(encoded_image: str):
    width, height = 25, 6
    layers = split_layers(encoded_image, width, height)
    decoded_image = decode_image(layers)
    return textwrap.fill(decoded_image, width).replace("0", " ")


# ******** Tests *************
@pytest.mark.parametrize(
    argnames=("encoded_image", "width", "height", "expected"),
    argvalues=[("123456789012", 3, 2, ["123456", "789012"])],
)
def test_split_layers(encoded_image: str, width: int, height: int, expected: list[str]):
    assert split_layers(encoded_image, width, height) == expected


@pytest.mark.parametrize(
    argnames=("encoded_image", "width", "height", "expected"),
    argvalues=[("0222112222120000", 2, 2, "0110")],
)
def test_decode_image(encoded_image: str, width: int, height: int, expected: str):
    layers = split_layers(encoded_image, width, height)
    assert decode_image(layers) == expected


if __name__ == "__main__":
    encoded_image = read_encoded_image("2019/day-08/input.txt")
    print(part_01(encoded_image))
    print(part_02(encoded_image))
