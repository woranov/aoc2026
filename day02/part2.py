def compute(data):
    """
    # >>> compute("rybryb")
    # 32
    >>> compute("vrvbvg")
    33
    >>> compute("groovyyoyo")
    55
    >>> compute("roygbvroygbvroygbv")
    103
    """
    col_to_pos = dict(zip("roygbv", range(6)))
    pos = 0
    total = 0

    program = data.strip()
    program = sorted(program, key=lambda c: col_to_pos[c] or 6, reverse=True)

    for c in program:
        new_pos = col_to_pos[c]
        dist = new_pos - pos
        if dist <= 0:
            dist += 6

        total += dist
        pos = new_pos

    return total


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
