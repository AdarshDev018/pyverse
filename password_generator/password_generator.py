import secrets
import string


def make_password(length, use_symbols):
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits]

    if use_symbols:
        groups.append("!@#$%^&*?")

    password = [secrets.choice(group) for group in groups]
    everything = "".join(groups)

    while len(password) < length:
        password.append(secrets.choice(everything))

    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def ask_length():
    while True:
        answer = input("Password length (8 to 64): ").strip()
        if answer.isdigit() and 8 <= int(answer) <= 64:
            return int(answer)
        print("Please enter a number between 8 and 64.")


length = ask_length()
use_symbols = input("Include symbols? (y/n): ").strip().lower() == "y"

print("\nHere are three options:")
for _ in range(3):
    print(make_password(length, use_symbols))
