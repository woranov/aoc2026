import collections
import functools
import operator

_TESTCASE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def compute(data):
    """
    >>> compute(_TESTCASE)
    193050
    """
    nums = map(int, data.splitlines())
    nums_counts = collections.Counter(nums)
    return functools.reduce(
        operator.mul, (num for num, _ in nums_counts.most_common()[-3:]), initial=1
    )


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
