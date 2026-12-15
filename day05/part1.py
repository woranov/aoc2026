import itertools


def press(display: str, button: str) -> str:
    if button.isdigit():
        return display + button

    if button.startswith("*"):
        return str(int(display) * int(button[1:]))

    if button.startswith("/"):
        return str(int(display) // int(button[1:]))

    if "->" in button:
        digit, repl = button.split("->")
        return display.replace(digit, repl)

    if button == "oct":
        return oct(int(display))[2:]

    if button == "bksp":
        return display[:-1] or "0"

    raise ValueError(f"Unknown button: {button}")


def compute(data):
    """
    >>> compute("[9] [*9] [/2] [1->9] [oct] [bksp]")
    4268
    """

    buttons = [btn_s.strip("[]") for btn_s in data.strip().split()]

    numbers = set()

    for num_presses in range(1, 4):
        for combination in itertools.product(*([buttons] * num_presses)):
            display = "0"
            for button in combination:
                display = press(display, button)

            numbers.add(int(display))

    return sum(numbers)


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
