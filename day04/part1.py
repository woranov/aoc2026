import itertools
from collections import defaultdict
from collections.abc import Iterator
from typing import Literal

_TESTCASE = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""


def seq(pattern: str) -> Iterator[str]:
    return itertools.chain.from_iterable(itertools.repeat(pattern))


def check(pattern: str, code: str) -> Iterator[str | Literal[True]]:
    cand_replacements = defaultdict(lambda: set("roygbv"))

    for i, (pat_c, code_c) in enumerate(zip(seq(pattern), code)):
        pat_idx = i % len(pattern)

        if pat_c == "?" == code_c:
            continue

        if pat_c == "?":
            cand_replacements[pat_idx].intersection_update(set(code_c))
            if not cand_replacements[pat_idx]:
                return False
            continue

        if code_c == "?":
            continue

        if pat_c != code_c:
            return False

    for i, cands in cand_replacements.items():
        for c in cands:
            yield pattern[:i] + c + pattern[i + 1 :]

    yield True


def find_pattern(pattern: str = "?", *, code: str) -> str:
    for pat in check(pattern, code):
        if pat is True:
            return pattern
        return find_pattern(pat, code=code)

    if len(pattern) == 1:
        new_pats = ["??"]
    else:
        new_pats = [f"?{pattern}", f"{pattern}?"]

    return min([find_pattern(p, code=code) for p in new_pats], key=len)


def compute(data):
    """
    >>> compute(_TESTCASE)
    16
    """
    total = 0
    for row in data.strip().splitlines():
        total += len(find_pattern(code=row))

    return total


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
