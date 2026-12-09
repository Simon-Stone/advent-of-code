def extend_step(s: str, N: int) -> str:
    letters = s[N - 1 : N - 1 + N]
    return s + letters[::-1]


def get_password(s: str, start: int, length: int):
    return s[start - 1 : start - 1 + length]


def part_01(seed: str, start: int, length: int):
    s = seed
    k = 1
    while len(s) < start + length:
        s = extend_step(s, k)
        k += 1
    return get_password(s, start, length)


def part_02(x):
    pass


# ********* Tests **********


def test_extend_step():
    assert extend_step("abcde", 1) == "abcdea"
    assert extend_step("abcdea", 2) == "abcdeacb"
    assert extend_step("abcdeacb", 3) == "abcdeacbedc"
    assert extend_step("abcdeacbedc", 4) == "abcdeacbedccaed"
    assert extend_step("abcdeacbedccaed", 5) == "abcdeacbedccaedebcae"
    assert extend_step("abcdeacbedccaedebcae", 6) == "abcdeacbedccaedebcaecdebca"
    assert (
        extend_step("abcdeacbedccaedebcaecdebca", 7)
        == "abcdeacbedccaedebcaecdebcaaccdebc"
    )
    assert extend_step("abcde", 8) == "abcde"


def test_part_01():
    assert part_01("abcde", 60, 8) == "dceacbed"


def test_part_02():
    assert part_01("abcde", 100000000000060, 8) == "edebcaac"


if __name__ == "__main__":
    print(part_01(seed="gsvckrtf", start=1476, length=16))
