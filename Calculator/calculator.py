def ask_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("That is not a number, try again.")


def calculate(first, sign, second):
    if sign == "+":
        return first + second
    if sign == "-":
        return first - second
    if sign == "*":
        return first * second
    if sign == "/":
        if second == 0:
            return None
        return first / second


while True:
    first = ask_number("First number: ")
    sign = input("Operation (+ - * /): ").strip()

    if sign not in ("+", "-", "*", "/"):
        print("I don't know that operation.")
        continue

    second = ask_number("Second number: ")
    result = calculate(first, sign, second)

    if result is None:
        print("You can't divide by zero.")
    else:
        print(f"Answer: {result:g}")

    if input("One more? (y/n): ").strip().lower() != "y":
        break
