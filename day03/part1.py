_TESTCASE1_1 = """\
#...#
.....
.....
.....
#...#
"""
_TESTCASE2_1 = """\
.#..#
.....
.....
.#..#
.....
"""
_TESTCASE3_1 = """\
.....
.....
.##..
.##..
.....
"""
_TESTCASE4_1 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""


_TESTCASE5_2 = """\
#..#
.##.
.##.
#..#
"""

_TESTCASE6_2 = """\
#...#
.....
..#.#
.....
#.#.#
"""
_TESTCASE7_2 = """\
.##..
.##.#
.....
#.##.
..##.
"""

_TESTCASE8_2 = """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""

_TESTCASE9_5 = """\
#.#.#
.....
#.#.#
.....
#.#.#
"""

_TESTCASE10_30 = """\
#####
#####
#####
#####
#####
"""


type Point = tuple[int, int]


def compute(data):
    """
    >>> compute(_TESTCASE1_1)
    1
    >>> compute(_TESTCASE2_1)
    1
    >>> compute(_TESTCASE3_1)
    1
    >>> compute(_TESTCASE4_1)
    1
    >>> compute(_TESTCASE5_2)
    2
    >>> compute(_TESTCASE6_2)
    2
    >>> compute(_TESTCASE7_2)
    2
    >>> compute(_TESTCASE8_2)
    2
    >>> compute(_TESTCASE9_5)
    5
    >>> compute(_TESTCASE10_30)
    30
    """

    points = set[Point]()

    for y, row in enumerate(data.strip().splitlines()):
        for x, c in enumerate(row):
            if c == "#":
                points.add((x, y))

    total = 0

    for x1, y1 in points:
        total += sum(
            1
            for (x2, y2) in points
            if x1 < x2
            and y1 < y2
            and x2 - x1 == y2 - y1
            and (x1, y2) in points
            and (x2, y1) in points
        )

    return total


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
