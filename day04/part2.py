import itertools
from collections import defaultdict
from collections.abc import Iterator
from typing import Literal

_TESTCASE = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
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
    pats = [pattern]

    while pattern := pats.pop():
        was_valid = False

        for pat in check(pattern, code):
            if pat is True:
                return pattern

            was_valid = True
            pats.append(pat)

        if was_valid:
            continue

        if len(pattern) == 1:
            pats.append("??")
        else:
            pats.extend([f"?{pattern}", f"{pattern}?"])

    assert False


def compute(data):
    """
    >>> compute(_TESTCASE)
    16
    """
    row = "".join(data.strip().splitlines())
    return len(find_pattern(code=row))


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
