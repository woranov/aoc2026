def compute(data):
    """
    >>> compute("obbvb")
    16
    >>> compute("roygbv")
    11
    >>> compute("vbgyor")
    30
    >>> compute("vvvvvv")
    35
    """
    col_to_pos = dict(zip("roygbv", range(6)))
    pos = 0
    total = 0

    for c in data.strip():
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
