def press(display: str, button: str) -> str:
    match button:
        case button if button.isdigit():
            res = display + button

        case button if button.startswith("*"):
            res = str(int(display) * int(button[1:]))

        case button if button.startswith("/"):
            res = str(int(display) // int(button[1:]))

        case button if "->" in button:
            digit, repl = button.split("->")
            res = display.replace(digit, repl)

        case "oct":
            res = oct(int(display))[2:]

        case "bksp":
            res = display[:-1] or "0"

        case _:
            raise ValueError(f"Unknown button: {button}")

    res = res.lstrip("0") or "0"
    return display if len(res) > 4 else res


def compute(data):
    """
    >>> compute("[9] [*9] [/2] [1->9] [oct] [bksp]")
    35332647
    """

    buttons: list[str] = [btn_s.strip("[]") for btn_s in data.strip().split()]
    numbers = set[int]()

    pending = [0]

    while pending:
        display = str(pending.pop())

        for button in buttons:
            new_display = press(display, button)
            new_num = int(new_display)

            if new_num not in numbers:
                numbers.add(new_num)
                pending.append(new_num)

    return sum(numbers)


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
