_TESTCASE1_1 = """\
#...#
.....
.....
.....
#...#
"""

_TESTCASE2_1 = """\
.#...
....#
.....
#....
...#.
"""

_TESTCASE3_1 = """\
..#..
.....
#...#
.....
..#..
"""


_TESTCASE4_6 = """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""

_TESTCASE5_6 = """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

_TESTCASE6_5 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""


_TESTCASE7_196 = """\
#######
#######
#######
#######
#######
#######
#######
"""


"""
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""


type Point = tuple[int, int]


def direction(p1: Point, p2: Point) -> Point:
    return (p2[0] - p1[0], p2[1] - p1[1])


def rotate90(p: Point) -> Point:
    x, y = p
    return -y, x


def add(p1: Point, p2: Point) -> Point:
    return (p1[0] + p2[0], p1[1] + p2[1])


def compute(data):
    """
    >>> compute(_TESTCASE1_1)
    1
    >>> compute(_TESTCASE2_1)
    1
    >>> compute(_TESTCASE3_1)
    1
    >>> compute(_TESTCASE4_6)
    6
    >>> compute(_TESTCASE5_6)
    6
    >>> compute(_TESTCASE6_5)
    5
    >>> compute(_TESTCASE7_196)
    196
    """

    points = set[Point]()

    for y, row in enumerate(data.strip().splitlines()):
        for x, c in enumerate(row):
            if c == "#":
                points.add((x, y))

    total = 0

    for p1 in points:
        x1, y1 = p1

        for p2 in (
            (x2, y2) for (x2, y2) in points if (x2, y2) != p1 and x2 > x1 and y2 >= y1
        ):
            x2, y2 = p2

            dirvec = direction(p1, p2)
            p3 = add(p2, rotate90(dirvec))
            p4 = add(p3, rotate90(rotate90(dirvec)))
            if p3 in points and p4 in points:
                total += 1

    return total


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
